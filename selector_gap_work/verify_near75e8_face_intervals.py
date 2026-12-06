"""Independently replay first-optimal-face restrictions and exact row deductions."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess,sys
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');P=ROOT/'global_selector_explore'
for p in [W/'verify_exact_first_stage_optima.py',P/'stoichiometric_propagation/verify_propagation_trace.py']:subprocess.run([sys.executable,str(p)],check=True,stdout=subprocess.DEVNULL)
s=(ROOT/'selected_repair/verify_selected_exact.py').read_text().split('\nx0=getflux')[0];n={'__file__':str(ROOT/'selected_repair/verify_selected_exact.py')};exec(compile(s,'independent_ast','exec'),n);ids,mets,rx,wt,getflux,bounds=[n[k] for k in ('ids','mets','rx','wt','getflux','bounds')];a=getflux(wt['nonzero_fluxes']);mi={v:i for i,v in enumerate(mets)};rows=[{} for _ in mets]
for j,r in enumerate(rx):
 for m,c in r['metabolites'].items():
  if c:rows[mi[m]][j]=F(c)
base=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];eta=F(3,4*10**6);records=json.loads((W/'near75e8_face_propagated_intervals.json').read_text())['results'];cert=json.loads((W/'exact_optimality_rref_search.json').read_text())
def floor(q):return q.numerator//q.denominator
def ceil(q):return -((-q.numerator)//q.denominator)
for rev,rec in enumerate(records):
 assert rec['order']==rev;G=rec['grid'];assert G==10**8;L=base[rev]['lower_ticks'].copy();H=base[rev]['upper_ticks'].copy();c=cert[rev];gene=['b1852','b2029'][rev];h=[F(c['h'].get(id,'0')) for id in ids];lm={k:F(v) for k,v in c['lambda'].items()}
 for j,r in enumerate(rx):
  lo,hi=bounds(j,[gene],F(1,8));q=h[j]+sum((lm.get(k,F(0))*F(v) for k,v in r['metabolites'].items()),F(0))
  if q>0:L[j]=max(L[j],floor(lo*G));H[j]=min(H[j],ceil((lo+eta/q)*G))
  if q<0:L[j]=max(L[j],floor((hi-eta/(-q))*G));H[j]=min(H[j],ceil(hi*G))
  if 1+h[j]>0:L[j]=max(L[j],floor((a[j]-eta/(1+h[j]))*G))
  if 1-h[j]>0:H[j]=min(H[j],ceil((a[j]+eta/(1-h[j]))*G))
 assert L==rec['initial_lower_ticks'] and H==rec['initial_upper_ticks'] and all(l<=u for l,u in zip(L,H))
 for ri,j,lnew,unew in rec['trace']:
  row=rows[ri];assert j in row and L[j]<=lnew<=unew<=H[j];c=row[j];mn=F(0);mx=F(0)
  for k,coef in row.items():
   if k!=j:mn+=min(coef*L[k],coef*H[k]);mx+=max(coef*L[k],coef*H[k])
  lo=min(-mn/c,-mx/c);hi=max(-mn/c,-mx/c)
  if lnew>L[j]:assert F(lnew)<=lo
  if unew<H[j]:assert F(unew)>=hi
  L[j]=lnew;H[j]=unew
 assert L==rec['lower_ticks'] and H==rec['upper_ticks'];print('PASS order',rev,'near-optimal sublevel interval deductions',len(rec['trace']),flush=True)
print('PASS 7.5e-7 near-optimal sublevel and propagated-box coverage; no sign conclusion.')
