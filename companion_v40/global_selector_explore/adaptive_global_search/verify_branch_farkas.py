"""Independent exact bounded-box Farkas check for two branch candidates.
A positive lower-bound-minus-RHS proves the first-stage branch infeasible.
"""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess,sys
import numpy as np
OUT=Path(__file__).resolve().parent;P=OUT.parent;ROOT=P.parent
subprocess.run([sys.executable,str(P/'stoichiometric_propagation/verify_propagation_trace.py')],check=True,stdout=subprocess.DEVNULL)
s=(ROOT/'optimality_certificates/verify_certificates.py').read_text().split('\nstats=[];computed=')[0];N={'__file__':str(ROOT/'optimality_certificates/verify_certificates.py')};exec(compile(s,'exact_independent_model','exec'),N)
ids,mets,cols,a,duals=[N[k] for k in ('ids','mets','column','x0','duals')];R=len(ids);M=len(mets);mi={m:i for i,m in enumerate(mets)};base=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];candidates=json.loads((OUT/'infeasible_branch_candidates.json').read_text())['results'];out=[]
for rec in candidates:
 if rec['step'] not in (6,13):continue
 rev=rec['order'];key='b1852_b2029_eps0.125_rev'+str(rev);z=base[rev];L=[F(v,z['grid']) for v in z['lower_ticks']];H=[F(v,z['grid']) for v in z['upper_ticks']]
 for j,side,p in rec['path']:
  p=F.from_float(float(p))
  if side=='L':H[j]=min(H[j],p)
  else:L[j]=max(L[j],p)
 assert all(l<=u for l,u in zip(L,H));U=F(duals[key,1]['primal_upper'])+F(1,100000);ray=np.load(OUT/('branch_farkas_ray_step'+str(rec['step'])+'.npz'))['ray'];assert len(ray)==M+2*R+1
 for sign in (1,-1):
  y=[F.from_float(float(sign*x)) for x in ray];lam=[max(F(0),-v) for v in y[M:]];nu=[-v for v in y[:M]];alpha=lam[:R];beta=lam[R:2*R];gamma=lam[-1];rhs=gamma*U;lower=F(0)
  for j in range(R):
   xcoeff=alpha[j]-beta[j]+sum((nu[mi[m]]*c for m,c in cols[j]),F(0));tcoeff=-alpha[j]-beta[j]+gamma;lower+=min(xcoeff*L[j],xcoeff*H[j])+min(F(0),tcoeff*U);rhs+=(alpha[j]-beta[j])*a[j]
  margin=lower-rhs
  if margin>0:break
 print('step',rec['step'],'exact lower minus RHS ~',float(margin),'sign',sign,'certified',margin>0,flush=True)
 if margin>0:out.append({'step':rec['step'],'order':rev,'exact_margin':str(margin),'margin_approx':float(margin),'sign':sign})
(OUT/'verified_branch_farkas_summary.json').write_text(json.dumps({'certified':out,'status':'exact box Farkas bounds'},indent=2)+'\n')
if len(out)!=2:raise SystemExit('One or more Farkas candidates did not certify infeasibility.')
print('PASS both previously unresolved numerical pruning decisions have exact infeasibility certificates.')
