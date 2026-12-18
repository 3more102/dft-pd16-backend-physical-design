#!/usr/bin/env python3
"""Rule-based ECO triage for normalized timing/SI violations; no netlist edits."""
import argparse,csv
from pathlib import Path
def action(row):
    typ=row['check'].strip().lower(); issue=row.get('dominant_issue','').strip().lower()
    if typ=='hold': return 'insert_delay_or_downsize; protect_setup; recheck_all_hold_corners'
    if typ=='setup':
        if issue in {'fanout','transition'}: return 'buffer_or_resize_driver; consider_low_vt_if_allowed; recheck_hold_power'
        if issue in {'crosstalk','si'}: return 'spacing_or_shielding_or_reroute; reextract; rerun_sta_si'
        return 'resize_or_vt_swap_or_rebuffer; useful_skew_candidate_after_review; recheck_hold'
    if typ in {'max_transition','transition'}: return 'buffer_or_resize_driver; inspect_route_capacitance'
    if typ in {'max_cap','capacitance'}: return 'buffer_load_or_resize_driver; inspect_fanout_partition'
    if typ in {'crosstalk','noise','si'}: return 'increase_spacing_or_shield_or_reroute_aggressor; reextract_si'
    return 'manual_review'
def plan_rows(stream):
    reader = csv.DictReader(stream, strict=True)
    fields = reader.fieldnames or []
    if len(set(fields)) != len(fields) or not {'path_id', 'check'} <= set(fields):
        raise ValueError('Expected unique headers including path_id and check.')
    rows = []
    for row in reader:
        if (None in row or None in row.values() or not row['path_id'].strip()
                or not row['check'].strip()):
            raise ValueError(f'Incomplete or malformed violation row at line {reader.line_num}.')
        row['recommended_action'] = action(row)
        rows.append(row)
    return rows


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('violations',type=Path); ap.add_argument('--out',type=Path,default=Path('results/timing_eco_plan.csv')); a=ap.parse_args(); rows=[]
    try:
        with a.violations.open(newline='') as f:
            rows = plan_rows(f)
    except (ValueError, csv.Error) as exc:
        ap.error(str(exc))
    a.out.parent.mkdir(parents=True,exist_ok=True); fields=list(rows[0]) if rows else ['path_id','check','slack_ns','clock_domain','dominant_issue','recommended_action']
    if 'recommended_action' not in fields: fields.append('recommended_action')
    with a.out.open('w',newline='') as f: w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    print(f'wrote {a.out}: {len(rows)} items')
if __name__=='__main__': main()
