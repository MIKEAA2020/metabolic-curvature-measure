#!/usr/bin/env python3
"""Raw-input KKT audit of deposited V6 endpoint witnesses (no LPEngine/COBRApy).

Builds stoichiometry, split-variable linking rows, bounds, and stage costs
straight from locked BiGG JSON records; checks all 18 saved HiGHS endpoint
primal/dual witnesses for 3 stages and all cross-complementarity products
on each triangle. Arithmetic is float64 and all statements are residual-
tolerance checks, not exact KKT proofs.
"""
from pathlib import Path
from decimal import Decimal
import json,hashlib
import numpy as np
import scipy.sparse as sp
ROOT=Path('/home/user');MODEL=ROOT/'revision_reproducibility/data/bigg_models/iJO1366.json'
WIT=ROOT/'v6_glc_o2_lshaped_global_witnesses.npz';CERT=ROOT/'v6_glc_o2_lshaped_global_certificate.json'
OUT=ROOT/'v6_glc_o2_raw_model_witness_audit_v26.json'
mod=json.loads(MODEL.read_text(),parse_float=Decimal,parse_int=Decimal);rx=mod['reactions'];mets=mod['metabolites'];R=len(rx);M=len(mets)
ridx={r['id']:i for i,r in enumerate(rx)};midx={m['id']:i for i,m in enumerate(mets)}
rr=[];cc=[];vv=[]
for j,r in enumerate(rx):
 for mid,val in r['metabolites'].items():
  f=float(val)
  if f:rr.append(midx[mid]);cc.append(j);vv.append(f)
for j in range(R):
 row=M+j;rr.extend([row,row,row]);cc.extend([j,R+j,2*R+j]);vv.extend([1.,-1.,1.])
Aeq=sp.coo_matrix((vv,(rr,cc)),shape=(M+R,3*R)).tocsr()
r3=[];c3=[];v3=[]
for j in range(R):r3.extend([0,0]);c3.extend([R+j,2*R+j]);v3.extend([1.,1.])
A3=sp.vstack([Aeq,sp.coo_matrix((v3,(r3,c3)),shape=(1,3*R)).tocsr()],format='csr')
base_lb=np.array([float(r['lower_bound']) for r in rx]);base_ub=np.array([float(r['upper_bound']) for r in rx]);obj=np.array([float(r.get('objective_coefficient',Decimal(0))) for r in rx]);bio0=np.flatnonzero(obj)
if len(bio0)!=1:raise RuntimeError('raw model does not have one biomass objective')
bio=int(bio0[0]);ig=ridx['EX_glc__D_e'];io=ridx['EX_o2_e'];w=np.random.default_rng(20240901).uniform(.5,1.5,R)
C=[np.r_[-obj,np.zeros(2*R)],np.r_[np.zeros(R),np.ones(2*R)],np.r_[w,np.zeros(2*R)]]
pz=np.load(WIT);cert=json.loads(CERT.read_text());qrows=[tuple(np.round(q,12)) for q in pz['q']]
def qid(q):return qrows.index(tuple(np.round(q,12)))
def maxv(a):return float(np.max(np.asarray(a),initial=0.))
def arrerr(a,b):
 a=np.asarray(a);b=np.asarray(b);fa=np.isfinite(a);fb=np.isfinite(b)
 if not np.array_equal(fa,fb) or not np.array_equal(np.isposinf(a),np.isposinf(b)) or not np.array_equal(np.isneginf(a),np.isneginf(b)):return float('inf')
 return maxv(np.abs(a[fa]-b[fb]))
def sideviol(lo,x,up):
 low=np.abs(lo)<1e20;high=np.abs(up)<1e20
 return max(maxv(np.maximum(lo[low]-x[low],0)),maxv(np.maximum(x[high]-up[high],0)))

