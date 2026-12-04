"""Probe biomass interval on numerical L1 adjustment-optimal faces for two loop orders."""
from pathlib import Path
code=Path('metabolic_loop_test.py').read_text().split('\nout=[]\n')[0]
exec(compile(code,'model_setup','exec'))
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for e in [.125,.03125]:
  for reverse in [False,True]:
   first=pair[1] if reverse else pair[0];lb1,ub1,_=bounds((first,),e);anchor,_=project(wt,lb1,ub1,'L1');lb,ub,_=bounds(pair,e)
   limits=list(zip(np.r_[lb,np.zeros(2*R)],np.r_[ub,np.full(2*R,5000.)]));rhs=np.r_[np.zeros(M),anchor]
   opts={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}
   base=linprog(obj,A_eq=Aeq,b_eq=rhs,bounds=limits,method='highs',options=opts);assert base.success
   eq=vstack([Aeq,csr_matrix(obj[None,:])],format='csr');r=np.r_[rhs,base.fun];target=np.zeros(3*R);target[bio]=1
   low=linprog(target,A_eq=eq,b_eq=r,bounds=limits,method='highs',options=opts);high=linprog(-target,A_eq=eq,b_eq=r,bounds=limits,method='highs',options=opts)
   if low.success and high.success:
    print('pair',pair,'eps',e,'reverse',reverse,'selected',base.x[bio],'optimal biomass range',low.x[bio],high.x[bio],'objective',base.fun,'max residual',max(np.max(np.abs(eq@low.x-r)),np.max(np.abs(eq@high.x-r))),flush=True)
   else:print('FAIL',pair,e,reverse,low.message,high.message,flush=True)
