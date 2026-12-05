"""Numerical FVA screening using a reusable HiGHS basis. Not a certificate.
Target coordinate intervals must later be independently dual-verified.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,time,sys
import highspy as hs
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack,eye
P=Path(__file__).resolve().parent;ROOT=P.parent;ns={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];exec(compile(src,'model_setup','exec'),ns)
R,M,S,box,flux,repaired,x0,ids,met,cols=[ns[k] for k in ('R','M','S','box','flux','repaired','x0','ids','met','columns')];D={(x['key'],x['stage']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results']};Q={(x['key'],x['direction']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/range_duals.json.gz').read_bytes()))['results']};I=eye(R,format='csr');Z=csr_matrix((M,R));Zr=csr_matrix((R,R));budget=csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:]);A=vstack([hstack([S,Z]),hstack([I,-I]),hstack([-I,-I]),budget],format='csc');key=sys.argv[1] if len(sys.argv)>1 else 'b1852_b2029_eps0.125_rev0';N=int(sys.argv[2]) if len(sys.argv)>2 else 100;pair=key.split('_')[:2];rev=int(key[-1]);es=key.split('_eps')[1].split('_')[0];e=F(es);lo,hi=box([pair[rev]],e);a=x0;anchor=flux(repaired[key,1]);y0=flux(repaired[key,2]);d=D[key,1];h1=[F(d['dual_h'].get(i,'0')) for i in ids];lm1={i:F(v) for i,v in d['dual_lambda'].items()};q1=[h1[j]+sum((lm1.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);L=[];H=[]
for j in range(R):
 l=max(lo[j],a[j]-U);u=min(hi[j],a[j]+U);h=h1[j];q=q1[j]
 if 1+h>0:l=max(l,a[j]-G/(1+h))
 if 1-h>0:u=min(u,a[j]+G/(1-h))
 if q>0:u=min(u,lo[j]+G/q)
 if q<0:l=max(l,hi[j]+G/q)
 assert l<=u;L.append(l);H.append(u)
# Rank by secant error at the repaired first-stage anchor.
rank=[]
for j in range(R):
 l,u,z=L[j],H[j],y0[j]
 if l<z<u and l<=anchor[j]<=u:
  sl=(abs(u-z)-abs(l-z))/(u-l);b=abs(l-z)-sl*l;err=sl*anchor[j]+b-abs(anchor[j]-z)
  rank.append((float(err),j))
rank.sort(reverse=True);print('key',key,'ambiguous',len(rank),'total local secant excess',sum(x for x,j in rank),'top five',[(e,ids[j]) for e,j in rank[:5]],flush=True)
lower=np.r_[list(map(float,L)),np.zeros(R)];upper=np.r_[list(map(float,H)),np.full(R,hs.kHighsInf)];af=np.array(list(map(float,a)));rl=np.r_[np.zeros(M),np.full(2*R+1,-hs.kHighsInf)];ru=np.r_[np.zeros(M),af,-af,float(U)]
lp=hs.HighsLp();lp.num_col_=2*R;lp.num_row_=M+2*R+1;lp.col_cost_=np.zeros(2*R);lp.col_lower_=lower;lp.col_upper_=upper;lp.row_lower_=rl;lp.row_upper_=ru;lp.a_matrix_.format_=hs.MatrixFormat.kColwise;lp.a_matrix_.start_=A.indptr.astype(np.int32);lp.a_matrix_.index_=A.indices.astype(np.int32);lp.a_matrix_.value_=A.data
h=hs.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('threads',1);h.setOptionValue('primal_feasibility_tolerance',1e-9);h.setOptionValue('dual_feasibility_tolerance',1e-9);assert h.passModel(lp)==hs.HighsStatus.kOk
start=time.time();out=[]
for k,(err,j) in enumerate(rank[:N]):
 vals=[]
 for sign in (1,-1):
  h.changeColCost(j,sign);h.run();status=h.getModelStatus()
  if status!=hs.HighsModelStatus.kOptimal:raise RuntimeError((key,j,status))
  vals.append(float(h.getSolution().col_value[j]));h.changeColCost(j,0.)
 out.append({'index':j,'id':ids[j],'old_lower':float(L[j]),'old_upper':float(H[j]),'target':float(y0[j]),'reference':float(anchor[j]),'old_excess':err,'numeric_min':vals[0],'numeric_max':vals[1]})
 if (k+1)%20==0:print('computed',k+1,'seconds',round(time.time()-start,1),flush=True)
 if (k+1)%20==0:(P/('fva_'+key+'.json')).write_text(json.dumps(out,indent=2)+'\n')
(P/('fva_'+key+'.json')).write_text(json.dumps(out,indent=2)+'\n');print('done, numerical only, seconds',round(time.time()-start,1),flush=True)
