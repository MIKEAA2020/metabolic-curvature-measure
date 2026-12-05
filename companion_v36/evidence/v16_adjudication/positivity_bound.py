"""Explicit componentwise sufficient bound for positivity of unprojected Euler step on [0,100]^d."""
from pathlib import Path
for name in 'HIJ':
 s=Path('artifacts',f'autopoiesis_network_{name}.py').read_text(); s=s[:s.find('print("=" * 78)')];ns={};exec(s,ns);net=ns['network_'+name]
 K={x:.05+(1. if x in net['food'] else 0.) for x in net['species']}
 for r in net['reactions']:
  kind=r['kind'];k={'constitutive':.3,'synthesis':2.,'autocatalytic':1.}.get(kind,.8)
  if kind!='constitutive':k=r.get('k_cat_override',k)
  amp=k*(1 if kind=='constitutive' else 100)/.1
  for x,d in r['stoich'].items():
   if d<0:K[x]+=abs(d)*amp
 worst=max(K,key=K.get)
 print(name,'max_K',K[worst],'species',worst,'sufficient_dt_at_most',1/K[worst], 'specific',[(s,round(K[s],3)) for s in ['ATP','NH3','alphaKG','ASP']])
