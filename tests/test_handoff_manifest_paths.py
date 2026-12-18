import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/signoff/make_handoff_manifest.py"
CONTENTS = b"ordinary test artifact\n"


class HandoffOutputTests(unittest.TestCase):
    def run_manifest(self, root, source, out):
        return subprocess.run([sys.executable, str(SCRIPT), str(source), "--out", str(out)],
                              cwd=root, capture_output=True, text=True)

    def test_do_not_replace_input(self):
        for alias in ("same", "normalized", "hardlink"):
            with self.subTest(alias=alias), tempfile.TemporaryDirectory() as folder:
                root=Path(folder)
                source=root/"artifact"
                source.write_bytes(CONTENTS)
                (root/"side").mkdir()
                destination = source if alias=="same" else root/"side"/".."/"artifact"
                if alias=="hardlink":
                    destination=root/"alias"
                    try:
                        os.link(source,destination)
                    except OSError:
                        continue
                r=self.run_manifest(root,source,destination)
                self.assertEqual(r.returncode, 2)
                self.assertIn("output aliases an input artifact",r.stderr)
                self.assertEqual(source.read_bytes(),CONTENTS)

    def test_distinct_output_has_correct_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            source,output=root/"artifact",root/"manifest.json"
            source.write_bytes(CONTENTS)
            r=self.run_manifest(root,source,output)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual(json.loads(output.read_text())["artifacts"][0]["sha256"],
                             hashlib.sha256(CONTENTS).hexdigest())
