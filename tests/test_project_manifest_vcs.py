import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "project_manifest.py"


class ProjectManifestVCS(unittest.TestCase):
    def test_git_checkout_metadata_does_not_change_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tools").mkdir()
            (root / ".github").mkdir()
            (root / "VERSION").write_text("1.0")
            (root / ".github/workflow.yml").write_text("project source")
            shutil.copy(SCRIPT, root / "tools")
            checkout = root / ".git"
            checkout.mkdir()
            (checkout / "config").write_text("fixture metadata")

            def manifest():
                subprocess.run([sys.executable, str(root / "tools" / SCRIPT.name)],
                               check=True, capture_output=True)
                return json.loads((root / "MANIFEST.json").read_text())

            normal = manifest()
            shutil.rmtree(checkout)
            checkout.write_text("gitdir: ../example")
            worktree = manifest()
            checkout.unlink()
            source_export = manifest()
            self.assertIn(".github/workflow.yml", [entry["path"] for entry in source_export["files"]])
            self.assertEqual(normal, source_export)
            self.assertEqual(worktree, source_export)
