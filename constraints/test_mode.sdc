# Scan shift timing mode example. Adjust scan clock period to ATE/library limits.
create_clock -name scan_clk -period 100.0 [get_ports clk]
set_case_analysis 1 [get_ports test_mode]
set_case_analysis 1 [get_ports scan_enable]
set_case_analysis 0 [get_ports lbist_enable]
set_input_delay  10.0 -clock scan_clk [get_ports scan_in[*]]
set_output_delay 10.0 -clock scan_clk [get_ports scan_out[*]]
