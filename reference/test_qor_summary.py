"""Exercise the report-summary CLI without depending on generated EDA files."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "qor_summary.py"


class QorSummary(unittest.TestCase):
    def run_reports(self, reports):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tools").mkdir()
            (root / "reports").mkdir()
            script = root / "tools" / SCRIPT.name
            shutil.copyfile(SCRIPT, script)
            for name, text in reports.items():
                (root / "reports" / name).write_text(text, encoding="ascii")
            result = subprocess.run(
                [sys.executable, str(script)], capture_output=True, text=True,
                check=True, timeout=10,
            )
            return json.loads(result.stdout)

    def test_preserves_full_exponents_and_numeric_signs(self):
        got = self.run_reports({
            "slow.rpt": "Total cell area: 1.25e+4\nWNS: -2.5E-04 ns\n",
            "fast.rpt": "Total cell area: .125\nWNS = +0.031 ns\n",
            "plain.rpt": "Total cell area: 806.25\nWNS -0.08\n",
        })
        self.assertEqual(got["area_reports"], {
            "slow.rpt": 12500.0, "fast.rpt": 0.125, "plain.rpt": 806.25,
        })
        self.assertEqual(got["wns_reports"], {
            "slow.rpt": -0.00025, "fast.rpt": 0.031, "plain.rpt": -0.08,
        })

    def test_ignores_malformed_overflow_and_different_metric_labels(self):
        got = self.run_reports({
            "malformed.rpt": "Total cell area: 1e+\nWNS: -2.5E-\n",
            "overflow.rpt": "Total cell area: 1e999\nWNS: -1e999\n",
            "different.rpt": "minimumWNS: -0.2\n",
        })
        self.assertEqual(got, {"status": "No generated EDA reports found yet."})


if __name__ == "__main__":
    unittest.main()
