"""Exact checks for rational feasible replacements of archived L1 path states.
Independent AST-based GPR parser; Fraction arithmetic; no optimization.
K=3 sign test uses rational upper bounds for exp(-3), J(3), and sqrt.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,decimal,ast,math,hashlib
import numpy as np
P=Path(__file__).resolve().parent;ROOT=P.parent;D=ROOT/'metabolic_loop/model_data'
modelbytes=(D/'iML1515.json').read_bytes();refbytes=(D/'m1_wt_reference.npy').read_bytes();m=json.loads(modelbytes,parse_float=decimal.Decimal);rx=m['reactions'];ids=[r['id'] for r in rx];mets=[r['id'] for r in m['metabolites']];ref=np.load(D/'m1_wt_reference.npy');archive_path=ROOT/'metabolic_loop/continuous_loop_selected_states.npz';assert hashlib.sha256(archive_path.read_bytes()).hexdigest()=='855195f0e7769970b16a1280bfccb8cb3c618f6941eae8330a61564fbf109323';archive=np.load(archive_path);wt=json.loads((ROOT/'exact_reference/wt_rational_reconstruction.json').read_text());items=json.loads((P/'repair_candidates.json').read_text());
assert hashlib.sha256(modelbytes).hexdigest()==wt['model_sha256'] and hashlib.sha256(refbytes).hexdigest()==wt['reference_sha256']
assert len(set(ids))==len(ids) and len(set(mets))==len(mets) and len(items)==24

def evaluate(n,ko):
 if isinstance(n,ast.Name):return n.id not in ko
 if isinstance(n,ast.BoolOp):
  if isinstance(n.op,ast.And):return all(evaluate(v,ko) for v in n.values)
  if isinstance(n.op,ast.Or):return any(evaluate(v,ko) for v in n.values)
 raise ValueError(ast.dump(n))
gpr=[ast.parse(r['gene_reaction_rule'],mode='eval').body if r['gene_reaction_rule'].strip() else None for r in rx]
def bounds(j,genes,e):
 l=Q(rx[j]['lower_bound']);u=Q(rx[j]['upper_bound']);w=Q.from_float(float(ref[j]))
 if gpr[j] is not None and not evaluate(gpr[j],set(genes)):
  if w>0:l,u=(1-e)*l,(1-e)*w
  elif w<0:l,u=(1-e)*w,(1-e)*u
  else:l,u=(1-e)*l,(1-e)*u
 return l,u

def getflux(obj):
 assert set(obj)<=set(ids)
 return [Q(obj.get(k,'0')) for k in ids]
def check(x,genes,e):
 s={k:Q(0) for k in mets}
 for j,(r,v) in enumerate(zip(rx,x)):
  l,u=bounds(j,genes,e);assert l<=v<=u,(r['id'],genes,e,l,v,u)
  for name,c in r['metabolites'].items():s[name]+=Q(c)*v
 assert all(v==0 for v in s.values())
def dist1(x,y):return sum((abs(v-Q.from_float(float(z))) for v,z in zip(x,y)),Q(0))
def norm2sq(x,y):return sum(((a-b)**2 for a,b in zip(x,y)),Q(0))
def upper_sqrt(a):
 scale=10**9;q=math.isqrt((a.numerator*scale*scale)//a.denominator)+1
 z=Q(q,scale);assert z*z>a;return z
x0=getflux(wt['nonzero_fluxes']);bio=ids.index('Ec_biomass_iML1515_core_75p37M');cut=Q.from_float(float(ref[bio]))/2;assert x0[bio]-cut>Q(36,100)
lookup={};maxdist=Q(0);maxstep=Q(0)
for item in items:
 key=item['key'];stage=item['stage'];assert item['status']=='OK';pair=key.split('_')[:2];rev=key.endswith('rev1');first=pair[1] if rev else pair[0];other=pair[0] if rev else pair[1];e=Q(key.split('_eps')[1].split('_')[0]);x=getflux(item['nonzero_fluxes']);assert (key,stage) not in lookup;lookup[key,stage]=x
 check(x,[first] if stage==1 else pair,e);assert x[bio]-cut>Q(36,100)
 if stage==2:
  check(x,[other],e);check(x,[],e)
  for t in (2,3,4):maxdist=max(maxdist,dist1(x,archive[key][t]))
 else:maxdist=max(maxdist,dist1(x,archive[key][1]))
assert maxdist<Q(1,20000)
# e^3 > sum_{j=0}^8 3^j/j! > 20, hence q=e^-3<1/20.
assert sum((Q(3**j,math.factorial(j)) for j in range(9)),Q(0))>20
# J(3)=2/9*(1+5q)<5/18; final error per order <= J(3)*(q^3*d0+q^2*d1).
q=Q(1,20);jbound=Q(5,18);rows=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for es in ['0.125','0.0625','0.03125']:
  keys=['_'.join(pair)+'_eps'+es+'_rev'+str(rev) for rev in (0,1)];xs=[(lookup[k,1],lookup[k,2]) for k in keys]
  e=Q(es);check(x0,[],e)
  for key in keys: maxdist=max(maxdist,dist1(x0,archive[key][0]));assert maxdist<Q(1,20000)
  dif=xs[0][1][bio]-xs[1][1][bio];assert dif<0
  ds=[]
  for x1,x2 in xs:
   d0=norm2sq(x0,x1);d1=norm2sq(x1,x2);maxstep=max(maxstep,d0,d1);ds.append((upper_sqrt(d0),upper_sqrt(d1)))
  err=jbound*(q**3*sum(z[0] for z in ds)+q**2*sum(z[1] for z in ds));assert err< -dif,(keys,float(err),float(dif))
  rows.append({'pair':pair,'epsilon':str(e),'exact_reference_difference':str(dif),'difference_approx':float(dif),'certified_K3_tracking_error_upper':str(err),'upper_approx':float(err)})
  print(pair,'epsilon',str(e),'exact repaired difference',float(dif),'K=3 endpoint error upper',float(err))
assert maxstep<Q(64) # every changing stage displacement has Euclidean norm <8
assert Q(3,2)*8/Q(34)<Q(36,100)
(P/'verified_selected_summary.json').write_text(json.dumps({'state_sha256':hashlib.sha256((ROOT/'metabolic_loop/continuous_loop_selected_states.npz').read_bytes()).hexdigest(),'max_L1_distance_upper':'1/20000','max_L1_distance_approx':float(maxdist),'exact_tracking_comparison':rows,'all_times_gain_sufficient':'K >= 34','endpoint_order_gain_sufficient':'K >= 3'},indent=2)+'\n')
print('PASS 24 rational selected-state replacements, exact 1919-row balance and control bounds; stage 2 is feasible for both releases.')
print('Every repaired stage (including identity releases) has exact L1 distance < 0.00005 to its archived binary64 state; max ~',float(maxdist))
print('All reference biomass margins >0.36, all changing-stage L2 displacements <8; K>=34 ensures all-times positive margin.')
print('At K>=3 the certified tracking error is below each exact repaired endpoint difference, so all six endpoint signs remain negative.')
print('NO L1-optimality, selector-independence, archived exact feasibility or biological kinetics certified.')
