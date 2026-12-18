#!/usr/bin/env python3
import argparse, json
import stat
from pathlib import Path

REQUIRED = {
    'scan_netlist': ['results/dft_pd16_soc_scan.v'],
    'postroute_netlist': ['results/dft_pd16_soc_postroute.v'],
    'setup_report': ['reports/06_setup.rpt'],
    'hold_report': ['reports/06_hold.rpt'],
    'si_setup_report': ['reports/si_setup.rpt'],
    'si_hold_report': ['reports/si_hold.rpt'],
    'noise_report': ['reports/noise_summary.rpt'],
    'low_power_dft': ['reports/low_power_dft_summary.rpt'],
    'atpg_stuck_at': ['reports/03_atpg_stuck_at_summary.rpt'],
    'atpg_transition': ['reports/03_atpg_transition_summary.rpt'],
    'scan_lockup_check': ['reports/scan_lockup_check.rpt'],
    'wrapper_dft_check': ['reports/wrapper_dft_check.rpt'],
    'post_repair_mbist': ['reports/post_repair_mbist.rpt'],
    'formality': ['reports/04_formality.rpt'],
    'ir_em': ['reports/ir_em_summary.rpt'],
    'antenna': ['reports/antenna_summary.rpt'],
    'density_fill': ['reports/density_fill_summary.rpt'],
    'drc': ['reports/drc_summary.rpt'],
    'lvs': ['reports/lvs_summary.rpt'],
    'handoff_manifest': ['results/handoff_manifest.json'],
}
SUPPORTING = {
    'signoff_scorecard': ['results/signoff_scorecard.md'],
    'release_dashboard': ['results/release_dashboard.md'],
    'bsdl_review_stub': ['results/dft_pd16_bsdl_review_stub.txt'],
    'scan_stitch_plan_demo': ['results/scan_stitch_plan.example.csv'],
    'fault_grading_demo': ['results/fault_grading.example.json'],
    'bisr_repair_packet_demo': ['results/bisr_repair_packet.example.json'],
    'timing_eco_plan_demo': ['results/timing_eco_plan.example.csv'],
}

def exists_any(root, paths):
    for path in paths:
        try:
            info = (root / path).stat()
        except (FileNotFoundError, NotADirectoryError):
            continue
        if stat.S_ISREG(info.st_mode) and info.st_size > 0:
            return True
    return False


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.'); ap.add_argument('--json-out'); a=ap.parse_args(); root=Path(a.root)
    out={k:exists_any(root,v) for k,v in REQUIRED.items()}
    support={k:exists_any(root,v) for k,v in SUPPORTING.items()}
    missing=[k for k,v in out.items() if not v]
    print('Release audit — required signoff evidence:')
    for k,v in out.items(): print(f'  {"PASS" if v else "TBD "}  {k}')
    print('Supporting/generated collateral:')
    for k,v in support.items(): print(f'  {"PASS" if v else "TBD "}  {k}')
    print(f'Overall: {"PASS" if not missing else "INCOMPLETE"}')
    if a.json_out: Path(a.json_out).write_text(json.dumps({'required':out,'supporting':support,'missing':missing},indent=2)+'\n')
if __name__=='__main__': main()
