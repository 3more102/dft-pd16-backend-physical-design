import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "tools" / "scan_lockup_checker.py"
HEADER = "chain,position,instance,clock_domain,lockup_before\n"


class LockupCheckerTests(unittest.TestCase):
    def run_checker(self, content):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "edges.csv"
            path.write_text(content)
            return subprocess.run([sys.executable, str(TOOL), str(path)],
                                  text=True, capture_output=True)

    def test_empty_and_incomplete_inputs_are_not_a_clean_audit(self):
        for content in ("", HEADER, "chain,position\n0,0\n", HEADER + "0,0,a,,0\n"):
            with self.subTest(content=content):
                result = self.run_checker(content)
                self.assertEqual(result.returncode, 2)
                self.assertIn("invalid scan connectivity", result.stderr)
                self.assertNotIn("missing_lockup_violations=0", result.stdout)

    def test_duplicate_positions_make_crossing_check_ambiguous(self):
        result = self.run_checker(HEADER + "0,0,a,A,0\n0,0,b,A,0\n0,1,c,B,1\n")
        self.assertEqual(result.returncode, 2)
        self.assertIn("duplicate position", result.stderr)

    def test_valid_unsorted_rows_and_missing_lockup(self):
        for lockup, expected in (("1", 0), ("0", 1)):
            result = self.run_checker(HEADER + f"0,1,b,B,{lockup}\n0,0,a,A,0\n")
            self.assertEqual(result.returncode, expected)
            self.assertIn("domain_crossings=1", result.stdout)
            self.assertIn(f"missing_lockup_violations={expected}", result.stdout)


if __name__ == "__main__":
    unittest.main()
