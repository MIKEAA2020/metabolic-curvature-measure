from pathlib import Path
import json, numpy as np
p=Path('evidence/v16_adjudication').resolve(); s=(p/'independent_ode_check.py').read_text(); ns={'__file__':str(p/'independent_ode_check.py')}; exec(s[:s.find("for name in 'HIJ':")],ns); build=ns['build']; data=json.loads((p/'late_equilibrium_candidates.json').read_text())
for n in 'HIJ':
 s=(p/'artifacts'/f'autopoiesis_network_{n}.py').read_text(); ns={};exec(s[:s.find('print("=" * 78)')],ns); net=ns['network_'+n];f,_,idx=build(net);x=np.array(data[n]['state']);v=f(0,x);res=np.max(np.abs(x-np.clip(x+v,0,100)));upper=np.array([idx[a] for a in data[n]['upper']]);below=sum(x[idx[a]]<.1 for a in net['non_food']);print(n,'natural',res,'raw rate norm',max(abs(v)),'active',len(upper),'min cap force',min(v[upper]),'nonfood below .1',below);assert res<1e-9 and min(v[upper])>0 and below=={'H':7,'I':7,'J':9}[n]
# Residual fails to imply a universal linear distance bound: -x^3 on [-1,1].
for x in [1e-1,1e-2,1e-3]:
 r=abs(x-np.clip(x-x**3,-1,1));print('cubic',x,'residual',r,'distance/residual',x/r)
# For anti-monotone f(x)=-2x and C=[-1,1], alpha=.2, bound constant 1/(1-q).
m=L=2.;a=.2;q=np.sqrt(1-2*a*m+a*a*L*L)
for x in np.linspace(-1,1,101):
 r=abs(x-np.clip(x-a*2*x,-1,1));assert abs(x)<=r/(1-q)+1e-12
print('strong-monotone check q',q)
