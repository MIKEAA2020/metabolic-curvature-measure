"""Numerical first-stage global relaxation with two joint competitors.
Uses numerical FVA and numerical competitor points, so NOT a proof/certificate.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye,diags
P=Path(__file__).resolve().parent;ROOT=P.parent;ns={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];exec(compile(src,'model_setup','exec'),ns)
R,M,S,box,flux,repaired,x0,ids,met,cols=[ns[k] for k in ('R','M','S','box','flux','repaired','x0','ids','met','columns')];bio=ids.index('Ec_biomass_iML1515_core_75p37M');D={(x['key'],x['stage']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results']};Q={(x['key'],x['direction']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/range_duals.json.gz').read_bytes()))['results']};I=eye(R,format='csr');Z=csr_matrix((R,R));Z1=csr_matrix((R,1));Ze=csr_matrix((M,2*R+1));Aeq=hstack([S,Ze],format='csr')
# Aeq corrected to include x,t,z0,z1,s
Aeq=hstack([S,csr_matrix((M,3*R+1))],format='csr');out=[]
pair=('b1852','b2029');es='0.125';e=F(es)
for rev in [0,1]:
 start=time.time();key='_'.join(pair)+'_eps'+es+'_rev'+str(rev);lo,hi=box([pair[rev]],e);jlo,jhi=box(pair,e);a=x0;ya=flux(repaired[key,2]);yb=[F(str(float(v))) for v in np.load(P/('competitor_'+key+'.npz'))['joint']];d=D[key,1];h1=[F(d['dual_h'].get(i,'0')) for i in ids];lm1={i:F(v) for i,v in d['dual_lambda'].items()};q1=[h1[j]+sum((lm1.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);L=[];H=[]
 for j in range(R):
  l=max(lo[j],a[j]-U);u=min(hi[j],a[j]+U);h=h1[j];q=q1[j]
  if 1+h>0:l=max(l,a[j]-G/(1+h))
  if 1-h>0:u=min(u,a[j]+G/(1-h))
  if q>0:u=min(u,lo[j]+G/q)
  if q<0:l=max(l,hi[j]+G/q)
  L.append(l);H.append(u)
 for z in json.loads((P/('fva_'+key+'.json')).read_text()):
  j=z['index'];L[j]=max(L[j],F(str(z['numeric_min']-1e-7)));H[j]=min(H[j],F(str(z['numeric_max']+1e-7)));assert L[j]<=H[j]
 direction=1 if rev==0 else -1;f=Q[key,direction];rho=F(f['rho']);h=[F(f['dual_h'].get(i,'0')) for i in ids];lm={i:F(v) for i,v in f['dual_lambda'].items()};q=[(F(direction) if j==bio else F(0))-h[j]+sum((lm.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];const=sum((max(q[j]*jlo[j],q[j]*jhi[j]) for j in range(R)),F(0))+rho*F(1,100000)
 slopes=[];ints=[]
 for y in (ya,yb):
  ss=[];bb=[]
  for j in range(R):
   l,u,z=L[j],H[j],y[j];sl=(abs(u-z)-abs(l-z))/(u-l) if u>l else F(0);ss.append(float(sl));bb.append(float(abs(l-z)-sl*l))
  slopes.append(np.array(ss));ints.append(np.array(bb))
 aa=np.array(list(map(float,a)));arr=[];rhs=[]
 arr += [hstack([I,-I,Z,Z,Z1]),hstack([-I,-I,Z,Z,Z1])];rhs += [aa,-aa]
 arr.append(csr_matrix(np.r_[np.zeros(R),np.ones(R),np.zeros(2*R+1)][None,:]));rhs.append(np.array([float(U)]))
 for k,y in enumerate((ya,yb)):
  zblock=[I,Z] if k==0 else [Z,I];arr.append(hstack([-diags(slopes[k]),Z,*zblock,Z1]));rhs.append(ints[k]);arr.append(hstack([Z,-I,*zblock,Z1]));rhs.append(np.abs(aa-np.array(list(map(float,y)))))
  row=np.zeros(4*R+1);row[2*R+k*R:3*R+k*R]=-1;row[-1]=1;arr.append(csr_matrix(row[None,:]));rhs.append(np.array([0.]))
 A=vstack(arr,format='csr');b=np.concatenate(rhs);objective=np.r_[-np.array(list(map(float,h))),np.zeros(3*R),-float(rho)];bounds=list(zip(map(float,L),map(float,H)))+[(0,None)]*(3*R+1)
 ans=linprog(objective,A_ub=A,b_ub=b,A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 if not ans.success:raise RuntimeError(ans.message)
 # Numerical competitor at current worst anchor; feasibility not certified.
 anchor=ans.x[:R];b2=list(zip(map(float,jlo),map(float,jhi)))+[(0,None)]*R
 joint=linprog(ns['obj'],A_ub=ns['Aub'],b_ub=np.r_[anchor,-anchor],A_eq=ns['Aeq'],b_eq=np.zeros(M),bounds=b2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 if not joint.success:raise RuntimeError(joint.message)
 np.savez_compressed(P/('competitor2_'+key+'.npz'),anchor=anchor,joint=joint.x[:R])
 item={'key':key,'upper_numeric':float(const)-float(ans.fun),'s':float(ans.x[-1]),'seconds':time.time()-start};out.append(item);print(json.dumps(item),flush=True)
print('numeric difference upper',out[0]['upper_numeric']+out[1]['upper_numeric']);(P/'two_competitor_results.json').write_text(json.dumps(out,indent=2)+'\n')
