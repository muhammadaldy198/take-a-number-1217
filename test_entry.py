"""Gate and rubric tests for the outage status line."""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE


class TestLine(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(LINE) <= 140)
        self.assertEqual(LINE.count("\n"), 0)
        LINE.encode("utf-8")

    def test_crit1_outage_status_hour_first(self):
        self.assertTrue(LINE.startswith("3:09 a.m. status:"))
        self.assertIn("down", LINE[:40])

    def test_crit2_calm_before_joke(self):
        self.assertLess(LINE.index("balances safe"), LINE.index("queueing"))

    def test_crit3_receipt_and_reversal(self):
        self.assertIn("41,208 retries", LINE)
        self.assertTrue(LINE.endswith("take a number behind them."))

    def test_crit5_no_fake_fix(self):
        for claim in ("fixed", "restored", "back up", "resolved"):
            self.assertNotIn(claim, LINE.lower())

    def test_no_saturated_cluster(self):
        for stock in ("coffee", "sleep", "pajama", "custody", "cart",
                      "pager", "CEO", "monitoring"):
            self.assertNotIn(stock.lower(), LINE.lower())

    def test_grader_sim(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            proc = subprocess.run(
                [sys.executable, "-P", "-s",
                 os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "main.py")],
                cwd="/", env=env, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                self.assertEqual(fh.read(), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
