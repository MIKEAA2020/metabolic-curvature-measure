"""Find exact-rational candidate dual bounds for selected FVA coordinates.
Output requires independent verify_branch_coordinates.py validation.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,lzma,time
import numpy as np,highspy as hs
from scipy.sparse import csr_matrix,vstack,hstack,eye
P=Path(__file__).resolve().parent;ROOT=P.parent;ns={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];exec(compile(src,'model_setup','exec'),ns)
R,M,S,box,flux,repaired,x0,ids,met,cols=[ns[k] for k in ('R','M','S','box','flux','repaired','x0','ids','met','columns')];D={(x['key'],x['stage']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results']};I=eye(R,format='csr');Z=csr_matrix((M,R));budget=csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:]);A=vstack([hstack([S,Z]),hstack([I,-I]),hstack([-I,-I]),budget],format='csc');pair=('b1852','b2029');e=F(1,8);logs=json.loads((P/'branch_global_search_results.json').read_text())['logs'];out=[]
for rev in (0,1):
 key='_'.join(pair)+'_eps0.125_rev'+str(rev);targets=next(z['ranked_indices'] for z in json.loads((P/'full_rank_remainder_targets.json').read_text())['logs'] if z['order']==rev);print('direction',rev,'targets',[ids[j] for j in targets],flush=True);lo,hi=box([pair[rev]],e);d=D[key,1];h1=[F(d['dual_h'].get(i,'0')) for i in ids];lm1={i:F(v) for i,v in d['dual_lambda'].items()};q1=[h1[j]+sum((lm1.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);L=[];H=[]
 for j in range(R):
  l=max(lo[j],x0[j]-U);u=min(hi[j],x0[j]+U);hh=h1[j];q=q1[j]
  if 1+hh>0:l=max(l,x0[j]-G/(1+hh))
  if 1-hh>0:u=min(u,x0[j]+G/(1-hh))
  if q>0:u=min(u,lo[j]+G/q)
  if q<0:l=max(l,hi[j]+G/q)
  assert l<=u;L.append(l);H.append(u)
 lower=np.r_[list(map(float,L)),np.zeros(R)];upper=np.r_[list(map(float,H)),np.full(R,hs.kHighsInf)];aa=np.array(list(map(float,x0)));rl=np.r_[np.zeros(M),np.full(2*R+1,-hs.kHighsInf)];ru=np.r_[np.zeros(M),aa,-aa,float(U)];lp=hs.HighsLp();lp.num_col_=2*R;lp.num_row_=M+2*R+1;lp.col_cost_=np.zeros(2*R);lp.col_lower_=lower;lp.col_upper_=upper;lp.row_lower_=rl;lp.row_upper_=ru;lp.a_matrix_.format_=hs.MatrixFormat.kColwise;lp.a_matrix_.start_=A.indptr.astype(np.int32);lp.a_matrix_.index_=A.indices.astype(np.int32);lp.a_matrix_.value_=A.data
 h=hs.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('threads',1);h.setOptionValue('primal_feasibility_tolerance',1e-9);h.setOptionValue('dual_feasibility_tolerance',1e-9);assert h.passModel(lp)==hs.HighsStatus.kOk
 for j in targets:
  for direction in (1,-1):
   h.changeColCost(j,-direction);h.run();assert h.getModelStatus()==hs.HighsModelStatus.kOptimal;sol=h.getSolution();row=np.asarray(sol.row_dual);pi=row[:M];mu=row[M:M+2*R];rho=F(str(round(float(max(0,-row[-1])),12)));hr=-mu[:R]+mu[R:];hh=[max(-rho,min(rho,F(str(round(float(v),12))))) for v in hr];lam=[F(str(round(float(v),12))) for v in pi];p=[(F(direction) if i==j else F(0))-hh[i]+sum((lam[k]*c for k,c in cols[i]),F(0)) for i in range(R)];cert=rho*U+sum((max(p[i]*L[i],p[i]*H[i])+hh[i]*x0[i] for i in range(R)),F(0));solver=-float(h.getObjectiveValue());print('coord',ids[j],'direction',direction,'numerical',solver,'cert',float(cert),'excess',float(cert)-solver,flush=True)
   out.append({'key':key,'coordinate':ids[j],'direction':direction,'upper':str(cert),'numerical_upper':solver,'rho':str(rho),'dual_h':{ids[i]:str(v) for i,v in enumerate(hh) if v},'dual_lambda':{met[i]:str(v) for i,v in enumerate(lam) if v}});h.changeColCost(j,0.)
(P/'remainder_coordinate_duals.json.xz').write_bytes(lzma.compress((json.dumps(out)+'\n').encode(),preset=6));print('DONE candidate exact bounds; independent verification required')
