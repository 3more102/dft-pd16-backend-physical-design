#!/usr/bin/env python3
from pathlib import Path
import importlib.util
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('chk',ROOT/'tools/scan_lockup_checker.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cross,viol=m.check(ROOT/'results/scan_stitch_plan.example.csv')
assert cross==8 and viol==[]
print('PASS: normalized scan connectivity has lockups at all domain crossings')
