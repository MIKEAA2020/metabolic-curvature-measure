"""Explore exchange competitors using exact propagated boxes and numerical LPs.
This program is NOT a global certificate or a feasible counterexample check.
"""
from pathlib import Path
from fractions import Fraction as F
import json,time,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
WORK=Path('/home/user/selector_gap_work');OUT=Path('/home/user/companion_v41/global_selector_explore/adaptive_global_search');P=OUT.parent;ROOT=P.parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0];src=src.replace("'dual_feasibility_tolerance':1e-9}","'dual_feasibility_tolerance':1e-9,'presolve':False}")
old="return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}";new="return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':float(s),'anchor':x}"
assert old in src;src=src.replace(old,new);ns={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'shared_model','exec'),ns)
R,M,S,models,solve,box,pair,e,ids=[ns[k] for k in ('R','M','S','models','solve','box','pair','e','ids')];states=json.loads((WORK/'exact_face_propagated_intervals.json').read_text())['results']; optima=json.loads((WORK/'verified_exact_first_stage_optima.json').read_text());iters=int(sys.argv[1]) if len(sys.argv)>1 else 12;results=[];start=time.time();lo,hi=box(pair,e);b2=list(zip(map(float,lo),map(float,hi)))+[(0,None)]*R;bio=ns['bio'];objective=ns['ns']['obj'];Aeq=ns['ns']['Aeq'];Aub=ns['ns']['Aub'];row=csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:]);Aub2=vstack([Aub,row],format='csr')
extras=json.loads((WORK/'round2_repaired_competitors.json').read_text())
for m in models:
 new=np.array([[float(v) for v in ns['flux'](r['nonzero_fluxes'])] for r in extras if r['key']==m['key'] and r['status']=='OK']);m['Y']=np.vstack([m['Y'],new])
for rev in (1,):
 m=models[rev];m['U']=float(F(optima[rev]['exact_optimum']))+1e-12;z=states[rev];assert z['order']==rev;m['L']=np.nextafter(np.array(z['lower_ticks'],dtype=float)/z['grid'],-np.inf);m['H']=np.nextafter(np.array(z['upper_ticks'],dtype=float)/z['grid'],np.inf)
 for it in range(iters+1):
  n=len(m['Y']);m['n']=n;m['num']=(n+2)*R+1;m['Aeq']=hstack([S,csr_matrix((M,(n+1)*R+1))],format='csr');r=solve(m,[])
  if r['status']!='optimal':raise RuntimeError((m['key'],it,r))
  anchor=r['anchor'];rhs=np.r_[anchor,-anchor];j=linprog(objective,A_ub=Aub,b_ub=rhs,A_eq=Aeq,b_eq=np.zeros(M),bounds=b2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});assert j.success,j.message
  c=np.zeros(2*R);c[bio]=-1 if rev==0 else 1;ext=linprog(c,A_ub=Aub2,b_ub=np.r_[rhs,j.fun+1e-5],A_eq=Aeq,b_eq=np.zeros(M),bounds=b2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});assert ext.success,ext.message
  out={'key':m['key'],'iteration':it,'competitors':n,'outer_upper_numeric':r['upper'],'joint_best_distance_numeric':float(j.fun),'joint_extreme_biomass_numeric':float(ext.x[bio]),'seconds':round(time.time()-start,2)};print(json.dumps(out),flush=True);results.append(out)
  np.savez_compressed(WORK/('face_exchange_candidate_'+m['key']+'_iter'+str(it)+'.npz'),anchor=anchor,joint=j.x[:R],extreme=ext.x[:R]);(WORK/'face_exchange_reverse_results.json').write_text(json.dumps({'status':'numerical only; no exact guarantee','results':results},indent=2)+'\n')
  m['Y']=np.vstack([m['Y'],j.x[:R]])
print('Numerical outer bounds and candidate values are not exact certificates or counterexamples.')
