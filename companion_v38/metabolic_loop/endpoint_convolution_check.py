"""Sharper selected-endpoint order-sign sufficient thresholds from the theorem's convolution.
Uses all four archived smoothstep displacement norms; no assumption that releases are exact identities.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
P=Path(__file__).resolve().parent
old=json.loads((P/'tracking_dynamics_results.json').read_text());data=np.load(P/'continuous_loop_selected_states.npz');out=[]
def bound(norms,K):
 J=quad(lambda u:6*u*(1-u)*np.exp(-K*(1-u)),0,1,epsabs=1e-13)[0]
 E=0.
 for d in norms:E=np.exp(-K)*E+J*d
 return E
for row in old['order_sign_thresholds']:
 pair=tuple(row['pair']);eps=row['eps']; arrays=[]
 for rev in (0,1):
  x=data['_'.join(pair)+f'_eps{eps}_rev{rev}'];arrays.append(np.linalg.norm(np.diff(x,axis=0),axis=1))
 target=abs(row['selected_reference_biomass_difference']);fun=lambda k:sum(bound(v,k) for v in arrays)-target
 root=brentq(fun,1e-8,1000,xtol=1e-11) if fun(1e-8)>0 and fun(1000)<0 else None
 out.append({'pair':pair,'eps':eps,'selected_difference':row['selected_reference_biomass_difference'],'stage_l2_displacements_forward':arrays[0].tolist(),'stage_l2_displacements_reverse':arrays[1].tolist(),'K_root_endpoint_sufficient_strictly_above':root,'sum_bound_at_root':sum(bound(v,root) for v in arrays) if root else None})
(P/'endpoint_convolution_results.json').write_text(json.dumps(out,indent=2)+'\n')
for r in out:print(r['pair'],r['eps'],'K endpoint root',r['K_root_endpoint_sufficient_strictly_above'],'stage norms',r['stage_l2_displacements_forward'],r['stage_l2_displacements_reverse'])
