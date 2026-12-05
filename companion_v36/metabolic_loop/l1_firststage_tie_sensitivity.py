"""Vary L1 optimal first-stage references, then solve second-stage projection."""
from pathlib import Path
code=Path('metabolic_loop_test.py').read_text().split('\nout=[]\n')[0];exec(compile(code,'model_setup','exec'))
rng=np.random.default_rng(11212026)
pair=('b0722','b2283');e=.125
for reverse in [False,True]:
 first=pair[1] if reverse else pair[0]; lb,ub,_=bounds((first,),e); limits=list(zip(np.r_[lb,np.zeros(2*R)],np.r_[ub,np.full(2*R,5000.)])); rhs=np.r_[np.zeros(M),wt]; opts={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}
 base=linprog(obj,A_eq=Aeq,b_eq=rhs,bounds=limits,method='highs',options=opts);assert base.success
 eq=vstack([Aeq,csr_matrix(obj[None,:])],format='csr');br=np.r_[rhs,base.fun]; jointlb,jointub,_=bounds(pair,e)
 for k in range(5):
  dir=np.r_[rng.normal(size=R),np.zeros(2*R)];z=linprog(dir,A_eq=eq,b_eq=br,bounds=limits,method='highs',options=opts)
  if not z.success:print('failed',reverse,k,z.message);continue
  anchor=z.x[:R];out,d=project(anchor,jointlb,jointub,'L1');print('reverse',reverse,'sample',k,'first-anchor-L1-difference',np.sum(abs(anchor-base.x[:R])),'first biomass',anchor[bio],'final biomass',out[bio],'final objective',d['objective'],'pinned residual',np.max(abs(eq@z.x-br)),flush=True)
