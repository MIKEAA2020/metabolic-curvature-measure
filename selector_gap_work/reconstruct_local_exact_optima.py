"""Attempt exact first-stage optimality by rational active-set reconstruction.
Exploratory: success requires a separately validated exact dual matching the primal.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys,time
import numpy as np,sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');p=ROOT/'optimality_certificates/verify_certificates.py';src=p.read_text().split('\nstats=[];computed=')[0];ns={'__file__':str(p)};exec(compile(src,'exact_model','exec'),ns)
ids,mets,cols,a,bounds,check,duals,flux=[ns[k] for k in ('ids','mets','column','x0','bounds','check','duals','flux')];mi={m:i for i,m in enumerate(mets)};R=len(ids);results=[];certs=json.loads((W/'exact_optimality_rref_search.json').read_text());mid={k:i for i,k in enumerate(mets)}
for rev in (0,1):
 gene=['b1852','b2029'][rev];key='b1852_b2029_eps0.125_rev'+str(rev);x=np.load(W/f'optimal_face_closest_{rev}.npz')['anchor'];original_bb=bounds([gene],F(1,8));c=certs[rev];h=[F(c['h'].get(id,'0')) for id in ids];lam={k:F(v) for k,v in c['lambda'].items()};q=[h[j]+sum((lam.get(k,F(0))*coeff for k,coeff in col),F(0)) for j,col in enumerate(cols)];bb=[]
 for j,(l,u) in enumerate(original_bb):
  lo,hi=l,u
  if q[j]>0:lo=hi=l
  if q[j]<0:lo=hi=u
  if abs(h[j])<1:lo=max(lo,a[j]);hi=min(hi,a[j])
  elif h[j]==1:lo=max(lo,a[j])
  else:hi=min(hi,a[j])
  assert lo<=hi;bb.append((lo,hi))
 act=np.array([j for j in range(len(ids)) if abs(x[j])>1e-8 or not bb[j][0]<=0<=bb[j][1]],dtype=int);d={};used=set()
 for j in act:
  for met,c in cols[j]:
   if c:used.add(mi[met])
 touched=sorted(used); row={v:i for i,v in enumerate(touched)}
 for k,j in enumerate(act):
  for met,c in cols[int(j)]:
   if c:d[row[mi[met]],k]=sp.Rational(c.numerator,c.denominator)
 nr=len(touched);fix=[]
 for k,j in enumerate(act):
  j=int(j);l,u=bb[j];candidates=[]
  if abs(x[j]-float(l))<1e-8:candidates.append(('lower',l))
  if abs(x[j]-float(u))<1e-8:candidates.append(('upper',u))
  if abs(x[j]-float(a[j]))<1e-8:candidates.append(('reference',a[j]))
  if candidates:
   typ,val=min(candidates,key=lambda c:abs(x[j]-float(c[1])));fix.append((k,j,typ,val));d[nr+len(fix)-1,k]=1;d[nr+len(fix)-1,len(act)]=sp.Rational(val.numerator,val.denominator)
 # Grow a consistent exact active set; numerical near-equalities can conflict.
 base={k:v for k,v in d.items() if k[0]<nr}; accepted=[]; rejected=[]
 for k,j,typ,val in sorted(fix,key=lambda t:(t[2]=='reference',abs(x[t[1]]-float(t[3])))):
  rownum=nr+len(accepted); trial=base.copy(); trial[rownum,k]=1; trial[rownum,len(act)]=sp.Rational(val.numerator,val.denominator)
  mat=sp.MutableSparseMatrix(rownum+1,len(act)+1,trial); _,pp=DomainMatrix.from_Matrix(mat).convert_to(QQ).rref()
  if len(act) in pp:rejected.append((ids[j],typ))
  else:base=trial;accepted.append((k,j,typ,val))
 print('greedy',rev,'accepted',len(accepted),'rejected',len(rejected),rejected[:8],flush=True)
 A=sp.MutableSparseMatrix(nr+len(accepted),len(act)+1,base);print('construct',rev,A.shape,'active',len(act),'fixed',len(fix),flush=True);t=time.time();rr,piv=DomainMatrix.from_Matrix(A).convert_to(QQ).rref();rr=rr.to_Matrix();print('rref',rev,'time',time.time()-t,'rank',len(piv),'inconsistent',len(act) in piv,flush=True)
 if len(act) in piv:results.append({'key':key,'status':'inconsistent guessed active set'});continue
 free=[i for i in range(len(act)) if i not in piv];q=[F(0)]*len(act)
 for k in free:q[k]=F.from_float(float(x[int(act[k])]))
 for i,j in enumerate(piv):
  z=F(str(rr[i,len(act)]))
  for k in free:
   c=rr[i,k]
   if c:z-=F(str(c))*q[k]
  q[j]=z
 v=[F(0)]*R
 for k,j in enumerate(act):v[int(j)]=q[k]
 bad=[(ids[j],float(max(l-v[j],v[j]-u))) for j,(l,u) in enumerate(bb) if not l<=v[j]<=u];dist=sum((abs(vj-aj) for vj,aj in zip(v,a)),F(0));lower=F(duals[key,1]['dual_lower']);r={'key':key,'status':'candidate' if not bad else 'bounds-failed','bad_first':bad[:10],'bad_count':len(bad),'objective_approx':float(dist),'gap_to_saved_dual_lower':float(dist-lower),'free':len(free),'nonzero_fluxes':{ids[j]:str(vj) for j,vj in enumerate(v) if vj}}
 if not bad:check(v,bb)
 results.append(r);print(json.dumps({k:v for k,v in r.items() if k!='nonzero_fluxes'}),flush=True)
(W/'local_exact_optimal_candidates.json').write_text(json.dumps(results,indent=2)+'\n')
