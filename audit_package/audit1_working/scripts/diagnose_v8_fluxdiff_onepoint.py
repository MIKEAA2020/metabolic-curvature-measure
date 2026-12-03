import numpy as np,cobra,sys
from cobra.util.solver import linear_reaction_coefficients
sys.path.insert(0,'/home/user/audit1_gitcheck/scripts')
from lp_engine import LPEngine
model=cobra.io.load_json_model('/home/user/audit1_gitcheck/data/bigg_models/iJO1366.json')
co=linear_reaction_coefficients(model); cb=np.zeros(len(model.reactions))
for r,c in co.items(): cb[model.reactions.index(r)]=c
bio=list(co.keys())[0].id
class E(LPEngine):
 def __init__(self,m,w,mode): super().__init__(m,w,cb);self.mode=mode
 def solve_lex(self,lb,ub,bio_idx,mu_tol=1e-9,pin_rel=1e-9):
  R=self.R;fub=np.maximum(ub,0);rub=np.maximum(-lb,0);vlb=np.r_[lb,np.zeros(R),np.zeros(R)];vub=np.r_[ub,fub,rub]
  c1=np.zeros(3*R);c1[:R]=-self.c_bio;res=self._lp(c1,np.c_[vlb,vub]);mu=float(res.x[bio_idx])
  vlb2=vlb.copy();vlb2[bio_idx]=max(vlb2[bio_idx],mu-mu_tol*max(1,abs(mu)))
  c2=np.r_[np.zeros(R),np.ones(R),np.ones(R)];res=self._lp(c2,np.c_[vlb2,vub]);s2=float(res.fun)
  c3=np.zeros(3*R)
  if self.mode=='signed':c3[:R]=self.w
  else:c3[:R]=-self.w
  res=self._lp(c3,np.c_[vlb2,vub],A_ub=self.A_ub,b_ub=np.array([s2+pin_rel*max(1,abs(s2))]))
  return res.x[:R].copy(),mu,s2
rng=np.random.default_rng(20240901);w0=rng.uniform(.5,1.5,len(model.reactions))
rng=np.random.default_rng(20240903);w2=np.clip(rng.lognormal(0,1,len(model.reactions)),.05,20)
bi=LPEngine(model,w0,cb).index[bio]
qg=[5.,4.2,3.4,2.7,2.,1.5,1.2,1.];qo=[22.,18.5,15.,12.,9.,7.,5.5,5.]
T=[]
for k in range(7):
 for j in range(8):
  f=j/8;T.append((qg[k]+f*(qg[k+1]-qg[k]),qo[k]+f*(qo[k+1]-qo[k])))
T.append((qg[-1],qo[-1]))
for ix in [0,4,8,16,24,32,40,48,56]:
 g,o=T[ix];vs=[]
 for w,mode in [(w0,'signed'),(w2,'max')]:
  en=E(model,w,mode);lb=en.lb0.copy();ub=en.ub0.copy();lb[en.index['EX_glc__D_e']]=-g;lb[en.index['EX_o2_e']]=-o
  vs.append(en.solve_lex(lb,ub,en.index[bio])[0])
 d=np.abs(vs[1]-vs[0]); k=np.argmax(d);print(ix,'maxdiff',d[k],model.reactions[k].id,model.reactions[k].name,'genes',model.reactions[k].gene_reaction_rule)
