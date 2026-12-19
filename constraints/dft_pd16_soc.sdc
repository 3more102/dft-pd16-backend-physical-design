# Functional mode constraints for dft_pd16_soc.
# Replace example periods/delays with characterized project requirements.
create_clock -name FUNC_CLK -period 10.000 [get_ports clk]
set_clock_uncertainty 0.150 [get_clocks FUNC_CLK]
set_clock_transition 0.100 [get_clocks FUNC_CLK]

# JTAG clock is asynchronous to the functional clock.
create_clock -name TCK -period 100.000 [get_ports tck]
set_clock_groups -asynchronous -group {FUNC_CLK} -group {TCK}

# Synopsys tools use opaque collections; OpenSTA uses Tcl lists of port objects.
proc dft_pd16_except_ports {ports names} {
    if {[llength [info commands remove_from_collection]]} {
        return [remove_from_collection $ports [get_ports $names]]
    }
    set result {}
    foreach port $ports {
        if {[lsearch -exact $names [get_full_name $port]] < 0} {
            lappend result $port
        }
    }
    return $result
}

set_input_delay  1.0 -clock FUNC_CLK [dft_pd16_except_ports [all_inputs] {clk tck rst_n trst_n tms tdi}]
set_output_delay 1.0 -clock FUNC_CLK [dft_pd16_except_ports [all_outputs] {tdo}]
rename dft_pd16_except_ports {}

# Functional analysis: test controls inactive.
set_case_analysis 0 [get_ports test_mode]
set_case_analysis 0 [get_ports scan_enable]
set_case_analysis 0 [get_ports lbist_enable]
set_case_analysis 0 [get_ports mbist_start]

set_false_path -from [get_ports rst_n]
set_false_path -from [get_ports trst_n]
