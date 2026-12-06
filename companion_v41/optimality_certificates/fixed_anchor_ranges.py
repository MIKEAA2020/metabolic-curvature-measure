"""Search dual certificates bounding biomass over each fixed-anchor L1 sublevel.
The level is repaired stage-2 objective plus 1e-5; this contains every
1e-5-near-optimal second-stage point for the fixed repaired anchor.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json,decimal,time,gzip
import numpy as np
from scipy.sparse import coo_matrix,eye,hstack,vstack,csr_matrix
from scipy.optimize import linprog
P=Path(__file__).resolve().parent;ROOT=P.parent;D=ROOT/'metabolic_loop/model_data';sys.path.insert(0,str(ROOT/'metabolic_loop'));from lp_engine_m4 import _parse_dnf,disabled_reactions
m=json.loads((D/'iML1515.json').read_text(),parse_float=decimal.Decimal);rx=m['reactions'];ids=[r['id'] for r in rx];met=[m['id'] for m in m['metabolites']];mi={s:i for i,s in enumerate(met)};R=len(ids);M=len(met);ref=np.load(D/'m1_wt_reference.npy');stored=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());x={(v['key'],v['stage']):v['nonzero_fluxes'] for v in stored};dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rx};bio=ids.index('Ec_biomass_iML1515_core_75p37M')
rows=[];cols=[];values=[];columns=[]
for j,r in enumerate(rx):
 col=[]
 for name,val in r['metabolites'].items():
  i=mi[name];rows.append(i);cols.append(j);values.append(float(val));col.append((i,F(val)))
 columns.append(col)
S=coo_matrix((values,(rows,cols)),shape=(M,R)).tocsr();I=eye(R,format='csr');Z=csr_matrix((M,R));Aeq=hstack([S,Z],format='csr');Aub=vstack([hstack([I,-I]),hstack([-I,-I]),csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:])],format='csr')
def flux(v):return [F(v.get(i,'0')) for i in ids]
def box(genes,e):
 disabled=set(disabled_reactions(dnf,genes));lo=[];hi=[]
 for j,r in enumerate(rx):
  l,u=F(r['lower_bound']),F(r['upper_bound']);w=F.from_float(float(ref[j]))
  if r['id'] in disabled:
   if w>0:l,u=(1-e)*l,(1-e)*w
   elif w<0:l,u=(1-e)*w,(1-e)*u
   else:l,u=(1-e)*l,(1-e)*u
  lo.append(l);hi.append(u)
 return lo,hi
results=[];keys=list(dict.fromkeys(v['key'] for v in stored))
if len(sys.argv)>1:keys=[k for k in keys if sys.argv[1] in k]
for key in keys:
 start=time.time();pair=key.split('_')[:2];eps=F(key.split('_eps')[1].split('_')[0]);a=flux(x[key,1]);y=flux(x[key,2]);level=sum((abs(v-w) for v,w in zip(y,a)),F(0))+F(1,100000);lo,hi=box(pair,eps);af=np.array([float(v) for v in a]);bounds=list(zip([float(v) for v in lo],[float(v) for v in hi]))+[(0,None)]*R
 for direction in (1,-1):
  obj=np.zeros(2*R);obj[bio]=-direction
  ans=linprog(obj,A_ub=Aub,b_ub=np.r_[af,-af,float(level)],A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  if not ans.success:raise RuntimeError((key,direction,ans.message))
  rho=F.from_float(float(max(0,-ans.ineqlin.marginals[-1])));hraw=-ans.ineqlin.marginals[:R]+ans.ineqlin.marginals[R:2*R];h=[max(-rho,min(rho,F.from_float(float(z)))) for z in hraw];lam=[F.from_float(float(z)) for z in ans.eqlin.marginals]
  q=[(F(direction) if j==bio else F(0))-h[j]+sum((lam[i]*c for i,c in columns[j]),F(0)) for j in range(R)];upper=sum((max(qj*l,qj*u)+hj*aj for qj,l,u,hj,aj in zip(q,lo,hi,h,a)),F(0))+rho*level
  rec={'key':key,'direction':direction,'level':str(level),'upper':str(upper),'upper_approx':float(upper),'solver_upper':-float(ans.fun),'rho':str(rho),'dual_h':{ids[j]:str(v) for j,v in enumerate(h) if v},'dual_lambda':{met[i]:str(v) for i,v in enumerate(lam) if v}}
  print(key,'dir',direction,'dual upper',float(upper),'solver',-float(ans.fun),'rho',float(rho),'sec',round(time.time()-start,2),flush=True);results.append(rec)
 (P/'range_duals.json.gz').write_bytes(gzip.compress((json.dumps({'results':results})+'\n').encode(),9,mtime=0))
print('DONE exact weak-duality bounds subject to independent validation, not all first-stage selectors')
