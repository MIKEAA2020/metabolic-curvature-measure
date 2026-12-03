"""Check pinned M4a pair knockout semantics, and active WT-bound violations.
Joint Boolean single-gene-knockout comparison concerns the eps=1 endpoint;
intermediate flux-relative constraints are an independently defined surrogate.
"""
import ast,csv,json,hashlib
from collections import Counter
from pathlib import Path
import numpy as np
root=Path('/home/user/companion_v17/evidence');p=root/'m4_step3/iML1515.json';w=root/'m4_step3/m1_wt_reference.npy';pairs=root/'m4a_pairs.csv'
m=json.loads(p.read_text());rx=m['reactions'];wt=np.load(w)
def evalnode(n,knocked):
 if isinstance(n,ast.Expression):return evalnode(n.body,knocked)
 if isinstance(n,ast.Name):return n.id not in knocked
 if isinstance(n,ast.BoolOp):
  v=[evalnode(x,knocked) for x in n.values]
  if isinstance(n.op,ast.And):return all(v)
  if isinstance(n.op,ast.Or):return any(v)
 raise ValueError(ast.dump(n))
parsed=[(r,ast.parse(r['gene_reaction_rule'],mode='eval')) for r in rx if r.get('gene_reaction_rule','').strip()]
def disabled(gs):return {r['id'] for r,rule in parsed if not evalnode(rule,set(gs))}
index={r['id']:i for i,r in enumerate(rx)}
rows=list(csv.DictReader(open(pairs))); out=[]
for q in rows:
 g1,g2=q['g1'],q['g2'];a=disabled([g1]);b=disabled([g2]);both=disabled([g1,g2]);missing=both-(a|b);assert (a|b)<=both
 nonzero1=[(r,float(wt[index[r]])) for r in sorted(a) if abs(wt[index[r]])>1e-9];nonzero2=[(r,float(wt[index[r]])) for r in sorted(b) if abs(wt[index[r]])>1e-9]
 out.append((q,missing,nonzero1,nonzero2))
print('model',hashlib.sha256(p.read_bytes()).hexdigest(),'WT',hashlib.sha256(w.read_bytes()).hexdigest(),'pairs',hashlib.sha256(pairs.read_bytes()).hexdigest(),'total',len(rows))
affected=[z for z in out if z[1]]
print('pairs where true joint Boolean disables extra reactions',len(affected),'classes',dict(Counter(z[0]['class_chi'] for z in affected)))
for q,missing,n1,n2 in affected:
 print('joint_mismatch',q['n1'],q['n2'],q['g1'],q['g2'],'class',q['class_chi'],'additional',sorted(missing))
q,missing,n1,n2=next(z for z in out if (z[0]['g1'],z[0]['g2'])==('b0722','b2283'))
for qname,nonzero in [('sdhD',n1),('nuoG',n2)]:
 print('pair',qname,'disabled nonzero WT',nonzero[:12],'count',len(nonzero))
 if nonzero:
  reaction,v=nonzero[0];eps=.125;new_bound=(1-eps)*v;print('example',reaction,'WT',v,'threshold',new_bound,'WT violates by',eps*abs(v))
print('Source-level GPR comparison only: not a fresh sweep, not a claim that extra reaction changes growth or score.')
