"""Conditional L1 optimal-face readout ranges and tangent path slack thresholds.
Floating-point, tolerance-classified diagnostics; not certified global bilevel extrema.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
HERE=Path(__file__).resolve().parent; LOOP=HERE.parent/'metabolic_loop'; __file__=str(LOOP/'metabolic_loop_test.py')
exec(compile((LOOP/'metabolic_loop_test.py').read_text().split('\nout=[]\n')[0],__file__,'exec'))
# A face calculation pins a numerically obtained optimal L1 objective within absolute tolerance.
FACETOL=1e-8
row=csr_matrix(np.r_[np.zeros(R),np.ones(2*R)].reshape(1,-1));
def face(anchor,lo,hi,cap_deviation=np.inf):
 lims=list(zip(np.r_[lo,np.zeros(2*R)],np.r_[hi,np.full(2*R,cap_deviation)]))
 b=np.r_[np.zeros(M),anchor];res=linprog(obj,A_eq=Aeq,b_eq=b,bounds=lims,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 if not res.success:raise RuntimeError(res.message)
 vec=np.zeros(3*R);vec[bio]=1;summary=[]
 for sign in [1,-1]:
  y=linprog(sign*vec,A_ub=row,b_ub=[res.fun+FACETOL],A_eq=Aeq,b_eq=b,bounds=lims,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  if not y.success:raise RuntimeError(y.message)
  summary.append({'biomass':float(y.x[bio]),'objective':float(obj@y.x),'mass':float(np.max(np.abs(S@y.x[:R]))),'lower_violation':float(max(0,np.max(lo-y.x[:R]))),'upper_violation':float(max(0,np.max(y.x[:R]-hi)))})
 return {'optimum':float(res.fun),'min':summary[0],'max':summary[1],'face_slack':FACETOL}

def tangent_bounds(genes,tol=1e-8):
 l,u,_=bounds(genes,0);l1,u1,_=bounds(genes,1)
 return np.where(abs(wt-l)<=tol,l1-l,-np.inf),np.where(abs(wt-u)<=tol,u1-u,np.inf)

def lift_critical(stages,gs):
 # Bound gaps are affine in eps; each positive initial slack and negative slope gives a crossing.
 events=[];nonpositive_baselines=[]
 for k,(z,genes) in enumerate(zip(stages,gs)):
  lb,ub,_=bounds(genes,0);l1,u1,_=bounds(genes,1);dl=l1-lb;du=u1-ub
  for side,slack,der in [('lower',wt-lb,z-dl),('upper',ub-wt,du-z)]:
   for j in np.flatnonzero(der<-1e-12):
    if slack[j]<=0:nonpositive_baselines.append((k,side,rx[j]['id'],float(slack[j]),float(der[j])))
    else:events.append((float(slack[j]/(-der[j])),k,side,rx[j]['id'],float(slack[j]),float(der[j])))
 events.sort();return {'first_positive_crossings':[{'eps':a,'stage':k,'side':s,'reaction':name,'base_slack':d,'gap_slope':v} for a,k,s,name,d,v in events[:12]],'nonpositive_start_and_negative_slope':nonpositive_baselines[:10]}

stored=np.load(HERE/'tangent_states.npz');old=np.load(LOOP/'continuous_loop_selected_states.npz');output=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for reverse in [False,True]:
  a,b=(pair[::-1] if reverse else pair);gs=[(),(a,),pair,(b,),()];zs=stored['_'.join(pair)+'_rev'+str(int(reverse))];lo,hi=tangent_bounds(pair)
  result={'pair':pair,'reverse':reverse,'tangent_joint_face_conditional_on_selected_first':face(zs[1],lo,hi),'tangent_lift_breakpoints':lift_critical(zs,gs),'finite_joint_faces_conditional_on_selected_first':[]}
  for eps in [.125,.03125]:
   oldstates=old['_'.join(pair)+f'_eps{eps}_rev{int(reverse)}'];lo,hi,_=bounds(pair,eps);r=face(oldstates[1],lo,hi,5000.);r['eps']=eps;r['selected_joint_biomass']=float(oldstates[2][bio]);result['finite_joint_faces_conditional_on_selected_first'].append(r)
  output.append(result);print(json.dumps(result),flush=True)
(HERE/'order_face_and_slack_results.json').write_text(json.dumps({'face_tolerance':FACETOL,'active_classification':1e-8,'baseline_mass_residual':float(np.max(np.abs(S@wt))),'results':output},indent=2)+'\n')
print('DONE: face ranges conditional on the fixed first-stage reference, with a relaxed optimum cap; selected tangent crossings are path-specific.',flush=True)
