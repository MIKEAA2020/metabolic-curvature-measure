"""Re-run selected deposited H/I/J functions without executing their top-level plots.
Original functions and model definitions are executed unchanged from the
source prefix; no manuscript or deposited files are modified.
"""
from pathlib import Path
import csv, numpy as np
p=Path(__file__).resolve().parent
for name,components in [('H',['PYR','AcCoA','ALA']),('I',['PYR','AcCoA','FBP']),('J',['G6P','AcCoA','ASP'])]:
 src=(p/'artifacts'/f'autopoiesis_network_{name}.py').read_text()
 marker='print("=" * 78)'; pos=src.find(marker)
 assert pos>0
 ns={'__name__':'diagnostic_not_main'};exec(compile(src[:pos],f'original_network_{name}.py','exec'),ns)
 network=ns[f'network_{name}']; sim=ns['simulate_network']; recover=ns['simulate_network_recover']
 base=sim(network,T=500);final=base[-1]; rows={r['component']:r for r in csv.DictReader((p/f'network_{name}.csv').open())}
 sp=network['species']; m=max(abs(base[-1][s]-base[-2][s]) for s in sp)
 print(f'\nNETWORK {name}: baseline last-step max norm {m:.8g}; below threshold among nonfood {[s for s in network["non_food"] if final[s]<.1]}')
 print('largest last-step changes:',sorted([(abs(base[-1][s]-base[-2][s]),s,base[-2][s],base[-1][s]) for s in sp],reverse=True)[:3])
 for c in components:
  k=sim(network,knockout_species=c,T=500); rec=recover(network,init=k[250],T=250); r=rows[c]
  print(c,'baseline',final[c], 'archived_baseline',r['baseline_conc'],'ko500',k[-1][c],'archived_ko',r['knockout_conc_final'],'recovery250',rec[-1][c],'archived_recovery',r['recover_conc_final'], 'baseline_vs_default_initial',abs(final[c]-k[0][c]),'tf_before_after',k[250].get('TF'),rec[0].get('TF'),'food_changed_count',sum(k[250][s]!=rec[0][s] for s in network['food']))
  for key,val in [('baseline_conc',final[c]),('knockout_conc_final',k[-1][c]),('recover_conc_final',rec[-1][c])]:
   assert abs(float(r[key])-val)<1e-8,(name,c,key,r[key],val)
