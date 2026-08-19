#!/usr/bin/env python3
from pathlib import Path
import importlib.util
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('grading',ROOT/'tools/fault_grading.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r=m.grade(ROOT/'dft/fault_grading/faults.example.csv')
assert r['overall']['total']==10 and r['overall']['detected']==4 and r['overall']['untestable']==2
assert r['overall']['detected_over_testable_pct']==50.0 and set(r['models'])=={'stuck_at','transition'}
print('PASS: normalized ATPG/fault-grading metrics')
