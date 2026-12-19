"""Smoke-test the actual open-source synthesis script's source hierarchy."""
import os
from pathlib import Path
import shutil
import subprocess
import unittest


FLOW = Path(__file__).resolve().parents[1] / "scripts/open_source"
YOSYS = os.environ.get("YOSYS") or shutil.which("yosys")


@unittest.skipUnless(YOSYS, "Yosys is required for hierarchy smoke testing")
class YosysHierarchyTest(unittest.TestCase):
    def test_documented_synthesis_sources_elaborate(self):
        script = (FLOW / "synth.ys").read_text()
        marker = "hierarchy -check -top dft_pd16_soc"
        source_commands, separator, _ = script.partition(marker)
        self.assertEqual(separator, marker, "synthesis script must check its top hierarchy")
        source_commands = source_commands.strip().replace("\\\n", " ")
        result = subprocess.run(
            [YOSYS, "-Q", "-T", "-p", f"{source_commands}; {marker}; check -assert"],
            cwd=FLOW, capture_output=True, text=True, check=False, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
