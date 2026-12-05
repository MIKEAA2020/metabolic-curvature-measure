import os,subprocess,hashlib,json,pathlib
root=pathlib.Path('/home/user');repo='/tmp/archival-history-scan';env=dict(os.environ,GIT_NO_LAZY_FETCH='1');cmd=['git','-C',repo,'cat-file','--batch-all-objects','--batch-check=%(objectname) %(objecttype) %(objectsize)'];listing=subprocess.check_output(cmd,env=env,stderr=subprocess.DEVNULL,text=True).splitlines();blobs=[x.split()[0] for x in listing if x.split()[1]=='blob'];targets={x['sha256'] for x in json.load(open(root/'recovery_deep/historical_hash_followup.json')) if not x.get('matches')};targets.add('41cd2db0bd0c18e528f1c7691851a3cf092e305c79bc00b4a42e4eef50c3d5dc');p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
count=0;matches=[];bytes_total=0
for oid in blobs:
 p.stdin.write((oid+'\n').encode());p.stdin.flush();hdr=p.stdout.readline().decode().strip().split()
 if len(hdr)!=3:raise RuntimeError('bad object header')
 size=int(hdr[2]);h=hashlib.sha256();left=size
 while left:
  chunk=p.stdout.read(min(left,1048576));
  if not chunk:raise RuntimeError('short read')
  h.update(chunk);left-=len(chunk)
 assert p.stdout.read(1)==b'\n';sha=h.hexdigest();count+=1;bytes_total+=size
 if sha in targets:matches.append({'git_blob':oid,'sha256':sha,'size':size})
p.stdin.close();assert p.wait()==0
out={'scope':'Only 1,364 blob objects already downloaded in a partial non-exhaustive main-history traversal; other historical objects were not fetched. No objects copied.','count':count,'bytes_hashed':bytes_total,'matches':matches};(root/'deeper_backup_search'/'partial_history_blob_hash_check.json').write_text(json.dumps(out,indent=2)+'\n');print('Hashed',count,'available blob objects, bytes',bytes_total,'matches',len(matches));print('Matches',matches)
