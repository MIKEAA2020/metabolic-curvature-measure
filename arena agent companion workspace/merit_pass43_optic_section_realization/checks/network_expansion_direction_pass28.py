"""Reimplement E14 closure and one explicit direction-aware sensitivity.
Qualitative scopes only; they are not FBA feasibility or causal closure.
"""
import json,csv
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'evidence'
model=json.loads((base/'structural_pass28'/'iJO1366.json').read_text())
rows=list(csv.DictReader((base/'structural_pass27'/'novelty_structural_benchmark_e14.csv').open()))
allowed=['EX_glc__D_e','EX_o2_e','EX_nh4_e','EX_pi_e','EX_so4_e','EX_mg2_e','EX_ca2_e','EX_cl_e','EX_k_e','EX_na1_e','EX_fe2_e','EX_mn2_e','EX_zn2_e','EX_cobalt2_e','EX_cu2_e','EX_mobd_e','EX_ni2_e','EX_sel_e']
rx={r['id']:r for r in model['reactions']}; assert all(x in rx for x in allowed)
seed={mid for rid in allowed for mid,coef in rx[rid]['metabolites'].items() if coef<0}
assert len(seed)==18
reactions=[r for r in model['reactions'] if not r['id'].startswith('EX_')]
def scopes(bound_aware):
 scope=set(seed); rounds=0
 while True:
  old=set(scope);rounds+=1
  for r in reactions:
   mets=r['metabolites'];fwd={m for m,c in mets.items() if c<0};products={m for m,c in mets.items() if c>0}
   if (not bound_aware or r['upper_bound']>0) and fwd <= scope:scope.update(products)
   if bound_aware and r['lower_bound']<0 and products <= scope:scope.update(fwd)
  if old==scope:break
 return scope,rounds
historical,nh=scopes(False);alternate,na=scopes(True)
print('seed',len(seed),'historical scope',len(historical),'passes including final no-change',nh)
print('direction-aware scope',len(alternate),'passes including final no-change',na)
print('set differences historical-only',len(historical-alternate),'direction-aware-only',len(alternate-historical))
for name,scope in [('historical',historical),('direction-aware',alternate)]:
 hits=[r for r in rows if r['metabolite_id'] in scope]; counts={(a,b):sum(int(r['dyn_internal'])==a and (r['metabolite_id'] in scope)==bool(b) for r in rows) for a in (0,1) for b in (0,1)}
 print(name,'test memberships',len(hits),'cross-tab dynamic,scope',counts,'agreement',(counts[0,0]+counts[1,1])/len(rows))
 print(name,'test in scope IDs',','.join(r['metabolite_id'] for r in hits))
# Sensitivity only: seed additions do not reconstruct a growth medium or FBA.
for extra in ({'h2o_e'},{'h_e'},{'h2o_e','h_e'}):
 original=set(seed);seed.update(extra);s,n=scopes(True)
 hits=[r for r in rows if r['metabolite_id'] in s]
 print('extra seeds',','.join(sorted(extra)),'scope',len(s),'new',len(s-alternate),'cytosolic glucose', 'glc__D_c' in s,'test members',len(hits))
 seed.clear();seed.update(original)
for rid in ('EX_h_e','EX_h2o_e'):
 print(rid,'model-file bound',rx[rid]['lower_bound'],'source script resets all exchange uptake and does not reopen this exchange')
assert len(historical)==45 and nh==3
assert all(int(r['ne_internal'])==(r['metabolite_id'] in historical) for r in rows)
print('This is qualitative network reachability under stated rule; not a validation of causal status, feasibility or a standard method.')
