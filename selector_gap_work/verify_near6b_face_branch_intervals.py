"""Independently verify exact binary coverage, optimal-face branches and pruning."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess,sys
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');subprocess.run([sys.executable,str(W/'verify_near6_face_intervals.py')],check=True,stdout=subprocess.DEVNULL)
s=(ROOT/'selected_repair/verify_selected_exact.py').read_text().split('\nx0=getflux')[0];n={'__file__':str(ROOT/'selected_repair/verify_selected_exact.py')};exec(compile(s,'independent_ast','exec'),n);ids,mets,rx=[n[k] for k in ('ids','mets','rx')];mi={v:i for i,v in enumerate(mets)};rows=[{} for _ in mets]
for j,r in enumerate(rx):
 for m,c in r['metabolites'].items():
  if c:rows[mi[m]][j]=F(c)
base=json.loads((W/'near6_face_propagated_intervals.json').read_text())['results'];logs=json.loads((W/'near6b_face_branch_results.json').read_text())['logs'];leaves=json.loads((W/'near6b_face_branch_intervals.json').read_text())['leaves'];states=[{():True},{():True}]
for step in sorted({x['step'] for x in logs}):
 pair=[x for x in logs if x['step']==step];assert len(pair)==2 and pair[0]['direction']==pair[1]['direction'];rev=pair[0]['direction'];assert {x['side'] for x in pair}=={'L','R'};assert pair[0]['branch_index']==pair[1]['branch_index'] and F.from_float(float(pair[0]['point']))==F.from_float(float(pair[1]['point']));good=[x for x in pair if x['result']['status']=='optimal'];assert good;parent=tuple(tuple(t) for t in good[0]['result']['path'][:-1]);assert parent in states[rev];del states[rev][parent]
 for z in pair:states[rev][parent+((z['branch_index'],z['side'],z['point']),)]=True
assert len(leaves)==13
def floor(q):return q.numerator//q.denominator
def ceil(q):return -((-q.numerator)//q.denominator)
pruned=0
for rec in leaves:
 rev=rec['order'];path=tuple(tuple(t) for t in rec['path']);assert path in states[rev];del states[rev][path];G=rec['grid'];assert G==10**8;L=base[rev]['lower_ticks'].copy();H=base[rev]['upper_ticks'].copy()
 for j,side,p in path:
  q=F.from_float(float(p))*G
  if side=='L':H[j]=min(H[j],ceil(q))
  else:assert side=='R';L[j]=max(L[j],floor(q))
 assert L==rec['initial_lower_ticks'] and H==rec['initial_upper_ticks'] and all(l<=u for l,u in zip(L,H))
 for ri,j,lnew,unew in rec['trace']:
  row=rows[ri];assert j in row and L[j]<=lnew<=unew<=H[j];c=row[j];mn=F(0);mx=F(0)
  for k,coef in row.items():
   if k!=j:mn+=min(coef*L[k],coef*H[k]);mx+=max(coef*L[k],coef*H[k])
  lo=min(-mn/c,-mx/c);hi=max(-mn/c,-mx/c)
  if lnew>L[j]:assert F(lnew)<=lo
  if unew<H[j]:assert F(unew)>=hi
  L[j]=lnew;H[j]=unew
 assert L==rec['lower_ticks'] and H==rec['upper_ticks']
 c=rec['contradiction']
 if c:
  assert c['kind']=='row';row=rows[c['row']];j=c['j'];coef=row[j];mn=F(0);mx=F(0)
  for k,v in row.items():
   if k!=j:mn+=min(v*L[k],v*H[k]);mx+=max(v*L[k],v*H[k])
  lo=min(-mn/coef,-mx/coef);hi=max(-mn/coef,-mx/coef);lb=max(L[j],floor(lo));ub=min(H[j],ceil(hi));assert lb==c['new_lower'] and ub==c['new_upper'] and lb>ub;pruned+=1
 print('PASS leaf',rec['number'],'order',rev,'pruned',bool(c),'deductions',len(rec['trace']),flush=True)
assert not states[0] and not states[1] and pruned==1
print('PASS exact 11-split coverage, twelve surviving boxes and one rational row-contradiction pruning.')
