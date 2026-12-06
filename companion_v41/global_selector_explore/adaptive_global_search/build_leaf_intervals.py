"""Exact branchwise row propagation for the numerical tree's remaining leaves.
Independent verifier must check initial boxes, branch coverage and row traces.
"""
from pathlib import Path
from fractions import Fraction as F
import importlib.util,json,time
OUT=Path(__file__).resolve().parent;P=OUT.parent
spec=importlib.util.spec_from_file_location('prop',P/'stoichiometric_propagation/exact_stoichiometric_propagation.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
base=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];leaves=json.loads((OUT/'correlated_branch_leaves.json').read_text());out=[]
def floor(q):return q.numerator//q.denominator
def ceil(q):return -((-q.numerator)//q.denominator)
for number,leaf in enumerate(leaves):
 rev=leaf['order'];b=base[rev];G=b['grid'];L=b['lower_ticks'].copy();H=b['upper_ticks'].copy()
 for j,side,point in leaf['path']:
  p=F.from_float(float(point))*G
  if side=='L':H[j]=min(H[j],ceil(p))
  else:L[j]=max(L[j],floor(p))
 assert all(l<=u for l,u in zip(L,H));initialL=L.copy();initialH=H.copy();trace=[];updates=[]
 for step in range(25):
  changes=0
  for rowi,row in enumerate(mod.rows):
   if not row:continue
   lo=[min(c*L[j],c*H[j]) for j,c in row];hi=[max(c*L[j],c*H[j]) for j,c in row];slo=sum(lo,F(0));shi=sum(hi,F(0))
   for k,(j,c) in enumerate(row):
    x=-(shi-hi[k])/c;y=-(slo-lo[k])/c;low=floor(min(x,y));up=ceil(max(x,y));oldL=L[j];oldH=H[j]
    if low>L[j]:L[j]=low;changes+=1
    if up<H[j]:H[j]=up;changes+=1
    assert L[j]<=H[j],(number,step,rowi,j)
    if oldL!=L[j] or oldH!=H[j]:trace.append([rowi,j,L[j],H[j]])
  updates.append(changes)
  if not changes:break
 out.append({'number':number,'order':rev,'path':leaf['path'],'grid':G,'initial_lower_ticks':initialL,'initial_upper_ticks':initialH,'lower_ticks':L,'upper_ticks':H,'trace':trace,'iteration_updates':updates})
 print('leaf',number,'order',rev,'path length',len(leaf['path']),'deductions',len(trace),'passes',len(updates),flush=True)
(OUT/'leaf_exact_intervals.json').write_text(json.dumps({'status':'exact candidate traces; independent replay required','leaves':out},indent=2)+'\n')
