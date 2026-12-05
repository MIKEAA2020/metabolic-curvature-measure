"""Projection-Euler sanity check on the exactly solvable moving cap of v30."""
import json, math
from pathlib import Path
k=3.;delta=.1;T=1.;out=[]
for N in (10,20,40,80,160,320):
 h=T/N;x=1-delta;err=0.;viol=0.
 for j in range(N):
  t=j*h;r=1-t-delta
  x=min(x-h*k*(x-r),1-(t+h))
  t+=h; exact=1-t-delta+min((1-math.exp(-k*t))/k,delta)
  err=max(err,abs(x-exact));viol=max(viol,x-(1-t))
 out.append({'N':N,'maximum_grid_error':err,'maximum_cap_violation':viol})
assert all(out[i+1]['maximum_grid_error']<out[i]['maximum_grid_error'] for i in range(len(out)-1))
assert max(r['maximum_cap_violation'] for r in out)<1e-14
Path(__file__).with_name('sweep_toy_convergence_results.json').write_text(json.dumps(out,indent=2)+'\n')
for x in out:print(x)
print('PASS: convergence on this scalar witness only; no general numerical convergence certificate.')
