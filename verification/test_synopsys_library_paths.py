"""Check Tcl list semantics before invoking any proprietary EDA command."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TCLSH = shutil.which("tclsh")


@unittest.skipUnless(TCLSH, "tclsh is required for the Tcl contract check")
class LibraryPaths(unittest.TestCase):
    def test_configured_library_is_one_list_element(self):
        for script, setting in (("project_setup.tcl", "link_library"),
                                ("06_primetime_sta.tcl", "link_path")):
            source = (ROOT / "scripts/synopsys" / script).read_text()
            lines = source.splitlines(keepends=True)
            cutoff = next(i for i, line in enumerate(lines)
                          if line.startswith(f"set_app_var {setting} "))
            for override in (None, "/example path/slow corner.db"):
                with self.subTest(script=script, override=override), tempfile.TemporaryDirectory() as folder:
                    env = {k: v for k, v in os.environ.items() if k != "SAED90_DB"}
                    if override is not None:
                        env["SAED90_DB"] = override
                    prefix = '''
proc set_app_var {name value} {
    if {$name ni {link_library link_path}} { return }
    set expected "saed90nm_max_hvt.db"
    if {[info exists ::env(SAED90_DB)]} { set expected $::env(SAED90_DB) }
    if {[llength $value] ne "2" || [lindex $value 0] ne "*" || [lindex $value 1] ne $expected} {
        puts stderr "$name split a single library path: $value"
        exit 41
    }
}
'''
                    probe = Path(folder) / "scripts" / "synopsys" / script
                    probe.parent.mkdir(parents=True)
                    probe.write_text(prefix + "".join(lines[:cutoff + 1]))
                    run = subprocess.run([TCLSH, str(probe)], env=env,
                                         text=True, capture_output=True, timeout=10)
                    self.assertEqual(run.returncode, 0, run.stderr)
