"""Exact outward-rounded interval propagation along stoichiometric rows.
The base dual and coordinate certificates must be verified before use; running
this program normally does so. No LP solver is needed. The resulting bounds
hold for the entire first-stage sublevel, not merely numerical samples.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys,subprocess,time
ROOT=Path(__file__).resolve().parents[2];P=ROOT/'global_selector_explore';OUT=Path(__file__).resolve().parent;GRID=10**8
s=(ROOT/'optimality_certificates/verify_certificates.py').read_text().split('\nstats=[];computed=')[0];N={'__file__':str(ROOT/'optimality_certificates/verify_certificates.py')};exec(compile(s,'rational_model','exec'),N)
ids,mets,cols,a,paths,duals,parse,bounds=[N[k] for k in ('ids','mets','column','x0','paths','duals','parse_dual','bounds')];R=len(ids);idx={v:i for i,v in enumerate(ids)};mi={v:i for i,v in enumerate(mets)};rows=[[] for _ in mets]
for j,col in enumerate(cols):
 for m,c in col:
  if c:rows[mi[m]].append((j,c))
def floor(v):return v.numerator//v.denominator
def ceil(v):return -((-v.numerator)//v.denominator)
def floorgrid(v):return floor(v*GRID)
def ceilgrid(v):return ceil(v*GRID)
def propagate(rev,steps=25):
 cert=[]
 for part in ('branch','ranked','adaptive','adaptive2','remainder'):cert+=json.loads((P/('verified_'+part+'_coordinate_summary.json')).read_text())
 pair=['b1852','b2029'];key='_'.join(pair)+'_eps0.125_rev'+str(rev);first=duals[key,1];h,st=parse(first);q=[u+v for u,v in zip(h,st)];bb=bounds([pair[rev]],F(1,8));U=F(first['primal_upper'])+F(1,100000);G=U-F(first['dual_lower']);L=[];H=[]
 for j,(l0,u0) in enumerate(bb):
  l=max(l0,a[j]-U);u=min(u0,a[j]+U)
  if 1+h[j]>0:l=max(l,a[j]-G/(1+h[j]))
  if 1-h[j]>0:u=min(u,a[j]+G/(1-h[j]))
  if q[j]>0:u=min(u,l0+G/q[j])
  if q[j]<0:l=max(l,u0+G/q[j])
  assert l<=u;L.append(l);H.append(u)
 for rec in cert:
  if rec['key']!=key:continue
  j=idx[rec['coordinate']];v=F(rec['upper'])
  if rec['direction']==1:H[j]=min(H[j],v)
  else:L[j]=max(L[j],-v)
 L=list(map(floorgrid,L));H=list(map(ceilgrid,H));initialL=L.copy();initialH=H.copy();stats=[];trace=[]
 for step in range(steps):
  changes=0
  for row_index,row in enumerate(rows):
   if not row:continue
   # Snapshot row values: every deduction uses a previously valid box.
   lo=[min(c*L[j],c*H[j]) for j,c in row];hi=[max(c*L[j],c*H[j]) for j,c in row];sl=sum(lo,F(0));sh=sum(hi,F(0))
   for k,(j,c) in enumerate(row):
    x=-(sh-hi[k])/c;y=-(sl-lo[k])/c;l=floor(min(x,y));u=ceil(max(x,y));
    oldL,oldH=L[j],H[j]
    if l>L[j]:L[j]=l;changes+=1
    if u<H[j]:H[j]=u;changes+=1
    if L[j]!=oldL or H[j]!=oldH:trace.append([row_index,j,L[j],H[j]])
    assert L[j]<=H[j],(rev,step,ids[j],L[j],H[j])
  stats.append(changes);print('rev',rev,'exact iteration',step,'updates',changes,flush=True)
  if not changes:break
 return {'key':key,'grid':GRID,'lower_ticks':L,'upper_ticks':H,'initial_lower_ticks':initialL,'initial_upper_ticks':initialH,'trace':trace,'tightened_coordinates':sum(l>l0 or h<h0 for l,h,l0,h0 in zip(L,H,initialL,initialH)),'iteration_updates':stats}
if __name__=='__main__':
 if '--skip-checks' not in sys.argv:
  for name in ('verify_branch_coordinates.py','verify_ranked_coordinates.py','verify_adaptive_coordinates.py','verify_adaptive2_coordinates.py','verify_remainder_coordinates.py'):
   subprocess.run([sys.executable,str(P/name)],check=True,stdout=subprocess.DEVNULL)
 start=time.time();out=[propagate(0),propagate(1)];(OUT/'exact_propagated_intervals.json').write_text(json.dumps({'status':'exact rational stoichiometric interval propagation','results':out},indent=2)+'\n');print('PASS exact propagated coordinate intervals; elapsed',round(time.time()-start,2),'seconds')
