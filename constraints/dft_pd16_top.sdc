# DFT-PD16 base functional constraints
set DESIGN dft_pd16_top
set CLK_PERIOD 10.000

create_clock -name core_clk -period $CLK_PERIOD [get_ports clk]
set_clock_uncertainty 0.20 [get_clocks core_clk]
set_clock_transition 0.10 [get_clocks core_clk]

set_input_delay  1.0 -clock core_clk [remove_from_collection [all_inputs] [get_ports {clk rst_n}]]
set_output_delay 1.0 -clock core_clk [all_outputs]

set_false_path -from [get_ports rst_n]
set_false_path -from [get_ports {test_mode scan_enable scan_in[*]}]
set_false_path -to   [get_ports {scan_out[*]}]

# Functional mode for normal timing closure.
set_case_analysis 0 [get_ports test_mode]
set_case_analysis 0 [get_ports scan_enable]
set_case_analysis 0 [get_ports lbist_enable]

set_max_transition 0.50 [current_design]
set_max_fanout 16 [current_design]
