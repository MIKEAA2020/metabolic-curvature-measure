"""Try to refute numerically pruned branches by exact interval propagation.
A reported solver-infeasible status is NOT itself a certificate.
"""
from pathlib import Path
from fractions import Fraction as F
import importlib.util,json
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1];P=OUT.parent
spec=importlib.util.spec_from_file_location('prop',P/'stoichiometric_propagation/exact_stoichiometric_propagation.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
records=json.loads((OUT/'correlated_branch_results.json').read_text())['logs'];base=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];out=[]
def floor(q):return q.numerator//q.denominator
def ceil(q):return -((-q.numerator)//q.denominator)
for step in sorted({v['step'] for v in records}):
 pair=[v for v in records if v['step']==step];assert len(pair)==2
 for bad in [v for v in pair if v['result']['status']=='solver-infeasible']:
  siblings=[v for v in pair if v is not bad and v['result']['status']=='optimal'];assert len(siblings)==1
  path=siblings[0]['result']['path'].copy();last=path[-1];assert last[0]==bad['branch_index'] and last[2]==bad['point'];path[-1]=[last[0],bad['side'],last[2]]
  rev=bad['direction'];b=base[rev];G=b['grid'];L=b['lower_ticks'].copy();H=b['upper_ticks'].copy();contradiction=None
  for j,side,point in path:
   p=F.from_float(float(point))*G
   if side=='L':H[j]=min(H[j],ceil(p))
   else:L[j]=max(L[j],floor(p))
   if L[j]>H[j]:contradiction={'kind':'split-box','index':j};break
  trace=[]
  if not contradiction:
   for iteration in range(30):
    changes=0
    for rowi,row in enumerate(mod.rows):
     if not row:continue
     lows=[min(c*L[j],c*H[j]) for j,c in row];highs=[max(c*L[j],c*H[j]) for j,c in row];smn=sum(lows,F(0));smx=sum(highs,F(0))
     for k,(j,c) in enumerate(row):
      x=-(smx-highs[k])/c;y=-(smn-lows[k])/c;lo=floor(min(x,y));hi=ceil(max(x,y));oldL,oldH=L[j],H[j]
      if lo>H[j] or hi<L[j]:contradiction={'kind':'row-interval','row':rowi,'index':j,'derived_lower':lo,'derived_upper':hi,'current_lower':L[j],'current_upper':H[j],'iteration':iteration};break
      if lo>L[j]:L[j]=lo;changes+=1
      if hi<H[j]:H[j]=hi;changes+=1
      if oldL!=L[j] or oldH!=H[j]:trace.append([rowi,j,L[j],H[j]])
     if contradiction:break
    if contradiction or not changes:break
  result={'step':step,'order':rev,'path':path,'certified_infeasible':bool(contradiction),'contradiction':contradiction,'trace':trace};out.append(result)
  print('step',step,'order',rev,'path length',len(path),'exact contradiction',bool(contradiction),'updates',len(trace),'row',contradiction,flush=True)
(OUT/'infeasible_branch_candidates.json').write_text(json.dumps({'status':'candidate exact deductions; independent verification required','results':out},indent=2)+'\n')
