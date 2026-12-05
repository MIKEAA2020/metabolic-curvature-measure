import os,json,hashlib,urllib.request,collections,pathlib,sys
root=pathlib.Path('/home/user');repo='MIKEAA2020/metabolic-curvature-measure'; token=(root/'.github_pat').read_text().strip()
def get(url):
 req=urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'User-Agent':'workspace-audit','Accept':'application/vnd.github+json'})
 with urllib.request.urlopen(req,timeout=90) as r:return json.load(r)
branch=get(f'https://api.github.com/repos/{repo}/branches/main');commit=branch['commit']['sha'];tree=get(f'https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1');print('HEAD',commit,'tree truncated',tree.get('truncated'),'entries',len(tree['tree']),flush=True)
blobs={x['sha'] for x in tree['tree'] if x['type']=='blob'}
resc=json.load(open(root/'WORKSPACE_RESCUE_MANIFEST.json'));rescue={x['sha256'] for x in resc['files']}
verified=(root/'WORKSPACE_RESCUE_REMOTE_VERIFICATION.json'); j=json.load(open(verified));assert j['all_ok']
old=json.load(open(root/'recovery_deep/older_798_remote_verification.json'));print('older structure',type(old).__name__,list(old)[:5] if isinstance(old,dict) else len(old),flush=True)
oldhash=set()
def collect(o):
 if isinstance(o,dict):
  if o.get('ok') is True and isinstance(o.get('sha256'),str):oldhash.add(o['sha256'])
  for x in o.values():collect(x)
 elif isinstance(o,list):
  for x in o:collect(x)
collect(old)
# Pinned version verification records independently verified previously. Match by contents, not names.
verified_hash=set()
for f in root.rglob('*REMOTE_VERIFICATION.json'):
 try:collect_dummy=json.loads(f.read_text())
 except Exception:continue
 def visit(o):
  if isinstance(o,dict):
   if o.get('ok') is True and isinstance(o.get('sha256'),str):verified_hash.add(o['sha256'])
   for v in o.values():visit(v)
  elif isinstance(o,list):
   for v in o:visit(v)
 visit(collect_dummy)
print('verified rescue and per-file hash inventories',len(rescue),len(oldhash),len(verified_hash),flush=True)
excluded={'__pycache__','.cache','.local','.texlive2025','.git','node_modules','.venv','uploads'};rows=[];counts=collections.Counter();matched=[]
for p in root.rglob('*'):
 if not p.is_file() or p.is_symlink() or any(x in excluded for x in p.relative_to(root).parts) or p.name.startswith('.'):continue
 data=p.read_bytes();sha=hashlib.sha256(data).hexdigest();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();cls='git-current' if blob in blobs else 'verified-rescue' if sha in rescue else 'verified-file' if sha in (oldhash|verified_hash) else 'unmatched';counts[cls]+=1
 if cls=='unmatched':rows.append({'path':str(p.relative_to(root)),'bytes':len(data),'sha256':sha})
print('Counts',dict(counts));print('UNMATCHED');print(json.dumps(rows,indent=2));
pathlib.Path('/tmp/current_backup_comparison.json').write_text(json.dumps({'repo_head':commit,'tree_truncated':tree.get('truncated'),'counts':counts,'unmatched':rows},indent=2))
