import urllib.request,urllib.parse,hashlib,json,pathlib,concurrent.futures
root=pathlib.Path('/home/user');out=root/'deeper_backup_search';token=(root/'.github_pat').read_text().strip();headers={'Authorization':'Bearer '+token,'User-Agent':'historical-package-verification'};commit='431b6c5ab8fe01dbec2ada9d86cba996e18618af';repo='MIKEAA2020/metabolic-curvature-measure';url=f'https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1';tree=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=90));assert not tree.get('truncated');files=[x for x in tree['tree'] if x['type']=='blob' and x['path'].startswith('audit_package/v37_release/')];assert len(files)==229
missing={x['sha256'] for x in json.load(open(root/'recovery_deep/historical_hash_followup.json')) if not x.get('matches')};missing.add('41cd2db0bd0c18e528f1c7691851a3cf092e305c79bc00b4a42e4eef50c3d5dc')
def run(x):
 u=f'https://raw.githubusercontent.com/{repo}/{commit}/'+urllib.parse.quote(x['path'],safe='/')
 try:
  with urllib.request.urlopen(urllib.request.Request(u,headers=headers),timeout=120) as r:b=r.read()
  h=hashlib.sha256(b).hexdigest();git=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();return {'path':x['path'],'size':len(b),'sha256':h,'git_blob_verified':git==x['sha'],'historically_missing_hash_match':h in missing}
 except Exception as e:return {'path':x['path'],'git_blob_verified':False,'error':type(e).__name__}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex: rows=list(ex.map(run,files))
r={'commit':commit,'total':len(rows),'verified':sum(x['git_blob_verified'] for x in rows),'historical_hash_matches':[x for x in rows if x.get('historically_missing_hash_match')],'files':rows};(out/'V37_FULL_REMOTE_VERIFICATION.json').write_text(json.dumps(r,indent=2)+'\n');print('VERIFIED',r['verified'],'/',r['total'],'historical missing matches',len(r['historical_hash_matches']),'failures',[x for x in rows if not x['git_blob_verified']]);raise SystemExit(r['total']!=r['verified'])
