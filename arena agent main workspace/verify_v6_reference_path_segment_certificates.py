#!/usr/bin/env python3
"""Independent post-hoc checker for all straight reference-path segments."""
from pathlib import Path
import sys,json
import numpy as np,scipy.sparse as sp,highspy,cobra
from scipy.sparse.csgraph import structural_rank
from scipy.sparse.linalg import splu
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility';sys.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
w=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));e=LPEngine(model,w,cb);R=e.R;bio=e.index[list(co.keys())[0].id];ig=e.index['EX_glc__D_e'];io=e.index['EX_o2_e']
npz=np.load(ROOT/'v6_reference_path_segment_witnesses.npz');cert=json.loads((ROOT/'v6_reference_path_segment_certificates.json').read_text());A3=sp.vstack([e.A_eq,e.A_ub],format='csr')
C=[]
for s in range(3):
 c=np.zeros(3*R)
 if s==0:c[:R]=-e.c_bio
 elif s==1:c=np.r_[np.zeros(R),np.ones(2*R)]
 else:c[:R]=e.w
 C.append(c)
qrows=[tuple(np.round(q,12)) for q in npz['q']]
def ix(q):return qrows.index(tuple(np.round(q,12)))
def desc(s,i):
 A=[e.A_eq,e.A_eq,A3][s]
 return {'A':A,'c':C[s],'x':npz[f's{s+1}_x'][i],'y':npz[f's{s+1}_y'][i],'rc':npz[f's{s+1}_rc'][i],
  'cl':npz[f's{s+1}_cl'][i],'cu':npz[f's{s+1}_cu'][i],'rl':npz[f's{s+1}_rl'][i],'ru':npz[f's{s+1}_ru'][i],'act':np.asarray(A@npz[f's{s+1}_x'][i])}
def violation(lo,x,up):
 linf=.5*highspy.kHighsInf;lo=np.asarray(lo);up=np.asarray(up);x=np.asarray(x)
 a=(lo>-linf);b=(up<linf)
 return max(float(np.max(np.maximum(lo[a]-x[a],0),initial=0)),float(np.max(np.maximum(x[b]-up[b],0),initial=0)))
def array_error(a,b):
 a=np.asarray(a);b=np.asarray(b);fa=np.isfinite(a);fb=np.isfinite(b)
 if not np.array_equal(fa,fb):return float('inf')
 err=float(np.max(np.abs(a[fa]-b[fb]),initial=0))
 if not np.array_equal(np.isposinf(a),np.isposinf(b)) or not np.array_equal(np.isneginf(a),np.isneginf(b)):return float('inf')
 return err
def audit(d):
 A=d['A'];x=d['x'];y=d['y'];rc=d['rc'];act=np.asarray(A@x);linf=.5*highspy.kHighsInf
 fl=d['cl']>-linf;fu=d['cu']<linf;frl=d['rl']>-linf;fru=d['ru']<linf
 bad=int(np.sum((rc>1e-8)&~fl)+np.sum((rc<-1e-8)&~fu)+np.sum((y>1e-8)&~frl)+np.sum((y<-1e-8)&~fru))
 colb=np.where(rc>=0,d['cl'],d['cu']);rowb=np.where(y>=0,d['rl'],d['ru']);cf=np.where(rc>=0,fl,fu);rf=np.where(y>=0,frl,fru)
 dualobj=float(rc[cf]@colb[cf]+y[rf]@rowb[rf])
 return {'bound':violation(d['cl'],x,d['cu']),'row':violation(d['rl'],act,d['ru']),'stationarity':float(np.max(np.abs(d['c']-A.T@y-rc))),
  'gap':abs(dualobj-float(d['c']@x)),'bad_signs':bad,'alpha':np.maximum(rc,0),'beta':np.maximum(-rc,0),'gamma':np.maximum(y,0),'delta':np.maximum(-y,0),'act':act}
def cross(a,d):
 sl=[np.maximum(d['x']-d['cl'],0),np.maximum(d['cu']-d['x'],0),np.maximum(d['act']-d['rl'],0),np.maximum(d['ru']-d['act'],0)];mul=[a['alpha'],a['beta'],a['gamma'],a['delta']];out=[]
 for m,v in zip(mul,sl):
  finite=np.isfinite(v);out.append(float(np.max(np.abs(m[finite]*v[finite]),initial=0)))
 return out
