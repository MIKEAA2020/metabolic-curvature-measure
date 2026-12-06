"""Exact first-stage optimum vs v37 local-anchor comparison and face diagnostics."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess,sys
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41')
subprocess.run([sys.executable,str(W/'verify_exact_first_stage_optima.py')],check=True)
s=(ROOT/'selected_repair/verify_selected_exact.py').read_text().split('\nx0=getflux')[0];N={'__file__':str(ROOT/'selected_repair/verify_selected_exact.py')};exec(compile(s,'independent_checker','exec'),N)
ids,rx,mets,wt,getflux,check=[N[k] for k in ('ids','rx','mets','wt','getflux','check')];a=getflux(wt['nonzero_fluxes']);repaired=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());certs=json.loads((W/'exact_optimality_rref_search.json').read_text());out=[]
for rev,rec in enumerate(certs):
 key='b1852_b2029_eps0.125_rev'+str(rev);assert rec['key']==key;gene=['b1852','b2029'][rev];x=getflux(rec['flux']);r=next(z for z in repaired if z['key']==key and z['stage']==1);y=getflux(r['nonzero_fluxes']);check(x,[gene],F(1,8));check(y,[gene],F(1,8));d=sum((abs(z-w) for z,w in zip(x,y)),F(0));R=F(12,10000)
 lam={k:F(v) for k,v in rec['lambda'].items()};h=[F(rec['h'].get(i,'0')) for i in ids];q=[h[j]+sum((lam.get(k,F(0))*F(c) for k,c in r['metabolites'].items()),F(0)) for j,r in enumerate(rx)]
 recout={'key':key,'distance_exact':str(d),'distance_approx':float(d),'radius':str(R),'witness_in_ball':d<=R,'h_interior':sum(abs(v)<1 for v in h),'q_nonzero':sum(v!=0 for v in q)};out.append(recout);print(key,'L1 distance',float(d),'inside radius?',d<=R,'h interior',recout['h_interior'],'nonzero q',recout['q_nonzero'],flush=True)
assert out[0]['witness_in_ball'] and not out[1]['witness_in_ball'];(W/'verified_optimal_face_local_bridge.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS: these two witnesses have the stated ball memberships; no claim about other optima.')
