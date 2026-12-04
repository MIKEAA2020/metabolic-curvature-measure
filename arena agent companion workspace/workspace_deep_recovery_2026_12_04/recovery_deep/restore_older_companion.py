#!/usr/bin/env python3
"""List or restore files from the older companion backup into a separate directory.
Examples: python3 restore_older_companion.py --list companion_v15
          python3 restore_older_companion.py --restore companion_v15/AUDIT_REPORT_v15.md
No existing different file is overwritten. Manifest and commit are pinned locally.
"""
import argparse,hashlib,pathlib,urllib.request,urllib.parse
HERE=pathlib.Path(__file__).resolve().parent
DEST=HERE/'historical_2026_12_01'
COMMIT='c981050fbe06032f3082b6b2bac6634fadedb728'
BASE='https://raw.githubusercontent.com/MIKEAA2020/metabolic-curvature-measure/'+COMMIT+'/'
REMOTE='arena agent companion workspace/workspace_backup_2026-12-01/'
p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--list');g.add_argument('--restore');a=p.parse_args();prefix=(a.list or a.restore).strip('/')
if not prefix or '..' in pathlib.PurePosixPath(prefix).parts:raise SystemExit('Invalid path')
rows=[]
for line in (HERE/'WORKSPACE_2026_12_01_SHA256SUMS.txt').read_text().splitlines():
 h,path=line.split('  ',1)
 if path==prefix or path.startswith(prefix+'/'):rows.append((h,path))
if not rows:raise SystemExit('No matching manifest entries')
if a.list:
 for h,path in rows:print(h,path)
 raise SystemExit()
for h,path in rows:
 dest=DEST/path
 if dest.exists():
  if not dest.is_file() or hashlib.sha256(dest.read_bytes()).hexdigest()!=h:raise SystemExit('Refusing to overwrite different file: '+str(dest))
  print('Already verified:',dest);continue
 url=BASE+urllib.parse.quote(REMOTE+path,safe='/')
 with urllib.request.urlopen(url,timeout=180) as f:data=f.read()
 if hashlib.sha256(data).hexdigest()!=h:raise SystemExit('SHA-256 mismatch: '+path)
 dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data);print('Restored and verified:',dest)
