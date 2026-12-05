from pathlib import Path
import numpy as np,json
p=Path(__file__).resolve().parent; refs=json.loads((p/'relaxed_projected_states.json').read_text())
for name in 'HIJ':
 s=(p/'artifacts'/f'autopoiesis_network_{name}.py').read_text();s=s[:s.find('print("=" * 78)')];
 for h in [.0003125,.0001,.00005]:
  src=s.replace('    dt = 0.05',f'    dt = {h!r}').replace('        trajectory.append({s: x[s] for s in sp})', '        trajectory[:] = [{s: x[s] for s in sp}]')
  ns={};exec(src,ns);net=ns['network_'+name];steps=round(5/h);x=ns['simulate_network'](net,T=steps)[-1];arr=np.array([x[z] for z in net['species']]);ref=np.array(refs[name]['endpoints']['0.0001:BDF']);diff=abs(arr-ref);j=np.argmax(diff)
  print(name,'h',h,'t',steps*h,'maxdiff to eps1e-4 BDF clipped endpoint',diff[j],net['species'][j], 'AcCoA',x['AcCoA'],'ASP',x['ASP'],flush=True)
