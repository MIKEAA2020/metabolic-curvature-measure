"""Conditional bounds and unconstrained lag countercheck on archived L1 paths.
No swept-process trajectory is simulated; sampled violations are lower bounds.
Unit stage durations and dimensionless gain K=k*T are modeling choices.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp
HERE=Path(__file__).resolve().parent
namespace={'__file__':str(HERE/'metabolic_loop_test.py')}
source=(HERE/'metabolic_loop_test.py').read_text().split('\nout=[]\n')[0]
exec(compile(source,'model_setup','exec'),namespace)
S,bounds,bio,cutoff=(namespace[k] for k in ('S','bounds','bio','cutoff'))
data=np.load(HERE/'continuous_loop_selected_states.npz')
previous=json.loads((HERE/'continuous_loop_results.json').read_text())
rows=[]
for item in previous:
 pair=tuple(item['pair']); eps=item['eps']; rev=item['reverse']; key='_'.join(pair)+f'_eps{eps}_rev{int(rev)}'; states=data[key]
 a,b=pair[::-1] if rev else pair
 sets=[(),(a,),pair,(b,),()]; box=[bounds(gs,eps)[:2] for gs in sets]
 maxspeed=max(1.5*float(np.linalg.norm(states[i+1]-states[i])) for i in range(4))
 margin=min(float(x[bio]-cutoff) for x in states)
 row={'pair':pair,'eps':eps,'reverse':rev,'min_reference_margin':margin,'unit_stage_max_l2_speed':maxspeed,'K_for_margin_sufficient':maxspeed/margin,'lag_tests':[]}
 for K in (1.,10.,50.,100.,1000.):
  # Integrate the scalar convolution kernel once. Exact expression for lag trajectory is
  # exp(-Ks)*x_init+(1-exp(-Ks))*stage_start+f(s)*(stage_end-stage_start).
  sol=solve_ivp(lambda s,y:[K*(3*s*s-2*s*s*s-y[0])],(0,1),[0.],rtol=2e-11,atol=2e-13,dense_output=True,max_step=min(.02,1/K))
  grid=np.linspace(0,1,201); f=sol.sol(grid)[0]; init=states[0].copy();maxviol=0.;maxmass=0.;minmargin=float('inf')
  for i in range(4):
   start,end=states[i],states[i+1];l0,u0=box[i];l1,u1=box[i+1]
   for s,fs in zip(grid,f):
    h=3*s*s-2*s*s*s;v=np.exp(-K*s)*init+(1-np.exp(-K*s))*start+fs*(end-start);lb=(1-h)*l0+h*l1;ub=(1-h)*u0+h*u1
    maxviol=max(maxviol,float(np.max(lb-v)),float(np.max(v-ub)));maxmass=max(maxmass,float(np.max(np.abs(S@v))));minmargin=min(minmargin,float(v[bio]-cutoff))
   init=np.exp(-K)*init+(1-np.exp(-K))*start+f[-1]*(end-start)
  row['lag_tests'].append({'K':K,'max_box_violation_sampled':maxviol,'max_mass_residual_sampled':maxmass,'min_biomass_margin_sampled':minmargin,'final_biomass':float(init[bio]),'final_l2_error':float(np.linalg.norm(init-states[-1]))})
 rows.append(row)
pairrows=[]
for pair in sorted({tuple(r['pair']) for r in rows}):
 for eps in sorted({r['eps'] for r in rows}):
  ff=next(r for r in rows if tuple(r['pair'])==pair and r['eps']==eps and not r['reverse']);rr=next(r for r in rows if tuple(r['pair'])==pair and r['eps']==eps and r['reverse'])
  x=data['_'.join(pair)+f'_eps{eps}_rev0'][-1,bio]; y=data['_'.join(pair)+f'_eps{eps}_rev1'][-1,bio];delta=float(x-y)
  pairrows.append({'pair':pair,'eps':eps,'selected_reference_biomass_difference':delta,'K_sufficient_for_order_sign':(ff['unit_stage_max_l2_speed']+rr['unit_stage_max_l2_speed'])/abs(delta) if delta else None})
out={'assumptions':'Same unit stage duration; zero initial tracking error; Euclidean bound for abstract moving-set inclusion, conditional on exact feasible target and solution. Lag simulation is unconstrained, not the inclusion. Floating point; 201 samples per stage. No calibration of gain or time.','paths':rows,'order_sign_thresholds':pairrows}
(HERE/'tracking_dynamics_results.json').write_text(json.dumps(out,indent=2)+'\n')
print('K margin threshold range',min(r['K_for_margin_sufficient'] for r in rows),max(r['K_for_margin_sufficient'] for r in rows))
print('K sign thresholds',pairrows)
for K in (1.,10.,50.,100.,1000.):
 vals=[next(t for t in r['lag_tests'] if t['K']==K)['max_box_violation_sampled'] for r in rows]
 print('K',K,'sampled box violation min/max',min(vals),max(vals),'paths >1e-8',sum(v>1e-8 for v in vals))
print('DONE: conditional sufficient bounds, and unconstrained lag diagnostic, not a simulation or validation of moving-set dynamics')
