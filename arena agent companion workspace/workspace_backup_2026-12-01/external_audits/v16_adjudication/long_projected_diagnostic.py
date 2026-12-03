"""Long-horizon penalty regularization; residual and constraint force diagnostics."""
from pathlib import Path
import json,numpy as np
from scipy.integrate import solve_ivp
P=Path(__file__).resolve().parent
s=(P/'independent_ode_check.py').read_text();q={'__file__':str(P/'independent_ode_check.py')};exec(compile(s[:s.find("for name in 'HIJ':")],'rhs','exec'),q);build=q['build'];allout={}
for name in 'HIJ':
 src=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text();src=src[:src.find('print("=" * 78)')];ns={};exec(src,ns);net=ns['network_'+name];f,x0,idx=build(net);sp=net['species'];runs={}
 for eps,method,rtol in [(.001,'BDF',1e-7),(.0001,'BDF',1e-7),(.0001,'Radau',1e-7)]:
  def rhs(t,y):
   x=np.clip(y,0,100);return f(t,x)-(y-x)/eps
  t_eval=[5,10,25,50,100]; sol=solve_ivp(rhs,(0,100),x0,method=method,rtol=rtol,atol=rtol/100,t_eval=t_eval)
  print('\n',name,eps,method,'success',sol.success,'nfev',sol.nfev,'message',sol.message,flush=True)
  if not sol.success:continue
  vals={}
  for j,t in enumerate(t_eval):
   y=sol.y[:,j];x=np.clip(y,0,100);v=f(t,x);proj=v.copy();proj[(x<=1e-10)&(v<0)]=0;proj[(x>=100-1e-10)&(v>0)]=0
   normal=(y-x)/eps; norder=np.argsort(-np.abs(normal))[:3]
   vals[str(t)]={'state':x.tolist(),'projected_residual_inf':float(max(abs(proj))),'f_inf':float(max(abs(v))),'normal_inf':float(max(abs(normal))),'n_upper':int(sum(x>=100-1e-10)),'viability_below_point1':int(sum(x[idx[c]]<.1 for c in net['non_food']))}
   print('t',t,'proj_resid',round(max(abs(proj)),6),'f_inf',round(max(abs(v)),4),'normal_inf',round(max(abs(normal)),4),'upper',sum(x>=100-1e-10),'below_0.1_nonfood',vals[str(t)]['viability_below_point1'],'normal_largest',[(sp[k],round(normal[k],4)) for k in norder],flush=True)
  runs[f'{eps}:{method}']=vals
 if '0.0001:BDF' in runs:
  for key in ['0.001:BDF','0.0001:Radau']:
   if key not in runs:continue
   for t in ['5','10','25','50','100']:
    a=np.array(runs[key][t]['state']);b=np.array(runs['0.0001:BDF'][t]['state']);j=np.argmax(abs(a-b));print('comparison',name,key,'t',t,'maxdiff',abs(a-b)[j],sp[j],flush=True)
 allout[name]=runs
(P/'long_projected_states.json').write_text(json.dumps(allout,indent=2))
