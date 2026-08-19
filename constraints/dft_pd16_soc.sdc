# Functional mode constraints for dft_pd16_soc.
# Replace example periods/delays with characterized project requirements.
create_clock -name FUNC_CLK -period 10.000 [get_ports clk]
set_clock_uncertainty 0.150 [get_clocks FUNC_CLK]
set_clock_transition 0.100 [get_clocks FUNC_CLK]

# JTAG clock is asynchronous to the functional clock.
create_clock -name TCK -period 100.000 [get_ports tck]
set_clock_groups -asynchronous -group {FUNC_CLK} -group {TCK}

set_input_delay  1.0 -clock FUNC_CLK [remove_from_collection [all_inputs] [get_ports {clk tck trst_n tms tdi}]]
set_output_delay 1.0 -clock FUNC_CLK [remove_from_collection [all_outputs] [get_ports tdo]]

# Functional analysis: test controls inactive.
set_case_analysis 0 [get_ports test_mode]
set_case_analysis 0 [get_ports scan_enable]
set_case_analysis 0 [get_ports lbist_enable]
set_case_analysis 0 [get_ports mbist_start]

set_false_path -from [get_ports rst_n]
set_false_path -from [get_ports trst_n]
