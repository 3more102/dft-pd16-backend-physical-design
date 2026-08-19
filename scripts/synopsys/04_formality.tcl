set PROJ_ROOT [file normalize [file join [file dirname [info script]] ../..]]
set DESIGN dft_pd16_soc
set RPT_DIR $PROJ_ROOT/reports
set RES_DIR $PROJ_ROOT/results

# Reference = pre-DFT synthesized netlist, Implementation = scan-inserted netlist.
# Scan/test controls must be constrained to functional values for functional equivalence.
read_verilog -r $RES_DIR/${DESIGN}_pre_dft.v
set_top r:/$DESIGN
read_verilog -i $RES_DIR/${DESIGN}_scan.v
set_top i:/$DESIGN

set_constant i:/$DESIGN/test_mode 0
set_constant i:/$DESIGN/scan_enable 0
set_constant i:/$DESIGN/lbist_enable 0
set_constant i:/$DESIGN/mbist_start 0

match
verify
report_verification > $RPT_DIR/04_formality.rpt
exit
