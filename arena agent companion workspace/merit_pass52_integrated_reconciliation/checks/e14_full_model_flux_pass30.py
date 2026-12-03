"""Independent FBA feasibility and optimality recheck of the local JSON model.
Boundary intervention and target are explicit; no causal claims.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
base=Path(__file__).resolve().parents[1]/'evidence'/'structural_pass28'
m=json.loads((base/'iJO1366.json').read_text()); mets=[x['id'] for x in m['metabolites']];mi={k:i for i,k in enumerate(mets)};rx=m['reactions'];ri={x['id']:i for i,x in enumerate(rx)}
rows=[];cols=[];data=[]
for j,r in enumerate(rx):
 for x,c in r['metabolites'].items():rows.append(mi[x]);cols.append(j);data.append(c)
S=coo_matrix((data,(rows,cols)),shape=(len(mets),len(rx))).tocsr(); c=np.zeros(len(rx));target='BIOMASS_Ec_iJO1366_core_53p95M';c[ri[target]]=-1
uptake={'EX_glc__D_e':-10,'EX_o2_e':-20,'EX_nh4_e':-1000,'EX_pi_e':-1000,'EX_so4_e':-1000,'EX_mg2_e':-1000,'EX_ca2_e':-1000,'EX_cl_e':-1000,'EX_k_e':-1000,'EX_na1_e':-1000,'EX_fe2_e':-1000,'EX_mn2_e':-1000,'EX_zn2_e':-1000,'EX_cobalt2_e':-1000,'EX_cu2_e':-1000,'EX_mobd_e':-1000,'EX_ni2_e':-1000,'EX_sel_e':-1000}
assert all(k in ri for k in uptake)
for name,opened in [('historical',()),('water_only',('EX_h2o_e',)),('proton_only',('EX_h_e',)),('water_and_proton',('EX_h2o_e','EX_h_e'))]:
 bounds=[(r['lower_bound'],r['upper_bound']) for r in rx]
 for r in rx:
  if r['id'].startswith('EX_'):
   j=ri[r['id']];bounds[j]=(0,bounds[j][1])
 for k,l in uptake.items():j=ri[k];bounds[j]=(l,bounds[j][1])
 for k in opened:j=ri[k];bounds[j]=(rx[j]['lower_bound'],bounds[j][1])
 res=linprog(c,A_eq=S,b_eq=np.zeros(len(mets)),bounds=bounds,method='highs')
 print(name,'status',res.status,res.message)
 if res.success:
  x=res.x;residual=S@x
  print('objective',target,'=',-res.fun,'nonzero_fluxes',int(np.sum(np.abs(x)>1e-8)),'balance_inf_norm',np.linalg.norm(residual,np.inf))
  print('exchanges: glucose',x[ri['EX_glc__D_e']],'oxygen',x[ri['EX_o2_e']],'water',x[ri['EX_h2o_e']],'proton',x[ri['EX_h_e']])
  violations=max(max(l-val,0,val-u) for val,(l,u) in zip(x,bounds));print('maximum bound violation',violations)
print('Computed from deposited JSON; original dynamically downloaded model identity not established.')

# The source's forward-producer score for FDP is linear, because both
# positive-stoichiometry producer reactions are irreversible forwards.
bounds=[(r['lower_bound'],r['upper_bound']) for r in rx]
for r in rx:
 if r['id'].startswith('EX_'):
  j=ri[r['id']];bounds[j]=(0,bounds[j][1])
for k,l in uptake.items():j=ri[k];bounds[j]=(l,bounds[j][1])
opt=linprog(c,A_eq=S,b_eq=np.zeros(len(mets)),bounds=bounds,method='highs'); assert opt.success
producers=[r for r in rx if r['metabolites'].get('fdp_c',0)>0]
assert {r['id'] for r in producers}=={'FRUK','PFK'} and all(r['lower_bound']>=0 for r in producers)
p=np.zeros(len(rx))
for r in producers:p[ri[r['id']]]=r['metabolites']['fdp_c']
for label,obj in [('minimum',p),('maximum',-p)]:
 fit=linprog(obj,A_ub=c.reshape(1,-1),b_ub=[opt.fun+1e-8],A_eq=S,b_eq=np.zeros(len(mets)),bounds=bounds,method='highs')
 assert fit.success
 print('FDP forward-producer score',label,'on biomass-optimal-within-1e-8 face',p@fit.x,'biomass',-c@fit.x,'balance residual',np.linalg.norm(S@fit.x,np.inf))
