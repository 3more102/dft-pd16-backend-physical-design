# TetraMAX/TestMAX-style starter. Command names/options vary by installed release;
# adapt library model paths and output pattern format to your environment.
set PROJ_ROOT [file normalize [file join [file dirname [info script]] ../..]]
set DESIGN dft_pd16_soc
set RPT_DIR $PROJ_ROOT/reports
set RES_DIR $PROJ_ROOT/results

# Typical classic flow outline:
# read_netlist $RES_DIR/${DESIGN}_scan.v
# read_netlist <your_standard_cell_atpg_model.v> -library
# run_build_model $DESIGN
# run_drc $RES_DIR/${DESIGN}.spf
# set_faults -model stuck
# add_faults -all
# run_atpg -auto
# report_summaries > $RPT_DIR/03_atpg_stuck_at_summary.rpt
# write_patterns $RES_DIR/${DESIGN}_stuck_at_patterns.stil -format stil
#
# set_faults -model transition
# add_faults -all
# run_atpg -auto
# report_summaries > $RPT_DIR/03_atpg_transition_summary.rpt
# write_patterns $RES_DIR/${DESIGN}_transition_patterns.stil -format stil

puts "ATPG starter created. Adapt command syntax to the installed TetraMAX/TestMAX release and library models."
exit
