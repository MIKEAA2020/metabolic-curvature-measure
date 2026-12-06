"""Independent exact checker for stage-wise objective gaps and fixed-anchor
near-optimal biomass ranges. Uses Fraction and AST gene rules, no LP solver.
"""
from pathlib import Path
from fractions import Fraction as Q
import ast,decimal,gzip,hashlib,json,math
import numpy as np
P=Path(__file__).resolve().parent;ROOT=P.parent;D=ROOT/'metabolic_loop/model_data';mb=(D/'iML1515.json').read_bytes();rb=(D/'m1_wt_reference.npy').read_bytes();m=json.loads(mb,parse_float=decimal.Decimal);rx=m['reactions'];ids=[v['id'] for v in rx];mets=[v['id'] for v in m['metabolites']];assert len(ids)==len(set(ids)) and len(mets)==len(set(mets));ref=np.load(D/'m1_wt_reference.npy');wt=json.loads((ROOT/'exact_reference/wt_rational_reconstruction.json').read_text());assert hashlib.sha256(mb).hexdigest()==wt['model_sha256'] and hashlib.sha256(rb).hexdigest()==wt['reference_sha256'];candidates=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());paths={(v['key'],v['stage']):v['nonzero_fluxes'] for v in candidates};assert len(paths)==24;keys=sorted(set(k for k,s in paths));assert len(keys)==12
obj=json.loads(gzip.decompress((P/'dual_candidates.json.gz').read_bytes()));duals={(v['key'],v['stage']):v for v in obj['results']};assert set(duals)==set(paths)
obj=json.loads(gzip.decompress((P/'range_duals.json.gz').read_bytes()));ranges={(v['key'],v['direction']):v for v in obj['results']};assert set(ranges)=={(k,d) for k in keys for d in (-1,1)}

def ev(n,ko):
 if isinstance(n,ast.Name):return n.id not in ko
 if isinstance(n,ast.BoolOp):
  if isinstance(n.op,ast.And):return all(ev(v,ko) for v in n.values)
  if isinstance(n.op,ast.Or):return any(ev(v,ko) for v in n.values)
 raise ValueError(ast.dump(n))
gpr=[ast.parse(r['gene_reaction_rule'],mode='eval').body if r['gene_reaction_rule'].strip() else None for r in rx];refq=[Q.from_float(float(x)) for x in ref];bio=ids.index('Ec_biomass_iML1515_core_75p37M')
def bounds(genes,e):
 out=[]
 for j,r in enumerate(rx):
  l,u=Q(r['lower_bound']),Q(r['upper_bound']);v=refq[j]
  if gpr[j] is not None and not ev(gpr[j],set(genes)):
   if v>0:l,u=(1-e)*l,(1-e)*v
   elif v<0:l,u=(1-e)*v,(1-e)*u
   else:l,u=(1-e)*l,(1-e)*u
  assert l<=u;out.append((l,u))
 return out

def flux(d):
 assert set(d)<=set(ids)
 return [Q(d.get(k,'0')) for k in ids]
x0=flux(wt['nonzero_fluxes']);column=[[(name,Q(c)) for name,c in r['metabolites'].items()] for r in rx]
def check(x,box):
 mass={met:Q(0) for met in mets}
 for j,z in enumerate(x):
  l,u=box[j];assert l<=z<=u,(ids[j],float(z),float(l),float(u))
  for met,c in column[j]:mass[met]+=c*z
 assert all(z==0 for z in mass.values())
def objective(x,a):return sum((abs(v-z) for v,z in zip(x,a)),Q(0))
def parse_dual(d):
 assert set(d['dual_h'])<=set(ids) and set(d['dual_lambda'])<=set(mets)
 h=[Q(d['dual_h'].get(i,'0')) for i in ids];lam={i:Q(v) for i,v in d['dual_lambda'].items()}
 st=[sum((lam.get(i,Q(0))*c for i,c in col),Q(0)) for col in column]
 return h,st
