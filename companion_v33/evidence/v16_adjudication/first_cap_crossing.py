from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
src=Path('independent_ode_check.py').read_text();module=src[:src.find("for name in 'HIJ':")];ns={'__file__':'independent_ode_check.py'};exec(compile(module,'rhs_module','exec'),ns)
for n in 'HIJ':
 p=Path('artifacts')/f'autopoiesis_network_{n}.py';s=p.read_text();s=s[:s.find('print("=" * 78)')];q={};exec(s,q);net=q['network_'+n];rhs,x0,idx=ns['build'](net)
 def evt(t,x):return 100-np.max(x)
 evt.terminal=True;evt.direction=-1
 sol=solve_ivp(rhs,(0,25),x0,method='BDF',rtol=1e-8,atol=1e-10,events=evt)
 x=sol.y[:,-1]; print(n,'first t',sol.t[-1],'coordinate',net['species'][np.argmax(x)],'concentration',max(x),'success',sol.success)
