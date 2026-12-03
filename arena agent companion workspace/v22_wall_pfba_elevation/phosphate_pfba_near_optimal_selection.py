"""Probe WT pFBA near-optimal face in the pinned iML phosphate condition.
Numerical near-optimal witnesses, not proof of exact nonuniqueness.
"""
import runpy,io,contextlib
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import hstack,csr_matrix,vstack
with contextlib.redirect_stdout(io.StringIO()):d=runpy.run_path('/home/user/companion_v22/phosphate_boolean_pfba_recheck.py')
r,S,c,b=d['load']('iML1515');n=len(r);tol=1e-9;wt=d['solve'](r,S,c,b,None,'proper',tol);ko=d['solve'](r,S,c,b,'b0180','proper',tol)
lb=np.array([x[0] for x in b]);ub=np.array([x[1] for x in b]);bounds=list(zip(np.maximum(lb,0),np.maximum(ub,0)))+list(zip(np.maximum(-ub,0),np.maximum(-lb,0)));A=hstack([S,-S],format='csr');obj=np.r_[c,-c]
# Preserve recorded optimum to solver precision and restrict pFBA objective
# to 1e-8 above the returned optimum, a deliberate numerical band.
ineq=vstack([csr_matrix(-obj.reshape(1,-1)),csr_matrix(np.ones((1,2*n)))],format='csr');bb=np.array([-wt['growth'],wt['pFBA_L1']+1e-8]); rng=np.random.default_rng(627)
score=lambda v:np.sum((lambda dv:dv[np.abs(dv)>1e-6])(ko['v']-v)**2)
print('baseline score',score(wt['v']),'growth',wt['growth'],'pFBA L1',wt['pFBA_L1'])
for j in range(6):
 cdir=rng.normal(size=n);r1=linprog(np.r_[cdir,-cdir],A_eq=A,b_eq=np.zeros(S.shape[0]),A_ub=ineq,b_ub=bb,bounds=bounds,method='highs',options={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol})
 if not r1.success:print('direction',j,'failed',r1.message);continue
 v=r1.x[:n]-r1.x[n:];print('direction',j,'score',score(v),'WT_L1_difference',np.abs(v-wt['v']).sum(),'split_L1_gap',r1.x.sum()-wt['pFBA_L1'],'growth_gap',wt['growth']-c@v,'mass_inf',np.linalg.norm(S@v,np.inf),'bounds_violation',max(np.max(lb-v),np.max(v-ub),0))
