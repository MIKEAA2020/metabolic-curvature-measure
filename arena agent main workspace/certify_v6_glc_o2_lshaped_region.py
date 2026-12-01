#!/usr/bin/env python3
"""Test convex primal-dual patch certificates for the sequential V6 lex LP.

For each one-sided 40-degree wedge, vertices are the anchor and the two
20-degree rays at radius 0.05. If stage values passed between LPs are affine,
convex combinations of vertex primal/dual certificates can certify the
stage optimum throughout the wedge. This script checks vertex feasibility,
stationarity, dual signs, and all cross-vertex complementarity products.
A passing stage certifies an affine optimal solution/value on that triangle
up to floating-point tolerances. For stage 3, a separate full-column-rank
check on equalities plus constraints carrying positive interpolated duals
tests singleton optimality throughout each triangle.
"""
from pathlib import Path
import sys,json,time
import numpy as np,scipy.sparse as sp,highspy,cobra
from scipy.sparse.csgraph import structural_rank
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility'
sys.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
w=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions))
e=LPEngine(model,w,cb);R=e.R;bio=e.index[list(co.keys())[0].id];ig=e.index['EX_glc__D_e'];io=e.index['EX_o2_e']
way=np.column_stack([np.array([5.,4.2,3.4,2.7,2.,1.5,1.2,1.]),np.array([22.,18.5,15.,12.,9.,7.,5.5,5.])])
anchor_ks=[2,4,5,6];eps=.05;ang=np.deg2rad(20.)

def rot(v,a):
 c,s=np.cos(a),np.sin(a);return np.array([c*v[0]-s*v[1],s*v[0]+c*v[1]])
def unit(v):return np.asarray(v,float)/np.linalg.norm(v)
def lp_solve(c,cl,cu,A,rl,ru):
 A=A.tocsr();lp=highspy.HighsLp();lp.num_col_=len(c);lp.num_row_=A.shape[0]
 lp.col_cost_=np.asarray(c,float);lp.col_lower_=np.asarray(cl,float);lp.col_upper_=np.asarray(cu,float)
 lp.row_lower_=np.asarray(rl,float);lp.row_upper_=np.asarray(ru,float)
 lp.a_matrix_.format_=highspy.MatrixFormat.kRowwise;lp.a_matrix_.start_=A.indptr.astype(np.int32);lp.a_matrix_.index_=A.indices.astype(np.int32);lp.a_matrix_.value_=A.data.astype(float)
 h=highspy.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('log_to_console',False);h.setOptionValue('presolve','off');h.setOptionValue('solver','simplex');h.setOptionValue('simplex_strategy',1);h.setOptionValue('primal_feasibility_tolerance',1e-7);h.setOptionValue('dual_feasibility_tolerance',1e-7)
 h.passModel(lp);h.run()
 if h.getModelStatus()!=highspy.HighsModelStatus.kOptimal:raise RuntimeError(str(h.getModelStatus()))
 sol=h.getSolution();bas=h.getBasis()
 return {'A':A,'c':np.asarray(c,float),'cl':np.asarray(cl,float),'cu':np.asarray(cu,float),'rl':np.asarray(rl,float),'ru':np.asarray(ru,float),
  'x':np.asarray(sol.col_value,float),'rowx':np.asarray(sol.row_value,float),'act':np.asarray(sol.row_value,float),'y':np.asarray(sol.row_dual,float),'rc':np.asarray(sol.col_dual,float),
  'basis_col_status':np.array([int(x) for x in bas.col_status],dtype=np.int8),'basis_row_status':np.array([int(x) for x in bas.row_status],dtype=np.int8),
  'n_nonbasic_zero_rc':int(sum(abs(sol.col_dual[i])<1e-9 for i,x in enumerate(bas.col_status) if x!=highspy.HighsBasisStatus.kBasic)),
  'obj':float(h.getObjectiveValue()), 'dual_obj':float(h.getDualObjectiveValue(0.0)) if False else None}