def audit_stage(si,vi,q):
 mu=float(pz['mu'][vi]);s2=float(pz['s2'][vi]);lb=base_lb.copy();ub=base_ub.copy();lb[ig]=-float(q[0]);lb[io]=-float(q[1])
 lo=np.r_[lb,np.zeros(R),np.zeros(R)];up=np.r_[ub,np.maximum(ub,0),np.maximum(-lb,0)]
 if si>=1:lo[bio]=max(lo[bio],mu-1e-9*max(1.,abs(mu)))
 if si==2:
  rl=np.r_[np.zeros(M+R),-np.inf];ru=np.r_[np.zeros(M+R),s2+1e-9*max(1.,abs(s2))];A=A3
 else:rl=np.zeros(M+R);ru=np.zeros(M+R);A=Aeq
 fields={k:pz[f's{si+1}_{k}'][vi] for k in ('x','y','rc','cl','cu','rl','ru')};x=fields['x'];y=fields['y'];rc=fields['rc']
 bounderr=max(arrerr(fields['cl'],lo),arrerr(fields['cu'],up),arrerr(fields['rl'],rl),arrerr(fields['ru'],ru))
 act=np.asarray(A@x).ravel();finite_lo=np.abs(lo)<1e20;finite_up=np.abs(up)<1e20;finite_rl=np.abs(rl)<1e20;finite_ru=np.abs(ru)<1e20
 bv=sideviol(lo,x,up);rv=sideviol(rl,act,ru);stat=maxv(np.abs(C[si]-A.T@y-rc))
 bad=int(np.sum((rc>1e-8)&~finite_lo)+np.sum((rc<-1e-8)&~finite_up)+np.sum((y>1e-8)&~finite_rl)+np.sum((y<-1e-8)&~finite_ru))
 cb=np.where(rc>=0,lo,up);rb=np.where(y>=0,rl,ru);cf=np.where(rc>=0,finite_lo,finite_up);rf=np.where(y>=0,finite_rl,finite_ru)
 dual=float(rc[cf]@cb[cf]+y[rf]@rb[rf]);gap=abs(float(C[si]@x)-dual)
 return {'x':x,'rc':rc,'y':y,'lo':lo,'up':up,'act':act,'rl':rl,'ru':ru,'alpha':np.maximum(rc,0),'beta':np.maximum(-rc,0),'gamma':np.maximum(y,0),'delta':np.maximum(-y,0),'res':{'bound_reconstruction':bounderr,'primal_bound':bv,'primal_row':rv,'stationarity':stat,'dual_gap':gap,'bad_signs':bad}}
def cross(a,d):
 sl=[np.maximum(d['x']-d['lo'],0),np.maximum(d['up']-d['x'],0),np.maximum(d['act']-d['rl'],0),np.maximum(d['ru']-d['act'],0)]
 ms=[a['alpha'],a['beta'],a['gamma'],a['delta']];out=[]
 for m,s in zip(ms,sl):
  finite=np.abs(s)<1e20;out.append(maxv(np.abs(m[finite]*s[finite])))
 return out
cache={};all_res=[];crossmax=0.;nregion=0
for tr in cert['triangles']:
 ids=[qid(q) for q in tr['vertices']]
 for si in range(3):
  z=[cache.setdefault((si,i),audit_stage(si,i,pz['q'][i])) for i in ids]
  for a in z:
   for d in z:crossmax=max(crossmax,max(cross(a,d)))
for (si,i),d in cache.items():all_res.append(d['res'])
keys=['bound_reconstruction','primal_bound','primal_row','stationarity','dual_gap']
worst={k:max(x[k] for x in all_res) for k in keys};worst['bad_signs']=max(x['bad_signs'] for x in all_res)
checks={'reconstructed_bounds_exact_float_match':worst['bound_reconstruction']<1e-12,'primal_bound_residual_pass':worst['primal_bound']<1e-8,'primal_row_residual_pass':worst['primal_row']<1e-7,'stationarity_residual_pass':worst['stationarity']<1e-7,'duality_gap_pass':worst['dual_gap']<1e-7,'dual_signs_pass':worst['bad_signs']==0,'cross_complementarity_pass':crossmax<1e-7}
out={'claim_tier':'independent (numerical residual checks)','method':'Raw locked BiGG JSON assembly; SciPy sparse arithmetic only for matrix products; no COBRApy or LPEngine; checks stored HiGHS primal/dual witnesses.','solver_used_for_check':False,'model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'witness_sha256':hashlib.sha256(WIT.read_bytes()).hexdigest(),'n_vertices':len(qrows),'n_stage_witnesses_checked':len(cache),'n_triangle_stage_crosschecks':len(cert['triangles'])*3,'worst_residuals':worst,'max_cross_complementarity':crossmax,'checks':checks,'all_pass':all(checks.values())}
OUT.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
