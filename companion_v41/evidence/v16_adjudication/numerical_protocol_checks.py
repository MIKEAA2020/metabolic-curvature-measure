"""Independent diagnostic: source-derived Euler update at fixed physical horizon.
Only dt literal is changed; source files are not modified. Also inspect all
recovery-start state overrides under the archived protocol.
"""
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent
for name in 'HIJ':
 src=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text();src=src[:src.find('print("=" * 78)')]
 namespaces={}
 for dt in [0.05,0.01,0.005,0.0025,0.00125]:
  code=src.replace('    dt = 0.05',f'    dt = {dt!r}')
  ns={'__name__':'numerical_diagnostic'};exec(compile(code,f'{name}_dt{dt}','exec'),ns); namespaces[dt]=ns
 network=namespaces[.05][f'network_{name}']; species=network['species']; out={}
 print('\nNETWORK',name,flush=True)
 for dt,ns in namespaces.items():
  tr=ns['simulate_network'](network,T=round(25/dt)); x=np.array([tr[-1][s] for s in species]);prev=np.array([tr[-2][s] for s in species]);out[dt]=x
  print('dt',dt,'endpoint_species', {s:round(tr[-1][s],7) for s in ['PYR','AcCoA','ASP']},'laststep_max',round(max(abs(x-prev)),8),'zeros',sum(x==0),'at_cap',sum(x==100),flush=True)
 for dt,x in out.items():print('endpoint max norm vs dt .00125',dt,round(max(abs(x-out[.00125])),8),flush=True)
 ns=namespaces[.05]; foodcounts=[]; atp=[];tf=[]
 for c in network['non_food']:
  k=ns['simulate_network'](network,knockout_species=c,T=250); a=k[-1];r=ns['simulate_network_recover'](network,init=a,T=0)[0]
  foodcounts.append(sum(a[s]!=r[s] for s in network['food']))
  if a.get('ATP')!=r.get('ATP'):atp.append((c,round(a['ATP'],6),r['ATP']))
  if a.get('TF')!=r.get('TF'):tf.append((c,round(a['TF'],6),r['TF']))
 print('reset tally food changed range, number',min(foodcounts),max(foodcounts),sum(n>0 for n in foodcounts),'/',len(foodcounts),'ATP',atp,'TF',tf,flush=True)
