#!/usr/bin/env python3
from pathlib import Path
import importlib.util
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('fp',ROOT/'tools/bisr_fuse_packet.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
p=m.make_packet(1,17,6)
assert p['physical_spare_row']==64 and p['bad_logical_row']==17
bits=[p['repair_valid']]+[(p['bad_logical_row']>>i)&1 for i in range(6)]+[p['even_xor_parity_bit']]
x=0
for b in bits: x^=b
assert x==0
print('PASS: project-local BISR repair packet parity')
invalid = []
for width in (-3, 0):
    try:
        m.make_packet(1, 0, width)
    except ValueError as error:
        if 'addr_w must be positive' in str(error):
            continue
    invalid.append(width)
assert not invalid, f'Incorrectly handled invalid address widths: {invalid}'