stats=[];computed={};range_bounds={};maxfirst=Q(0);maxsecond=Q(0);cut=refq[bio]/2
assert sum((Q(5**j,math.factorial(j)) for j in range(7)),Q(0))>100
assert Q(6,125)*(3+Q(7,100))<Q(3,20)
for key in keys:
 pair=key.split('_')[:2];rev=key.endswith('rev1');first=pair[1] if rev else pair[0];e=Q(key.split('_eps')[1].split('_')[0]);b0=bounds([],e);b1=bounds([first],e);bj=bounds(pair,e);a1=flux(paths[key,1]);a2=flux(paths[key,2]);check(x0,b0);check(a1,b1);check(a2,bj);assert x0[bio]-cut>Q(36,100) and a1[bio]-cut>Q(36,100);assert sum(((x-y)**2 for x,y in zip(a1,x0)),Q(0))<64
 # Joint box must be contained in both single and baseline boxes for all states.
 for gs in ([],pair[:1],pair[1:]):
  b=bounds(gs,e);assert all(L<=l<=u<=U for (l,u),(L,U) in zip(bj,b))
 for stage,a,y,b in [(1,x0,a1,b1),(2,a1,a2,bj)]:
  d=duals[key,stage];assert d['genes']==([first] if stage==1 else pair) and Q(d['epsilon'])==e
  h,st=parse_dual(d);assert all(-1<=v<=1 for v in h)
  primal=objective(y,a);lower=sum((min((h[j]+st[j])*l,(h[j]+st[j])*u)-h[j]*a[j] for j,(l,u) in enumerate(b)),Q(0));gap=primal-lower
  assert primal==Q(d['primal_upper']) and lower==Q(d['dual_lower']) and gap==Q(d['gap']) and gap>=0
  if stage==1:maxfirst=max(maxfirst,gap);assert gap<Q(6,1000000)
  else:maxsecond=max(maxsecond,gap);assert gap<Q(32,1000000)
  stats.append({'key':key,'stage':stage,'gap':str(gap),'gap_approx':float(gap)});computed[key,stage]=primal
 for direction in (1,-1):
  d=ranges[key,direction];rho=Q(d['rho']);assert rho>=0;h,st=parse_dual(d);assert all(-rho<=v<=rho for v in h);level=computed[key,2]+Q(1,100000);assert level==Q(d['level']) and level<21
  upper=rho*level+sum((max(((Q(direction) if j==bio else Q(0))-h[j]+st[j])*l,((Q(direction) if j==bio else Q(0))-h[j]+st[j])*u)+h[j]*a1[j] for j,(l,u) in enumerate(bj)),Q(0))
  assert upper==Q(d['upper']);range_bounds[key,direction]=upper
  if direction==-1:assert -upper-cut>Q(36,100)
comparisons=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for es in ['0.125','0.0625','0.03125']:
  base='_'.join(pair)+'_eps'+es+'_rev';upper=range_bounds[base+'0',1]+range_bounds[base+'1',-1];assert upper<-Q(374,1000000)
  # q=e^-5<1/100, J(5)<3/20, d0 each <8, d1 each <= level.
  error5=Q(3,20)*(Q(16,1000000)+(computed[base+'0',2]+computed[base+'1',2]+Q(2,100000))/10000);assert upper+error5<0
  print(pair,'epsilon',str(Q(es)),'certified forward-minus-reverse upper',float(upper))
  comparisons.append({'pair':pair,'epsilon':str(Q(es)),'upper':str(upper),'upper_approx':float(upper),'K5_tracking_error_upper':str(error5),'K5_upper_approx':float(error5)})
print('PASS exact weak duality: 24 primal-dual gaps; maximum first-stage',float(maxfirst),'maximum second-stage',float(maxsecond))
print('PASS exact fixed-anchor near-optimal class: all six differences < -0.000374; joint boxes are nested in release sets.')
assert Q(3,2)*21/88<Q(36,100)
print('PASS K>=5 sign transfer for all fixed-anchor 1e-5-near-optimal joint selections; K>=88 also guarantees all-times positive margin.')
print('Selection independence is ONLY for joint-stage 1e-5-near-optimal points at the two specified repaired first-stage anchors. No universal first-stage claim.')
(P/'verified_certificate_summary.json').write_text(json.dumps({'stage_gaps':stats,'max_first_gap':str(maxfirst),'max_second_gap':str(maxsecond),'comparisons':comparisons,'nearoptimal_tolerance':'1/100000','universal_negative_upper':'-374/1000000'},indent=2)+'\n')
