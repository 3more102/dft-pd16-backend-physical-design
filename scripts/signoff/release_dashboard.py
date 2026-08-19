#!/usr/bin/env python3
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
metrics_path=ROOT/'results/signoff_metrics.json'
metrics=json.loads(metrics_path.read_text()) if metrics_path.exists() else {}

def ge(key, threshold):
    v=metrics.get(key); return None if v is None else v >= threshold

def le(key, threshold):
    v=metrics.get(key); return None if v is None else v <= threshold

def yes(key):
    v=metrics.get(key); return None if v is None else v is True

checks=[
 ('DFT DRC', le('dft_drc_violations',0)),
 ('Scan balance', le('scan_chain_imbalance_pct',10.0)),
 ('Stuck-at ATPG', ge('stuck_at_coverage_pct',95.0)),
 ('Transition ATPG', ge('transition_coverage_pct',90.0)),
 ('Cross-domain scan lockups', yes('scan_lockup_clean')),
 ('Core-wrapper DFT', yes('wrapper_drc_clean')),
 ('Post-repair MBIST', yes('post_repair_mbist_clean')),
 ('Formal equivalence', yes('formal_equiv_clean')),
 ('Setup timing', ge('setup_wns_ns',0.0)),
 ('Hold timing', ge('hold_wns_ns',0.0)),
 ('SI-aware setup', ge('si_setup_wns_ns',0.0)),
 ('SI-aware hold', ge('si_hold_wns_ns',0.0)),
 ('Noise/crosstalk', yes('noise_clean')),
 ('Low-power DFT', yes('low_power_dft_clean')),
 ('EM', yes('em_clean')),
 ('Antenna', le('antenna_unwaived',0)),
 ('Density/fill', yes('density_clean')),
 ('ERC', le('erc_unwaived',0)),
 ('DRC', le('drc_unwaived',0)),
 ('LVS', yes('lvs_clean')),
]
status=lambda x: 'TBD' if x is None else ('PASS' if x else 'FAIL')
lines=['# DFT-PD16 Release Dashboard','', '| Gate | Status |','|---|---|']
for name,val in checks: lines.append(f'| {name} | {status(val)} |')
vals=[status(v) for _,v in checks]
overall='PASS' if all(v=='PASS' for v in vals) else ('FAIL' if 'FAIL' in vals else 'INCOMPLETE')
lines += ['', f'**Release gate:** {overall}', '', 'Generated from measured signoff metrics only; missing values remain TBD.']
out=ROOT/'results/release_dashboard.md'; out.write_text('\n'.join(lines)+'\n')
print(f'wrote {out}: {overall}')
