.PHONY: svcheck manifest audit check ref mbist bisr bisr-e2e fuse boundary wrapper scanplan lockupcheck faultgrade fusepacket eco bsdl scorecard dashboard demo handoff runbook all-checks clean
svcheck:
	python3 tools/sv_structure_check.py
manifest:
	python3 tools/project_manifest.py
audit:
	python3 tools/release_audit.py
check:
	python3 tools/check_repo.py
ref:
	python3 reference/run_reference_tests.py
mbist:
	python3 reference/test_mbist_algorithm.py
bisr:
	python3 reference/test_bisr_model.py
bisr-e2e:
	python3 reference/test_bisr_end_to_end.py
fuse:
	python3 reference/test_fuse_shadow_model.py
boundary:
	python3 reference/test_boundary_scan_model.py
wrapper:
	python3 reference/test_ieee1500_model.py
scanplan:
	python3 reference/test_scan_stitch_planner.py
	python3 reference/test_scan_stitch_balance.py
	python3 tools/scan_stitch_planner.py dft/scan_planning/scan_cells.example.csv --chains 4 --out results/scan_stitch_plan.example.csv
lockupcheck: scanplan
	python3 tools/scan_lockup_checker.py results/scan_stitch_plan.example.csv --report results/scan_lockup_check.example.rpt
	python3 reference/test_scan_lockup_checker.py
faultgrade:
	python3 reference/test_fault_grading.py
	python3 tools/fault_grading.py dft/fault_grading/faults.example.csv --json-out results/fault_grading.example.json
fusepacket:
	python3 reference/test_bisr_fuse_packet.py
	python3 tools/bisr_fuse_packet.py --bad-row 17 --out results/bisr_repair_packet.example.json
eco:
	python3 tools/timing_eco_planner.py pd/eco/timing_violations.example.csv --out results/timing_eco_plan.example.csv
bsdl:
	python3 tools/bsdl_stub_generator.py
scorecard:
	python3 scripts/signoff/signoff_scorecard.py
dashboard:
	python3 scripts/signoff/release_dashboard.py
demo:
	python3 tools/qor_summary.py --demo
handoff:
	python3 scripts/signoff/make_handoff_manifest.py README.md VERSION --out results/demo_handoff_manifest.json
runbook:
	./scripts/backend/runbook.sh
all-checks: ref mbist bisr bisr-e2e fuse boundary wrapper scanplan lockupcheck faultgrade fusepacket eco check svcheck bsdl demo scorecard dashboard handoff audit
clean:
	find . -name '__pycache__' -type d -prune -exec rm -rf {} +
	rm -f reports/*.log reports/*.rpt results/demo_handoff_manifest.json results/signoff_scorecard.md results/release_dashboard.md results/dft_pd16_bsdl_review_stub.txt
