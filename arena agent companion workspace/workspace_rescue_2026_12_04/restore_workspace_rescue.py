#!/usr/bin/env python3
"""List or restore SHA-256-verified files from the pinned workspace rescue.
Usage: python3 restore_workspace_rescue.py --list
       python3 restore_workspace_rescue.py --restore companion_v17/evidence/m4_step3
       python3 restore_workspace_rescue.py --restore companion_v24/companion_categorical_v24.tex
Restores under /home/user. Existing matching files are skipped; different files
are never overwritten unless --overwrite is explicitly supplied.
"""
import argparse,hashlib,json,pathlib,tarfile,tempfile,urllib.parse,urllib.request
ROOT=pathlib.Path('/home/user')
COMMIT='624f05c94b9b048fcc04446e689cca6b6c4a139c'
BASE='https://raw.githubusercontent.com/MIKEAA2020/metabolic-curvature-measure/'+COMMIT+'/'
FOLDER='arena agent companion workspace/workspace_rescue_2026_12_04/'
MANIFEST=ROOT/'WORKSPACE_RESCUE_MANIFEST.json'
def sha(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
 return h.hexdigest()
def url(name):return BASE+urllib.parse.quote(FOLDER+name,safe='/')
p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
g=p.add_mutually_exclusive_group(required=True);g.add_argument('--list',action='store_true');g.add_argument('--restore',metavar='RELATIVE_PATH');p.add_argument('--overwrite',action='store_true');args=p.parse_args()
if not MANIFEST.exists():raise SystemExit('Local manifest missing. Recover it from the pinned repository rescue folder before proceeding.')
m=json.loads(MANIFEST.read_text());files=m['files'];archives={x['name']:x for x in m['archives']}
if args.list:
 for a in m['archives']:print(a['name'],a['members'],'files',a['size'],'bytes')
 raise SystemExit(0)
prefix=args.restore.strip('/')
if not prefix or '..' in pathlib.PurePosixPath(prefix).parts:raise SystemExit('Invalid path')
chosen=[x for x in files if x['path']==prefix or x['path'].startswith(prefix+'/')]
if not chosen:raise SystemExit('No archived files match that path.')
for a in sorted({x['archive'] for x in chosen}):
 wanted={x['path']:x for x in chosen if x['archive']==a}; info=archives[a]
 with tempfile.TemporaryDirectory(prefix='arena-restore-') as td:
  ap=pathlib.Path(td)/a
  print('Downloading',a,'...')
  with urllib.request.urlopen(url(a),timeout=180) as response, open(ap,'wb') as dest:
   for chunk in iter(lambda:response.read(1024*1024),b''):dest.write(chunk)
  if ap.stat().st_size!=info['size'] or sha(ap)!=info['sha256']:raise SystemExit('Archive verification failed: '+a)
  with tarfile.open(ap,'r:gz') as t:
   for name,rec in wanted.items():
    member=t.getmember(name)
    if not member.isfile() or member.size!=rec['size']:raise SystemExit('Invalid archived member: '+name)
    destination=ROOT/name
    if destination.exists():
     if destination.is_file() and sha(destination)==rec['sha256']:print('Already present:',name);continue
     if not args.overwrite:raise SystemExit('Refusing to overwrite different existing path: '+name)
    destination.parent.mkdir(parents=True,exist_ok=True)
    tmp=pathlib.Path(td)/'member.tmp';h=hashlib.sha256()
    with t.extractfile(member) as f,open(tmp,'wb') as out:
     for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk);out.write(chunk)
    if h.hexdigest()!=rec['sha256']:raise SystemExit('Member verification failed: '+name)
    import shutil,os
    with tempfile.NamedTemporaryFile(dir=destination.parent,prefix='.restore-',delete=False) as f:
     staging=pathlib.Path(f.name)
    try:
     shutil.copyfile(tmp,staging);os.replace(staging,destination)
    finally:
     staging.unlink(missing_ok=True)
    print('Restored:',name)
print('Done:',len(chosen),'matching files.')
