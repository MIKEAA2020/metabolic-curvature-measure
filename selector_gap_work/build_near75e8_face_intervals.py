"""Construct candidate exact stoichiometric propagation traces on optimal faces."""
from pathlib import Path
from fractions import Fraction as F
import importlib.util,json
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');P=ROOT/'global_selector_explore';spec=importlib.util.spec_from_file_location('prop',P/'stoichiometric_propagation/exact_stoichiometric_propagation.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
p=ROOT/'optimality_certificates/verify_certificates.py';s=p.read_text().split('\nstats=[];computed=')[0];n={'__file__':str(p)};exec(compile(s,'model','exec'),n);ids,mets,cols,a,bounds=[n[k] for k in ('ids','mets','column','x0','bounds')];base=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];cert=json.loads((W/'exact_optimality_rref_search.json').read_text());out=[];eta=F(3,4*10**6)
def floor(q):return q.numerator//q.denominator
def ceil(q):return -((-q.numerator)//q.denominator)
for rev in (0,1):
 b=base[rev];G=b['grid'];L=b['lower_ticks'].copy();H=b['upper_ticks'].copy();c=cert[rev];gene=['b1852','b2029'][rev];bb=bounds([gene],F(1,8));h=[F(c['h'].get(id,'0')) for id in ids];lam={k:F(v) for k,v in c['lambda'].items()};q=[h[j]+sum((lam.get(k,F(0))*v for k,v in col),F(0)) for j,col in enumerate(cols)]
 for j,(lo,hi) in enumerate(bb):
  if q[j]>0:L[j]=max(L[j],floor(lo*G));H[j]=min(H[j],ceil((lo+eta/q[j])*G))
  if q[j]<0:L[j]=max(L[j],floor((hi-eta/(-q[j]))*G));H[j]=min(H[j],ceil(hi*G))
  if 1+h[j]>0:L[j]=max(L[j],floor((a[j]-eta/(1+h[j]))*G))
  if 1-h[j]>0:H[j]=min(H[j],ceil((a[j]+eta/(1-h[j]))*G))
 assert all(l<=u for l,u in zip(L,H));initialL=L.copy();initialH=H.copy();trace=[];updates=[]
 for step in range(25):
  changes=0
  for ri,row in enumerate(mod.rows):
   if not row:continue
   lo=[min(c*L[j],c*H[j]) for j,c in row];hi=[max(c*L[j],c*H[j]) for j,c in row];slo=sum(lo,F(0));shi=sum(hi,F(0))
   for k,(j,c) in enumerate(row):
    t=-(shi-hi[k])/c;u=-(slo-lo[k])/c;low=floor(min(t,u));up=ceil(max(t,u));oldL=L[j];oldH=H[j];L[j]=max(L[j],low);H[j]=min(H[j],up);assert L[j]<=H[j],(rev,step,ri,j)
    if oldL!=L[j] or oldH!=H[j]:trace.append([ri,j,L[j],H[j]]);changes+=1
  updates.append(changes)
  if not changes:break
 out.append({'order':rev,'grid':G,'initial_lower_ticks':initialL,'initial_upper_ticks':initialH,'lower_ticks':L,'upper_ticks':H,'trace':trace,'iteration_updates':updates});print('order',rev,'trace',len(trace),'passes',len(updates),'fixed coordinates',sum(l==u for l,u in zip(L,H)),flush=True)
(W/'near75e8_face_propagated_intervals.json').write_text(json.dumps({'status':'candidate rational traces; require independent replay','results':out},indent=2)+'\n')
