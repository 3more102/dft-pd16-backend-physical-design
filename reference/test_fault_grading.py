#!/usr/bin/env python3
from pathlib import Path
import importlib.util
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('grading',ROOT/'tools/fault_grading.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r=m.grade(ROOT/'dft/fault_grading/faults.example.csv')
assert r['overall']['total']==10 and r['overall']['detected']==4 and r['overall']['untestable']==2
assert r['overall']['detected_over_testable_pct']==50.0 and set(r['models'])=={'stuck_at','transition'}
print('PASS: normalized ATPG/fault-grading metrics')

from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "faults.csv"
    valid = "fault_id,model,status\nf1,stuck_at,DETECTED\nf1,transition,UNTESTED\n"
    cases = {
        'repeat': (valid + " f1 ,STUCK_AT,detected\n", 2),
        'conflict': (valid + "f1,stuck_at,UNTESTABLE\n", "conflicting"),
        'no ID column': ("model,status\nstuck_at,DETECTED\n", "required"),
        'blank ID': (valid + ",stuck_at,DETECTED\n", "nonempty"),
        'blank model': (valid + "f2,,UNTESTED\n", "nonempty"),
    }
    errors = []
    for name, (data, expected) in cases.items():
        path.write_text(data)
        try:
            actual = m.grade(path)["overall"]["total"]
        except ValueError as exc:
            actual = str(exc)
        if isinstance(expected, str):
            if not isinstance(actual, str) or expected not in actual:
                errors.append((name, actual))
        elif actual != expected:
            errors.append((name, actual))
    assert not errors, errors
    path.write_text(cases["repeat"][0])
    result = m.grade(path)
    assert result["overall"]["raw_detected_pct"] == 50.0
    assert result["models"]["transition"]["untested"] == 1
print('PASS: duplicate fault identities, conflicting states, and required fields')
