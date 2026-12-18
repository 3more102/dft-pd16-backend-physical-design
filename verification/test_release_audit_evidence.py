"""Run the release audit against minimal filesystem fixtures."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "release_audit.py"
spec = importlib.util.spec_from_file_location("release_audit", SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class EvidenceTests(unittest.TestCase):
    def test_empty_placeholders_do_not_satisfy_the_gate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            report = root / "audit.json"
            for candidates in audit.REQUIRED.values():
                artifact = root / candidates[0]
                artifact.parent.mkdir(parents=True, exist_ok=True)
                artifact.write_bytes(b"fixture data")
            for gate in ("setup_report", "handoff_manifest"):
                with self.subTest(gate=gate):
                    artifact = root / audit.REQUIRED[gate][0]
                    artifact.write_bytes(b"")
                    proc = subprocess.run(
                        [sys.executable, str(SCRIPT), "--root", temp, "--json-out", str(report)],
                        check=True, capture_output=True, text=True)
                    self.assertEqual(json.loads(report.read_text())["missing"], [gate])
                    self.assertIn("Overall: INCOMPLETE", proc.stdout)
                artifact.write_bytes(b"fixture data")
            subprocess.run([sys.executable, str(SCRIPT), "--root", temp,
                            "--json-out", str(report)], check=True, capture_output=True)
            self.assertEqual(json.loads(report.read_text())["missing"], [])


if __name__ == "__main__":
    unittest.main()
