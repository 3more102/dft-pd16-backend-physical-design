import argparse,re,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

# Consume the full report token; a malformed exponent is not a mantissa.
NUMBER = r"([+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?)(?![\w.])"

def parse_first(label,text):
    for match in re.finditer(label + NUMBER,text,re.I|re.M):
        value=float(match.group(1))
        if math.isfinite(value):
            return value
    return None

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--demo',action='store_true'); args=ap.parse_args()
    if args.demo:
        data={'note':'demo parser output only; no EDA result is claimed','area':None,'setup_wns':None,'hold_wns':None,'scan_chains':4}
        print(json.dumps(data,indent=2)); return
    rpt=ROOT/'reports'
    data={}
    for p in rpt.glob('*.rpt'):
        text=p.read_text(errors='ignore')
        area=parse_first(r'\bTotal cell area:[ 	]*',text)
        if area is not None: data.setdefault('area_reports',{})[p.name]=area
        wns=parse_first(r'\bWNS\b[ 	]*[:=]?[ 	]*',text)
        if wns is not None: data.setdefault('wns_reports',{})[p.name]=wns
    print(json.dumps(data if data else {'status':'No generated EDA reports found yet.'},indent=2))
if __name__=='__main__': main()