def solve3(q):
 lb=e.lb0.copy();ub=e.ub0.copy();lb[ig]=-q[0];lb[io]=-q[1]
 fub=np.maximum(ub,0);rub=np.maximum(-lb,0);cl=np.r_[lb,np.zeros(R),np.zeros(R)];cu=np.r_[ub,fub,rub]
 Aeq=e.A_eq.tocsr();rl=e.b_eq0.copy();ru=e.b_eq0.copy()
 c1=np.zeros(3*R);c1[:R]=-e.c_bio
 s1=lp_solve(c1,cl,cu,Aeq,rl,ru);mu=float(s1['x'][bio]);
 cl2=cl.copy();cl2[bio]=max(cl2[bio],mu-1e-9*max(1.,abs(mu)))
 c2=np.r_[np.zeros(R),np.ones(2*R)]
 s2=lp_solve(c2,cl2,cu,Aeq,rl,ru);p2=s2['obj'];
 Aub=e.A_ub.tocsr();A3=sp.vstack([Aeq,Aub],format='csr');rl3=np.r_[rl,np.array([-highspy.kHighsInf])];ru3=np.r_[ru,np.array([p2+1e-9*max(1.,abs(p2))])]
 c3=np.zeros(3*R);c3[:R]=e.w
 s3=lp_solve(c3,cl2,cu,A3,rl3,ru3)
 return {'mu':mu,'s2':p2,'stages':[s1,s2,s3]}

def vertex_audit(d):
 A=d['A'];x=d['x'];y=d['y'];rc=d['rc'];cl=d['cl'];cu=d['cu'];rl=d['rl'];ru=d['ru'];
 station=np.asarray(d['c']-A.T@y-rc)
 act=np.asarray(A@x)
 lo=np.maximum(cl-x,0);up=np.maximum(x-cu,0)
 rlo=np.maximum(rl-act,0);rup=np.maximum(act-ru,0)
 # finite-side dual-sign checks; equality rows may have either sign.
 invalid_col=max(float(np.max(np.maximum(rc[(np.isfinite(cl)&(rc<0))],0))) if False else 0.,0.)
 linf=0.5*highspy.kHighsInf
 finite_cl=cl>-linf;finite_cu=cu<linf;finite_rl=rl>-linf;finite_ru=ru<linf
 bad_cl=np.where((rc>1e-8)&~finite_cl)[0];bad_cu=np.where((rc<-1e-8)&~finite_cu)[0]
 bad_rl=np.where((y>1e-8)&~finite_rl)[0];bad_ru=np.where((y<-1e-8)&~finite_ru)[0]
 # dual lower bound objective, choosing the active bound implied by multiplier sign.
 colb=np.where(rc>=0,cl,cu);rowb=np.where(y>=0,rl,ru)
 colfinite=np.where(rc>=0,finite_cl,finite_cu);rowfinite=np.where(y>=0,finite_rl,finite_ru)
 dobj=float(np.sum(rc[colfinite]*colb[colfinite])+np.sum(y[rowfinite]*rowb[rowfinite]))
 return {'primal_bound_violation':float(max(lo.max(initial=0),up.max(initial=0))),
  'primal_row_violation':float(max(rlo.max(initial=0),rup.max(initial=0))),
  'stationarity_inf':float(np.max(np.abs(station))),
  'dual_objective_gap':float(abs(dobj-d['obj'])),'bad_col_dual_signs':int(len(bad_cl)+len(bad_cu)),'bad_row_dual_signs':int(len(bad_rl)+len(bad_ru)),
  'alpha':np.maximum(rc,0),'beta':np.maximum(-rc,0),'gamma':np.maximum(y,0),'delta':np.maximum(-y,0),'act':act,'dobj':dobj}

def cross_comp(di,dj,ai,bi,gi,diu):
 # all products lambda_i * slack_j needed for complementarity to persist on a convex patch
 cj=[np.maximum(dj['x']-dj['cl'],0),np.maximum(dj['cu']-dj['x'],0),np.maximum(dj['act']-dj['rl'],0),np.maximum(dj['ru']-dj['act'],0)]
 mult=[ai,bi,gi,diu]
 vals=[]
 for l,m in zip(mult,cj):
  finite=np.isfinite(m);vals.append(float(np.max(np.abs(l[finite]*m[finite]),initial=0)))
 return vals

