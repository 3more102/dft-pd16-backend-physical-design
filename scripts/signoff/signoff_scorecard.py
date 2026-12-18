#!/usr/bin/env python3
import argparse, json, math
from pathlib import Path

FIELDS = [
    ('dft_drc_violations', 'DFT DRC violations', 0, 'max'),
    ('scan_chain_imbalance_pct', 'Scan-chain imbalance (%)', 10.0, 'max'),
    ('stuck_at_coverage_pct', 'Stuck-at coverage (%)', 95.0, 'min'),
    ('transition_coverage_pct', 'Transition coverage (%)', 90.0, 'min'),
    ('scan_lockup_clean', 'Cross-domain scan lockup check clean', True, 'bool'),
    ('wrapper_drc_clean', 'Core-wrapper DFT checks clean', True, 'bool'),
    ('post_repair_mbist_clean', 'Post-repair MBIST clean', True, 'bool'),
    ('formal_equiv_clean', 'Formal equivalence clean', True, 'bool'),
    ('setup_wns_ns', 'Setup WNS (ns)', 0.0, 'min'),
    ('hold_wns_ns', 'Hold WNS (ns)', 0.0, 'min'),
    ('si_setup_wns_ns', 'SI-aware setup WNS (ns)', 0.0, 'min'),
    ('si_hold_wns_ns', 'SI-aware hold WNS (ns)', 0.0, 'min'),
    ('noise_clean', 'Noise/crosstalk checks clean', True, 'bool'),
    ('low_power_dft_clean', 'Low-power DFT checks clean', True, 'bool'),
    ('em_clean', 'EM clean', True, 'bool'),
    ('antenna_unwaived', 'Antenna unwaived', 0, 'max'),
    ('density_clean', 'Metal density/fill clean', True, 'bool'),
    ('erc_unwaived', 'ERC unwaived', 0, 'max'),
    ('drc_unwaived', 'DRC unwaived', 0, 'max'),
    ('lvs_clean', 'LVS clean', True, 'bool'),
]

def evaluate(v, target, mode):
    if v is None: return 'TBD'
    if mode == 'bool': return 'PASS' if v is target else 'FAIL'
    if type(v) not in (int, float) or (type(v) is float and not math.isfinite(v)):
        return 'FAIL'
    if mode == 'min': return 'PASS' if v >= target else 'FAIL'
    if mode == 'max': return 'PASS' if v <= target else 'FAIL'
    return 'FAIL'

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--metrics', default='results/signoff_metrics.json'); ap.add_argument('--out', default='results/signoff_scorecard.md'); args=ap.parse_args()
    p=Path(args.metrics)
    metrics=json.loads(p.read_text()) if p.exists() else {}
    lines=['# Signoff Readiness Scorecard','', '| Check | Value | Target | Status |','|---|---:|---:|---|']
    statuses=[]
    for key,label,target,mode in FIELDS:
        v=metrics.get(key); st=evaluate(v,target,mode); statuses.append(st)
        target_text = 'true' if mode == 'bool' else (f'>= {target}' if mode == 'min' else f'<= {target}')
        lines.append(f'| {label} | {"TBD" if v is None else v} | {target_text} | {st} |')
    overall='PASS' if statuses and all(s=='PASS' for s in statuses) else ('FAIL' if 'FAIL' in statuses else 'INCOMPLETE')
    lines += ['', f'**Overall:** {overall}', '', '> `TBD` is intentionally not treated as a pass.']
    out=Path(args.out); out.parent.mkdir(parents=True, exist_ok=True); out.write_text('\n'.join(lines)+'\n')
    print(f'wrote {out}: {overall}')
if __name__=='__main__': main()
