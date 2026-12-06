from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
P=Path(__file__).resolve().parent;s=(P/'independent_ode_check.py').read_text();q={'__file__':str(P/'independent_ode_check.py')};exec(s[:s.find("for name in 'HIJ':")],q);build=q['build']
for n in 'HIJ':
 s=(P/'artifacts'/f'autopoiesis_network_{n}.py').read_text();s=s[:s.find('print("=" * 78)')];ns={};exec(s,ns);net=ns['network_'+n];f,x,idx=build(net)
 for cap in [50.,100.,200.]:
  eps=.0001
  def rhs(t,y):
   p=np.clip(y,0,cap);return f(t,p)-(y-p)/eps
  sol=solve_ivp(rhs,(0,100),x,method='BDF',rtol=1e-7,atol=1e-9,t_eval=[25,100]);print(n,'cap',cap,'success',sol.success,'nfev',sol.nfev,flush=True)
  if not sol.success:continue
  for t,y in zip([25,100],sol.y.T):
   z=np.clip(y,0,cap);v=f(t,z);v[(z<=1e-10)&(v<0)]=0;v[(z>=cap-1e-10)&(v>0)]=0
   print('t',t,'PYR/AcCoA/ASP/GLU',[round(z[idx[a]],6) for a in ['PYR','AcCoA','ASP','GLU']],'projected_resid_inf',round(max(abs(v)),7),'n_nonfood_below_.1',sum(z[idx[a]]<.1 for a in net['non_food']),'upper_count',sum(z>=cap-1e-10),flush=True)
