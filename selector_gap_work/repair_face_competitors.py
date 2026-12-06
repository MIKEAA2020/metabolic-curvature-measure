"""Experimental exact reconstruction of numerical branch-local competitors.
Results must pass the independent model verifier before use in any certificate.
"""
from pathlib import Path
import json,time,sys,numpy as np
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');p=ROOT/'selected_repair/search_repair.py'; source=p.read_text().split("\nif __name__=='__main__':")[0];ns={'__file__':str(p)};exec(compile(source,str(p),'exec'),ns)
rows=json.loads((W/'round2_repaired_competitors.json').read_text())
for path in sorted(W.glob('face_exchange_candidate_*rev1_iter*.npz')):
 key=path.name[len('face_exchange_candidate_'):].split('_iter')[0];data=np.load(path);x=data['joint'];ns['stored']={key:[x,x,x]};start=time.time()
 try: r=ns['one'](key,2)
 except Exception as ex:r={'key':key,'status':repr(ex)}
 r['candidate_file']=path.name;rows.append(r);print(json.dumps({k:v for k,v in r.items() if k!='nonzero_fluxes'}),'seconds',round(time.time()-start,2),flush=True);(W/'face_repaired_competitors.json').write_text(json.dumps(rows,indent=2)+'\n')
print('Candidate reconstruction only: independent exact verification required.')
