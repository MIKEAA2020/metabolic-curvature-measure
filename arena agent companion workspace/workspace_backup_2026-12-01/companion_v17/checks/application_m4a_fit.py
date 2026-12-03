"""Recompute published M4a log slopes from archived scalar outputs.
This does not rerun flux optimization or recover missing vector states.
"""
import csv, math, collections
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parents[1]/'evidence'
by=collections.defaultdict(list)
with (p/'m4a_scaling.csv').open(newline='') as f:
 for r in csv.DictReader(f): by[(r['g1'],r['g2'])].append(r)
reported={}
with (p/'m4a_pairs.csv').open(newline='') as f:
 for r in csv.DictReader(f): reported[(r['g1'],r['g2'])]=r
slopes=[]; counts=collections.Counter(); errors=[]
for k,rows in by.items():
 vals=[]; allfeas=[]
 for r in rows:
  if r['feasible']!='True': continue
  try: e,c=float(r['eps']),float(r['chi'])
  except ValueError: continue
  if math.isfinite(c): allfeas.append(c)
  if math.isfinite(c) and c>1e-6: vals.append((e,c))
 if len(vals)>=3:
  x,y=np.log(np.array(vals)).T
  slope=float(np.linalg.lstsq(np.column_stack((x,np.ones(len(x)))),y,rcond=None)[0][0]);slopes.append(slope)
  cls=('sublinear' if slope<.7 else 'slope~1' if slope<1.3 else 'slope~1.5' if slope<1.7 else 'slope~2' if slope<2.3 else 'superlinear')
  errors.append(abs(slope-float(reported[k]['slope_chi'])))
 else: cls='zero' if allfeas and all(c<=1e-6 for c in allfeas) else 'insufficient'
 counts[cls]+=1
 if cls!=reported[k]['class_chi']: raise AssertionError((k,cls,reported[k]['class_chi']))
print('pairs:',len(by),'classes:',dict(counts),'fit-count:',len(slopes))
print('slope median:',np.median(slopes),'mean:',np.mean(slopes),'min/max:',min(slopes),max(slopes))
print('max discrepancy from pair summary:',max(errors))
