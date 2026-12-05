"""Numerical catching-up illustration: one chosen epsilon=.125 order per pair.
Projection QPs are floating-point approximations; no certified convergence claimed.
"""
from pathlib import Path
import sys,json,time
import numpy as np
from scipy.sparse import eye,vstack
import osqp
HERE=Path(__file__).resolve().parent
namespace={'__file__':str(HERE/'metabolic_loop_test.py')}
exec(compile((HERE/'metabolic_loop_test.py').read_text().split('\nout=[]\n')[0],'model_setup','exec'),namespace)
S,bounds,bio,cutoff,R,M=(namespace[k] for k in ('S','bounds','bio','cutoff','R','M'))
states=np.load(HERE/'continuous_loop_selected_states.npz')
A=vstack([S,eye(R,format='csr')],format='csc');P=eye(R,format='csc');out=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 eps=.125; key='_'.join(pair)+f'_eps{eps}_rev0'; ref=states[key]; sets=[(),(pair[0],),pair,(pair[1],),()]; box=[bounds(g,eps)[:2] for g in sets]
 for N in (10,20,40):
  K=3.;h=1./N; x=ref[0].copy();solver=osqp.OSQP();lo=np.r_[np.zeros(M),box[0][0]];hi=np.r_[np.zeros(M),box[0][1]]
  solver.setup(P=P,q=-x,A=A,l=lo,u=hi,eps_abs=2e-8,eps_rel=2e-8,max_iter=100000,polishing=True,verbose=False,check_termination=25)
  maxmass=maxbox=maxtracking=0.;st=__import__('time').time(); statuses={}
  for stage in range(4):
   for j in range(1,N+1):
    z=j/N;zprev=(j-1)/N;a=3*z*z-2*z*z*z;ap=3*zprev*zprev-2*zprev*zprev*zprev
    r=(1-a)*ref[stage]+a*ref[stage+1];rp=(1-ap)*ref[stage]+ap*ref[stage+1]
    lo=np.r_[np.zeros(M),(1-a)*box[stage][0]+a*box[stage+1][0]];hi=np.r_[np.zeros(M),(1-a)*box[stage][1]+a*box[stage+1][1]]
    q=-(x+h*(-K*(x-rp)));solver.update(q=q,l=lo,u=hi);res=solver.solve(raise_error=False);statuses[res.info.status]=statuses.get(res.info.status,0)+1
    if res.info.status_val not in (1,2):raise RuntimeError('QP '+res.info.status)
    x=res.x;maxmass=max(maxmass,float(np.max(np.abs(S@x))));maxbox=max(maxbox,float(np.max(lo[M:]-x)),float(np.max(x-hi[M:])));maxtracking=max(maxtracking,float(np.linalg.norm(x-r)))
  record={'pair':pair,'N_per_stage':N,'K':K,'max_mass_residual':maxmass,'max_box_violation':maxbox,'max_sampled_tracking_error':maxtracking,'final_l2_error':float(np.linalg.norm(x-ref[-1])),'final_biomass':float(x[bio]),'selected_final_biomass':float(ref[-1,bio]),'statuses':statuses,'seconds':time.time()-st}
  print(json.dumps(record),flush=True);out.append(record)
  (HERE/'sweep_catching_up_results.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE: discretization diagnostics only; no certified rates or exact reference.',flush=True)
