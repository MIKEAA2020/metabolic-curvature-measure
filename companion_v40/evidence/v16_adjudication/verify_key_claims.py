"""Independent finite examples underlying the v16 audit; no manuscript edits."""
import numpy as np
from collections import Counter
import csv
from pathlib import Path
p=Path(__file__).resolve().parent
J=np.array([[1.,0.]]); W=np.diag([.5,.5]);v=(W@J.T@np.linalg.inv(J@W@J.T)).ravel()
print('simplex KKT paper=',v,'sum=',v.sum(),'tangent solution=[1,-1]')
for nu in (.1,.002):
 print('nu',nu,'area/linear standard deviations coincide at a=',nu/5)
for x in (-.1,0.,.1):
 # Clarke right support for E=max(0,x), at fixed direction +1.
 print('E=max(0,x), x=',x,'Clarke support v=1=', 0 if x<0 else 1)
for n in 'HIJ':
 rows=list(csv.DictReader((p/f'network_{n}.csv').open()))
 a=next(r for r in rows if r['component']=='AcCoA')
 lows=[r['component'] for r in rows if float(r['baseline_conc'])<.1]
 print(n,'AcCoA endpoint',a['recover_conc_final'],'verdict',a['verdict'],'baseline<threshold',lows)
