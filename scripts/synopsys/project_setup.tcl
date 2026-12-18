# EDIT THESE PATHS FOR YOUR ENVIRONMENT.
set PROJ_ROOT [file normalize [file join [file dirname [info script]] ../..]]
set DESIGN dft_pd16_soc
set RTL_DIR $PROJ_ROOT/rtl
set RPT_DIR $PROJ_ROOT/reports
set RES_DIR $PROJ_ROOT/results
file mkdir $RPT_DIR
file mkdir $RES_DIR

# Example SAED90nm naming from common academic kits; use your actual paths.
if {![info exists env(SAED90_DB)]} {
    set TARGET_LIB "saed90nm_max_hvt.db"
} else {
    set TARGET_LIB $env(SAED90_DB)
}
set_app_var target_library [list $TARGET_LIB]
set_app_var link_library [list * $TARGET_LIB]

set RTL_FILES [list \
    $RTL_DIR/alu16.sv \
    $RTL_DIR/regfile16x16.sv \
    $RTL_DIR/scratchpad_64x16.sv \
    $RTL_DIR/scratchpad_64x16_redundant.sv \
    $RTL_DIR/lfsr16.sv \
    $RTL_DIR/misr16.sv \
    $RTL_DIR/mbist_controller.sv \
    $RTL_DIR/bisr_controller_v2.sv \
    $RTL_DIR/boundary_scan_register.sv \
    $RTL_DIR/jtag_tap.sv \
    $RTL_DIR/dft_pd16_core.sv \
    $RTL_DIR/dft_pd16_top.sv \
    $RTL_DIR/dft_pd16_soc.sv]