def patch_certificate(verts,check_unique=False):
 audits=[vertex_audit(v) for v in verts]
 crossmax=[0.,0.,0.,0.]
 for i,a in enumerate(audits):
  for j,v in enumerate(verts):
   vals=cross_comp(v,verts[j],a['alpha'],a['beta'],a['gamma'],a['delta'])
   crossmax=[max(x,y) for x,y in zip(crossmax,vals)]
 maxa={k:max(x[k] for x in audits) for k in ['primal_bound_violation','primal_row_violation','stationarity_inf','dual_objective_gap','bad_col_dual_signs','bad_row_dual_signs']}
 basic=int(highspy.HighsBasisStatus.kBasic)
 common_basic_cols=int(np.sum(np.logical_and.reduce([v['basis_col_status']==basic for v in verts])))
 common_basic_rows=int(np.sum(np.logical_and.reduce([v['basis_row_status']==basic for v in verts])))
 result={'vertex_max_residuals':maxa,'max_cross_complementarity_products':{'col_lower':crossmax[0],'col_upper':crossmax[1],'row_lower':crossmax[2],'row_upper':crossmax[3]},'all_vertex_duality_ok':max(maxa['primal_bound_violation'],maxa['primal_row_violation'],maxa['stationarity_inf'],maxa['dual_objective_gap'])<1e-7 and maxa['bad_col_dual_signs']==0 and maxa['bad_row_dual_signs']==0,'convex_patch_complementarity_ok':max(crossmax)<1e-7,'common_basic_columns_across_vertices':common_basic_cols,'common_basic_rows_across_vertices':common_basic_rows}
 if check_unique:
  alpha=np.mean([a['alpha'] for a in audits],axis=0);beta=np.mean([a['beta'] for a in audits],axis=0)
  gamma=np.mean([a['gamma'] for a in audits],axis=0);delta=np.mean([a['delta'] for a in audits],axis=0)
  fixed=(alpha>1e-10)|(beta>1e-10);free=np.flatnonzero(~fixed)
  neq=e.A_eq.shape[0];A=verts[0]['A'];active_rows=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=neq))
  B=sp.vstack([e.A_eq[:,free],A[active_rows][:,free]],format='csr')
  sr=int(structural_rank(B))
  res={'n_free_columns_after_positive_dual_bounds':int(len(free)),'n_active_inequality_rows':int(len(active_rows)),'constraint_matrix_shape':[int(B.shape[0]),int(B.shape[1])],'structural_rank':sr,'structurally_full_column_rank':bool(sr==len(free))}
  try:
   from scipy.sparse.linalg import splu
   gram=(B.T@B).tocsc();lu=splu(gram,diag_pivot_thresh=0.0);diag=np.abs(lu.U.diagonal())
   res['gram_sparse_lu_succeeded']=True;res['gram_lu_min_abs_pivot']=float(diag.min(initial=np.inf));res['gram_lu_max_abs_pivot']=float(diag.max(initial=0.))
  except Exception as ex:res['gram_sparse_lu_succeeded']=False;res['gram_sparse_lu_error']=str(ex)
  result['stage3_uniqueness_rank_check']=res
 return result


# Two overlapping rectangles form an L-shaped two-parameter region that
# contains the full reference path while excluding the sampled low-O2/high-
# glucose chamber found by the full bounding-box probe.
regions={
 'upper_oxygen':{'q_glc':[2.0,3.5,5.0],'q_o2':[9.25,15.625,22.0]},
 'lower_glucose':{'q_glc':[1.0,1.75,2.5],'q_o2':[5.0,13.5,22.0]}}
cache={};start=time.time();certs=[]
def get(q):
 key=tuple(np.round(q,12))
 if key not in cache:cache[key]=solve3(np.array(q,float))
 return cache[key]
def tri_grid(region_name,conf):
 gs=conf['q_glc'];os=conf['q_o2'];out=[]
 for i in range(len(gs)-1):
  for j in range(len(os)-1):
   p00=np.array([gs[i],os[j]]);p10=np.array([gs[i+1],os[j]]);p01=np.array([gs[i],os[j+1]]);p11=np.array([gs[i+1],os[j+1]])
   out.extend([(p00,p10,p11),(p00,p11,p01)])
 for ti,qs in enumerate(out):
  sols=[get(q) for q in qs];stages=[]
  for si in range(3):
   cc=patch_certificate([z['stages'][si] for z in sols],check_unique=(si==2));cc['stage']=si+1;stages.append(cc)
  certs.append({'region':region_name,'triangle_index':ti,'vertices':[q.tolist() for q in qs],'stages':stages,
   'mu_vertex_values':[z['mu'] for z in sols],'s2_vertex_values':[z['s2'] for z in sols]})
  print(f'{region_name} tri {ti+1}/{len(out)} '+','.join(str(x['convex_patch_complementarity_ok']) for x in stages),flush=True)
