"""Numerically test feasibility of first-stage points in pruned branches.
An optimizer result here is not an exact feasibility or infeasibility proof.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import vstack,csr_matrix
OUT=Path(__file__).resolve().parent;P=OUT.parent;ROOT=P.parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0];N={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'numerical_model','exec'),N);R,M,models,aa=N['R'],N['M'],N['models'],N['aa'];engine=N['ns'];A=vstack([engine['Aub'],csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:])],format='csr');E=engine['Aeq'];b0=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];candidates=json.loads((OUT/'infeasible_branch_candidates.json').read_text())['results'];out=[]
for r in candidates:
 rev=r['order'];z=b0[rev];L=np.array(z['lower_ticks'],float)/z['grid'];H=np.array(z['upper_ticks'],float)/z['grid']
 for j,side,p in r['path']:
  if side=='L':H[j]=min(H[j],float(p))
  else:L[j]=max(L[j],float(p))
 bd=list(zip(L,H))+[(0,None)]*R;u=np.r_[aa,-aa,models[rev]['U']];res=linprog(np.zeros(2*R),A_ub=A,b_ub=u,A_eq=E,b_eq=np.zeros(M),bounds=bd,method='highs',options={'presolve':False,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});item={'step':r['step'],'order':rev,'status':int(res.status),'message':res.message}
 if res.success:
  x=res.x[:R];np.savez_compressed(OUT/('pruned_branch_firststage_'+str(r['step'])+'.npz'),anchor=x);item['max_balance_residual']=float(np.max(abs(N['S']@x)));item['objective']=float(sum(abs(x-aa)));item['budget']=models[rev]['U']
 print(json.dumps(item),flush=True);out.append(item)
(OUT/'pruned_firststage_numerical.json').write_text(json.dumps({'status':'floating point only','results':out},indent=2)+'\n')
