import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools/timing_eco_planner.py"


class TimingEcoInput(unittest.TestCase):
    def invoke(self, csv):
        with tempfile.TemporaryDirectory() as tmp:
            source, output = (Path(tmp) / name for name in ("input.csv", "plan.csv"))
            source.write_text(csv, encoding="ascii")
            result = subprocess.run([sys.executable, str(SCRIPT), str(source), "--out", str(output)],
                                    capture_output=True, text=True)
            return result, output.read_text() if output.exists() else None

    def test_bad_rows_never_publish_a_plan(self):
        for csv in ("path_id,check,check\nP1,hold,setup\n", "path_id,check\n,setup\n",
                    "path_id,check,dominant_issue\nP1,hold\n", "path_id,check\nP1,hold,extra\n"):
            with self.subTest(csv=csv):
                result, output = self.invoke(csv)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIsNone(output)

    def test_valid_rows_with_optional_field_omitted_or_blank(self):
        for csv, recommendation in (("path_id,check\nP1,hold\n", "insert_delay"),
                                    ("path_id,check,dominant_issue\nP1,setup,\n", "resize_or_vt")):
            result, output = self.invoke(csv)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(recommendation, output)