for name,conf in regions.items():tri_grid(name,conf)
# Compare the affine maps inferred from each region's stage-3 triangle vertices
# and verify the reference path is contained in this L-shaped union.
R=e.R;Klist=[];v0=None
for tri in certs:
 qs=np.asarray(tri['vertices']);ix=[list(cache).index(tuple(np.round(q,12))) for q in qs];vv=np.stack([cache[tuple(np.round(q,12))]['stages'][2]['x'][:R] for q in qs]);dQ=np.column_stack([qs[1]-qs[0],qs[2]-qs[0]]);dV=np.column_stack([vv[1]-vv[0],vv[2]-vv[0]]);Klist.append(dV@np.linalg.inv(dQ))
Kref=Klist[0]
way=np.array([[5.,22.],[4.2,18.5],[3.4,15.],[2.7,12.],[2.,9.],[1.5,7.],[1.2,5.5],[1.,5.]])
def in_union(q):
 g,o=q;return (2-1e-10<=g<=5+1e-10 and 9.25-1e-10<=o<=22+1e-10) or (1-1e-10<=g<=2.5+1e-10 and 5-1e-10<=o<=22+1e-10)
path_grid=np.vstack([a+(b-a)*t for a,b in zip(way[:-1],way[1:]) for t in np.linspace(0,1,1001)])
allpass=all(st['all_vertex_duality_ok'] and st['convex_patch_complementarity_ok'] for tr in certs for st in tr['stages'])
rankpass=all(tr['stages'][2]['stage3_uniqueness_rank_check']['structurally_full_column_rank'] and tr['stages'][2]['stage3_uniqueness_rank_check']['gram_sparse_lu_succeeded'] for tr in certs)
out={'description':'Finite primal-dual convex-interpolation certificate over the union of two overlapping uptake rectangles. Each rectangle is exactly tiled by the listed triangles. This is a global claim on the explicit 2D L-shaped domain only, not on the full [1,5]x[5,22] bounding box or all exchange bounds.',
 'regions':regions,'n_unique_vertex_solves':len(cache),'n_triangles':len(certs),'solver':'HiGHS 1.16.0 simplex, presolve off; primal/dual feasibility 1e-7; hybrid lex bands 1e-9',
 'all_triangle_stage_certificates_pass':allpass,'all_stage3_uniqueness_checks_pass':rankpass,
 'worst_residuals':{k:max(tr['stages'][si]['vertex_max_residuals'][k] for tr in certs for si in range(3)) for k in ['primal_bound_violation','primal_row_violation','stationarity_inf','dual_objective_gap']},
 'max_cross_complementarity':max(max(max(st['max_cross_complementarity_products'].values()) for st in tr['stages']) for tr in certs),
 'min_stage3_gram_lu_pivot':min(tr['stages'][2]['stage3_uniqueness_rank_check']['gram_lu_min_abs_pivot'] for tr in certs),
 'stage1_mu_range':[min(min(tr['mu_vertex_values']) for tr in certs),max(max(tr['mu_vertex_values']) for tr in certs)],
 'stage2_s2_range':[min(min(tr['s2_vertex_values']) for tr in certs),max(max(tr['s2_vertex_values']) for tr in certs)],
 'affine_map_consistency':{'max_pairwise_K_L1_difference':float(max(np.abs(a-b).sum() for a in Klist for b in Klist)),'all_maps_match_reference_K_within_1e-7':bool(max(np.abs(a-Kref).sum() for a in Klist)<1e-7)},
 'reference_path_coverage':{'dense_probe_points':len(path_grid),'all_in_union':bool(all(in_union(q) for q in path_grid))},
 'triangles':certs,'wall_seconds':time.time()-start}
(ROOT/'v6_glc_o2_lshaped_global_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
arr={'q':np.array(list(cache.keys()),float),'mu':np.array([cache[k]['mu'] for k in cache]),'s2':np.array([cache[k]['s2'] for k in cache]),'K_regions':np.stack(Klist)}
for si in range(3):
 for field in ['x','rowx','y','rc','cl','cu','rl','ru','basis_col_status','basis_row_status']:
  arr[f's{si+1}_{field}']=np.stack([cache[k]['stages'][si][field] for k in cache])
 arr[f's{si+1}_objective']=np.array([cache[k]['stages'][si]['obj'] for k in cache])
np.savez_compressed(ROOT/'v6_glc_o2_lshaped_global_witnesses.npz',**arr)
print(json.dumps({k:v for k,v in out.items() if k not in ('triangles','regions')},indent=2))
