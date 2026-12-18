set PROJ_ROOT [file normalize [file join [file dirname [info script]] ../..]]
set DESIGN dft_pd16_soc
set RPT_DIR $PROJ_ROOT/reports
set RES_DIR $PROJ_ROOT/results

if {![info exists env(SAED90_DB)]} {
    set TARGET_LIB saed90nm_max_hvt.db
} else { set TARGET_LIB $env(SAED90_DB) }
set_app_var link_path [list * $TARGET_LIB]

read_verilog $RES_DIR/${DESIGN}_postroute.v
current_design $DESIGN
link_design $DESIGN
read_sdc $RES_DIR/${DESIGN}_postroute.sdc
if {[file exists $RES_DIR/${DESIGN}.spef]} { read_parasitics $RES_DIR/${DESIGN}.spef }

update_timing
check_timing > $RPT_DIR/06_check_timing.rpt
report_global_timing > $RPT_DIR/06_global_timing.rpt
report_timing -delay_type max -max_paths 50 -path_type full_clock_expanded > $RPT_DIR/06_setup.rpt
report_timing -delay_type min -max_paths 50 -path_type full_clock_expanded > $RPT_DIR/06_hold.rpt
report_constraint -all_violators > $RPT_DIR/06_constraints.rpt
report_power > $RPT_DIR/06_power.rpt
exit
