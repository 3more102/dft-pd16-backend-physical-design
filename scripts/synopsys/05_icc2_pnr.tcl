# ICC2 starter flow. Replace tech/ref-lib variables with your actual NDM setup.
set PROJ_ROOT [file normalize [file join [file dirname [info script]] ../..]]
set DESIGN dft_pd16_soc
set RPT_DIR $PROJ_ROOT/reports
set RES_DIR $PROJ_ROOT/results
file mkdir $RPT_DIR
file mkdir $RES_DIR

if {![info exists env(ICC2_TECH_LIB)] || ![info exists env(ICC2_REF_LIBS)]} {
    puts "ERROR: Set ICC2_TECH_LIB and ICC2_REF_LIBS for your technology."
    exit 2
}
set TECH_LIB $env(ICC2_TECH_LIB)
set REF_LIBS $env(ICC2_REF_LIBS)

create_lib $RES_DIR/${DESIGN}.ndm -technology $TECH_LIB -ref_libs $REF_LIBS
read_verilog $RES_DIR/${DESIGN}_scan.v
current_design $DESIGN
link_block
read_sdc $RES_DIR/${DESIGN}_scan.sdc

# Floorplan: 65% target utilization and symmetric core offset.
initialize_floorplan -core_utilization 0.65 -core_offset {10 10 10 10}

# Basic power planning is technology-specific; source a project-specific script here.
if {[file exists $PROJ_ROOT/constraints/power_plan.tcl]} {
    source $PROJ_ROOT/constraints/power_plan.tcl
}

place_pins -self
place_opt
report_qor > $RPT_DIR/05_qor_placement.rpt
report_congestion > $RPT_DIR/05_congestion_placement.rpt

clock_opt
report_clock_timing -type skew > $RPT_DIR/05_clock_skew.rpt
report_qor > $RPT_DIR/05_qor_cts.rpt

route_auto
route_opt
report_qor > $RPT_DIR/05_qor_route.rpt
report_timing -max_paths 30 > $RPT_DIR/05_timing_route.rpt
report_design -all > $RPT_DIR/05_design_route.rpt

write_verilog $RES_DIR/${DESIGN}_postroute.v
write_sdc -output $RES_DIR/${DESIGN}_postroute.sdc
write_sdf $RES_DIR/${DESIGN}_postroute.sdf
# write_parasitics -format spef -output $RES_DIR/${DESIGN}.spef  ;# enable for your flow
# write_gds -library $RES_DIR/${DESIGN}.gds                        ;# syntax/setup is release/tech dependent

save_block
save_lib
exit
