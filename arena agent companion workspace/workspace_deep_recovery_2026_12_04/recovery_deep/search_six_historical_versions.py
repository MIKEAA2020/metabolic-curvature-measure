"""Search reachable Git history for six known prior baseline SHA-256 values."""
import csv,subprocess,hashlib,json,pathlib
G=['git','--git-dir=/tmp/workspace_history_review.git'];here=pathlib.Path('/home/user/recovery_deep');rows=list(csv.DictReader(open(here/'branch_inventory/WORKSPACE_BASELINE_DIFFERENCES.csv')));results=[]
for r in rows:
 p=r['path']; candidates=['arena agent main workspace/'+p]
 if p.startswith('audit_package/'):
  tail=p[len('audit_package/'):];candidates+=['audit_package/v37_release/'+tail,p]
 paths={}
 for cp in candidates:
  raw=subprocess.check_output(G+['log','--all','--format=%H','--',cp],text=True).splitlines()
  for c in raw:
   rawline=subprocess.run(G+['ls-tree','-z',c,'--',cp],capture_output=True).stdout
   if not rawline:continue
   head,_=rawline.split(b'\t',1);oid=head.decode().split()[2];paths.setdefault(oid,{'oid':oid,'commit':c,'path':cp})
 hits=[];versions=[]
 for oid,v in paths.items():
  try:
   data=subprocess.check_output(G+['cat-file','blob',oid],stderr=subprocess.DEVNULL,timeout=60)
   h=hashlib.sha256(data).hexdigest();entry={**v,'sha256':h,'size':len(data)};versions.append(entry)
   if h==r['baseline_sha256'] or h==r['current_sha256']:
    kind='baseline' if h==r['baseline_sha256'] else 'then_current';entry['match']=kind;hits.append(entry)
    dest=here/'branch_baseline_recovered'/kind/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
  except Exception as e:versions.append({**v,'error':str(e)})
 result={'path':p,'expected_baseline_sha256':r['baseline_sha256'],'expected_then_current_sha256':r['current_sha256'],'distinct_blobs':len(paths),'matches':hits,'versions':versions};results.append(result)
 print(p,'blobs',len(paths),'matches',[(h['match'],h['commit'][:8],h['path']) for h in hits],flush=True)
(here/'six_file_git_history_results.json').write_text(json.dumps(results,indent=2)+'\n')
