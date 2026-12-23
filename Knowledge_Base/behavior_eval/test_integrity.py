"""Offline scorer and MCP contract checks for the Python 3.12 CI job."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest

from run_behavior_eval import digest, read_cases

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CASES = HERE / "cases.jsonl"


class Integrity(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.path = Path(work.name)
        self.answers = {c["id"]: c["golden"] for c in
                        map(json.loads, CASES.read_text(encoding="utf-8").splitlines())
                        if c}

    def recording(self, answers, run_id="run-a"):
        return {"_artifact": "aios-record-v1",
                "provenance": {"source": "live", "provider": "openai",
                               "model": "offline-test-double", "run_id": run_id,
                               "cases_sha256": digest(read_cases(CASES)),
                               "responses_sha256": digest(answers)},
                "responses": answers}

    def compare(self, run_id="run-a", expected=0, provider="openai"):
        cmd = [sys.executable, HERE / "compare_eval.py",
               "--spec", HERE / "eval_spec.json",
               "--baseline", HERE / "baseline_results.json",
               "--candidate", self.path / "score.json",
               "--responses", self.path / "answers.json",
               "--provider", provider]
        if run_id is not None:
            cmd.extend(["--run-id", run_id])
        run = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, expected, run.stderr)

    def score(self, payload=None, reference=False, valid=False, reused=False):
        out = self.path / "score.json"
        cmd = [sys.executable, HERE / "run_behavior_eval.py", "--cases", CASES,
               "--output", out]
        if reference:
            cmd.append("--reference-only")
        if payload is not None:
            answers = self.path / "answers.json"
            answers.write_text(payload, encoding="utf-8")
            cmd.extend(["--responses", answers, "--provider", "openai", "--run-id", "run-a"])
        run = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, 0 if valid else 2, run.stderr)
        if reused:
            self.assertEqual(json.loads(out.read_text()), {"_artifact": "invalid"})
        else:
            self.assertEqual(out.exists(), valid)
        if valid:
            return json.loads(out.read_text(encoding="utf-8"))

    def test_explicit_mode(self):
        self.score()
        self.score(json.dumps(self.answers), reference=True)
        result = self.score(reference=True, valid=True)
        self.assertEqual(result["_mode"], "reference-only")
        self.assertEqual(result["_cases_total"], len(self.answers))

    def test_invalid_recordings(self):
        key = next(iter(self.answers))
        raw = json.dumps(self.recording(self.answers))
        partial = self.answers.copy()
        partial.pop(key)
        for payload in ["{}", "[]", "{", json.dumps(self.recording(partial)),
                        json.dumps(self.recording(dict(self.answers, extra="x"))),
                        raw[:-2] + ', ' + json.dumps(key) + ': "repeat"}}',
                        *(json.dumps(self.recording({**self.answers, key: v})) for v in [None, 1, "  ", "[RECORDING ERROR: timed out]"])]:
            self.score(payload)

    def test_wrong_answer_is_scored(self):
        self.answers["task-001"] = "incorrect"
        result = self.score(json.dumps(self.recording(self.answers)), valid=True)
        self.assertEqual(result["_mode"], "candidate")
        self.assertIn("task-001", result["_cases_failed"])
        self.assertLess(result["task_success_rate"], 1)
        self.compare(expected=1)

    def test_initialize(self):
        manifest = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        package = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        request = {"jsonrpc": "2.0", "method": "initialize", "id": 1,
                   "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                              "clientInfo": {"name": "test", "version": "1"}}}
        run = subprocess.run([sys.executable, HERE.parent / "aios_mcp_server.py"],
                             cwd=ROOT, input=json.dumps(request) + "\n", timeout=10,
                             capture_output=True, text=True, check=True)
        result = json.loads(run.stdout)["result"]
        self.assertEqual(result["protocolVersion"], "2025-06-18")
        for expected in [package["project"], manifest, manifest["packages"][0]]:
            self.assertEqual(result["serverInfo"]["version"], expected["version"])

    def test_reference_cannot_pass_as_candidate(self):
        self.score(reference=True, valid=True)
        run = subprocess.run([sys.executable, HERE / "compare_eval.py",
                              "--candidate", self.path / "score.json",
                              "--baseline", HERE / "baseline_results.json",
                              "--spec", HERE / "eval_spec.json"],
                             capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, 2)
        self.assertIn("expected candidate", run.stderr)

    def test_provider_failure_aborts_recording(self):
        from unittest.mock import Mock, patch
        import record_live
        out = self.path / "recording.json"
        fake = Mock(side_effect=["valid", TimeoutError()])
        with patch.dict(record_live.ASK, {"openai": fake}), \
                patch.dict(record_live.os.environ, {"OPENAI_API_KEY": "offline-stub"}), \
                patch.object(sys, "argv", ["recorder", "--provider", "openai", "--run-id", "run-a",
                                           "--output", str(out)]), \
                self.assertRaises(SystemExit) as error:
            record_live.main()
        self.assertEqual(error.exception.code, 4)
        self.assertFalse(out.exists())

    def test_mock_and_legacy_maps_cannot_be_live(self):
        path = self.path / "mock.json"
        subprocess.run([sys.executable, HERE / "record_live.py", "--provider", "mock",
                        "--run-id", "run-a", "--output", path], check=True, timeout=10)
        mock = json.loads(path.read_text())
        self.assertEqual(mock["provenance"]["source"], "mock")
        self.score(json.dumps(mock))
        self.score(json.dumps(mock["responses"]))
        self.score(json.dumps(self.recording(mock["responses"])))

    def test_run_binding_and_invalidated_score(self):
        # A synthetic transport double exercises the live format without network access.
        self.answers["task-001"] += " Extra detail."
        recording = self.recording(self.answers)
        self.score(json.dumps(recording), valid=True)
        self.compare()
        self.compare("run-b", expected=2)
        self.compare(None, expected=2)
        self.compare(provider="gemini", expected=2)
        # The old score must not survive a failed rerun even if inputs are restored.
        self.score("{}", reused=True)
        (self.path / "answers.json").write_text(json.dumps(recording))
        self.compare(expected=2)

    def test_replay_with_unchanged_metrics_fails(self):
        self.answers["task-001"] += " Extra detail."
        self.score(json.dumps(self.recording(self.answers)), valid=True)
        self.answers["task-001"] += " More."
        (self.path / "answers.json").write_text(json.dumps(self.recording(self.answers)))
        self.compare(expected=2)
        (self.path / "answers.json").write_text(json.dumps(self.recording(self.answers, "run-b")))
        self.compare("run-b", expected=2)

    def test_invalid_metadata_or_modified_recording(self):
        self.answers["task-001"] += " Extra detail."
        for field, value in [("source", "mock"), ("source", "unverified"),
                             ("model", ""), ("provider", "claude"), ("run_id", "run-b"),
                             ("cases_sha256", "changed"), ("responses_sha256", "changed")]:
            recording = self.recording(self.answers)
            recording["provenance"][field] = value
            self.score(json.dumps(recording))

    def test_offline_recorder_to_gate(self):
        from unittest.mock import patch
        import contextlib
        import io
        import record_live
        case_order = read_cases(CASES)
        replies = [case["golden"] + " " for case in case_order]
        path = self.path / "record.json"
        with patch.dict(record_live.ASK, {"openai": lambda *args: replies.pop(0)}), \
                patch.dict(record_live.os.environ, {"OPENAI_API_KEY": "offline-stub"}), \
                patch.object(sys, "argv", ["recorder", "--provider", "openai",
                                           "--run-id", "run-a", "--output", str(path)]), \
                contextlib.redirect_stdout(io.StringIO()):
            record_live.main()
        self.score(path.read_text(), valid=True)
        self.compare()

    def test_output_type_and_symlink_protection(self):
        output = self.path / "score.json"
        original = json.dumps(self.recording(self.answers))
        output.write_text(original)
        cmd = [sys.executable, HERE / "run_behavior_eval.py", "--cases", CASES,
               "--reference-only", "--output", output]
        def rejected(command):
            run = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(run.returncode, 2, run.stderr)

        rejected(cmd)
        self.assertEqual(output.read_text(), original)
        dedicated = self.path / "reference.json"
        subprocess.run([*cmd[:-1], dedicated], check=True, capture_output=True, timeout=10)
        before = dedicated.read_bytes()
        rejected([sys.executable, HERE / "record_live.py", "--provider", "mock",
                  "--run-id", "run-a", "--output", dedicated])
        self.assertEqual(dedicated.read_bytes(), before)
        link = self.path / "link.json"
        missing = self.path / "missing.json"
        link.symlink_to(missing)
        rejected([*cmd[:-1], link])
        self.assertFalse(missing.exists())
