"""Sample first-stage tangent near-optimal faces, then solve and probe the second stage.
Not global bilevel extrema; bounds are solver-tolerance numerical results.
"""
from pathlib import Path
import numpy as np,json
P=Path(__file__).resolve().parent;__file__=str(P/'order_face_and_slack_check.py');exec(compile((P/'order_face_and_slack_check.py').read_text().split('\nstored=np.load')[0],__file__,'exec'))
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
P=HERE
TOL=1e-8

def first_candidates(genes):
 lo,hi=tangent_bounds(genes);lim=list(zip(np.r_[lo,np.zeros(2*R)],np.r_[hi,np.full(2*R,np.inf)]));b=np.zeros(M+R)
 opt=linprog(obj,A_eq=Aeq,b_eq=b,bounds=lim,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 if not opt.success:raise RuntimeError(opt.message)
 vals=[('selected',opt.x[:R],float(opt.fun))]
 for rid in ['Ec_biomass_iML1515_core_75p37M','PPPGO3','MALS']:
  j=idx[rid]
  for sign in [1,-1]:
   c=np.zeros(3*R);c[j]=sign
   r=linprog(c,A_ub=row,b_ub=[opt.fun+TOL],A_eq=Aeq,b_eq=b,bounds=lim,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
   if not r.success:raise RuntimeError(r.message)
   vals.append((rid+('_min' if sign==1 else '_max'),r.x[:R],float(obj@r.x)))
 return opt.fun,vals
out=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for reverse in [False,True]:
  a=pair[1] if reverse else pair[0];opt,cands=first_candidates((a,));lo,hi=tangent_bounds(pair);rr=[]
  for label,anchor,v in cands:
   f=face(anchor,lo,hi);rr.append({'first_probe':label,'first_optimum':float(opt),'first_observed_objective':v,'first_biomass':float(anchor[bio]),'joint_biomass_min':f['min']['biomass'],'joint_biomass_max':f['max']['biomass'],'joint_objective':f['optimum']})
  out.append({'pair':pair,'reverse':reverse,'cases':rr});print(json.dumps(out[-1]),flush=True)
(P/'first_stage_face_sampling_results.json').write_text(json.dumps({'first_face_objective_slack':TOL,'second_face_objective_slack':FACETOL,'active_classification':1e-8,'results':out},indent=2)+'\n')
print('DONE: only finitely many first-stage probes; separate numerical face solves, not global selection bounds.',flush=True)
