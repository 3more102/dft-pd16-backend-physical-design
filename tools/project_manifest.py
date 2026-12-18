#!/usr/bin/env python3
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
EXCLUDE={'MANIFEST.json'}
rows=[]
for p in sorted(x for x in ROOT.rglob('*') if x.is_file()):
    rel=p.relative_to(ROOT).as_posix()
    if rel in EXCLUDE or {'.git', '__pycache__'}.intersection(p.relative_to(ROOT).parts) or rel.startswith('results/') and rel not in {'results/signoff_metrics.example.json'}:
        continue
    data=p.read_bytes()
    rows.append({'path':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
out={'project':'DFT-PD16','version':(ROOT/'VERSION').read_text().strip(),'file_count':len(rows),'files':rows}
(ROOT/'MANIFEST.json').write_text(json.dumps(out,indent=2)+'\n')
print(f"wrote MANIFEST.json: version={out['version']} files={out['file_count']}")
