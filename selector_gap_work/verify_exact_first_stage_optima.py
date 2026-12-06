"""Independently verify exact primal-dual first-stage optimality, with no solver.
Uses v35's AST-based GPR/model verifier, independently of candidate generation.
"""
from pathlib import Path
from fractions import Fraction as F
import json
W=Path('/home/user/selector_gap_work'); ROOT=Path('/home/user/companion_v41');p=ROOT/'selected_repair/verify_selected_exact.py';src=p.read_text().split('\nx0=getflux')[0];N={'__file__':str(p)};exec(compile(src,'independent_ast_verifier','exec'),N)
rx,ids,mets,wt,getflux,check,bounds=[N[k] for k in ('rx','ids','mets','wt','getflux','check','bounds')];a=getflux(wt['nonzero_fluxes']);rows=json.loads((W/'exact_optimality_rref_search.json').read_text());assert len(rows)==2;summary=[]
for rev,rec in enumerate(rows):
 key='b1852_b2029_eps0.125_rev'+str(rev);gene=['b1852','b2029'][rev];assert rec['key']==key and rec['status']=='exact KKT verified';x=getflux(rec['flux']);check(x,[gene],F(1,8));assert set(rec['lambda'])<=set(mets) and set(rec['h'])<=set(ids)
 lam={k:F(v) for k,v in rec['lambda'].items()};h=[F(rec['h'].get(i,'0')) for i in ids];assert all(abs(v)<=1 for v in h)
 primal=sum((abs(v-w) for v,w in zip(x,a)),F(0));dual=F(0)
 for j,r in enumerate(rx):
  st=sum((lam.get(k,F(0))*F(c) for k,c in r['metabolites'].items()),F(0));q=h[j]+st;l,u=bounds(j,[gene],F(1,8));dual+=min(q*l,q*u)-h[j]*a[j]
 assert primal==dual,(key,float(primal-dual))
 summary.append({'key':key,'epsilon':'1/8','gene':gene,'exact_optimum':str(primal),'optimum_approx':float(primal),'primal_equals_dual':True,'uniqueness_claimed':False});print('PASS',key,'exact primal = dual =',str(primal),'~',float(primal),flush=True)
(W/'verified_exact_first_stage_optima.json').write_text(json.dumps(summary,indent=2)+'\n');print('PASS exact first-stage objective optimality for both orders; no uniqueness or second-stage sign claim.')
