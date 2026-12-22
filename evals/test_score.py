"""Exercise verdict precedence, counting and ledger validation offline."""

import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "human-tester" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from score import score


def check(index, status="PASS", critical=False, severity=None):
    row = dict(id=str(index), area="Demo", status=status, critical=critical)
    if status in ("PASS", "FAIL"):
        row["evidence"] = "Synthetic observation"
    else:
        row["reason"] = "Synthetic limitation"
    if severity:
        row["severity"] = severity
    return row


class ScoringTests(unittest.TestCase):
    def test_recorded_retry_report(self):
        rows = json.loads((ROOT / "examples/retry.json").read_text(encoding="utf-8"))
        result = score(rows)
        self.assertEqual(result["decision"], "Hold release")
        self.assertEqual((result["passed"], result["total"], result["percentage"]), (2, 3, 66.7))
        self.assertEqual((result["failed"], result["unresolved"]), (1, 0))

    def test_example_cli(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "score.py"), str(ROOT / "examples/checkout.json")],
            capture_output=True, check=True, text=True)
        self.assertEqual(json.loads(result.stdout), dict(
            decision="Hold release", passed=3, total=6, percentage=50,
            failed=2, unresolved=1, blocked=1, not_run=0, excluded=0))

    def test_high_score_cannot_clear_a_blocker(self):
        for severity in ("P0", "P1"):
            result = score([check(i) for i in range(99)] + [check(99, "FAIL", True, severity)])
            self.assertEqual(result["percentage"], 99)
            self.assertEqual(result["decision"], "Hold release")

    def test_blocker_overrides_critical_gap(self):
        result = score([check(1, "FAIL", True, "P1"), check(2, "BLOCKED", True)])
        self.assertEqual(result["decision"], "Hold release")
        self.assertEqual(result["unresolved"], 1)

    def test_no_conclusions(self):
        for rows in ([], [check(1, "N/A")], [check(1, "BLOCKED")], [check(1, "NOT RUN")]):
            result = score(rows)
            self.assertEqual(result["decision"], "Insufficient evidence")
            self.assertEqual(result["percentage"], 0 if result["total"] else None)

    def test_missing_critical_evidence(self):
        for status in ("BLOCKED", "NOT RUN"):
            result = score([check(1), check(2, status, True)])
            self.assertEqual(result["decision"], "Insufficient evidence")
            self.assertEqual(result["percentage"], 50)

    def test_exclusions_and_gaps(self):
        result = score([check(1), check(2, "BLOCKED"), check(3, "NOT RUN"), check(4, "N/A")])
        self.assertEqual(result["decision"], "Ready with caveats")
        self.assertEqual(result["percentage"], 33.3)
        self.assertEqual(result["unresolved"], 2)
        self.assertEqual(result["excluded"], 1)

    def test_retest_replaces_old_result(self):
        rows = [check(1), check(2, "FAIL", False, "P2")]
        self.assertEqual(score(rows)["decision"], "Ready with caveats")
        with self.assertRaises(ValueError):
            score(rows + [check(2)])
        rows[1] = check(2)
        self.assertEqual(score(rows)["decision"], "Ready within the reviewed scope")
        self.assertEqual(score(rows)["percentage"], 100)

    def test_rounding(self):
        self.assertEqual(score([check(0)] + [check(i, "NOT RUN") for i in range(1, 16)])["percentage"], 6.3)
        rows = [check(i) for i in range(3000)] + [check(3000, "BLOCKED")]
        self.assertEqual(score(rows)["percentage"], 99.9)

    def test_invalid_records(self):
        for bad in (None, {}, [None], [check(1, "UNKNOWN")], [check(1, "FAIL")],
                    [check(1, "FAIL", True, "P3")], [check(1, severity="P0")],
                    [dict(check(1), critical="yes")], [dict(check(1), evidence=" ")],
                    [dict(check(1, "N/A"), reason="")], [dict(check(1), id=" ")],
                    [dict(check(1), area="")]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                score(bad)

    def test_bad_input_cli(self):
        result = subprocess.run([sys.executable, str(SCRIPTS / "score.py")],
                                input="invalid", capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
