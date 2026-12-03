from pathlib import Path
import numpy as np,json
from scipy.integrate import solve_ivp
from scipy.optimize import root
P=Path(__file__).resolve().parent;s=(P/'independent_ode_check.py').read_text();q={'__file__':str(P/'independent_ode_check.py')};exec(s[:s.find("for name in 'HIJ':")],q);build=q['build'];saved={}
for n in 'HIJ':
 s=(P/'artifacts'/f'autopoiesis_network_{n}.py').read_text();s=s[:s.find('print("=" * 78)')];ns={};exec(s,ns);net=ns['network_'+n];f,x0,idx=build(net);sp=net['species'];eps=.0001
 def rhs(t,y):
  x=np.clip(y,0,100);return f(t,x)-(y-x)/eps
 sol=solve_ivp(rhs,(0,1000),x0,method='BDF',rtol=1e-8,atol=1e-10,t_eval=[100,250,500,1000]);print('\n',n,'integration',sol.success,sol.message,'nfev',sol.nfev,flush=True)
 if not sol.success:continue
 for t,y in zip(sol.t,sol.y.T):
  x=np.clip(y,0,100);v=f(t,x);nat=x-np.clip(x+v,0,100); print('t',t,'natural_res',max(abs(nat)),'at_cap',sum(x>=100-1e-8),'below.1',sum(x[idx[c]]<.1 for c in net['non_food']),flush=True)
 x=np.clip(sol.y[:,-1],0,100);upper=np.where(x>=100-1e-8)[0];lower=np.where(x<=1e-10)[0];free=np.array([i for i in range(len(x)) if i not in set(upper)|set(lower)]);x[upper]=100;x[lower]=0
 def fun(v):
  z=x.copy();z[free]=v;return f(0,z)[free]
 r=root(fun,x[free],method='hybr',options={'xtol':1e-10,'maxfev':10000});z=x.copy();z[free]=r.x;v=f(0,z);natural=z-np.clip(z+v,0,100);violation=max(0.,-min(z),max(z)-100)
 print('root',r.success,'nfev',r.nfev,'bound_violation',violation,'natural_res',max(abs(natural)),'free_res',max(abs(v[free])),'min_cap_force',min(v[upper]),'upper',len(upper),'below .1',[(a,round(z[idx[a]],9)) for a in net['non_food'] if z[idx[a]]<.1],flush=True)
 if violation<1e-7 and max(abs(natural))<1e-6:
  jac=np.empty((len(free),len(free)))
  for j,i in enumerate(free):
   h=1e-6*max(1,abs(z[i]));a=z.copy();b=z.copy();a[i]+=h;b[i]-=h;jac[:,j]=(f(0,a)[free]-f(0,b)[free])/(2*h)
  print('free face spectral abscissa',max(np.linalg.eigvals(jac).real),'capforce',min(v[upper]),flush=True)
 saved[n]={'species':sp,'state':z.tolist(),'upper':[sp[k] for k in upper], 'natural_res':float(max(abs(natural))),'bounds_error':float(violation),'root_success':bool(r.success)}
(P/'late_equilibrium_candidates.json').write_text(json.dumps(saved,indent=2))
