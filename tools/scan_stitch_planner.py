#!/usr/bin/env python3
"""Technology-neutral physical scan-stitch planning aid.

Consumes a normalized cell list and creates balanced chains while preserving
clock-domain groups. A lockup is requested whenever a chain crosses domains.
The DFT/P&R tool remains the source of truth for inserted scan connectivity.
"""
from __future__ import annotations
import argparse, csv, math
from collections import defaultdict
from pathlib import Path

def read_cells(path: Path):
    rows=[]
    with path.open(newline='') as f:
        for r in csv.DictReader(f):
            rows.append({'instance':r['instance'].strip(),'clock_domain':r['clock_domain'].strip(),'x_um':float(r['x_um']),'y_um':float(r['y_um'])})
    if not rows: raise SystemExit('no scan cells found')
    return rows

def serpentine(cells):
    if not cells: return []
    ys=[c['y_um'] for c in cells]
    pitch=max((max(ys)-min(ys))/max(1,int(math.sqrt(len(cells)))),1.0)
    rows=defaultdict(list)
    for c in cells: rows[int(round(c['y_um']/pitch))].append(c)
    out=[]
    for i,key in enumerate(sorted(rows)):
        out.extend(sorted(rows[key],key=lambda c:c['x_um'],reverse=bool(i%2)))
    return out

def plan(cells,n_chains):
    domains=defaultdict(list)
    for c in cells: domains[c['clock_domain']].append(c)
    chains=[[] for _ in range(n_chains)]
    next_chain=0
    for domain in sorted(domains):
        # Continue the round-robin across clock groups instead of assigning
        # every remainder to the same chains. Domain groups stay contiguous.
        for c in serpentine(domains[domain]):
            chains[next_chain].append(c)
            next_chain=(next_chain+1)%n_chains
    output=[]; lockups=0
    for ci,chain in enumerate(chains):
        prev_domain=None
        for pos,c in enumerate(chain):
            need=prev_domain is not None and c['clock_domain']!=prev_domain
            lockups += int(need)
            output.append({'chain':ci,'position':pos,**c,'lockup_before':int(need)})
            prev_domain=c['clock_domain']
    lengths=[len(c) for c in chains]; avg=sum(lengths)/len(lengths)
    imbalance=0.0 if avg==0 else (max(lengths)-min(lengths))/avg*100.0
    return output,lengths,imbalance,lockups

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('cells',type=Path); ap.add_argument('--chains',type=int,default=4); ap.add_argument('--out',type=Path,default=Path('results/scan_stitch_plan.csv')); a=ap.parse_args()
    if a.chains<1: raise SystemExit('--chains must be >= 1')
    rows,lengths,imbalance,lockups=plan(read_cells(a.cells),a.chains)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['chain','position','instance','clock_domain','x_um','y_um','lockup_before']); w.writeheader(); w.writerows(rows)
    print(f'wrote {a.out}'); print(f'chain_lengths={lengths}'); print(f'imbalance_pct={imbalance:.2f}'); print(f'lockups_required={lockups}')
if __name__=='__main__': main()
