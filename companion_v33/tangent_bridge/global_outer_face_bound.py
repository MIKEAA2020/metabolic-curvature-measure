"""Provable-form but numerical outer bounds over all first-stage tangent selectors.
The triangle bound encloses all exact selectors under exact inputs/LP optimality;
this script uses floating-point active classification and is not a certificate.
"""
from pathlib import Path
import json,numpy as np
HERE0=Path(__file__).resolve().parent;__file__=str(HERE0/'order_face_and_slack_check.py')
exec(compile((HERE0/'order_face_and_slack_check.py').read_text().split('\nstored=np.load')[0],__file__,'exec'))
zn=np.load(HERE/'tangent_states.npz');results=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 rr=[]
 for reverse in [False,True]:
  a=zn['_'.join(pair)+'_rev'+str(int(reverse))][1];lo,hi=tangent_bounds(pair);first_upper=float(np.linalg.norm(a,1))
  # Any first-stage optimum x has ||x||_1 <= ||a||_1 if a is exactly optimal (also true when a is merely feasible).
  # Thus ||x-a||_1 <= 2||a||_1. The joint-stage optimal y then obeys ||y-a||_1 <= d(a,D)+4||a||_1.
  FACETOL=4*first_upper+1e-8
  f=face(a,lo,hi)
  record={'pair':pair,'reverse':reverse,'first_reference_l1':first_upper,'first_reference_difference_upper':2*first_upper,'face_allowance':FACETOL,'joint_opt_at_anchor':f['optimum'],'outer_biomass_min':f['min']['biomass'],'outer_biomass_max':f['max']['biomass'],'lower_residual':f['min'],'upper_residual':f['max']};rr.append(record);print(json.dumps(record),flush=True)
 results+=rr
 print('DIFFERENCE_OUTER',pair,rr[0]['outer_biomass_min']-rr[1]['outer_biomass_max'],rr[0]['outer_biomass_max']-rr[1]['outer_biomass_min'],flush=True)
(HERE/'global_outer_face_bound_results.json').write_text(json.dumps({'notes':'Floating point, tolerant active classification; exact set-inclusion proof requires exact input and solved optima. Bounds are intentionally conservative.','results':results},indent=2)+'\n')
