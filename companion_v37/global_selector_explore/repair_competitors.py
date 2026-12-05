"""Find rational feasible joint competitors near numerical exchange candidates.
Each candidate is separately checked by verify_repaired_competitors.py.
"""
from pathlib import Path
import importlib.util,json,time
import numpy as np
P=Path(__file__).resolve().parent;ROOT=P.parent
spec=importlib.util.spec_from_file_location('repair',ROOT/'selected_repair/search_repair.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);base=mod.stored;out=[]
for rev in (0,1):
 key='b1852_b2029_eps0.125_rev'+str(rev)
 names=['competitor_'+key+'.npz','competitor2_'+key+'.npz']+['exchange_'+key+'_n'+str(i)+'.npz' for i in range(3,9)]
 for name in names:
  y=np.load(P/name)['joint'];states=base[key].copy();states[2]=y;mod.stored={key:states};start=time.time();r=mod.one(key,2);r['candidate_file']=name
  print(name,'status',r['status'],'L1',r.get('L1'),'seconds',round(time.time()-start,2),flush=True);out.append(r)
(P/'rational_competitors.json').write_text(json.dumps(out,indent=2)+'\n')
