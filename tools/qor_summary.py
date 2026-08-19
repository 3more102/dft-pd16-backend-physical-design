import argparse,re,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def parse_first(pattern,text):
    m=re.search(pattern,text,re.I|re.M)
    return m.group(1) if m else None

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--demo',action='store_true'); args=ap.parse_args()
    if args.demo:
        data={'note':'demo parser output only; no EDA result is claimed','area':None,'setup_wns':None,'hold_wns':None,'scan_chains':4}
        print(json.dumps(data,indent=2)); return
    rpt=ROOT/'reports'
    data={}
    for p in rpt.glob('*.rpt'):
        text=p.read_text(errors='ignore')
        area=parse_first(r'Total cell area:\s*([\d.]+)',text)
        if area: data.setdefault('area_reports',{})[p.name]=float(area)
        wns=parse_first(r'WNS\s*[:=]?\s*(-?[\d.]+)',text)
        if wns: data.setdefault('wns_reports',{})[p.name]=float(wns)
    print(json.dumps(data if data else {'status':'No generated EDA reports found yet.'},indent=2))
if __name__=='__main__': main()
