"""Candidate active-set projected equilibria with verification and linearization.
No proof of existence or stability: numerical root and finite-difference only.
"""
from pathlib import Path
import json,numpy as np
from scipy.optimize import root
P=Path(__file__).resolve().parent;s=(P/'independent_ode_check.py').read_text();q={'__file__':str(P/'independent_ode_check.py')};exec(s[:s.find("for name in 'HIJ':")],q);build=q['build'];data=json.loads((P/'long_projected_states.json').read_text());out={}
for name in 'HIJ':
 s=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text();s=s[:s.find('print("=" * 78)')];ns={};exec(s,ns);net=ns['network_'+name];f,x0,idx=build(net);sp=net['species']; x=np.array(data[name]['0.0001:BDF']['100']['state']); upper=np.where(x>=100-1e-8)[0]; lower=np.where(x<=1e-10)[0]; fixed=set(upper)|set(lower);free=np.array([i for i in range(len(x)) if i not in fixed]);x[upper]=100;x[lower]=0
 def fun(v):
  z=x.copy();z[free]=v;return f(0,z)[free]
 sol=root(fun,x[free],method='hybr',options={'xtol':1e-10,'maxfev':10000});z=x.copy();z[free]=sol.x;v=f(0,z)
 natural=z-np.clip(z+v,0,100);bound_violation=max(0.,-min(z),max(z)-100)
 print('\n',name,'root_success',sol.success,'msg',sol.message,'nfev',sol.nfev,'fixed_upper',len(upper),'free',len(free),'bound_violation',bound_violation,'max_free_res',max(abs(v[free])),'natural_res',max(abs(natural)),'min_upper_force',min(v[upper]) if len(upper) else None,'below_0.1',[(a,round(z[idx[a]],9)) for a in net['non_food'] if z[idx[a]]<.1],flush=True)
 # Finite-difference free-block eigenvalues: local active-face only; meaningful only if complementarity valid.
 if bound_violation < 1e-6 and max(abs(natural))<1e-5:
  m=len(free);jac=np.empty((m,m));
  for j,i in enumerate(free):
   h=1e-6*max(1.,abs(z[i]));zp=z.copy();zm=z.copy();zp[i]+=h;zm[i]-=h;jac[:,j]=(f(0,zp)[free]-f(0,zm)[free])/(2*h)
  eig=np.linalg.eigvals(jac);print('free_block spectral_abscissa',max(eig.real),'smallest cap force',min(v[upper]), 'upper species',[sp[k] for k in upper],flush=True)
 out[name]={'state':z.tolist(),'species':sp,'upper':[sp[k] for k in upper], 'success':bool(sol.success),'natural_res':float(max(abs(natural))), 'bound_violation':float(bound_violation)}
(P/'active_equilibrium_candidates.json').write_text(json.dumps(out,indent=2))
