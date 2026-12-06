"""Independent exact verification of selected first-stage coordinate bounds.
Recomputes the dual-gap tightening, box-dual readout bounds, and input semantics
using the AST/Fraction verifier. Does not certify whole FVA or branch tree.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,subprocess,sys
OUT=Path(__file__).resolve().parent;P=OUT.parent;ROOT=P.parent
subprocess.run([sys.executable,str(ROOT/'optimality_certificates/verify_certificates.py')],stdout=subprocess.DEVNULL,check=True)
s=(ROOT/'optimality_certificates/verify_certificates.py').read_text().split('\nstats=[];computed=')[0];N={'__file__':str(ROOT/'optimality_certificates/verify_certificates.py')};exec(compile(s,'independent_base','exec'),N)
ids=N['ids'];cols=N['column'];ref=N['x0'];duals=N['duals'];parse=N['parse_dual'];bounds=N['bounds'];certs=json.loads(gzip.decompress((OUT/'pruning_coordinate_duals.json.gz').read_bytes()));assert len(certs)==2;interval_cache={};out=[]
for rec in certs:
 key=rec['key'];rev=int(key[-1]);pair=key.split('_')[:2]
 if key not in interval_cache:
  first=duals[key,1];h,st=parse(first);q=[a+b for a,b in zip(h,st)];box=bounds([pair[rev]],F(1,8));U=F(first['primal_upper'])+F(1,100000);lower=F(first['dual_lower']);G=U-lower;assert G>0;L=[];H=[]
  for j,(l0,u0) in enumerate(box):
   a=ref[j];l=max(l0,a-U);u=min(u0,a+U)
   if 1+h[j]>0:l=max(l,a-G/(1+h[j]))
   if 1-h[j]>0:u=min(u,a+G/(1-h[j]))
   if q[j]>0:u=min(u,l0+G/q[j])
   if q[j]<0:l=max(l,u0+G/q[j])
   assert l<=u;L.append(l);H.append(u)
  interval_cache[key]=(U,L,H)
 U,L,H=interval_cache[key];rho=F(rec['rho']);assert rho>=0;h,st=parse(rec);assert all(abs(z)<=rho for z in h);j=ids.index(rec['coordinate']);direction=rec['direction'];assert direction in (-1,1);p=[(F(direction) if i==j else F(0))-h[i]+st[i] for i in range(len(ids))];upper=rho*U+sum((max(p[i]*L[i],p[i]*H[i])+h[i]*ref[i] for i in range(len(ids))),F(0));assert upper==F(rec['upper']);out.append({'key':key,'coordinate':rec['coordinate'],'direction':direction,'upper':str(upper),'upper_approx':float(upper)})
print('PASS: two exact rational coordinate bounds for the reverse-order first-stage sublevel; inputs and base duals separately verified.')
for key in sorted(interval_cache):
 group=[r for r in out if r['key']==key];print(key,'distinct coordinates',len({r['coordinate'] for r in group}),'directional bounds',len(group))
print('Bounds apply to all first-stage selections with objective <= repaired objective + 1e-5. This does not certify all 1,991 screened coordinates or the global branch search.')
(OUT/'verified_pruning_coordinate_summary.json').write_text(json.dumps(out,indent=2)+'\n')

by={(r['coordinate'],r['direction']):F(r['upper']) for r in out};cand=json.loads((OUT/'infeasible_branch_candidates.json').read_text())['results'];proven=[]
for rec in cand:
 for j,side,p in rec['path']:
  name=ids[j];point=F.from_float(float(p))
  if (name,side)==('ADK1','R') and by[name,1]<point:proven.append(rec['step']);break
  if (name,side)==('FACOAE160','L') and -by[name,-1]>point:proven.append(rec['step']);break
assert set(proven)=={0,8,9,17},proven
print('PASS exact infeasibility of four numerically pruned first-stage branches:',sorted(proven))
print('The other two numerical infeasibility reports require verify_branch_farkas.py; leaf objectives require separate checking.')
(OUT/'verified_pruning_summary.json').write_text(json.dumps({'certified_infeasible_steps':sorted(proven),'unresolved_numerical_steps':[6,13]},indent=2)+'\n')
