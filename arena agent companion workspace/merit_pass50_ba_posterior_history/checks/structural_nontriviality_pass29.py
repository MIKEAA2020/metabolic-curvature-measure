"""Exact certificates for the deposited E14 reaction slice and proxy table."""
import ast,csv,json
from collections import Counter
from pathlib import Path
from sympy import Matrix, Rational
base=Path(__file__).resolve().parents[1]/'evidence'
source=ast.parse((base/'structural_pass27'/'novelty_structural_benchmark_e14.py').read_text())
central=set(next(ast.literal_eval(n.value) for n in source.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='central_carbon_mets' for t in n.targets) and isinstance(n.value,ast.List)))
model=json.loads((base/'structural_pass28'/'iJO1366.json').read_text())
rx=[r for r in model['reactions'] if not r['id'].startswith('EX_') and (cm:={m for m in r['metabolites'] if m.endswith('_c')}) and cm<=central]
ms=sorted(central); assert len(ms)==28 and len(rx)==14
S=Matrix([[Rational(str(r['metabolites'].get(m,0))) for r in rx] for m in ms])
w=Matrix([2 if m in ('fdp_c','pep_c') else 1 for m in ms])
assert all(x>0 for x in w) and (w.T*S)==Matrix.zeros(1,len(rx))
active=[i for i,r in enumerate(rx) if r['lower_bound']<0 or r['upper_bound']>0]
assert {rx[i]['id'] for i in range(len(rx)) if i not in active}=={'SUCFUMtpp','SUCMALtpp'}
A=S[:,active];null=A.nullspace(); assert len(null)==1
v=null[0]; nz={rx[i]['id']:v[j] for j,i in enumerate(active) if v[j]!=0}
assert nz=={'FRUpts2pp':-1,'GLCptspp':1,'PGI':1}
for rid in ('FRUpts2pp','GLCptspp'):
 r=next(r for r in rx if r['id']==rid); assert r['lower_bound']==0 and r['upper_bound']>0
print('slice 28 x 14; positive exact left-null witness: all 1, except fdp_c=2 and pep_c=2')
print('12 enabled directions: rank',A.rank(),'nullity',len(null),'exact null vector',nz)
print('opposite signs on two irreversible reactions force the nullspace coefficient to zero')
print('Therefore Sv >= 0 with original reaction bounds implies v = 0 in this restricted balance model.')
rows=list(csv.DictReader((base/'structural_pass27'/'novelty_structural_benchmark_e14.csv').open()))
groups={}
for r in rows:
 key=(int(r['ne_internal']),int(r['cot_internal']));groups.setdefault(key,Counter())[int(r['dyn_internal'])]+=1
print('joint proxy groups (negative,positive):', {k:(v[0],v[1]) for k,v in groups.items()})
best=sum(max(v.values()) for v in groups.values());print('best in-sample feature-only classification',best,'/',len(rows));assert best==30
print('Exact statements concern this specified matrix and table, not biological causal validity.')
