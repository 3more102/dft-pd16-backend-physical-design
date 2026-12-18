#!/usr/bin/env python3
import argparse,re,json
from pathlib import Path
PATTERNS={
 'test_coverage_pct':[r'test\s+coverage\s*[:=]\s*([0-9.]+)%',r'fault\s+coverage\s*[:=]\s*([0-9.]+)%'],
 'patterns':[r'patterns?\s*[:=]\s*(\d+)',r'number\s+of\s+patterns\s*[:=]\s*(\d+)'],
 'detected_faults':[r'detected\s+faults?\s*[:=]\s*(\d+)'],
 'undetected_faults':[r'undetected\s+faults?\s*[:=]\s*(\d+)'],
}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('report'); ap.add_argument('--json-out'); a=ap.parse_args(); txt=Path(a.report).read_text(errors='ignore')
    out={}
    for k,ps in PATTERNS.items():
        for p in ps:
            m=re.search(r"^[ \t]*" + p + r"[ \t]*$",txt,re.I | re.M)
            if m: out[k]=float(m.group(1)) if 'pct' in k else int(m.group(1)); break
    print(json.dumps(out,indent=2))
    if a.json_out: Path(a.json_out).write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__': main()
