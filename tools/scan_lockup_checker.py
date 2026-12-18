#!/usr/bin/env python3
"""Check normalized scan-chain connectivity for missing domain-crossing lockups."""
import argparse,csv
from collections import defaultdict
from pathlib import Path

def check(path):
    chains=defaultdict(list)
    seen=set()
    with path.open(newline='') as f:
        reader=csv.DictReader(f, strict=True)
        required={'chain','position','instance','clock_domain'}
        fields=reader.fieldnames or []
        if not required.issubset(fields) or len(fields)!=len(set(fields)):
            raise ValueError('missing required columns or duplicate header fields')
        for row in reader:
            if (None in row or any(v is None for v in row.values()) or
                    not row['instance'].strip() or not row['clock_domain'].strip()):
                raise ValueError(f'line {reader.line_num}: incomplete row')
            try:
                chain,position=int(row['chain']),int(row['position'])
            except ValueError as exc:
                raise ValueError(f'line {reader.line_num}: invalid chain or position') from exc
            if chain<0 or position<0:
                raise ValueError(f'line {reader.line_num}: negative chain or position')
            if (chain,position) in seen:
                raise ValueError(f'line {reader.line_num}: duplicate position {position} in chain {chain}')
            seen.add((chain,position))
            chains[chain].append(row)
    if not chains:
        raise ValueError('no connectivity rows')
    violations=[]; crossings=0
    for chain,rows in chains.items():
        rows=sorted(rows,key=lambda r:int(r['position']))
        for prev,cur in zip(rows,rows[1:]):
            if prev['clock_domain']!=cur['clock_domain']:
                crossings+=1
                if str(cur.get('lockup_before','0')).strip().lower() not in {'1','true','yes'}:
                    violations.append((chain,prev['instance'],cur['instance'],prev['clock_domain'],cur['clock_domain']))
    return crossings,violations

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('connectivity',type=Path); ap.add_argument('--report',type=Path); a=ap.parse_args()
    try:
        crossings,violations=check(a.connectivity)
    except (OSError, ValueError, csv.Error) as exc:
        ap.exit(2, f'invalid scan connectivity: {exc}\n')
    lines=[f'domain_crossings={crossings}',f'missing_lockup_violations={len(violations)}']
    for v in violations: lines.append('VIOLATION chain=%d %s(%s) -> %s(%s)'%(v[0],v[1],v[3],v[2],v[4]))
    text='\n'.join(lines)+'\n'; print(text,end='')
    if a.report: a.report.parent.mkdir(parents=True,exist_ok=True); a.report.write_text(text)
    raise SystemExit(1 if violations else 0)
if __name__=='__main__': main()
