from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
required=[
 'rtl/dft_pd16_chip.sv','rtl/dft_pd16_soc.sv','rtl/dft_pd16_top.sv','rtl/dft_pd16_core.sv',
 'rtl/mbist_controller.sv','rtl/jtag_tap.sv','rtl/boundary_scan_register.sv','rtl/boundary_pad_wrapper.sv',
 'rtl/bisr_controller.sv','rtl/bisr_address_remap.sv','rtl/bisr_controller_v2.sv','rtl/scratchpad_64x16_redundant.sv','rtl/bisr_fuse_shadow.sv',
 'rtl/ijtag_sib.sv','rtl/ijtag_network.sv','rtl/scan_compression_demo.sv','rtl/occ_capture_sequencer.sv',
 'rtl/scan_lockup_latch.sv','rtl/scan_domain_bridge_demo.sv','rtl/ieee1500_wrapper_demo.sv',
 'constraints/dft_pd16_soc.sdc','constraints/mcmm/modes.tcl','constraints/low_power/dft_pd16_low_power.upf',
 'scripts/synopsys/01_synth_dc.tcl','scripts/synopsys/02_dft_insert.tcl','scripts/synopsys/05_icc2_pnr.tcl','scripts/synopsys/06_primetime_sta.tcl',
 'scripts/signoff/signoff_scorecard.py','scripts/signoff/release_dashboard.py','scripts/signoff/make_handoff_manifest.py',
 'pd/hierarchy_plan.yaml','pd/useful_skew_cts_strategy.yaml','dft/package_pins.csv',
 'tools/bsdl_stub_generator.py','tools/sv_structure_check.py','tools/project_manifest.py','tools/scan_stitch_planner.py','tools/scan_lockup_checker.py','tools/fault_grading.py','tools/timing_eco_planner.py','tools/bisr_fuse_packet.py',
 'docs/dft_strategy.md','docs/physical_design_flow.md','docs/scan_aware_physical_design.md','docs/jtag_mbist_architecture.md','docs/boundary_ijtag_bisr_architecture.md','docs/low_power_dft.md','docs/hierarchical_physical_design.md','docs/package_boundary_scan.md','docs/spare_cell_eco.md','docs/antenna_metal_fill.md','docs/mcmm_strategy.md','docs/tapeout_release_checklist.md',
 'docs/clock_domain_scan_lockup.md','docs/ieee1500_core_wrapper.md','docs/bisr_redundancy_fuse_flow.md','docs/atpg_fault_grading.md','docs/si_crosstalk_useful_skew_eco.md',
 'verification/assertions/dft_pd16_sva.sv','verification/boundary_scan/README.md']
missing=[p for p in required if not (ROOT/p).is_file()]
if missing:
    print('MISSING:',*missing,sep='\n  '); sys.exit(1)
def require_token(token, content, path):
    if token not in content:
        sys.exit(f'missing DFT token {token} in {path}')

text=(ROOT/'rtl/dft_pd16_soc.sv').read_text()
for token in ['scan_enable','scan_in','scan_out','test_mode','lbist_signature','mbist_start','mbist_fail','tck','tdo','boundary_capture','boundary_update','bisr_repair_valid','scratchpad_64x16_redundant']:
    require_token(token, text, 'rtl/dft_pd16_soc.sv')
mb=(ROOT/'rtl/mbist_controller.sv').read_text()
for token in ['W0_UP','R0_UP_REQ','R1_DN_REQ','R0_DN_REQ','fail_addr']: require_token(token, mb, 'rtl/mbist_controller.sv')
tap=(ROOT/'rtl/jtag_tap.sv').read_text()
for token in ['TEST_LOGIC_RESET','SHIFT_DR','SHIFT_IR','IR_IDCODE','IR_USER1','IR_EXTEST','IR_SAMPLE','IR_BYPASS']: require_token(token, tap, 'rtl/jtag_tap.sv')
ij=(ROOT/'rtl/ijtag_network.sv').read_text()
for token in ['ijtag_sib','instrument0_status','instrument1_status']: require_token(token, ij, 'rtl/ijtag_network.sv')
for path,tokens in {
 'rtl/ieee1500_wrapper_demo.sv':['WIR_EXTEST','WIR_INTEST','WIR_BYPASS'],
 'rtl/scan_lockup_latch.sv':['always_latch','scan_enable'],
 'rtl/bisr_controller_v2.sv':['repair_exhausted','mbist_fail_addr'],
 'rtl/scratchpad_64x16_redundant.sv':['mem [0:64]',"7'd64"],
}.items():
    txt=(ROOT/path).read_text()
    for token in tokens: require_token(token, txt, path)
print(f'PASS: repository integrity ({len(required)} required artifacts + v4 scan/BISR/wrapper checks)')
