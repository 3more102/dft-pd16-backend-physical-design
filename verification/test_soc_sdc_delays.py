"""Exercise common SoC SDC in both STA collection API shapes (no PDK required)."""
import shutil
import subprocess
import unittest
from pathlib import Path

SDC = Path(__file__).resolve().parents[1] / "constraints" / "dft_pd16_soc.sdc"
SETUP = r"""
foreach cmd {create_clock set_clock_uncertainty set_clock_transition set_clock_groups set_case_analysis} {
    proc $cmd args {}
}
proc get_clocks {name} { return $name }
proc get_ports {names} {
    set result {}
    foreach name $names { lappend result "@$name" }
    return $result
}
proc get_full_name {handle} { return [string range $handle 1 end] }
proc all_inputs {} { return {@clk @tck @rst_n @trst_n @tms @tdi @start {@imm[0]} @tck_aux} }
proc all_outputs {} { return {@tdo @done {@result[0]} @tdo_aux} }
proc set_input_delay args { set ::inputs $args }
proc set_output_delay args { set ::outputs $args }
proc set_false_path args { lappend ::false_paths [lindex $args end] }
"""
SYNOPSYS_COLLECTION = r"""
proc remove_from_collection {ports rejected} {
    set result {}
    foreach p $ports {
        if {$p ni $rejected} { lappend result $p }
    }
    return $result
}
rename get_full_name {}
"""
ASSERTIONS = r"""
foreach {var expected} {
    inputs {1.0 -clock FUNC_CLK {@start {@imm[0]} @tck_aux}}
    outputs {1.0 -clock FUNC_CLK {@done {@result[0]} @tdo_aux}}
    false_paths {@rst_n @trst_n}
} {
    if {[set $var] ne $expected} {
        puts stderr "$var: expected $expected, got [set $var]"
        exit 1
    }
}
if {[info commands dft_pd16_except_ports] ne {}} { exit 1 }
puts PASS
"""


@unittest.skipUnless(shutil.which("tclsh"), "requires tclsh")
class SoCDelaySelectionTests(unittest.TestCase):
    def check_delays(self, api):
        code = SETUP + api + '\nif {[catch {\n' + SDC.read_text() + (
            '\n} message]} {puts stderr $message; exit 1}\n'
        ) + ASSERTIONS
        run = subprocess.run(["tclsh"], input=code, text=True, capture_output=True, check=False)
        self.assertEqual((run.returncode, run.stdout.strip(), run.stderr), (0, "PASS", ""))

    def test_opensta_like_port_objects(self):
        self.check_delays("")

    def test_synopsys_like_collection(self):
        self.check_delays(SYNOPSYS_COLLECTION)


if __name__ == "__main__":
    unittest.main()
