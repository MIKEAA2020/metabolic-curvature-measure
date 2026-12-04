"""Numerical exploration of normalized tangent LP; not an exact model certificate."""
from pathlib import Path
import os,json,hashlib,sys
import numpy as np
from scipy.optimize import linprog
SCRIPT_DIR=Path(__file__).resolve().parent; D=SCRIPT_DIR.parent/'metabolic_loop'; __file__=str(D/'metabolic_loop_test.py'); code=(D/'metabolic_loop_test.py').read_text().split('\nout=[]\n')[0];exec(compile(code,str(D/'metabolic_loop_test.py'),'exec'))
from scipy.sparse import hstack,vstack,csr_matrix,eye
OUT=SCRIPT_DIR;v0=wt.copy();tol=1e-8
# MOMA objective for normalized z about normalized reference a.
mat=vstack([hstack([S,csr_matrix((M,2*R))]),hstack([eye(R),-eye(R),eye(R)])],format='csr');objective=np.r_[np.zeros(R),np.ones(2*R)];
def tangent_box(genes):
 l0,u0,_=bounds(genes,0.);l1,u1,_=bounds(genes,1.); dl=l1-l0;du=u1-u0
 lower=np.where(np.abs(v0-l0)<=tol,dl,-np.inf);upper=np.where(np.abs(v0-u0)<=tol,du,np.inf)
 return lower,upper,l0,u0,dl,du

def solve(a,lo,hi):
 res=linprog(objective,A_eq=mat,b_eq=np.r_[np.zeros(M),a],bounds=list(zip(np.r_[lo,np.zeros(2*R)],np.r_[hi,np.full(2*R,np.inf)])),method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 if not res.success:raise RuntimeError(res.message)
 z=res.x[:R];return z,{'objective':float(res.fun),'mass_residual':float(np.max(np.abs(S@z))),'bound_violation':float(max(0,np.max(lo-z),np.max(z-hi)))}
rows=[];solutions={};order_coefficients=[]; print('WT baseline residual',np.max(np.abs(S@v0)), 'baseline violation',max(0,np.max(lb0-v0),np.max(v0-ub0)),flush=True)
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for reverse in [False,True]:
  a,b=(pair[::-1] if reverse else pair); stages=[(a,),pair,(b,),()]; anchor=np.zeros(R); arr=[anchor.copy()];details=[];radius=1.;Rprev=0.
  for genes in stages:
   lo,hi,l0,u0,dl,du=tangent_box(genes);q,_=solve(np.zeros(R),lo,hi);Rcur=2*Rprev+float(np.linalg.norm(q,1));
   # For each nonactive coordinate require R + |bound derivative| >= enough to cover all normalized displacements with L1 norm <= R.
   masklo=np.abs(v0-l0)>tol;maskhi=np.abs(v0-u0)>tol
   cand1=(v0[masklo]-l0[masklo])/(Rcur+np.abs(dl[masklo])+1e-300);cand2=(u0[maskhi]-v0[maskhi])/(Rcur+np.abs(du[maskhi])+1e-300)
   rc=float(min(1.,np.min(cand1) if cand1.size else 1.,np.min(cand2) if cand2.size else 1.)); radius=min(radius,rc)
   z,info=solve(anchor,lo,hi);info.update(R_bound=Rcur,conservative_radius=rc,active_lower=int(np.isfinite(lo).sum()),active_upper=int(np.isfinite(hi).sum()));anchor=z;arr.append(z.copy());details.append(info);Rprev=Rcur
  solutions[(pair,reverse)]=np.asarray(arr); row={'pair':pair,'reverse':reverse,'radius_tolerance_classified':radius,'details':details};rows.append(row);print('TANGENT',json.dumps(row),flush=True)
 # Compare original v25 resolved endpoint vs independently selected tangent endpoint.
 A=solutions[(pair,False)][-1];B=solutions[(pair,True)][-1];order_coefficients.append({'pair':pair,'biomass':float(A[bio]-B[bio]),'l1':float(np.linalg.norm(A-B,1))});print('TANGENT_ORDER',pair,'bio_coefficient',float(A[bio]-B[bio]),'l1_coefficient',float(np.linalg.norm(A-B,1)),flush=True)
 for eps in [.125,.0625,.03125]:
  # tangent endpoints need not be feasible at this epsilon; explicitly check.
  checks=[]
  for rev in [False,True]:
   a,b=(pair[::-1] if rev else pair); sets=[(),(a,),pair,(b,),()];states=solutions[(pair,rev)];maxb=maxs=0.
   for st,genes in zip(states,sets):
    lb,ub,_=bounds(genes,eps);bv,sr=stats(v0+eps*st,lb,ub);maxb=max(maxb,bv);maxs=max(maxs,sr)
   checks.append({'reverse':rev,'max_original_bound_violation':maxb,'max_original_mass_residual':maxs})
  print('LIFT',eps,json.dumps(checks),flush=True)
 (OUT/'tangent_experiment.json').write_text(json.dumps({'baseline_residual':float(np.max(np.abs(S@v0))),'baseline_bound_violation':float(max(0,np.max(lb0-v0),np.max(v0-ub0))),'active_tolerance':tol,'rows':rows,'order_coefficients':order_coefficients},indent=2))
 np.savez_compressed(OUT/'tangent_states.npz',**{'_'.join(p)+'_rev'+str(int(r)):x for (p,r),x in solutions.items()})
print('DONE; tangent LP uses tolerance-classified active constraints, not exact arithmetic; separate selected tangent paths, ties allowed.',flush=True)
