import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER = Path(__file__).resolve().parents[1] / "tools/sv_structure_check.py"


class StructureLiterals(unittest.TestCase):
    def check(self, source):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tools").mkdir()
            (root / "rtl").mkdir()
            shutil.copy(CHECKER, root / "tools")
            (root / "rtl/sample.sv").write_text(source)
            return subprocess.run([sys.executable, str(root / "tools" / CHECKER.name)],
                                  capture_output=True, text=True)

    def test_ignored_lexemes(self):
        for line in ('initial $display("http://host/[");',
                     'initial $display("module");', r'wire \[module ;'):
            with self.subTest(line=line):
                r = self.check("module m; " + line + " endmodule")
                self.assertEqual(r.returncode, 0, r.stdout)

    def test_genuine_bracket_mismatch(self):
        r = self.check("module m; logic [x; endmodule")
        self.assertEqual(r.returncode, 1)
        self.assertIn("unclosed delimiter", r.stdout)
