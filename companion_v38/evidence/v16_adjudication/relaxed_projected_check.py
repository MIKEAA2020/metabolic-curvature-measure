"""Independent stiff penalized approximation to the box normal-cone dynamics.
Penalty eps relaxes normal constraint; not exact PDS. BDF/Radau with dense sample.
"""
from pathlib import Path
import numpy as np,json
from scipy.integrate import solve_ivp
P=Path(__file__).resolve().parent
s=(P/'independent_ode_check.py').read_text();env={'__file__':str(P/'independent_ode_check.py')};exec(compile(s[:s.find("for name in 'HIJ':")],'rhs','exec'),env);build=env['build']
results={}
for name in 'HIJ':
 src=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text();src=src[:src.find('print("=" * 78)')];ns={};exec(src,ns);net=ns['network_'+name];f,x0,idx=build(net); sp=net['species'];d=len(sp)
 # Independently verify f against original source update at multiple random interior points.
 h=1e-8; code=src.replace('    dt = 0.05',f'    dt = {h!r}');ns2={};exec(code,ns2)
 rng=np.random.default_rng(481);errors=[]
 for _ in range(4):
  x=rng.uniform(1,50,d);initial=dict(zip(sp,x));step=ns2['simulate_network'](net,T=1,init_concs=initial)[-1];slope=(np.array([step[a] for a in sp])-x)/h;errors.append(max(abs(slope-f(0,x))))
 print('\n',name,'RHS random slope max discrepancy',max(errors),flush=True)
 out={};
 for eps,method,rtol,atol in [(0.01,'BDF',1e-7,1e-9),(.001,'BDF',1e-7,1e-9),(.0001,'BDF',1e-7,1e-9),(.0001,'Radau',1e-7,1e-9)]:
  def rhs(t,y):
   p=np.clip(y,0,100);return f(t,p)-(y-p)/eps
  sol=solve_ivp(rhs,[0,5],x0,method=method,rtol=rtol,atol=atol,t_eval=np.linspace(0,5,501))
  y=sol.y[:,-1];x=np.clip(y,0,100); violation=np.maximum(np.maximum(-sol.y,sol.y-100),0)
  key=f'{eps}:{method}';out[key]=x
  print('eps',eps,method,'success',sol.success,'nfev',sol.nfev,'samples max box violation',np.max(violation),'endpoint', {a:round(x[idx[a]],7) for a in ('GLU','PYR','AcCoA','ASP')},flush=True)
 for key in ['0.01:BDF','0.001:BDF','0.0001:Radau']:
  delta=abs(out[key]-out['0.0001:BDF']);j=np.argmax(delta);print(name,key,'vs .0001 BDF maxdiff',delta[j],sp[j],flush=True)
 results[name]={'species':sp,'endpoints':{k:v.tolist() for k,v in out.items()}}
(P/'relaxed_projected_states.json').write_text(json.dumps(results,indent=2))
