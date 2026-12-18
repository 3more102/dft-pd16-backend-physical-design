#!/usr/bin/env python3
"""Lightweight structural sanity check. This is NOT an HDL compiler."""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[1]
files=sorted((ROOT/'rtl').glob('*.sv'))+sorted((ROOT/'sim').glob('*.sv'))+sorted((ROOT/'verification').rglob('*.sv'))
errors=[]
for p in files:
    s=p.read_text()
    # Mask comments, strings and escaped identifiers without shifting diagnostics.
    ignored = r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\\\S+'
    s=re.sub(ignored, lambda m: re.sub(r'[^\n]', ' ', m[0]), s, flags=re.S)
    nm=len(re.findall(r'\bmodule\b',s)); ne=len(re.findall(r'\bendmodule\b',s))
    if nm != ne: errors.append(f'{p.relative_to(ROOT)}: module={nm}, endmodule={ne}')
    pairs={'(':')','[':']','{':'}'}; stack=[]
    for i,ch in enumerate(s):
        if ch in pairs: stack.append((ch,i))
        elif ch in pairs.values():
            if not stack or pairs[stack[-1][0]] != ch:
                errors.append(f'{p.relative_to(ROOT)}: unmatched {ch} near char {i}'); break
            stack.pop()
    if stack: errors.append(f'{p.relative_to(ROOT)}: unclosed delimiter(s), last={stack[-1][0]}')
if errors:
    print('SV STRUCTURE CHECK FAILED')
    for e in errors: print('  '+e)
    sys.exit(1)
print(f'PASS: structural sanity for {len(files)} SystemVerilog files (not a compile)')
