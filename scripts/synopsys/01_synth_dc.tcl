source [file join [file dirname [info script]] project_setup.tcl]

analyze -format sverilog $RTL_FILES
elaborate $DESIGN
current_design $DESIGN
link
check_design > $RPT_DIR/01_check_design.rpt

source $PROJ_ROOT/constraints/dft_pd16_soc.sdc
set_fix_multiple_port_nets -all -buffer_constants
compile_ultra

report_qor > $RPT_DIR/01_qor_pre_dft.rpt
report_area -hierarchy > $RPT_DIR/01_area_pre_dft.rpt
report_timing -max_paths 20 -transition_time -nets -attributes > $RPT_DIR/01_timing_pre_dft.rpt
report_power > $RPT_DIR/01_power_pre_dft.rpt

write -format ddc -hierarchy -output $RES_DIR/${DESIGN}_pre_dft.ddc
write -format verilog -hierarchy -output $RES_DIR/${DESIGN}_pre_dft.v
write_sdc $RES_DIR/${DESIGN}_pre_dft.sdc
exit
