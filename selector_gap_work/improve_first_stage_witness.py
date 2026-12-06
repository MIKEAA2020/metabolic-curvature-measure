"""Explore rational first-stage repairs closer to the first L1 optimum.
Exact validation and comparison are done by the model verifier, not this generator.
"""
from pathlib import Path
import json,time,numpy as np
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');p=ROOT/'selected_repair/search_repair.py';source=p.read_text().split("\nif __name__=='__main__':")[0];ns={'__file__':str(p)};exec(compile(source,str(p),'exec'),ns)
rows=[]
for rev in (0,1):
 key='b1852_b2029_eps0.125_rev'+str(rev);x=np.load(W/f'sample_{rev}_0.npz')['anchor'];ns['stored']={key:[x,x,x]}
 for slack in (1e-9,1e-10,1e-11,0.):
  t=time.time()
  try:r=ns['one'](key,1,slack)
  except Exception as ex:r={'key':key,'status':repr(ex)}
  r['slackrate']=slack;rows.append(r);print(json.dumps({k:v for k,v in r.items() if k!='nonzero_fluxes'}),'seconds',round(time.time()-t,2),flush=True)
(W/'first_stage_repair_candidates.json').write_text(json.dumps(rows,indent=2)+'\n')
