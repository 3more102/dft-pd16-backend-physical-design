#!/usr/bin/env python3
import csv, argparse
from pathlib import Path
ap=argparse.ArgumentParser(description='Generate a BSDL-style review stub; not a qualified BSDL file')
ap.add_argument('--pins', default='dft/package_pins.csv')
ap.add_argument('--out', default='results/dft_pd16_bsdl_review_stub.txt')
a=ap.parse_args()
# This is a review stub for the project's fixed 16-bit demo TAP BSR, not
# a general package generator. An incomplete map cannot change that length.
width = 16
with open(a.pins, newline='') as source:
    rows = list(csv.DictReader(source))

bits = set()
pins = set()
for lineno, row in enumerate(rows, start=2):
    try:
        bit = int(row.get('boundary_bit') or '')
    except ValueError:
        ap.error(f'line {lineno}: invalid boundary bit')
    pin = (row.get('pin') or '').strip()
    if not 0 <= bit < width:
        ap.error(f'line {lineno}: boundary bit {bit} is out of range')
    if bit in bits:
        ap.error(f'line {lineno}: duplicate boundary bit {bit}')
    if not pin:
        ap.error(f'line {lineno}: missing pin name')
    if pin in pins:
        ap.error(f'line {lineno}: duplicate pin {pin}')
    bits.add(bit)
    pins.add(pin)

missing = sorted(set(range(width)) - bits)
if missing:
    ap.error(f'missing boundary bit indices: {", ".join(map(str, missing))}')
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
