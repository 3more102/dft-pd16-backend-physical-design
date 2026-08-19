# Mode intent snippets. Source only after clocks/ports exist.
proc apply_func_mode {} {
    set_case_analysis 0 [get_ports test_mode]
    set_case_analysis 0 [get_ports scan_enable]
    set_case_analysis 0 [get_ports lbist_enable]
}
proc apply_scan_shift_mode {} {
    set_case_analysis 1 [get_ports test_mode]
    set_case_analysis 1 [get_ports scan_enable]
    set_case_analysis 0 [get_ports lbist_enable]
}
proc apply_capture_mode {} {
    set_case_analysis 1 [get_ports test_mode]
    set_case_analysis 0 [get_ports scan_enable]
    set_case_analysis 0 [get_ports lbist_enable]
}
