"""Interval Krawczyk certificate for the candidate free-face roots.
mpmath.iv directed intervals, model inputs interpreted as exact binary floats.
"""
from pathlib import Path
import json,numpy as np,mpmath as mp
mp.iv.dps=40; I=mp.iv; P=Path(__file__).resolve().parent
D=json.loads((P/'late_equilibrium_candidates.json').read_text())
def point(x): return I.mpf(float(x))
def midpoint(x): return (float(x.a)+float(x.b))/2
for name in 'HIJ':
 s=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text();s=s[:s.find('print("=" * 78)')];ns={};exec(s,ns);net=ns['network_'+name];sp=net['species'];ix={s:i for i,s in enumerate(sp)};m=len(sp);cand=D[name];center=np.array(cand['state']); upper=np.array([ix[s] for s in cand['upper']],int); free=np.array([i for i in range(m) if i not in set(upper)],int);nf=len(free); freepos={a:j for j,a in enumerate(free)};fd=set(net['food']);rx=net['reactions']
 def calc(X,derivative=True):
  F=[-point(.05)*X[i]+(point(1.)*(point(10.)-X[i]) if sp[i] in fd else point(0)) for i in range(m)]
  J=[[point(0) for j in range(nf)] for i in range(m)] if derivative else None
  if derivative:
   for j,i in enumerate(free):J[i][j]=-point(.05)-(point(1.) if sp[i] in fd else point(0))
  for r in rx:
   kind=r['kind'];k={'constitutive':.3,'synthesis':2.,'autocatalytic':1.}.get(kind,.8)
   if kind!='constitutive':k=r.get('k_cat_override',k)
   subs=[ix[a] for a,d in r['stoich'].items() if d<0];cat=ix[r['catalyst']] if r['catalyst'] is not None else None
   # All variables in tested boxes positive. Null nonconstitutive catalysts have zero rate.
   if kind!='constitutive' and cat is None:continue
   factors=[X[i]/(point(.1)+X[i]) for i in subs]
   factor=point(k)*(point(1) if kind=='constitutive' else X[cat]);rate=factor
   for a in factors:rate*=a
   dr={}
   if derivative:
    if kind!='constitutive' and cat in freepos:
     val=point(k)
     for a in factors:val*=a
     dr[freepos[cat]]=val
    for t,i in enumerate(subs):
     if i not in freepos:continue
     val=factor*point(.1)/(point(.1)+X[i])**2
     for z,a in enumerate(factors):
      if z!=t:val*=a
     j=freepos[i];dr[j]=dr.get(j,point(0))+val
   for a,d in r['stoich'].items():
    i=ix[a];F[i]+=point(d)*rate
    if derivative:
     for j,v in dr.items():J[i][j]+=point(d)*v
  return F,J
 xpoint=[point(a) for a in center];F0,J0=calc(xpoint);matrix=np.array([[midpoint(J0[i][j]) for j in range(nf)] for i in free]); Y=np.linalg.inv(matrix)
 # Krawczyk x0 - Y F(x0) + (I-Y J(X))(X-x0).  Strictly inside box certifies root.
 success=False
 for rad in [1e-8,1e-7,1e-6,1e-5]:
  X=[point(a) for a in center]
  for i in free:X[i]=I.mpf([float(center[i]-rad),float(center[i]+rad)])
  if any(float(X[i].a)<=0 or float(X[i].b)>=100 for i in free):continue
  F,J=calc(X);kf=[];margin=[]
  row_sums=[]
  for row,i in enumerate(free):
   row_sum=point(0)
   offset=-sum((point(Y[row,j])*F0[free[j]] for j in range(nf)),point(0))
   for k,ik in enumerate(free):
    a=(point(1) if row==k else point(0))-sum((point(Y[row,j])*J[free[j]][k] for j in range(nf)),point(0))
    row_sum+=abs(a).b
    offset+=a*(X[ik]-point(center[ik]))
   row_sums.append(row_sum)
   kf.append(offset)
   if not (offset.a > (X[i]-point(center[i])).a and offset.b < (X[i]-point(center[i])).b):break
   margin.append((float(offset.a),float(offset.b)))
  if len(margin)!=nf or not all(v.b < point(1) for v in row_sums):continue
  cap_min=min(float(F[i].a) for i in upper)
  if cap_min<=0:continue
  below=[sp[i] for i in free if sp[i] in net['non_food'] and X[i].b < point(.1)]
  print(name,'CERTIFIED rad',rad,'nfree',nf,'K_maxabs',max(max(abs(a),abs(b)) for a,b in margin),'max_preconditioned_jacobian_row_sum_upper',max(float(v.b) for v in row_sums),'cap_min_lower',cap_min,'strictly_below_0.1',below,flush=True)
  success=True;break
 if not success:print(name,'NO CERTIFICATE',flush=True)
