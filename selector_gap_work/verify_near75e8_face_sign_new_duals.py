"""Exact-rational, solver-independent certificate for the 321-interval root
relaxation. Floating-point solver multipliers are arbitrary suggestions only;
weak duality plus a finite-box residual correction proves the reported bounds.
"""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess,sys,math
import numpy as np
WORK=Path('/home/user/selector_gap_work');OUT=Path('/home/user/companion_v41/global_selector_explore/adaptive_global_search');P=OUT.parent;ROOT=P.parent
subprocess.run([sys.executable,str(WORK/'verify_near75e8_face_branch_intervals.py')],check=True)
optima=json.loads((WORK/'verified_exact_first_stage_optima.json').read_text())
# Independently check source certificates and regenerate verified summaries.
for name in ('verify_branch_coordinates.py','verify_ranked_coordinates.py','verify_adaptive_coordinates.py','verify_adaptive2_coordinates.py','verify_remainder_coordinates.py','verify_repaired_competitors.py'):
 subprocess.run([sys.executable,str(P/name)],check=True,stdout=subprocess.DEVNULL)
s=(ROOT/'optimality_certificates/verify_certificates.py').read_text().split('\nstats=[];computed=')[0];N={'__file__':str(ROOT/'optimality_certificates/verify_certificates.py')};exec(compile(s,'independent_rational_model','exec'),N)
ids,mets,cols,a,paths,duals,ranges,parse,bounds,flux,check,bio=[N[k] for k in ('ids','mets','column','x0','paths','duals','ranges','parse_dual','bounds','flux','check','bio')];R=len(ids);M=len(mets);idx={k:i for i,k in enumerate(ids)};mid={k:i for i,k in enumerate(mets)};zero=F(0);eps=F(1,8);tol=F(1,100000);T=10**15;B=10**10
# Round each summand upward to fixed precision to avoid enormous common
# denominators; this is exact conservative arithmetic, not a floating bound.
def ceil_ticks(v,scale=T):return -((-v.numerator*scale)//v.denominator)
def floor_grid(v,scale=B):return F((v.numerator*scale)//v.denominator,scale)
def ceil_grid(v,scale=B):return F(ceil_ticks(v,scale),scale)
def qfloat(v):
 assert math.isfinite(float(v));return F.from_float(float(v))
def multiplier(v):return max(zero,-qfloat(v))
cert=[]
for part in ('branch','ranked','adaptive','adaptive2','remainder'):cert+=json.loads((P/('verified_'+part+'_coordinate_summary.json')).read_text())
competitor_records=json.loads((P/'rational_competitors.json').read_text())+json.loads((WORK/'face_repaired_competitors.json').read_text());results=[];pair=['b1852','b2029']
leaves=[r for r in json.loads((WORK/'near75e8_face_branch_intervals.json').read_text())['leaves'] if r['contradiction'] is None];assert len(leaves)==7
for leaf in leaves:
 rev=leaf['order']
 key='_'.join(pair)+'_eps0.125_rev'+str(rev);first=duals[key,1];h1,st1=parse(first);q1=[v+w for v,w in zip(h1,st1)];bb=bounds([pair[rev]],eps);U=F(optima[rev]['exact_optimum'])+F(3,4*10**6);G=U-F(first['dual_lower']);assert G>=0;L=[];H=[]
 for j,(l0,u0) in enumerate(bb):
  l=max(l0,a[j]-U);u=min(u0,a[j]+U)
  if 1+h1[j]>0:l=max(l,a[j]-G/(1+h1[j]))
  if 1-h1[j]>0:u=min(u,a[j]+G/(1-h1[j]))
  if q1[j]>0:u=min(u,l0+G/q1[j])
  if q1[j]<0:l=max(l,u0+G/q1[j])
  L.append(l);H.append(u)
 for rec in cert:
  if rec['key']!=key:continue
  j=idx[rec['coordinate']];v=F(rec['upper'])
  if rec['direction']==1:H[j]=min(H[j],v)
  else:L[j]=max(L[j],-v)
 L=[F(v,leaf['grid']) for v in leaf['lower_ticks']];H=[F(v,leaf['grid']) for v in leaf['upper_ticks']];assert all(l<=u for l,u in zip(L,H));check(a,bounds([],eps));check(flux(paths[key,1]),bb)
 ys=[flux(paths[key,2])]+[flux(rec['nonzero_fluxes']) for rec in competitor_records if rec['key']==key];assert len(ys)==24+4*rev;bj=bounds(pair,eps)
 for y in ys:check(y,bj)
 direction=1 if rev==0 else -1;readout=ranges[key,direction];rho=F(readout['rho']);h,st=parse(readout);assert rho>=0 and all(abs(z)<=rho for z in h);q=[(F(direction) if j==bio else zero)-h[j]+st[j] for j in range(R)]
 # c^T y <= rho*(s+tol)+h^T x + K over the joint box.
 ticks=ceil_ticks(rho*tol)
 for j,(l,u) in enumerate(bj):ticks+=ceil_ticks(max(q[j]*l,q[j]*u))
 dual=np.load(WORK/('near75e8_face_branch_dual_'+str(leaf['number'])+'.npz'));arr=dual['inequality_marginals'];eq=dual['equality_marginals'];n=len(ys);assert len(arr)==2*R+1+n*(2*R+1) and len(eq)==M
 lam=[multiplier(v) for v in arr];nu=[-qfloat(v) for v in eq];rx=h.copy();rt=[zero]*R;rz=[[zero]*R for _ in range(n)];rs=rho
 for j in range(R):
  alpha=lam[j];beta=lam[R+j];rx[j]+=-alpha+beta;rt[j]+=alpha+beta;ticks+=ceil_ticks((alpha-beta)*a[j])
 gamma=lam[2*R];ticks+=ceil_ticks(gamma*U)
 for j in range(R):rt[j]-=gamma
 zmax=[]
 for k,y in enumerate(ys):
  cap=[max(abs(L[j]-y[j]),abs(H[j]-y[j])) for j in range(R)];zmax.append(cap);off=2*R+1+k*(2*R+1);eta=lam[off+2*R];rs-=eta
  for j in range(R):
   slope=(abs(H[j]-y[j])-abs(L[j]-y[j]))/(H[j]-L[j]) if H[j]>L[j] else zero;intercept=abs(L[j]-y[j])-slope*L[j];alpha=lam[off+j];beta=lam[off+R+j]
   rx[j]+=alpha*slope;rt[j]+=beta;rz[k][j]+=-alpha-beta+eta;ticks+=ceil_ticks(alpha*intercept+beta*abs(a[j]-y[j]))
 for j in range(R):
  rx[j]-=sum((nu[mid[met]]*coeff for met,coeff in cols[j]),zero)
  ticks+=ceil_ticks(max(rx[j]*L[j],rx[j]*H[j]))+ceil_ticks(max(zero,rt[j]*U))
 for k in range(n):
  for j in range(R):ticks+=ceil_ticks(max(zero,rz[k][j]*zmax[k][j]))
 smax=min(sum(row,zero) for row in zmax);ticks+=ceil_ticks(max(zero,rs*smax));upper=F(ticks,T)
 results.append({'leaf':leaf['number'],'order':rev,'key':key,'certified_upper':str(upper),'upper_approx':float(upper),'coordinate_intervals':len({r['coordinate'] for r in cert if r['key']==key}),'competitors':n,'upper_rounding_tick':'1/1000000000000000'})
 print('leaf',leaf['number'],key,'exact certified component upper',str(upper),'~',float(upper),flush=True)
order_upper=[max(F(r['certified_upper']) for r in results if r['order']==rev) for rev in (0,1)];total=sum(order_upper,zero);print('EXACT exhaustive branch difference upper',str(total),'~',float(total));assert total<0,'failed target bound';print('PASS strict negative sign over all 7.5e-7-near-optimal first-stage choices and all 1e-5-near-optimal joint selections.')
(WORK/'verified_near75e8_face_sign_bound.json').write_text(json.dumps({'status':'exact rational optimal-face exhaustive branch sign certificate','first_tolerance':'3/4000000','joint_tolerance':'1/100000','epsilon':'1/8','pair':pair,'leaves':results,'order_upper':[str(x) for x in order_upper],'difference_upper':str(total),'difference_upper_approx':float(total),'rounded_up_conclusion':'strictly negative','global_sign_proved_for_first_stage_tolerance_7.5e-7':True,'global_sign_proved_for_first_stage_tolerance_1e-5':False},indent=2)+'\n')
