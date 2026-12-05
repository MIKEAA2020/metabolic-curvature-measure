"""Repeat deposited H/I/J phase-I rows with original simulator functions."""
from pathlib import Path
import csv,math
P=Path(__file__).resolve().parent
for name in 'HIJ':
 src=(P/'artifacts'/f'autopoiesis_network_{name}.py').read_text(); pos=src.find('print("=" * 78)');assert pos>0
 ns={'__name__':'phase1_diagnostic'};exec(compile(src[:pos],f'network_{name}_source.py','exec'),ns)
 net=ns['network_'+name];records,baseline=ns['closure_test'](net,'check',T=500)
 old={r['component']:r for r in csv.DictReader((P/f'network_{name}.csv').open())}
 fields=['baseline_conc','knockout_conc_final','knockout_min','recover_conc_final']; maxerr={x:0. for x in fields}; flag_errors=0
 for r in records:
  oldr=old[r['component']]
  for x in fields:maxerr[x]=max(maxerr[x],abs(float(oldr[x])-r[x]))
  for x in ['knockout_success','recover_success','causally_internal','verdict']:
   if str(r[x])!=oldr[x]:flag_errors+=1
 print(name,'n',len(records),'max_abs_error',maxerr,'flag_mismatches',flag_errors,flush=True)
