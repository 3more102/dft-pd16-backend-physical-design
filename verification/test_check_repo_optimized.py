"""Exercise missing HDL tokens and missing files with python -O."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class OptimizedRepositoryChecks(unittest.TestCase):
    def test_bad_workspace_is_rejected_with_optimization(self):
        with tempfile.TemporaryDirectory() as directory:
            tree = Path(directory) / "fixture"
            shutil.copytree(ROOT, tree, ignore=shutil.ignore_patterns(".git", "__pycache__"))

            def run():
                return subprocess.run([sys.executable, "-B", "-O", str(tree / "tools/check_repo.py")],
                                      text=True, capture_output=True)

            self.assertEqual(run().returncode, 0)
            hdl = tree / "rtl/mbist_controller.sv"
            source = hdl.read_text()
            self.assertIn("W0_UP", source)
            hdl.write_text(source.replace("W0_UP", "WRITE_ZERO"))
            with self.subTest("token"):
                result = run()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("missing DFT token W0_UP in rtl/mbist_controller.sv", result.stderr)
            hdl.write_text(source)

            doc = tree / "docs/dft_strategy.md"
            doc.unlink()
            doc.mkdir()
            with self.subTest("directory"):
                result = run()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("docs/dft_strategy.md", result.stdout)


if __name__ == "__main__":
    unittest.main()