qerr=0.;branch_reports=[];reports=[]
for seg in cert['intervals']:
 ids=[ix(seg['q_start']),ix(seg['q_end'])];z=[]
 # independently reconstruct LP bounds and RHS at each endpoint, including piecewise maxima.
 for j,i in enumerate(ids):
  q=np.asarray(seg['q_start'] if j==0 else seg['q_end'],float);lb=e.lb0.copy();ub=e.ub0.copy();lb[ig]=-q[0];lb[io]=-q[1]
  cl=np.r_[lb,np.zeros(R),np.zeros(R)];cu=np.r_[ub,np.maximum(ub,0),np.maximum(-lb,0)]
  mu=float(npz['mu'][i]);s2=float(npz['s2'][i]);cl2=cl.copy();cl2[bio]=max(cl[bio],mu-1e-9*max(1.,abs(mu)))
  stage_expected=[(cl,cu,e.b_eq0.copy(),e.b_eq0.copy()),(cl2,cu,e.b_eq0.copy(),e.b_eq0.copy()),
   (cl2,cu,np.r_[e.b_eq0,[-highspy.kHighsInf]],np.r_[e.b_eq0,[s2+1e-9*max(1.,abs(s2))]])]
  diffs=[]
  for s,(clx,cux,rlx,rux) in enumerate(stage_expected):
   d=desc(s,i);diffs.extend([array_error(d['cl'],clx),array_error(d['cu'],cux),array_error(d['rl'],rlx),array_error(d['ru'],rux)])
  qerr=max(qerr,*map(float,diffs));z.append([desc(s,i) for s in range(3)])
 mu=npz['mu'][ids];s2=npz['s2'][ids];branch=bool(0<min(mu) and max(mu)<1 and min(s2)>1)
 # Explicitly verify branch formulas used by hybrid absolute/relative bands.
 branch_reports.append({'segment':seg['segment_index'],'mu_range':[float(min(mu)),float(max(mu))],'s2_range':[float(min(s2)),float(max(s2))],'mu_tolerance_branch_constant':bool(np.all(np.maximum(1,np.abs(mu))==1)),'s2_tolerance_branch_relative':bool(np.all(np.maximum(1,np.abs(s2))==s2)),'positive_biomass_pin_above_original_lower_bound':bool(all(mu[k]-1e-9*max(1,abs(mu[k]))>e.lb0[bio] for k in range(2)))})
 stage_results=[]
 for s in range(3):
  ds=[z[0][s],z[1][s]];au=[audit(d) for d in ds];cm=[0.,0.,0.,0.]
  for a in au:
   for d in ds:cm=[max(x,y) for x,y in zip(cm,cross(a,d))]
  stage_results.append({'stage':s+1,'max_residuals':{k:max(a[k] for a in au) for k in ['bound','row','stationarity','gap','bad_signs']},'cross_complementarity_components':cm,'max_cross_complementarity':max(cm)})
 # Stage-3 uniqueness under the union of positive dual bounds across endpoints.
 au3=[audit(d) for d in (z[0][2],z[1][2])];alpha=np.mean([a['alpha'] for a in au3],axis=0);beta=np.mean([a['beta'] for a in au3],axis=0);gamma=np.mean([a['gamma'] for a in au3],axis=0);delta=np.mean([a['delta'] for a in au3],axis=0)
 free=np.flatnonzero(~((alpha>1e-10)|(beta>1e-10)));act=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=e.A_eq.shape[0]));B=sp.vstack([e.A_eq[:,free],A3[act][:,free]],format='csr');sr=int(structural_rank(B));piv=np.abs(splu((B.T@B).tocsc(),diag_pivot_thresh=0.0).U.diagonal())
 ok=all(x['max_residuals']['bound']<1e-8 and x['max_residuals']['row']<1e-7 and x['max_residuals']['stationarity']<1e-7 and x['max_residuals']['gap']<1e-7 and x['max_residuals']['bad_signs']==0 and x['max_cross_complementarity']<1e-7 for x in stage_results)
 reports.append({'segment':seg['segment_index'],'stage_checks':stage_results,'stage3_free_columns':len(free),'stage3_rank':sr,'stage3_full_column_rank':sr==len(free),'stage3_gram_min_pivot':float(piv.min()),'all_vertex_and_cross_checks_pass':ok,'affine_branch_checks_pass':branch})
