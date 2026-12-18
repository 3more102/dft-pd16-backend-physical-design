#!/usr/bin/env python3
import argparse, math, re, statistics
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
    if not math.isfinite(a.max_imbalance_pct) or a.max_imbalance_pct < 0:
        ap.error('--max-imbalance-pct must be finite and nonnegative')
    vals=parse_lengths(Path(a.report).read_text(errors='ignore'))
    if not vals: raise SystemExit('No scan-chain lengths recognized in report')
    if any(v == 0 for v in vals):
        ap.exit(2, 'Scan-chain lengths must be positive\n')
    avg=statistics.mean(vals); imb=(max(vals)-min(vals))/avg*100 if avg else 0
    print(f'chains={len(vals)} min={min(vals)} max={max(vals)} avg={avg:.2f} imbalance={imb:.2f}%')
    raise SystemExit(0 if imb <= a.max_imbalance_pct else 2)
if __name__=='__main__': main()
