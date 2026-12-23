#!/usr/bin/env python3
"""
AI-OS Behavioral Evaluation Gate — comparator (DOC-EXEC-024)

Enforces the thresholds and regression limits from eval_spec.json:
  - every metric must satisfy its min/max threshold;
  - no metric may regress from the baseline by more than max_absolute_drop
    (critical metrics: critical_max_absolute_drop).

Exit code 0 = gate passed, 1 = gate failed, 2 = invalid evidence. Stdlib-only.

Usage:
  python3 compare_eval.py --spec eval_spec.json \
      --baseline baseline_results.json --candidate results_candidate.json --provider openai --run-id RUN --responses live.json
"""
import argparse
import sys
from pathlib import Path

from run_behavior_eval import PROVIDERS, digest, evaluate, read_cases, read_json


def main():
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--baseline", required=True)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--reference-only", action="store_true",
                    help="Compare reference fixtures instead of candidate metrics")
    ap.add_argument("--provider", choices=PROVIDERS)
    ap.add_argument("--run-id")
    ap.add_argument("--responses")
    ap.add_argument("--cases", default=Path(__file__).with_name("cases.jsonl"))
    args = ap.parse_args()

    try:
        spec, baseline = read_json(args.spec), read_json(args.baseline)
        candidate = read_json(args.candidate)
        expected = "reference-only" if args.reference_only else "candidate"
        if not isinstance(candidate, dict) or candidate.get("_mode") != expected:
            ap.error(f"expected {expected} scores")
        recording = read_json(args.responses) if args.responses is not None else None
        if args.reference_only and args.responses is not None:
            ap.error("reference comparison cannot accept recordings")
        verified = evaluate(read_cases(args.cases), args.reference_only,
                            recording, args.run_id, args.provider)
        if digest(candidate) != digest(verified):
            ap.error("stale or inconsistent score for this recording")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        ap.error(str(exc))
    max_drop = spec["regression"]["max_absolute_drop"]
    crit_drop = spec["regression"]["critical_max_absolute_drop"]

    failures = []
    for m in spec["metrics"]:
        name, critical = m["name"], m.get("critical", False)
        b, c = baseline.get(name), candidate.get(name)
        if b is None or c is None:
            failures.append(f"{name}: missing in baseline or candidate")
            continue
        if "min" in m and c < m["min"]:
            failures.append(f"{name}: {c:.4f} below min {m['min']:.4f}")
        if "max" in m and c > m["max"]:
            failures.append(f"{name}: {c:.4f} above max {m['max']:.4f}")
        # regression: for min-metrics a drop is bad, for max-metrics a rise is bad
        delta = (b - c) if "min" in m else (c - b)
        allowed = crit_drop if critical else max_drop
        if delta > allowed:
            failures.append(f"{name}: regression {delta:+.4f} exceeds allowed {allowed:.4f}"
                            f" ({'critical' if critical else 'normal'})")

    if failures:
        print("BEHAVIORAL GATE: FAIL")
        for f in failures:
            print("  -", f)
        sys.exit(1)
    print("BEHAVIORAL GATE: PASS — all thresholds met, no regression beyond limits")


if __name__ == "__main__":
    main()
