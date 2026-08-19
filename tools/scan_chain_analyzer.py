#!/usr/bin/env python3
import argparse, re, statistics
from pathlib import Path

def parse_lengths(text):
    pats=[r'chain\s*\S*.*?(?:length|cells)\s*[:=]\s*(\d+)', r'(?:scan path|chain)\s+\S+.*?\b(\d+)\s+(?:cells|elements)']
    vals=[]
    for line in text.splitlines():
        for p in pats:
            m=re.search(p,line,re.I)
            if m: vals.append(int(m.group(1))); break
    return vals

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('report'); ap.add_argument('--max-imbalance-pct',type=float,default=10.0); a=ap.parse_args()
    vals=parse_lengths(Path(a.report).read_text(errors='ignore'))
    if not vals: raise SystemExit('No scan-chain lengths recognized in report')
    avg=statistics.mean(vals); imb=(max(vals)-min(vals))/avg*100 if avg else 0
    print(f'chains={len(vals)} min={min(vals)} max={max(vals)} avg={avg:.2f} imbalance={imb:.2f}%')
    raise SystemExit(0 if imb <= a.max_imbalance_pct else 2)
if __name__=='__main__': main()
