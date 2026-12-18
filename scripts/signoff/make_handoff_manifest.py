#!/usr/bin/env python3
import argparse, hashlib, json
from pathlib import Path

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='*')
    ap.add_argument('--out', default='results/handoff_manifest.json')
    args = ap.parse_args()
    out = Path(args.out)
    rows = []
    for name in args.files:
        p = Path(name)
        if not p.is_file():
            raise SystemExit(f'missing artifact: {p}')
        if out.resolve() == p.resolve() or (out.exists() and out.samefile(p)):
            ap.error(f'output aliases an input artifact: {p}')
        rows.append({'path': str(p), 'bytes': p.stat().st_size, 'sha256': sha256(p)})
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({'artifacts': rows}, indent=2) + '\n')
    print(f'wrote {out} ({len(rows)} artifacts)')
if __name__ == '__main__': main()
