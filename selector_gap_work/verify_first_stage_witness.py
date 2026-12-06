"""Check candidate first-stage witnesses and objective gaps by exact rational arithmetic."""
from pathlib import Path
from fractions import Fraction as F
import json
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');p=ROOT/'optimality_certificates/verify_certificates.py';s=p.read_text().split('\nstats=[];computed=')[0];ns={'__file__':str(p)};exec(compile(s,'exact_model','exec'),ns)
a,flux,bounds,check,duals=[ns[k] for k in ('x0','flux','bounds','check','duals')];rows=json.loads((W/'first_stage_repair_candidates.json').read_text());out=[]
for rev in (0,1):
 key='b1852_b2029_eps0.125_rev'+str(rev);gene=['b1852','b2029'][rev];best=None
 for r in rows:
  if r['key']!=key or r['status']!='OK':continue
  x=flux(r['nonzero_fluxes']);check(x,bounds([gene],F(1,8)));d=sum((abs(xj-aj) for xj,aj in zip(x,a)),F(0))
  if best is None or d<best[0]:best=(d,r)
 assert best is not None
 d,r=best;old=F(duals[key,1]['primal_upper']);lower=F(duals[key,1]['dual_lower']);h,st=ns['parse_dual'](duals[key,1]);assert all(abs(z)<=1 for z in h);bb=bounds([gene],F(1,8));q=[v+w for v,w in zip(h,st)];computed=sum((min(qj*l,qj*u)-hj*aj for qj,(l,u),hj,aj in zip(q,bb,h,a)),F(0));assert lower<=computed and d<old and d>=lower
 rec={'key':key,'stage':1,'genes':[gene],'epsilon':'1/8','nonzero_fluxes':r['nonzero_fluxes'],'distance_exact':str(d),'distance_approx':float(d),'verified_dual_lower':str(lower),'gap_exact':str(d-lower),'gap_approx':float(d-lower),'old_upper_approx':float(old),'slackrate':r['slackrate']};out.append(rec);print(key,'objective',float(d),'old',float(old),'certified gap',float(d-lower),'slackrate',r['slackrate'],flush=True)
(W/'verified_first_stage_witnesses.json').write_text(json.dumps(out,indent=2)+'\n')
