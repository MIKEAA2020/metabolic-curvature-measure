"""Floating-point exploration, not a certificate: sample extreme first-stage
near-optimal faces and re-optimize the joint-stage biomass range.
"""
from pathlib import Path
import json,gzip,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
P=Path(__file__).resolve().parent;ROOT=P.parent;ns={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];exec(compile(src,'model_setup','exec'),ns)
R,M,Aeq,Aub,obj,box,flux,repaired,x0,ids=[ns[k] for k in ('R','M','Aeq','Aub','obj','box','flux','repaired','x0','ids')];bio=ids.index('Ec_biomass_iML1515_core_75p37M');rng=np.random.default_rng(9473);duals=json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results'];D={(r['key'],r['stage']):r for r in duals};tol=1e-8;row=csr_matrix(obj.reshape(1,-1)); firstA=vstack([Aub,row],format='csr');out=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for reverse in (0,1):
  key='_'.join(pair)+'_eps0.125_rev'+str(reverse);first=pair[reverse];lo,hi=box([first],ns['F'](1,8));lim=list(zip(map(float,lo),map(float,hi)))+[(0,None)]*R;a=np.array(list(map(float,x0)));budget=float(ns['F'](D[key,1]['primal_upper']))+1e-7
  alo,ahi=box(list(pair),ns['F'](1,8));bounds2=list(zip(map(float,alo),map(float,ahi)))+[(0,None)]*R
  for i in range(4):
   st=time.time();c=np.r_[rng.normal(size=R),np.zeros(R)];firstopt=linprog(c,A_ub=firstA,b_ub=np.r_[a,-a,budget],A_eq=Aeq,b_eq=np.zeros(M),bounds=lim,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
   if not firstopt.success:print('first FAIL',key,i,firstopt.message,flush=True);continue
   x=firstopt.x[:R];v=linprog(obj,A_ub=Aub,b_ub=np.r_[x,-x],A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
   if not v.success:print('joint FAIL',key,i,v.message,flush=True);continue
   ext=[]
   for sign in (1,-1):
    c=np.zeros(2*R);c[bio]=sign
    p=linprog(c,A_ub=firstA,b_ub=np.r_[x,-x,v.fun+tol],A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not p.success:raise RuntimeError(p.message)
    ext.append(float(p.x[bio]))
   rowout={'key':key,'sample':i,'first_l1':float(np.linalg.norm(x-a,1)),'anchor_distance_l1':float(np.linalg.norm(x-np.array(list(map(float,flux(repaired[key,1])))),1)),'first_biomass':float(x[bio]),'joint_optimum':float(v.fun),'joint_biomass_min':ext[0],'joint_biomass_max':ext[1]};out.append(rowout);print(json.dumps(rowout),'seconds',round(time.time()-st,2),flush=True)
  (P/'sample_anchor_distance_results.json').write_text(json.dumps({'seed':9473,'first_level':'repaired objective + 1e-7','joint_allowance':tol,'results':out},indent=2)+'\n')
print('DONE: solver-tolerance samples only; no global range or exact feasibility conclusion.')
