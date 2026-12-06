"""Independently verify coverage, pruning and exact leaf interval traces."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess,sys
OUT=Path(__file__).resolve().parent;P=OUT.parent;ROOT=P.parent
for n in ('verify_branch_pruning.py','verify_branch_farkas.py'):subprocess.run([sys.executable,str(OUT/n)],check=True,stdout=subprocess.DEVNULL)
s=(ROOT/'optimality_certificates/verify_certificates.py').read_text().split('\nstats=[];computed=')[0];N={'__file__':str(ROOT/'optimality_certificates/verify_certificates.py')};exec(compile(s,'independent_model','exec'),N)
ids,mets,cols=[N[k] for k in ('ids','mets','column')];mi={m:i for i,m in enumerate(mets)};rows=[{} for _ in mets]
for j,col in enumerate(cols):
 for met,c in col:
  if c:rows[mi[met]][j]=c
base=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];logs=json.loads((OUT/'correlated_branch_results.json').read_text())['logs'];candidate=json.loads((OUT/'infeasible_branch_candidates.json').read_text())['results'];leaves=json.loads((OUT/'leaf_exact_intervals.json').read_text())['leaves'];certified={*json.loads((OUT/'verified_pruning_summary.json').read_text())['certified_infeasible_steps'],*[x['step'] for x in json.loads((OUT/'verified_branch_farkas_summary.json').read_text())['certified']]};assert certified=={0,6,8,9,13,17};states=[{():True},{():True}]
for step in sorted({x['step'] for x in logs}):
 pair=[x for x in logs if x['step']==step];assert len(pair)==2 and pair[0]['direction']==pair[1]['direction'];rev=pair[0]['direction'];assert {x['side'] for x in pair}=={'L','R'};assert pair[0]['branch_index']==pair[1]['branch_index'] and F.from_float(float(pair[0]['point']))==F.from_float(float(pair[1]['point']));good=[x for x in pair if x['result']['status']=='optimal'];assert good;path=good[0]['result']['path'];parent=tuple(tuple(t) for t in path[:-1]);assert parent in states[rev];del states[rev][parent]
 for x in pair:
  if x['result']['status']=='optimal':
   child=tuple(tuple(t) for t in x['result']['path']);assert child[:-1]==parent and child[-1][0]==x['branch_index'] and child[-1][1]==x['side'] and F.from_float(float(child[-1][2]))==F.from_float(float(x['point']));states[rev][child]=True
  else:
   assert x['result']['status']=='solver-infeasible' and step in certified
   rec=next(r for r in candidate if r['step']==step);assert rec['order']==rev;path2=tuple(tuple(t) for t in rec['path']);assert path2[:-1]==parent and path2[-1][0]==x['branch_index'] and path2[-1][1]==x['side'] and F.from_float(float(path2[-1][2]))==F.from_float(float(x['point']))
assert len(states[0])==5 and len(states[1])==11 and len(leaves)==16
for rec in leaves:
 rev=rec['order'];path=tuple(tuple(x) for x in rec['path']);assert path in states[rev];del states[rev][path];G=rec['grid'];assert G==10**8;L=base[rev]['lower_ticks'].copy();H=base[rev]['upper_ticks'].copy()
 for j,side,p in path:
  q=F.from_float(float(p))*G
  if side=='L':H[j]=min(H[j],-((-q.numerator)//q.denominator))
  else:L[j]=max(L[j],q.numerator//q.denominator)
 assert L==rec['initial_lower_ticks'] and H==rec['initial_upper_ticks'] and all(l<=u for l,u in zip(L,H))
 for rownum,j,lnew,unew in rec['trace']:
  row=rows[rownum];assert j in row and L[j]<=lnew<=unew<=H[j];c=row[j];mn=F(0);mx=F(0)
  for k,coef in row.items():
   if k!=j:mn+=min(coef*L[k],coef*H[k]);mx+=max(coef*L[k],coef*H[k])
  low=min(-mn/c,-mx/c);high=max(-mn/c,-mx/c)
  if lnew>L[j]:assert F(lnew)<=low
  if unew<H[j]:assert F(unew)>=high
  L[j]=lnew;H[j]=unew
 assert L==rec['lower_ticks'] and H==rec['upper_ticks'];print('PASS leaf',rec['number'],'order',rev,'trace updates',len(rec['trace']),flush=True)
assert not states[0] and not states[1]
print('PASS exact binary branch coverage, six pruned-branch infeasibility certificates, and all 16 leaf boxes; no leaf readout bound certified here.')
