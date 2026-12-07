from pathlib import Path
import hashlib,json,requests,time,concurrent.futures
root=Path('/home/user/selector_gap_work');commit=Path('/home/user/SELECTOR_SIGN_GIT_COMMIT.txt').read_text().strip();files=[p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
def one(p):
 path=p.relative_to(root).as_posix();url='https://raw.githubusercontent.com/MIKEAA2020/metabolic-curvature-measure/'+commit+'/selector_gap_work/'+requests.utils.quote(path,safe='/')
 for i in range(6):
  try:
   r=requests.get(url,timeout=90)
   if r.status_code in (429,500,502,503,504):time.sleep(2**i);continue
   r.raise_for_status();d=p.read_bytes();assert hashlib.sha256(d).digest()==hashlib.sha256(r.content).digest(),path
   return {'path':path,'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest()}
  except requests.RequestException:
   if i==5:raise
   time.sleep(2**i)
 raise RuntimeError('remote download failed '+path)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:rows=list(pool.map(one,files))
Path('/home/user/SELECTOR_SIGN_REMOTE_VERIFICATION.json').write_text(json.dumps({'commit':commit,'checked':len(rows),'files':rows},indent=2)+'\n');print('PASS independent raw downloads',len(rows),'/',len(files),'commit',commit)
