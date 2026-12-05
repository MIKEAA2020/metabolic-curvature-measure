"""Numerically search for duals and produce exact-rational lower bounds.
Output is independently checked by verify_dual_gaps.py, not solver status.
"""
from pathlib import Path
from fractions import Fraction as F
import decimal,json,sys,time,gzip
import numpy as np
from scipy.sparse import coo_matrix,eye,hstack,vstack,csr_matrix
from scipy.optimize import linprog
P=Path(__file__).resolve().parent;ROOT=P.parent;D=ROOT/'metabolic_loop/model_data';sys.path.insert(0,str(ROOT/'metabolic_loop'));from lp_engine_m4 import _parse_dnf,disabled_reactions
m=json.loads((D/'iML1515.json').read_text(),parse_float=decimal.Decimal);rx=m['reactions'];ids=[r['id'] for r in rx];met=[m['id'] for m in m['metabolites']];mi={s:i for i,s in enumerate(met)};R=len(ids);M=len(met);ref=np.load(D/'m1_wt_reference.npy');stored=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());repaired={(v['key'],v['stage']):v['nonzero_fluxes'] for v in stored};w0=json.loads((ROOT/'exact_reference/wt_rational_reconstruction.json').read_text())['nonzero_fluxes'];dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rx}
rows=[];cols=[];values=[];columns=[]
for j,r in enumerate(rx):
 col=[]
 for name,val in r['metabolites'].items():
  i=mi[name];rows.append(i);cols.append(j);values.append(float(val));col.append((i,F(val)))
 columns.append(col)
S=coo_matrix((values,(rows,cols)),shape=(M,R)).tocsr();I=eye(R,format='csr');Z=csr_matrix((M,R));Aeq=hstack([S,Z],format='csr');Aub=vstack([hstack([I,-I]),hstack([-I,-I])],format='csr');obj=np.r_[np.zeros(R),np.ones(R)]
def flux(v):return [F(v.get(i,'0')) for i in ids]
x0=flux(w0)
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
 pair=key.split('_')[:2];rev=key.endswith('rev1');first=pair[1] if rev else pair[0];eps=F(key.split('_eps')[1].split('_')[0]);x1=flux(repaired[key,1]);x2=flux(repaired[key,2])
 for stage,anchor,x,genes in [(1,x0,x1,[first]),(2,x1,x2,pair)]:
  start=time.time();lo,hi=box(genes,eps);a=np.array([float(v) for v in anchor]);bounds=list(zip([float(v) for v in lo],[float(v) for v in hi]))+[(0,None)]*R
  opt=linprog(obj,A_ub=Aub,b_ub=np.r_[a,-a],A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  if not opt.success:raise RuntimeError((key,stage,opt.message))
  hraw=-opt.ineqlin.marginals[:R]+opt.ineqlin.marginals[R:];pi=opt.eqlin.marginals
  h=[max(F(-1),min(F(1),F.from_float(float(z)))) for z in hraw];lam=[-F.from_float(float(z)) for z in pi]
  q=[h[j]+sum((lam[i]*c for i,c in columns[j]),F(0)) for j in range(R)]
  lower=sum((min(qj*l,qj*u)-hj*aj for qj,l,u,hj,aj in zip(q,lo,hi,h,anchor)),F(0));upper=sum((abs(v-a) for v,a in zip(x,anchor)),F(0));gap=upper-lower
  assert gap>=0
  rec={'key':key,'stage':stage,'genes':genes,'epsilon':str(eps),'primal_upper':str(upper),'dual_lower':str(lower),'gap':str(gap),'gap_approx':float(gap),'solver_optimum':float(opt.fun),'dual_h':{ids[j]:str(v) for j,v in enumerate(h) if v},'dual_lambda':{met[i]:str(v) for i,v in enumerate(lam) if v}}
  results.append(rec);print(json.dumps({'key':key,'stage':stage,'solver':float(opt.fun),'primal':float(upper),'dual':float(lower),'gap':float(gap),'seconds':round(time.time()-start,2)}),flush=True)
 (P/'dual_candidates.json.gz').write_bytes(gzip.compress((json.dumps({'results':results},indent=2)+'\n').encode(),compresslevel=9,mtime=0))
print('DONE numerical dual candidates; exact independent verification required')
