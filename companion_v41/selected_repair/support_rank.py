from pathlib import Path
import json,decimal,time
import numpy as np,sympy as sp
from sympy import QQ
from sympy.polys.matrices import DomainMatrix
P=Path(__file__).resolve().parent.parent;m=json.loads((P/'metabolic_loop/model_data/iML1515.json').read_text(),parse_float=decimal.Decimal);data=np.load(P/'metabolic_loop/continuous_loop_selected_states.npz');rx=m['reactions'];met={v['id']:i for i,v in enumerate(m['metabolites'])}
for key in data.files:
 states=data[key]
 for stage in [1,2]:
  active=np.flatnonzero(abs(states[stage])>1e-12);touched=sorted({met[k] for j in active for k in rx[int(j)]['metabolites']});d={v:i for i,v in enumerate(touched)};A=sp.MutableSparseMatrix(len(touched),len(active),{(d[met[k]],i):sp.Rational(str(v)) for i,j in enumerate(active) for k,v in rx[int(j)]['metabolites'].items() if v});tt=time.time();r,p=DomainMatrix.from_Matrix(A).convert_to(QQ).rref();print(key,'stage',stage,'support',len(active),'rank',len(p),'free',len(active)-len(p),'elapsed',round(time.time()-tt,3),flush=True)
