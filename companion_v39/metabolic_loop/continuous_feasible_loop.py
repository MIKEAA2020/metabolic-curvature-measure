"""Reconstruct L1 discrete iML states and join them by C1 feasible paths.
The interpolated capacity control and open-loop reference velocity are selected constructions, not measured kinetics.
"""
import json
from pathlib import Path
code=Path('metabolic_loop_test.py').read_text().split('\nout=[]\n')[0];exec(compile(code,'model_setup','exec'))
out=[];snapshots={}
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for e in [.125,.0625,.03125]:
  for reverse in [False,True]:
   states,details=path(pair,e,'L1',reverse);a,b=(pair[::-1] if reverse else pair)
   sets=[(),(a,),pair,(b,),()]; bnds=[bounds(gs,e)[:2] for gs in sets]
   maxmass=maxbound=0.;minmargin=float('inf');max_l1_speed=0.;max_l2_speed=0.
   for stage in range(4):
    x0,x1=states[stage:stage+2];l0,u0=bnds[stage];l1,u1=bnds[stage+1]
    max_l1_speed=max(max_l1_speed,1.5*float(np.linalg.norm(x1-x0,1)))
    max_l2_speed=max(max_l2_speed,1.5*float(np.linalg.norm(x1-x0,2)))
    for t in np.linspace(0,1,41):
     a0=3*t*t-2*t*t*t;v=(1-a0)*x0+a0*x1;lb=(1-a0)*l0+a0*l1;ub=(1-a0)*u0+a0*u1
     bv,sm=stats(v,lb,ub);maxbound=max(maxbound,bv);maxmass=max(maxmass,sm);minmargin=min(minmargin,float(v[bio]-cutoff))
   # Exact values at endpoints yield the minimum of an affine margin; samples are checks only.
   analytical_min=min(float(v[bio]-cutoff) for v in states)
   assert abs(minmargin-analytical_min)<1e-10 and maxmass<3e-12 and maxbound<1e-10 and minmargin>0
   row={'pair':pair,'eps':e,'reverse':reverse,'minimum_margin_endpoint_formula':analytical_min,'max_mass_residual_sampled':maxmass,'max_bound_violation_sampled':maxbound,'max_l1_flux_speed_unit_duration':max_l1_speed,'max_l2_flux_speed_unit_duration':max_l2_speed,'return_l1':float(np.linalg.norm(states[-1]-wt,1)),'biomass_final':float(states[-1][bio])}
   out.append(row);key='_'.join(pair)+f'_eps{e}_rev{int(reverse)}';snapshots[key]=np.asarray(states)
   print(json.dumps(row),flush=True)
np.savez_compressed('continuous_loop_selected_states.npz',**snapshots)
Path('continuous_loop_results.json').write_text(json.dumps(out,indent=2))
# Scalar finite-relaxation obstruction: cap c(t)=1-t and xdot=-a max(x-c,0).
from scipy.integrate import solve_ivp
alpha=3.;tend=.5
sol=solve_ivp(lambda t,x:[-alpha*max(x[0]-(1-t),0)],(0,tend),[1.],rtol=1e-11,atol=1e-13)
gap=float(sol.y[0,-1]-(1-tend));exact=(1-np.exp(-alpha*tend))/alpha
assert abs(gap-exact)<1e-10
print('scalar finite gain cap violation at t=.5 numerical',gap,'exact',exact,flush=True)
print('PASS: chosen interpolation; 12 paths; 41 time samples per stage; exact affine-feasibility argument separate from samples.')
