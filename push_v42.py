"""Create a v41 repository checkpoint and independently download every included file.
PAT is read from a private workspace file; never printed. Atomic ref update rejects races.
"""
import base64,hashlib,json,os,time,concurrent.futures
from pathlib import Path
import requests
P=Path('/home/user/companion_v42'); REPO='MIKEAA2020/metabolic-curvature-measure'; API='https://api.github.com/repos/'+REPO
TOKEN=Path('/home/user/.github_pat').read_text().strip()
headers={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'}
def req(method,url,**kw):

 for attempt in range(6):
  r=requests.request(method,url,headers=headers,timeout=90,**kw)
  if r.status_code not in (500,502,503,504): break
  time.sleep(2**attempt)
 if not r.ok: raise RuntimeError(f'GitHub {method} {url.split("?")[0]} status {r.status_code}: {r.text[:400]}')
 return r.json()
ref=req('GET',API+'/git/ref/heads/main');parent=ref['object']['sha'];print('Main parent',parent,flush=True)
tree=req('GET',API+'/git/trees/'+parent+'?recursive=1')
if tree.get('truncated'):raise RuntimeError('Repository tree truncated; cannot safely reuse known blobs')
known={x['sha'] for x in tree['tree'] if x['type']=='blob'}
files=[]
for p in sorted(P.rglob('*')):
 if not p.is_file() or '__pycache__' in p.parts:continue
 rel=p.relative_to(P)
 if len(rel.parts)==1 and (p.name.startswith('build_') or p.suffix in {'.aux','.log','.out','.toc','.blg','.bbl'} or p.name=='companion_refs_v17.bib'):continue
 if rel.as_posix()=='audit_review/manuscript_extract.txt':continue
 data=p.read_bytes();sha=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 files.append((p,'companion_v42/'+rel.as_posix(),data,sha))
new={sha:data for p,path,data,sha in files if sha not in known}
print('Files',len(files),'new distinct blobs',len(new),flush=True)
def upload(item):
 sha,data=item;r=req('POST',API+'/git/blobs',json={'content':base64.b64encode(data).decode(),'encoding':'base64'})
 if r['sha']!=sha:raise RuntimeError('Uploaded blob sha mismatch')
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(upload,new.items()))
entries=[{'path':path,'mode':'100644','type':'blob','sha':sha} for p,path,data,sha in files]
newtree=req('POST',API+'/git/trees',json={'base_tree':parent,'tree':entries})['sha']
commit=req('POST',API+'/git/commits',json={'message':'Preserve v42 exact first stage optima and global certificate manuscript','tree':newtree,'parents':[parent]})['sha']
req('PATCH',API+'/git/refs/heads/main',json={'sha':commit,'force':False});print('Pushed',commit,flush=True)
# Fetch contents by immutable commit and path from GitHub, not local upload responses.
def verify(row):
 p,path,data,sha=row
 url='https://raw.githubusercontent.com/'+REPO+'/'+commit+'/'+requests.utils.quote(path,safe='/')
 r=requests.get(url,timeout=90);r.raise_for_status()
 if hashlib.sha256(r.content).digest()!=hashlib.sha256(data).digest():raise RuntimeError('Download mismatch '+path)
 return {'path':path,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:checked=list(pool.map(verify,files))
result={'commit':commit,'parent':parent,'checked':len(checked),'files':checked}
out=Path('/home/user/V42_GITHUB_VERIFICATION.json');out.write_text(json.dumps(result,indent=2)+'\n');print('Independent raw download SHA-256 verified',len(checked),'/',len(files),'manifest',out,flush=True)
