"""Refine original projected Euler at equal physical horizon and measure projection corrections.
In-memory source instrumentation only; checkpoint and totals, not full trajectories.
"""
from pathlib import Path
import numpy as np,json
P=Path(__file__).resolve().parent
all_out={}
for name in 'HIJ':
 source=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text();source=source[:source.find('print("=" * 78)')]
 netout={}
 for h in [.00125,.000625,.0003125]:
  code=source.replace('    dt = 0.05',f'    dt = {h!r}')
  code=code.replace('            x[s] = max(0.0, min(max_conc, x[s] + dt * dx[s]))', '''            raw = x[s] + dt * dx[s]
            value = max(0.0, min(max_conc, raw))
            if raw > max_conc:
                _proj_upper[s] = _proj_upper.get(s, 0.) + raw - value
                _proj_upper_events[s] = _proj_upper_events.get(s, 0) + 1
            elif raw < 0:
                _proj_lower[s] = _proj_lower.get(s, 0.) + value - raw
                _proj_lower_events[s] = _proj_lower_events.get(s, 0) + 1
            x[s] = value''')
  code=code.replace('        trajectory.append({s: x[s] for s in sp})', '        trajectory[:] = [{s: x[s] for s in sp}]')
  ns={'__name__':'proj_refine','_proj_upper':{},'_proj_lower':{},'_proj_upper_events':{},'_proj_lower_events':{}}
  exec(compile(code,name,'exec'),ns);net=ns['network_'+name]
  x=ns['simulate_network'](net,T=round(25/h))[-1]
  netout[str(h)]=[x[s] for s in net['species']]
  u=ns['_proj_upper'];l=ns['_proj_lower'];ue=ns['_proj_upper_events'];le=ns['_proj_lower_events']
  print(name,'h',h,'selected', {s:round(x[s],6) for s in ('PYR','AcCoA','ASP','GLU')}, 'upper_total',round(sum(u.values()),5),'lower_total',round(sum(l.values()),5),'upper_top',sorted(u.items(),key=lambda z:-z[1])[:3], 'lower_top',sorted(l.items(),key=lambda z:-z[1])[:3], 'upper_events',sum(ue.values()),'lower_events',sum(le.values()),flush=True)
 reference=np.array(netout[str(.0003125)])
 for h in [.00125,.000625]:
  other=np.array(netout[str(h)]);j=np.argmax(abs(other-reference)); print(name,'max diff vs finest',h,float(abs(other-reference)[j]),net['species'][j],flush=True)
 all_out[name]={'species':net['species'],'states':netout}
(P/'projected_refinement_states.json').write_text(json.dumps(all_out,indent=2))
