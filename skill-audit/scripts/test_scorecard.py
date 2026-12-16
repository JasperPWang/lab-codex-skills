"""Synthetic fixtures only; these are not results of agent experiments."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scorecard import scorecard


class ScorecardTests(unittest.TestCase):
    def setUp(self):
        self.runs = [
            dict(id=f"sample{i}{arm}", arm=arm, rep=i, audit="clean",
                 score=50 + 10*i + offset, passed=i > 1, hard_fail=False,
                 probes={"complete": i > 1})
            for arm, offset in zip("ABC", (10, 5, 0)) for i in (3, 1, 2)
        ]
        self.data = {"task": "synthetic", "runs": self.runs}

    def test_summary_and_pairing(self):
        self.runs[1]["hard_fail"] = True
        self.runs[4]["score"] = 10
        result = scorecard(self.data)
        self.assertEqual(result["arms"]["A"], {
            "n": 3, "passed": 2, "hard_failures": 1, "median": 80,
            "range": [70, 90], "probe_pass_counts": {"complete": 2},
        })
        self.assertEqual(result["paired_score_deltas"]["A-B"], [60, 5, 5])

    def test_invalid_record(self):
        for field, value in (("arm", "D"), ("id", self.runs[1]["id"]),
                             ("rep", 1), ("rep", True), ("score", -1), ("score", True),
                             ("score", float("nan")), ("passed", "false"),
                             ("hard_fail", True), ("probes", {})):
            with self.subTest(field=field, value=value):
                bad = dict(self.runs[0], **{field: value})
                with self.assertRaises(ValueError):
                    scorecard(dict(self.data, runs=[bad] + self.runs[1:]))

    def test_requires_review(self):
        for value in ("leak", "unknown", "unblinded", None):
            self.runs[0]["audit"] = value
            with self.assertRaisesRegex(ValueError, "audit not clean"):
                scorecard(self.data)

    def test_cli_blocks_invalid_comparisons(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            cmd = [sys.executable, "-B", str(Path(__file__).with_name("scorecard.py")), str(path)]
            for state in ("clean", "leak", "incomplete"):
                if state == "incomplete":
                    self.runs.pop(0)
                else:
                    self.runs[0]["audit"] = state
                path.write_text(json.dumps(self.data), encoding="utf-8")
                result = subprocess.run(cmd, capture_output=True, text=True)
                if state == "clean":
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(json.loads(result.stdout), scorecard(self.data))
                else:
                    self.assertEqual(result.returncode, 2)
                    self.assertIn(state, result.stderr)
                    self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
