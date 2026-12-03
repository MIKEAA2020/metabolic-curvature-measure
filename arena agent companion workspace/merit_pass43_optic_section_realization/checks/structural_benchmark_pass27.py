"""Audit historical E14 derived table and source; not an NE/COT reimplementation."""
import ast,csv
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
base=Path(__file__).resolve().parents[1]/'evidence'/'structural_pass27'
rows=list(csv.DictReader((base/'novelty_structural_benchmark_e14.csv').open()))
source=(base/'novelty_structural_benchmark_e14.py').read_text()
tree=ast.parse(source)
central=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='central_carbon_mets' for t in n.targets) and isinstance(n.value,ast.List))
central=set(central)
assert len(rows)==50 and len(central)==28 and len({r['metabolite_id'] for r in rows})==50
for label in ('ne_internal','cot_internal'):
 counts={(a,b):sum(int(r['dyn_internal'])==a and int(r[label])==b for r in rows) for a in (0,1) for b in (0,1)}
 print(label,counts,'agreement',(counts[0,0]+counts[1,1])/len(rows))
outside=[r for r in rows if r['metabolite_id'] not in central]
print('outside declared COT metabolite list',len(outside),'dynamic positives',sum(int(r['dyn_internal']) for r in outside),'dynamic negatives',sum(1-int(r['dyn_internal']) for r in outside))
print('COT table membership equals declared-list membership:',all(int(r['cot_internal'])==(r['metabolite_id'] in central) for r in rows))
# The source LP's constraints admit zero even in an obviously depleting
# one-reaction matrix; this tests vacuity, not the biochemical network.
S=np.array([[-1.0]])
r=linprog(np.zeros(1),A_ub=-S,b_ub=np.zeros(1),bounds=[(0,None)],method='highs')
assert r.success and np.allclose(r.x,0)
print('depleting reaction: archived-form LP succeeds with v=',r.x.tolist())
print('Historical source loops use written stoichiometric orientation and do not inspect reaction bounds in expansion.')
