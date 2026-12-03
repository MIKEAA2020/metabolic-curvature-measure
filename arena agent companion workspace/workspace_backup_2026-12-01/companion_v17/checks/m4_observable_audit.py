import csv,json,math
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.special import ndtr
p=Path('evidence');rows=list(csv.DictReader((p/'m4c_scaling.csv').open()));groups=defaultdict(list)
for r in rows:groups[float(r['sigma'])].append({k:float(r[k]) for k in ('eps','D_machine','D_analytic')})
summ=json.loads((p/'m4c_summary.json').read_text())
for sig,g in sorted(groups.items()):
 first=g[0];valid=[x for x in g if x['D_machine']>3e-7]; chosen=valid[0] if valid else None
 for typ,mask in [('slope_small',lambda x:x['eps']<=sig/3),('slope_large',lambda x:x['eps']>=3*sig)]:
  use=[r for r in valid if mask(r)];fit=float(np.polyfit(np.log([x['eps'] for x in use]),np.log([x['D_machine'] for x in use]),1)[0]) if len(use)>=2 else None
  target=summ['slopes_machine'][str(sig)][typ]; assert (fit is None and target is None) or abs(fit-target)<1e-12
 print('sigma',sig,'first eps',first['eps'],'D_machine',first['D_machine'],'D_analytic',first['D_analytic'],'first uncensored eps',chosen['eps'] if chosen else None,'density ratio overstatement',(chosen['eps']/first['eps'])**2 if chosen else None,'small slope',summ['slopes_machine'][str(sig)]['slope_small'])
# Smooth gaussian convolution of (t-a)_+ ; symmetric signed events cancel at x=0.
def hingeconv(t,a,s):
 z=(t-a)/s;return (t-a)*ndtr(z)+s*np.exp(-z*z/2)/np.sqrt(2*np.pi)
def D(f,e):return f(e)-2*f(0)+f(-e)
f=lambda t:hingeconv(t,.2,.3)-hingeconv(t,-.2,.3)
for e in [.1,.03,.01]:assert abs(D(f,e))<1e-14
# fixed finite nodes produce a piecewise affine surrogate, hence zero below nearest translated kink.
nodes=[-1.,0.,1.];weights=[.25,.5,.25];a=.15;s=.2; g=lambda t:sum(w*max(t+s*z-a,0) for z,w in zip(nodes,weights));radius=min(abs(a-s*z) for z in nodes)
assert abs(D(g,radius/2))<1e-14
print('symmetric signed events: exact centered second difference zero; finite-node nearest kink radius',radius)
