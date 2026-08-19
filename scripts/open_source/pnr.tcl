set proj [file normalize [file join [file dirname [info script]] ../..]]
read_lef $::env(TECH_LEF)
read_lef $::env(CELL_LEF)
read_liberty $::env(LIBERTY)
read_verilog $proj/results/dft_pd16_soc_yosys.v
link_design dft_pd16_soc
read_sdc $proj/constraints/dft_pd16_soc.sdc

initialize_floorplan -utilization 65 -aspect_ratio 1.0 -core_space 10 -site $::env(SITE)
place_pins -random
# Power connectivity names must match the chosen PDK/cells and may need editing.
# add_global_connection ...
# global_connect

global_placement
detailed_placement
estimate_parasitics -placement
repair_design
clock_tree_synthesis
repair_timing

global_route
detailed_route
estimate_parasitics -global_routing

report_checks -path_delay max -group_count 20 > $proj/reports/openroad_setup.rpt
report_checks -path_delay min -group_count 20 > $proj/reports/openroad_hold.rpt
report_design_area > $proj/reports/openroad_area.rpt
write_def $proj/results/dft_pd16_soc.def
write_verilog $proj/results/dft_pd16_soc_openroad.v
