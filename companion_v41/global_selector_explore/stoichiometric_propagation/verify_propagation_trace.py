"""Independently replay rational stoichiometric interval deductions.
Checks each saved step from the previous box using the exact model row. The
initial coordinate certificates are re-verified first. No numerical LP solver.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,subprocess,sys
ROOT=Path(__file__).resolve().parents[2];P=ROOT/'global_selector_explore';OUT=Path(__file__).resolve().parent
for n in ('verify_branch_coordinates.py','verify_ranked_coordinates.py','verify_adaptive_coordinates.py','verify_adaptive2_coordinates.py','verify_remainder_coordinates.py'):
 subprocess.run([sys.executable,str(P/n)],stdout=subprocess.DEVNULL,check=True)
s=(ROOT/'optimality_certificates/verify_certificates.py').read_text().split('\nstats=[];computed=')[0];N={'__file__':str(ROOT/'optimality_certificates/verify_certificates.py')};exec(compile(s,'independent_model','exec'),N)
ids,mets,cols,a,duals,parse,bounds=[N[k] for k in ('ids','mets','column','x0','duals','parse_dual','bounds')];mi={v:i for i,v in enumerate(mets)};lookup={v:i for i,v in enumerate(ids)};rows=[{} for _ in mets]
for j,col in enumerate(cols):
 for m,c in col:
  if c:rows[mi[m]][j]=c
records=json.loads((OUT/'exact_propagated_intervals.json').read_text())['results'];cert=[]
for part in ('branch','ranked','adaptive','adaptive2','remainder'):cert+=json.loads((P/('verified_'+part+'_coordinate_summary.json')).read_text())
for rev,record in enumerate(records):
 key='b1852_b2029_eps0.125_rev'+str(rev);assert record['key']==key;scale=record['grid'];assert scale==10**8;stage=duals[key,1];h,st=parse(stage);q=[x+y for x,y in zip(h,st)];box=bounds([['b1852','b2029'][rev]],Q(1,8));U=Q(stage['primal_upper'])+Q(1,100000);G=U-Q(stage['dual_lower']);L=[];H=[]
 for j,(l,u) in enumerate(box):
  lower=max(l,a[j]-U);upper=min(u,a[j]+U)
  if h[j]>-1:lower=max(lower,a[j]-G/(1+h[j]))
  if h[j]<1:upper=min(upper,a[j]+G/(1-h[j]))
  if q[j]>0:upper=min(upper,l+G/q[j])
  if q[j]<0:lower=max(lower,u+G/q[j])
  L.append(lower);H.append(upper)
 for rec in cert:
  if rec['key']!=key:continue
  j=lookup[rec['coordinate']];v=Q(rec['upper'])
  if rec['direction']==1:H[j]=min(H[j],v)
  else:L[j]=max(L[j],-v)
 # Integer ticks are deliberately rounded outwards.
 L=[(v*scale).numerator//(v*scale).denominator for v in L];H=[-((-(v*scale).numerator)//(v*scale).denominator) for v in H]
 assert L==record['initial_lower_ticks'] and H==record['initial_upper_ticks']
 for i,(rownum,j,lnew,unew) in enumerate(record['trace']):
  row=rows[rownum];assert j in row and L[j]<=lnew<=unew<=H[j];c=row[j];mn=Q(0);mx=Q(0)
  for k,coef in row.items():
   if k==j:continue
   mn+=min(coef*L[k],coef*H[k]);mx+=max(coef*L[k],coef*H[k])
  low=min(-mn/c,-mx/c);high=max(-mn/c,-mx/c)
  if lnew>L[j]:assert Q(lnew)<=low,(rev,i,'lower')
  if unew<H[j]:assert Q(unew)>=high,(rev,i,'upper')
  L[j]=lnew;H[j]=unew
 assert L==record['lower_ticks'] and H==record['upper_ticks'];print('PASS',key,'exact one-row implication replay, steps',len(record['trace']),'tightened coordinates',record['tightened_coordinates'],flush=True)
print('PASS independent replay: every stored interval covers the entire certified initial sublevel.')
