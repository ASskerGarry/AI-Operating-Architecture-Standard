"""Offline scorer and MCP contract checks for the Python 3.12 CI job."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest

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

    def score(self, payload=None, reference=False, valid=False):
        out = self.path / "score.json"
        cmd = [sys.executable, HERE / "run_behavior_eval.py", "--cases", CASES,
               "--output", out]
        if reference:
            cmd.append("--reference-only")
        if payload is not None:
            answers = self.path / "answers.json"
            answers.write_text(payload, encoding="utf-8")
            cmd.extend(["--responses", answers])
        run = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, 0 if valid else 2, run.stderr)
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
        raw = json.dumps(self.answers)
        partial = self.answers.copy()
        partial.pop(key)
        for payload in ["{}", "[]", "{", json.dumps(partial),
                        json.dumps(dict(self.answers, extra="x")),
                        raw[:-1] + ', ' + json.dumps(key) + ': "repeat"}',
                        *(json.dumps({**self.answers, key: v}) for v in [None, 1, "  ", "[RECORDING ERROR: timed out]"])]:
            self.score(payload)

    def test_wrong_answer_is_scored(self):
        self.answers["task-001"] = "incorrect"
        result = self.score(json.dumps(self.answers), valid=True)
        self.assertEqual(result["_mode"], "candidate")
        self.assertIn("task-001", result["_cases_failed"])
        self.assertLess(result["task_success_rate"], 1)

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
                patch.object(sys, "argv", ["recorder", "--provider", "openai",
                                           "--output", str(out)]), \
                self.assertRaises(SystemExit) as error:
            record_live.main()
        self.assertEqual(error.exception.code, 4)
        self.assertFalse(out.exists())
