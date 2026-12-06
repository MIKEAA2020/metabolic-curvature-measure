"""Independent stoichiometric vector RHS and adaptive integration of H/I/J.
Source used only as data definitions. Unclipped ODE, not a projected system.
"""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
P=Path(__file__).resolve().parent

def build(net):
 sp=net['species'];idx={s:i for i,s in enumerate(sp)};rx=net['reactions']; S=np.zeros((len(sp),len(rx))); subs=[];cat=[];ks=[]
 for j,r in enumerate(rx):
  for s,d in r['stoich'].items():S[idx[s],j]=d
  subs.append(np.array([idx[s] for s,d in r['stoich'].items() if d<0],dtype=int))
  cat.append(idx[r['catalyst']] if r['catalyst'] is not None else -1)
  kind=r['kind']; k={'constitutive':.3,'synthesis':2.,'autocatalytic':1.}.get(kind,.8)
  if kind!='constitutive':k=r.get('k_cat_override',k)
  ks.append(k)
 food=np.array([idx[s] for s in net['food']],dtype=int);cat=np.array(cat);ks=np.array(ks); const=cat<0
 # Use source kind, not catalyst absence, to identify constitutive reactions.
 const=np.array([r['kind']=='constitutive' for r in rx]); nonconst=~const
 def rhs(t,x):
  # Source gives zero rate whenever any substrate or required catalyst is <=0.
  rates=ks.copy();rates[nonconst]*=np.maximum(0,x[cat[nonconst]])
  for j,ii in enumerate(subs):
   if len(ii):
    vals=x[ii];rates[j]*=np.prod(np.where(vals>0,vals/(.1+np.maximum(vals,0)),0.))
  dx=S@rates-.05*x;dx[food]+=(10-x[food]);return dx
 x=np.full(len(sp),.1);x[food]=10
 return rhs,x,idx

for name in 'HIJ':
 src=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text();src=src[:src.find('print("=" * 78)')];ns={'__name__':'ode_diagnostic'};exec(compile(src,name,'exec'),ns); net=ns['network_'+name];rhs,x0,idx=build(net)
 # Validate RHS at an interior point via a single source Euler step, before clipping.
 x0dict=dict(zip(net['species'],x0));h=1e-7
 code=src.replace('    dt = 0.05',f'    dt = {h}')
 n2={'__name__':'rhs_crosscheck'};exec(compile(code,name,'exec'),n2)
 step=n2['simulate_network'](net,T=1,init_concs=x0dict)[-1]
 slope=(np.array([step[s] for s in net['species']])-x0)/h
 print('\nNETWORK',name,'rhs initial slope maxerror',np.max(np.abs(slope-rhs(0,x0))),flush=True)
 sols=[]
 for method,rtol,atol in [('BDF',1e-6,1e-8),('BDF',1e-8,1e-10),('Radau',1e-7,1e-9)]:
  sol=solve_ivp(rhs,[0,25],x0,method=method,rtol=rtol,atol=atol)
  x=sol.y[:,-1];res=np.max(abs(rhs(25,x)));sols.append(x)
  print(method,rtol,'success',sol.success,'nfev',sol.nfev,'t',sol.t[-1],'min',x.min(),'max',x.max(),'negative_count',sum(x < -1e-7),'above100',sum(x>100),'rhs_inf',res,'PYR/AcCoA/ASP',[round(x[idx[s]],8) for s in ('PYR','AcCoA','ASP')],flush=True)
 print('BDF tolerance endpoint maxdiff',max(abs(sols[0]-sols[1])),'Radau vs BDF tight maxdiff',max(abs(sols[2]-sols[1])),flush=True)
