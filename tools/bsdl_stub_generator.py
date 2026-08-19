#!/usr/bin/env python3
import csv, argparse
from pathlib import Path
ap=argparse.ArgumentParser(description='Generate a BSDL-style review stub; not a qualified BSDL file')
ap.add_argument('--pins', default='dft/package_pins.csv')
ap.add_argument('--out', default='results/dft_pd16_bsdl_review_stub.txt')
a=ap.parse_args()
rows=list(csv.DictReader(open(a.pins)))
width=max(int(r['boundary_bit']) for r in rows)+1
lines=[
'-- DFT-PD16 BSDL-STYLE REVIEW STUB',
'-- NOT package-qualified BSDL. Generate/validate real BSDL with the DFT/package flow.',
f'-- Boundary register length: {width}',
'-- Instruction opcodes: EXTEST=0000 IDCODE=0001 USER1=0010 SAMPLE/PRELOAD=0011 BYPASS=1111',
'--',
'-- Pin map:'
]
for r in rows:
    lines.append(f"-- bit {int(r['boundary_bit']):02d}: {r['pin']} ({r['direction']}) role={r['role']}")
out=Path(a.out); out.parent.mkdir(parents=True, exist_ok=True); out.write_text('\n'.join(lines)+'\n')
print(f'wrote {out} ({width} boundary bits, {len(rows)} pin records)')