# Independently compare every deposited sampled point to the endpoint affine
# selector. This is an extra consistency check against the exact 8x path file.
path=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')
if [r.id for r in model.reactions] != path['reaction_ids'].astype(str).tolist():raise RuntimeError('reaction order mismatch between model and saved trajectory')
way=np.array([[5.,22.],[4.2,18.5],[3.4,15.],[2.7,12.],[2.,9.],[1.5,7.],[1.2,5.5],[1.,5.]])
endpoint_flux=np.stack([npz['s3_x'][ix(q)][:R] for q in way]);sample_q=path['T'];sample_v=path['fluxes'];path_res=[];covered=[]
for q,v in zip(sample_q,sample_v):
 candidates=[]
 for j,(q0,q1) in enumerate(zip(way[:-1],way[1:])):
  dv=q1-q0;t=float((q-q0)@dv/(dv@dv));proj=q0+t*dv
  if -1e-10<=t<=1+1e-10 and np.linalg.norm(q-proj)<=1e-9:
   pred=(1-t)*endpoint_flux[j]+t*endpoint_flux[j+1];candidates.append((float(np.max(np.abs(v-pred))),j,t))
 if not candidates:raise RuntimeError(f'path sample is not on an audited segment: {q}')
 path_res.append(min(candidates));covered.append(q)
path_max=max(x[0] for x in path_res);collinear_joins=[]
for k in range(1,len(way)-1):
 d0=way[k]-way[k-1];d1=way[k+1]-way[k];fac=float((d1@d0)/(d0@d0))
 if fac>0 and np.linalg.norm(d1-fac*d0)<1e-12:
  left=endpoint_flux[k]-endpoint_flux[k-1];right=endpoint_flux[k+1]-endpoint_flux[k]
  collinear_joins.append({'anchor_index':k,'parameter_step_ratio':fac,'max_one_sided_flux_derivative_mismatch':float(np.max(np.abs(right-fac*left)))})
path_check={'n_deposited_samples':len(sample_q),'n_samples_covered':len(path_res),'max_flux_affine_residual':path_max,'max_residual_sample_index':int(np.argmax([x[0] for x in path_res])),'all_samples_covered':len(path_res)==len(sample_q),'collinear_join_derivative_checks':collinear_joins,'max_collinear_join_derivative_mismatch':max((x['max_one_sided_flux_derivative_mismatch'] for x in collinear_joins),default=0.)}
out={'verification':'Independent reconstruction from locked model and saved endpoint witnesses; does not call the generator functions. Checks all endpoint KKT witnesses, cross-endpoint complementarity, sequential affine RHS branches, exact LP-bound reconstruction, stage-3 active-rank uniqueness, and all stored path samples against the certified endpoint-affine selector.','n_segments':len(reports),'max_reconstructed_LP_bound_error':qerr,'all_reconstructed_bounds_match':qerr<1e-10,'all_segments_verified':all(r['all_vertex_and_cross_checks_pass'] and r['affine_branch_checks_pass'] and r['stage3_full_column_rank'] for r in reports) and qerr<1e-10,'sequential_branches':branch_reports,'segments':reports,'deposited_path_check':path_check}
(ROOT/'v6_reference_path_segment_independent_check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'all_segments_verified':out['all_segments_verified'],'n_segments':len(reports),'max_reconstructed_LP_bound_error':qerr,'max_residuals':{k:max(r['stage_checks'][s]['max_residuals'][k] for r in reports for s in range(3)) for k in ['bound','row','stationarity','gap']},'max_cross_complementarity':max(r['stage_checks'][s]['max_cross_complementarity'] for r in reports for s in range(3)),'minimum_stage3_gram_pivot':min(r['stage3_gram_min_pivot'] for r in reports),'deposited_path_check':path_check},indent=2))
