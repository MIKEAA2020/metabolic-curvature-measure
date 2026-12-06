"""EXPERIMENTAL exact candidate reconstruction; not an optimality certificate."""
from pathlib import Path
import json,decimal,sys,time
from fractions import Fraction as F
import numpy as np,sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack
P=Path(__file__).resolve().parent;ROOT=P.parent;D=ROOT/'metabolic_loop/model_data';sys.path.insert(0,str(ROOT/'metabolic_loop'));from lp_engine_m4 import _parse_dnf,disabled_reactions
m=json.loads((D/'iML1515.json').read_text(),parse_float=decimal.Decimal);ref=np.load(D/'m1_wt_reference.npy');stored=np.load(ROOT/'metabolic_loop/continuous_loop_selected_states.npz');rx=m['reactions'];ids=[r['id'] for r in rx];met={v['id']:i for i,v in enumerate(m['metabolites'])};dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rx}

def one(key,stage,slackrate=1e-8):
 genes=key.split('_')[:2];e=F(key.split('_eps')[1].split('_')[0]);rev=key.endswith('rev1');first=genes[1] if rev else genes[0];knock=[first] if stage==1 else genes;disabled=set(disabled_reactions(dnf,knock));x=stored[key][stage];active=np.flatnonzero(abs(x)>1e-12);touched=sorted({met[k] for j in active for k in rx[int(j)]['metabolites']});d={v:i for i,v in enumerate(touched)}
 A=sp.MutableSparseMatrix(len(touched),len(active),{(d[met[k]],i):sp.Rational(str(v)) for i,j in enumerate(active) for k,v in rx[int(j)]['metabolites'].items() if v});rr,piv=DomainMatrix.from_Matrix(A).convert_to(QQ).rref();rr=rr.to_Matrix();free=[i for i in range(len(active)) if i not in piv];k=len(free);n=len(active)
 basis=sp.MutableSparseMatrix(n,k,{(j,i):1 for i,j in enumerate(free)})
 for i,j in enumerate(piv):
  for f,t in enumerate(free):
   if rr[i,t]:basis[j,f]=-rr[i,t]
 Q=csr_matrix(np.array(basis.tolist(),dtype=float)); norms=np.asarray(abs(Q).max(axis=1).toarray()).ravel();lo=[];hi=[]
 for j in active:
  j=int(j);r=rx[j];l,u=F(r['lower_bound']),F(r['upper_bound']);w=F.from_float(float(ref[j]))
  if r['id'] in disabled:
   if w>0:l,u=(1-e)*l,(1-e)*w
   elif w<0:l,u=(1-e)*w,(1-e)*u
   else:l,u=(1-e)*l,(1-e)*u
  lo.append(l);hi.append(u)
 lf=np.array([float(q) for q in lo]);uf=np.array([float(q) for q in hi]);slack=np.where((norms>1e-14)&(uf-lf>1e-12),slackrate*norms,0.)
 Z=csr_matrix((n,n));I=eye(n,format='csr');Aub=vstack([hstack([Q,Z]),hstack([-Q,Z]),hstack([Q,-I]),hstack([-Q,-I])],format='csr');obj=np.r_[np.zeros(k),np.ones(n)];target=x[active]
 sol=linprog(obj,A_ub=Aub,b_ub=np.r_[uf-slack,-lf-slack,target,-target],bounds=[(None,None)]*k+[(0,None)]*n,method='highs',options={'primal_feasibility_tolerance':1e-9})
 if not sol.success:return {'key':key,'stage':stage,'status':'LP '+sol.message,'support':n,'free':k}
 c=[sp.Rational(str(v)) for v in sol.x[:k]];vals=basis*sp.Matrix(c);flux=[F(str(q)) for q in vals];bad=[(ids[int(active[j])],float(max(lo[j]-v,v-hi[j]))) for j,v in enumerate(flux) if not lo[j]<=v<=hi[j]];err=sum(abs(v-F.from_float(float(x[int(j)]))) for j,v in zip(active,flux));err+=sum(abs(F.from_float(float(x[j]))) for j in range(len(x)) if j not in active)
 out={'key':key,'stage':stage,'genes':knock,'epsilon':str(e),'support':n,'free':k,'status':'OK' if not bad else 'exact-bound-failure','bad_count':len(bad),'bad_first':bad[:5],'L1':float(err),'nonzero_fluxes':{ids[int(j)]:str(v) for j,v in zip(active,flux) if v}}
 return out
if __name__=='__main__':
 keys=stored.files
 if len(sys.argv)>1:keys=[q for q in keys if sys.argv[1] in q]
 out=[]
 for key in keys:
  for stage in (1,2):
   start=time.time()
   try:r=one(key,stage)
   except Exception as ex:r={'key':key,'stage':stage,'status':repr(ex)}
   print(json.dumps({k:v for k,v in r.items() if k!='nonzero_fluxes'}),'time',round(time.time()-start,2),flush=True);out.append(r)
 (P/'repair_candidates.json').write_text(json.dumps(out,indent=2)+'\n')
