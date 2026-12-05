"""Independent exact verifier for six constructed joint-control witnesses.
Uses Python AST boolean evaluator, not the construction script's DNF parser.
All decimal model numbers, binary64 input values and dyadic epsilons are
interpreted exactly. No numerical optimization is trusted for certification.
"""
from pathlib import Path
import ast, decimal, json, hashlib
from fractions import Fraction as Q
import numpy as np
P=Path(__file__).resolve().parent;D=P.parent/'metabolic_loop/model_data'
modelbytes=(D/'iML1515.json').read_bytes();refbytes=(D/'m1_wt_reference.npy').read_bytes();m=json.loads(modelbytes,parse_float=decimal.Decimal);ref=np.load(D/'m1_wt_reference.npy');rx=m['reactions'];ids=[r['id'] for r in rx];metabolites=[v['id'] for v in m['metabolites']];w0=json.loads((P/'wt_rational_reconstruction.json').read_text());data=json.loads((P/'joint_control_witnesses.json').read_text())['results']
assert hashlib.sha256(modelbytes).hexdigest()==w0['model_sha256'];assert hashlib.sha256(refbytes).hexdigest()==w0['reference_sha256'];assert len(set(ids))==len(ids) and len(set(metabolites))==len(metabolites)

def evaluate(node,knocked):
 if isinstance(node,ast.Name):return node.id not in knocked
 if isinstance(node,ast.BoolOp):
  vals=[evaluate(z,knocked) for z in node.values]
  if isinstance(node.op,ast.And):return all(vals)
  if isinstance(node.op,ast.Or):return any(vals)
 raise ValueError('Unexpected GPR AST '+ast.dump(node))
parsed=[ast.parse(r['gene_reaction_rule'],mode='eval').body if r['gene_reaction_rule'].strip() else None for r in rx]
def bounds(j,genes,e):
 r=rx[j];l,u=Q(r['lower_bound']),Q(r['upper_bound']);w=Q.from_float(float(ref[j]));disabled=parsed[j] is not None and not evaluate(parsed[j],set(genes))
 if disabled:
  if w>0:l,u=(1-e)*l,(1-e)*w
  elif w<0:l,u=(1-e)*w,(1-e)*u
  else:l,u=(1-e)*l,(1-e)*u
 return l,u,disabled

def flux(v):
 assert set(v)<=set(ids)
 return [Q(v.get(k,'0')) for k in ids]
def balance(x):
 s={k:Q(0) for k in metabolites}
 for r,v in zip(rx,x):
  for name,coeff in r['metabolites'].items():s[name]+=Q(coeff)*v
 assert all(v==0 for v in s.values())
def inside(x,genes,e):
 n=0
 for j,v in enumerate(x):
  l,u,d=bounds(j,genes,e);assert l<=v<=u,(ids[j],genes,str(e),str(l),str(v),str(u));n+=d
 return n
x0=flux(w0['nonzero_fluxes']);balance(x0);bio=ids.index('Ec_biomass_iML1515_core_75p37M');cutoff=Q.from_float(float(ref[bio]))/2
assert x0[bio]>cutoff
expected={(p,e) for p in [('b0722','b2283'),('b1852','b2029')] for e in ['1/8','1/16','1/32']};assert {(tuple(a['genes']),a['epsilon']) for a in data}==expected and len(data)==6
min_margin=x0[bio]-cutoff;max_l1=Q(0)
for item in data:
 pair=tuple(item['genes']);e=Q(item['epsilon']);v=flux(item['nonzero_fluxes']);balance(v);assert v[bio]>cutoff
 max_l1=max(max_l1,sum((abs(a-b) for a,b in zip(v,x0)),Q(0)))
 assert inside(x0,(),e)==0
 counts=[inside(v,genes,e) for genes in ((),pair[:1],pair[1:],pair)]
 assert counts[-1]==item['disabled_reaction_count'];min_margin=min(min_margin,v[bio]-cutoff)
 print(pair,'epsilon',str(e),'disabled (baseline,A,B,joint)',counts,'biomass',float(v[bio]))
assert min_margin>Q(314,1000) and max_l1<Q(1024,10)
assert Q(3,2)*Q(1024,10)/490 < Q(314,1000)
print('PASS: all six exact mass-balanced witnesses satisfy baseline, both single-intervention and joint bounds; every reference and witness has biomass margin > 0.314.')
print('Exact uniform L1 distance from rational reference < 102.4; K >= 490 is sufficient for the conservative tracking-margin bound.')
print('By shared convex interpolation, both protocol orders admit exactly feasible positive-margin references throughout all stages. These are constructed witnesses, not archived L1-selected endpoints.')
