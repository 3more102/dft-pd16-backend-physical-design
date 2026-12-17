#!/usr/bin/env python3
"""Normalize and summarize ATPG/fault-simulation grading CSV data."""
import argparse,csv,json
from collections import Counter,defaultdict
from pathlib import Path
VALID={'DETECTED','POSSIBLY_DETECTED','UNTESTABLE','UNTESTED','ABORTED'}
def grade(path):
    overall=Counter(); by_model=defaultdict(Counter)
    seen = {}
    with path.open(newline='') as f:
        reader = csv.DictReader(f)
        if not {'fault_id', 'model', 'status'}.issubset(reader.fieldnames or []):
            raise ValueError('required CSV columns: fault_id, model, status')
        for row in reader:
            fault_id = (row['fault_id'] or '').strip()
            model = (row['model'] or '').strip().lower()
            st = (row['status'] or '').strip().upper()
            if not fault_id or not model:
                raise ValueError(f'line {reader.line_num}: fault_id and model must be nonempty')
            if st not in VALID:
                raise ValueError(f'line {reader.line_num}: unsupported status {st!r}')
            key = (model, fault_id)
            if key in seen:
                if seen[key] != st:
                    raise ValueError(
                        f'line {reader.line_num}: conflicting states for {model}/{fault_id}: '
                        f'{seen[key]} and {st}'
                    )
                continue
            seen[key] = st
            overall[st] += 1
            by_model[model][st] += 1
    def metrics(c):
        total=sum(c.values()); testable=total-c['UNTESTABLE']; detected=c['DETECTED']
        return {'total':total,'detected':detected,'possibly_detected':c['POSSIBLY_DETECTED'],'untestable':c['UNTESTABLE'],'untested':c['UNTESTED'],'aborted':c['ABORTED'],'raw_detected_pct':round(100*detected/total,3) if total else None,'detected_over_testable_pct':round(100*detected/testable,3) if testable else None}
    return {'overall':metrics(overall),'models':{m:metrics(c) for m,c in sorted(by_model.items())}}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('csv_file',type=Path); ap.add_argument('--json-out',type=Path); a=ap.parse_args(); out=grade(a.csv_file); print(json.dumps(out,indent=2))
    if a.json_out: a.json_out.parent.mkdir(parents=True,exist_ok=True); a.json_out.write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__': main()
