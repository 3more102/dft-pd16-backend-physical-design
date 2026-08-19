#!/usr/bin/env python3
from pathlib import Path
import importlib.util
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('planner',ROOT/'tools/scan_stitch_planner.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rows,lengths,imbalance,lockups=m.plan(m.read_cells(ROOT/'dft/scan_planning/scan_cells.example.csv'),4)
assert lengths==[4,4,4,4] and imbalance==0.0 and lockups==8
assert sum(int(r['lockup_before']) for r in rows)==8
print('PASS: clock-domain-aware scan planner balances 4 chains and marks lockups')
