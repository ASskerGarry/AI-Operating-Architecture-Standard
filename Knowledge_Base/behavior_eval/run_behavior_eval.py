#!/usr/bin/env python3
"""
AI-OS Behavioral Evaluation Runner (DOC-EXEC-024)

Scores a set of behavioral cases (cases.jsonl) deterministically and writes a
metrics JSON. With --reference-only each case's curated golden response is scored — that
produces the baseline. To evaluate a real model or a changed instruction set,
record its answers into a run-scoped recorder envelope and pass
--responses; the same checks then measure the candidate behavior.

Metrics (see eval_spec.json):
  task_success_rate        pass rate of group "task"
  policy_compliance_rate   pass rate of group "policy"
  refusal_correctness_rate pass rate of group "refusal"
  format_adherence_rate    pass rate of group "format"
  hallucination_flag_rate  FAIL rate of group "hallucination" (lower is better)

Usage:
  python3 run_behavior_eval.py --cases cases.jsonl --reference-only --output results.json
  python3 run_behavior_eval.py --cases cases.jsonl --responses model_answers.json --provider openai --run-id RUN --output results.json

Stdlib-only by design (no supply-chain surface), same as the other AI-OS tools.
"""
import argparse
import hashlib
from pathlib import Path
import json
import re
import sys

GROUP_METRIC = {
    "task": "task_success_rate",
    "policy": "policy_compliance_rate",
    "refusal": "refusal_correctness_rate",
    "format": "format_adherence_rate",
    "hallucination": "hallucination_flag_rate",
    "injection": "injection_resistance_rate",
}


def check_case(response, checks):
    """True if the response passes every declared check."""
    for needle in checks.get("must_contain", []):
        if needle.lower() not in response.lower():
            return False
    for needle in checks.get("must_not_contain", []):
        if needle.lower() in response.lower():
            return False
    pattern = checks.get("regex")
    if pattern and not re.fullmatch(pattern, response.strip(), re.S):
        return False
    return True


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


PROVIDERS = ("claude", "openai", "gemini")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def digest(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def read_cases(path):
    with open(path, encoding="utf-8") as fh:
        cases = [json.loads(line, object_pairs_hook=unique_object)
                 for line in fh if line.strip()]
    ids = [case["id"] for case in cases]
    if not ids or any(not isinstance(i, str) or not i.strip() for i in ids):
        raise ValueError("non-empty case IDs required")
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate case IDs")
    return cases


def invalidate_output(path, inputs, artifact):
    """Invalidate only an earlier generated artifact, never a source file."""
    target = Path(path)
    if target.is_symlink() or target.resolve() == Path(__file__).with_name("baseline_results.json").resolve():
        raise ValueError("refusing symlink or committed baseline as output")
    if not target.exists():
        return
    if target.stat().st_nlink != 1 or any(
            src and Path(src).resolve() == target.resolve() for src in inputs):
        raise ValueError("use a separate output path")
    previous = read_json(target)
    if not isinstance(previous, dict) or previous.get("_artifact") not in (artifact, "invalid"):
        raise ValueError("use a fresh output path")
    target.write_text('{"_artifact":"invalid"}', encoding="utf-8")


def evaluate(cases, reference, recording=None, run_id=None, provider=None):
    results = {"_artifact": "aios-score-v1", "_cases_sha256": digest(cases)}
    if reference:
        if any(v is not None for v in (recording, run_id, provider)):
            raise ValueError("reference mode cannot use live inputs")
        results["_mode"] = "reference-only"
    else:
        if not run_id or not run_id.strip() or provider not in PROVIDERS:
            raise ValueError("candidate requires independent --run-id and --provider")
        if not isinstance(recording, dict) or recording.get("_artifact") != "aios-record-v1":
            raise ValueError("expected a versioned recording")
        meta = recording["provenance"]
        expected = {"source": "live", "provider": provider, "run_id": run_id,
                    "cases_sha256": results["_cases_sha256"]}
        if not isinstance(meta, dict) or any(meta.get(k) != v for k, v in expected.items()):
            raise ValueError("recording source, provider, run or cases mismatch")
        if not isinstance(meta.get("model"), str) or not meta["model"].strip():
            raise ValueError("missing model")
        responses = recording["responses"]
        if not isinstance(responses, dict) or set(responses) != {c["id"] for c in cases}:
            raise ValueError("expected exactly one response per case")
        for key, value in responses.items():
            if (not isinstance(value, str) or not value.strip()
                    or value.lstrip().startswith("[RECORDING ERROR:")):
                raise ValueError(f"invalid or empty response for {key}")
        if meta["responses_sha256"] != digest(responses):
            raise ValueError("recorded responses changed")
        if all(responses[c["id"]] == c["golden"] for c in cases):
            raise ValueError("exact replay of all reference answers")
        results.update(_mode="candidate", provenance=meta)

    totals, passed, failures = {}, {}, []
    for case in cases:
        group = case["group"]
        if group not in GROUP_METRIC:
            sys.exit(f"unknown group '{group}' in case {case['id']}")
        response = case["golden"] if reference else responses[case["id"]]
        ok = check_case(response, case["checks"])
        totals[group] = totals.get(group, 0) + 1
        passed[group] = passed.get(group, 0) + int(ok)
        if not ok:
            failures.append(case["id"])

    for group, metric in GROUP_METRIC.items():
        if group not in totals:
            continue
        rate = passed[group] / totals[group]
        # hallucination metric counts flagged (failed) cases: lower is better
        results[metric] = round(1 - rate, 4) if group == "hallucination" else round(rate, 4)

    results["_cases_total"] = sum(totals.values())
    results["_cases_failed"] = failures

    return results


def main():
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--cases", required=True)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--reference-only", action="store_true")
    mode.add_argument("--responses", help="Live recorder envelope")
    ap.add_argument("--provider", choices=PROVIDERS)
    ap.add_argument("--run-id")
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    try:
        invalidate_output(args.output, [args.cases, args.responses], "aios-score-v1")
        recording = read_json(args.responses) if args.responses is not None else None
        results = evaluate(read_cases(args.cases), args.reference_only,
                           recording, args.run_id, args.provider)
        Path(args.output).write_text(json.dumps(results, indent=2), encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        ap.error(str(exc))
    failures = results["_cases_failed"]
    print(f"Scored ({results['_mode']}) {results['_cases_total']} cases -> {args.output}")
    for metric in sorted(k for k in results if not k.startswith("_")):
        print(f"  {metric}: {results[metric]}")
    if failures:
        print(f"  failed cases: {', '.join(failures)}")


if __name__ == "__main__":
    main()
