#!/usr/bin/env python3
"""Independent GLPK rebuild/check of the V6 L-shaped certificate vertices.

This deliberately does NOT import COBRApy or LPEngine. It reads the locked
BiGG JSON directly, constructs the split-variable LP matrices from raw
reaction/metabolite records, and solves all 3 stages with GLPK. It compares
stage objectives and selected fluxes against the deposited HiGHS witnesses.
It is a cross-implementation/backend check, not an exact-arithmetic proof.
"""
from pathlib import Path
from decimal import Decimal
import json, hashlib, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import structural_rank
from scipy.sparse.linalg import splu
import swiglpk as glp

ROOT=Path('/home/user')
OUT=ROOT/'audit_package/V37_INDEPENDENT_GLPK_KKT_RANK.json'
WIT_OUT=ROOT/'audit_package/V37_INDEPENDENT_GLPK_KKT_RANK.npz'
MODEL=ROOT/'revision_reproducibility/data/bigg_models/iJO1366.json'
WIT=ROOT/'v6_glc_o2_lshaped_global_witnesses.npz'
model=json.loads(MODEL.read_text(), parse_float=Decimal, parse_int=Decimal)
rxns=model['reactions']; mets=model['metabolites']; R=len(rxns); M=len(mets)
rxn_ids=[r['id'] for r in rxns]; ridx={x:i for i,x in enumerate(rxn_ids)}
midx={m['id']:i for i,m in enumerate(mets)}
# Model FBA objective comes directly from objective_coefficient fields.
obj=np.array([float(r.get('objective_coefficient',Decimal(0))) for r in rxns])
bi=np.flatnonzero(obj)
if len(bi)!=1: raise RuntimeError(f'expected one biomass objective, found {len(bi)}')
bio=int(bi[0]); ig=ridx['EX_glc__D_e']; io=ridx['EX_o2_e']
w=np.random.default_rng(20240901).uniform(.5,1.5,R)
# Build one sparse coordinate representation from the raw JSON, independent of LPEngine.
I=[];J=[];V=[]
for rj,r in enumerate(rxns):
 for met,val in r['metabolites'].items():
  I.append(midx[met]+1);J.append(rj+1);V.append(float(val))
for j in range(R):
 row=M+j+1
 I.extend([row,row,row]);J.extend([j+1,R+j+1,2*R+j+1]);V.extend([1.,-1.,1.])
NE=len(V)
IA=glp.intArray(NE+1);JA=glp.intArray(NE+1);AR=glp.doubleArray(NE+1)
for k,(i,j,v) in enumerate(zip(I,J,V),start=1): IA[k]=i;JA[k]=j;AR[k]=v
def set_bound(prob,col,lo,up):
 if lo is None and up is None: glp.glp_set_col_bnds(prob,col,glp.GLP_FR,0,0)
 elif lo is None: glp.glp_set_col_bnds(prob,col,glp.GLP_UP,0,float(up))
 elif up is None: glp.glp_set_col_bnds(prob,col,glp.GLP_LO,float(lo),0)
 elif float(lo)==float(up): glp.glp_set_col_bnds(prob,col,glp.GLP_FX,float(lo),float(up))
 else: glp.glp_set_col_bnds(prob,col,glp.GLP_DB,float(lo),float(up))

def solve_stage(q,stage,mu=None,s2=None):
 lb=np.array([float(r['lower_bound']) for r in rxns]); ub=np.array([float(r['upper_bound']) for r in rxns])
 lb[ig]=-float(q[0]);lb[io]=-float(q[1])
 lo=np.r_[lb,np.zeros(R),np.zeros(R)];up=np.r_[ub,np.maximum(ub,0),np.maximum(-lb,0)]
 if stage>=2: lo[bio]=max(lo[bio],float(mu)-1e-9*max(1.,abs(float(mu))))
 nrows=M+R+(1 if stage==3 else 0)
 p=glp.glp_create_prob();glp.glp_set_obj_dir(p,glp.GLP_MIN);glp.glp_add_cols(p,3*R);glp.glp_add_rows(p,nrows)
 for k in range(3*R): set_bound(p,k+1,lo[k],up[k])
 for k in range(M+R): glp.glp_set_row_bnds(p,k+1,glp.GLP_FX,0.,0.)
 rl=np.zeros(nrows);ru=np.zeros(nrows)
 if stage==3:
  cap=float(s2)+1e-9*max(1.,abs(float(s2)));glp.glp_set_row_bnds(p,nrows,glp.GLP_UP,0.,cap);rl[-1]=-np.inf;ru[-1]=cap
 if stage==3:
  nmat=NE+2*R; ia=glp.intArray(nmat+1);ja=glp.intArray(nmat+1);ar=glp.doubleArray(nmat+1)
  for k in range(1,NE+1): ia[k]=IA[k];ja[k]=JA[k];ar[k]=AR[k]
  row=nrows
  for j in range(R):
   k=NE+2*j+1;ia[k]=row;ja[k]=R+j+1;ar[k]=1.
   ia[k+1]=row;ja[k+1]=2*R+j+1;ar[k+1]=1.
  glp.glp_load_matrix(p,nmat,ia,ja,ar)
 else:
  glp.glp_load_matrix(p,NE,IA,JA,AR)
 if stage==1:
  for j,c in enumerate(obj): glp.glp_set_obj_coef(p,j+1,-float(c))
 elif stage==2:
  for j in range(R,3*R): glp.glp_set_obj_coef(p,j+1,1.)
 else:
  for j,c in enumerate(w): glp.glp_set_obj_coef(p,j+1,float(c))
 parm=glp.glp_smcp();glp.glp_init_smcp(parm);parm.msg_lev=glp.GLP_MSG_OFF;parm.tol_bnd=1e-9;parm.tol_dj=1e-9;parm.presolve=glp.GLP_ON
 rc=glp.glp_simplex(p,parm);status=glp.glp_get_status(p)
 if rc!=0 or status!=glp.GLP_OPT:
  stat=glp.glp_get_status(p);glp.glp_delete_prob(p);raise RuntimeError(f'GLPK fail stage {stage} rc={rc} status={stat} q={q}')
 x=np.array([glp.glp_get_col_prim(p,j+1) for j in range(3*R)])
 rc=np.array([glp.glp_get_col_dual(p,j+1) for j in range(3*R)])
 y=np.array([glp.glp_get_row_dual(p,j+1) for j in range(nrows)])
 objval=float(glp.glp_get_obj_val(p));glp.glp_delete_prob(p)
 return {'x':x,'obj':objval,'rc':rc,'y':y,'lo':lo,'up':up,'rl':rl,'ru':ru}

witness=np.load(WIT);Q=np.asarray(witness['q'],float);cert=json.loads((ROOT/'v6_glc_o2_lshaped_global_certificate.json').read_text())
# independent input hashes to make the rebuild reproducible
out={'status':'Independent raw-JSON GLPK KKT/cross-complementarity and active-rank diagnostic.','method':'Raw BiGG JSON assembly + GLPK 5.0; no COBRApy/LPEngine imports.','model_path':str(MODEL),'model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'n_reactions':R,'n_metabolites':M,'n_vertices':len(Q),'n_stage_solves':0,'vertices':[],'solver':'GLPK 5.0 simplex; tol_bnd=tol_dj=1e-9; presolve on','independence_note':'Distinct raw-JSON builder and simplex backend. Checks remain floating-point and tolerance-dependent.','glpk_stage3_fluxes':[]}
t0=time.time();s3sol=[];allsol=[[],[],[]]
for i,q in enumerate(Q):
 st1=solve_stage(q,1);mu=float(st1['x'][bio]);st2=solve_stage(q,2,mu=mu);s2=float(st2['obj']);st3=solve_stage(q,3,mu=mu,s2=s2);allsol[0].append(st1);allsol[1].append(st2);allsol[2].append(st3);s3sol.append(st3);out['glpk_stage3_fluxes'].append(st3['x'][:R].tolist())
 ref1=witness['s1_x'][i];ref2=witness['s2_x'][i];ref3=witness['s3_x'][i]
 diffs={'stage1_flux_inf':float(np.max(np.abs(st1['x'][:R]-ref1[:R]))),'stage2_flux_inf':float(np.max(np.abs(st2['x'][:R]-ref2[:R]))),'stage3_flux_inf':float(np.max(np.abs(st3['x'][:R]-ref3[:R]))),'stage1_mu_abs':abs(mu-float(witness['mu'][i])),'stage2_s2_abs':abs(s2-float(witness['s2'][i]))}
 out['vertices'].append({'index':i,'q':q.tolist(),'glpk_mu':mu,'highs_mu':float(witness['mu'][i]),'glpk_s2':s2,'highs_s2':float(witness['s2'][i]),'glpk_stage3_objective':st3['obj'],'highs_stage3_objective':float(w@ref3[:R]),'stage3_objective_abs':abs(st3['obj']-float(w@ref3[:R])),'glpk_stage3_parsimony':float(np.sum(st3['x'][R:])),'highs_stage3_parsimony':float(np.sum(ref3[R:])),**diffs})
 out['n_stage_solves']+=3
 print(f"{i+1:02d}/{len(Q)} q={q.tolist()} diff3={diffs['stage3_flux_inf']:.3g} mu={diffs['stage1_mu_abs']:.3g} s2={diffs['stage2_s2_abs']:.3g}",flush=True)
# Independently check GLPK KKT identities and cross-vertex complementarity for all three lexicographic stages.
Aeq=sp.coo_matrix((np.asarray(V,float),(np.asarray(I,int)-1,np.asarray(J,int)-1)),shape=(M+R,3*R)).tocsr()
cap=sp.csr_matrix((np.ones(2*R),(np.zeros(2*R,dtype=int),np.r_[np.arange(R,2*R),np.arange(2*R,3*R)])),shape=(1,3*R))
A3=sp.vstack([Aeq,cap],format='csr');As=[Aeq,Aeq,A3]
c1=np.r_[-obj,np.zeros(2*R)];c2=np.r_[np.zeros(R),np.ones(2*R)];c3=np.r_[w,np.zeros(2*R)];cs=[c1,c2,c3]
GX=np.asarray(out['glpk_stage3_fluxes'],float);g_rc=np.stack([z['rc'] for z in s3sol]);g_y=np.stack([z['y'] for z in s3sol])
stage_kkt=[];stage_multsets=[];stage_slacksets=[]
for si,solutions in enumerate(allsol):
 vk=[];mult_i=[];slack_i=[];A=As[si];c=cs[si]
 for i,z in enumerate(solutions):
  x=z['x'];rc=z['rc'];y=z['y'];act=np.asarray(A@x).ravel();lo,up,rl,ru=z['lo'],z['up'],z['rl'],z['ru']
  flo=np.isfinite(lo);fup=np.isfinite(up);frl=np.isfinite(rl);fru=np.isfinite(ru)
  bviol=max(float(np.max(np.maximum(lo[flo]-x[flo],0),initial=0)),float(np.max(np.maximum(x[fup]-up[fup],0),initial=0)))
  rviol=max(float(np.max(np.maximum(rl[frl]-act[frl],0),initial=0)),float(np.max(np.maximum(act[fru]-ru[fru],0),initial=0)))
  station=float(np.max(np.abs(c-np.asarray(A.T@y).ravel()-rc)))
  badcol=int(np.sum((rc>1e-8)&~flo)+np.sum((rc< -1e-8)&~fup));badrow=int(np.sum((y>1e-8)&~frl)+np.sum((y< -1e-8)&~fru))
  cb=np.where(rc>=0,lo,up);rb=np.where(y>=0,rl,ru);cf=np.isfinite(cb);rf=np.isfinite(rb)
  dobj=float(np.sum(rc[cf]*cb[cf])+np.sum(y[rf]*rb[rf]));gap=abs(dobj-z['obj'])
  vk.append({'vertex_index':i,'bound_violation':bviol,'row_violation':rviol,'stationarity_inf':station,'dual_objective_gap':gap,'bad_col_dual_signs':badcol,'bad_row_dual_signs':badrow})
  slo=np.where(flo,x-lo,0.);sup=np.where(fup,up-x,0.);srl=np.where(frl,act-rl,0.);sru=np.where(fru,ru-act,0.)
  slack_i.append((slo,sup,srl,sru));mult_i.append((np.maximum(rc,0),np.maximum(-rc,0),np.maximum(y,0),np.maximum(-y,0)))
 stage_kkt.append(vk);stage_multsets.append(mult_i);stage_slacksets.append(slack_i)
out['stage_glpk_vertex_kkt']=stage_kkt
out['all_stage_glpk_vertex_kkt_pass_1e-7']=all(max(z['bound_violation'],z['row_violation'],z['stationarity_inf'],z['dual_objective_gap'])<1e-7 and z['bad_col_dual_signs']==0 and z['bad_row_dual_signs']==0 for vk in stage_kkt for z in vk)
out['worst_vertex_kkt_residual_by_stage']=[max(max(z['bound_violation'],z['row_violation'],z['stationarity_inf'],z['dual_objective_gap']) for z in vk) for vk in stage_kkt]
# Check every vertex's dual multipliers against every other vertex's primal slacks on each triangle.
stage_patch_cross=[]
for si in range(3):
 tri_results=[]
 for tr in cert['triangles']:
  ids=[int(np.where(np.all(np.round(Q,12)==np.round(q,12),axis=1))[0][0]) for q in tr['vertices']];cross=[0.,0.,0.,0.]
  for ii in ids:
   al,be,ga,de=stage_multsets[si][ii]
   for jj in ids:
    slo,sup,srl,sru=stage_slacksets[si][jj]
    for kk,(mult,slack) in enumerate(zip((al,be,ga,de),(slo,sup,srl,sru))):cross[kk]=max(cross[kk],float(np.max(np.abs(mult*slack),initial=0)))
  tri_results.append({'region':tr['region'],'triangle_index':tr['triangle_index'],'cross_complementarity_by_side':{'col_lower':cross[0],'col_upper':cross[1],'row_lower':cross[2],'row_upper':cross[3]},'max_cross_complementarity':max(cross),'pass_1e-7':max(cross)<1e-7})
 stage_patch_cross.append(tri_results)
out['stage_patch_cross_complementarity']=stage_patch_cross
out['all_stage_triangle_cross_complementarity_pass_1e-7']=all(z['pass_1e-7'] for st in stage_patch_cross for z in st)
out['max_triangle_cross_complementarity_by_stage']=[max(z['max_cross_complementarity'] for z in st) for st in stage_patch_cross]
# Legacy aliases make it explicit that the active-mask/rank checks below are stage 3.
vertex_kkt=stage_kkt[2];multsets=stage_multsets[2];slacksets=stage_slacksets[2]
out['all_stage3_glpk_vertex_kkt_pass_1e-7']=all(max(z['bound_violation'],z['row_violation'],z['stationarity_inf'],z['dual_objective_gap'])<1e-7 and z['bad_col_dual_signs']==0 and z['bad_row_dual_signs']==0 for z in vertex_kkt)
active_sets=[]
for ti,tr in enumerate(cert['triangles']):
 ids=[int(np.where(np.all(np.round(Q,12)==np.round(q,12),axis=1))[0][0]) for q in tr['vertices']]
 hrc=witness['s3_rc'][ids];grc=g_rc[ids]
 hfix=(np.mean(np.maximum(hrc,0),axis=0)>1e-10)|(np.mean(np.maximum(-hrc,0),axis=0)>1e-10)
 gfix=(np.mean(np.maximum(grc,0),axis=0)>1e-10)|(np.mean(np.maximum(-grc,0),axis=0)>1e-10)
 cross=[0.,0.,0.,0.]
 for ii in ids:
  al,be,ga,de=multsets[ii]
  for jj in ids:
   slo,sup,srl,sru=slacksets[jj]
   for kk,(mult,slack) in enumerate(zip((al,be,ga,de),(slo,sup,srl,sru))):cross[kk]=max(cross[kk],float(np.max(np.abs(mult*slack),initial=0)))
 # Structural/numerical full-column-rank check using the GLPK reduced-cost bound mask.
 free=np.flatnonzero(~gfix); ga=np.mean(np.maximum(g_y[ids],0),axis=0); de=np.mean(np.maximum(-g_y[ids],0),axis=0)
 active_rows=np.flatnonzero((ga+de>1e-10)&(np.arange(len(ga))>=M+R))
 B=sp.vstack([Aeq[:,free],A3[active_rows][:,free]],format='csr');sr=int(structural_rank(B));rank={'n_fixed_columns':int(gfix.sum()),'n_free_columns':int(len(free)),'n_active_inequality_rows':int(len(active_rows)),'matrix_shape':[int(B.shape[0]),int(B.shape[1])],'structural_rank':sr,'structurally_full_column_rank':bool(sr==len(free))}
 try:
  lu=splu((B.T@B).tocsc(),diag_pivot_thresh=0.0);piv=np.abs(lu.U.diagonal());rank.update({'gram_sparse_lu_succeeded':True,'gram_lu_min_abs_pivot':float(piv.min(initial=np.inf)),'gram_lu_max_abs_pivot':float(piv.max(initial=0.))})
 except Exception as ex:rank.update({'gram_sparse_lu_succeeded':False,'gram_sparse_lu_error':str(ex)})
 active_sets.append({'region':tr['region'],'triangle_index':tr['triangle_index'],'highs_fixed_count':int(hfix.sum()),'glpk_fixed_count':int(gfix.sum()),'same_fixed_mask':bool(np.array_equal(hfix,gfix)),'symmetric_difference_count':int(np.sum(hfix!=gfix)),'glpk_fixed_global_column_indices':np.flatnonzero(gfix).astype(int).tolist(),'min_mean_abs_highs_positive_reduced_cost':float(np.min(np.abs(np.mean(hrc,axis=0)[hfix]))) if hfix.any() else None,'min_mean_abs_glpk_positive_reduced_cost':float(np.min(np.abs(np.mean(grc,axis=0)[gfix]))) if gfix.any() else None,'glpk_cross_complementarity_by_side':{'col_lower':cross[0],'col_upper':cross[1],'row_lower':cross[2],'row_upper':cross[3]},'glpk_cross_complementarity_pass_1e-7':max(cross)<1e-7,'glpk_rank_check':rank})
out['stage3_active_bound_mask_comparison']=active_sets
out['all_triangle_active_bound_masks_match']=all(x['same_fixed_mask'] for x in active_sets)
out['all_triangle_glpk_cross_complementarity_pass_1e-7']=all(x['glpk_cross_complementarity_pass_1e-7'] for x in active_sets)
out['all_triangle_glpk_rank_checks_full_and_lu']=all(x['glpk_rank_check']['structurally_full_column_rank'] and x['glpk_rank_check']['gram_sparse_lu_succeeded'] for x in active_sets)
out['worst_stage3_glpk_kkt_residual']=max(max(z['bound_violation'],z['row_violation'],z['stationarity_inf'],z['dual_objective_gap']) for z in vertex_kkt)
out['max_triangle_glpk_cross_complementarity_product']=max(max(x['glpk_cross_complementarity_by_side'].values()) for x in active_sets)
out['min_glpk_rank_gram_lu_pivot']=min(x['glpk_rank_check'].get('gram_lu_min_abs_pivot',float('inf')) for x in active_sets)
# Reconstruct every triangle's selected stage-3 affine Jacobian directly from GLPK vertex fluxes.
GX=np.asarray(out['glpk_stage3_fluxes'],float); Karch=witness['K_regions']; Kgl=[]; krows=[]
for ti,tr in enumerate(cert['triangles']):
 ids=[int(np.where(np.all(np.round(Q,12)==np.round(q,12),axis=1))[0][0]) for q in tr['vertices']]
 dq=Q[ids[1:]]-Q[ids[0]]; df=GX[ids[1:]]-GX[ids[0]]
 kg=np.linalg.solve(dq,df).T; Kgl.append(kg); delta=kg-Karch[ti]
 krows.append({'region':tr['region'],'triangle_index':tr['triangle_index'],'max_abs_K_difference_vs_archived':float(np.max(np.abs(delta))),'max_L1_column_K_difference_vs_archived':float(np.max(np.sum(np.abs(delta),axis=0)))})
Kgl=np.stack(Kgl); out['triangle_K_crosscheck']=krows
out['max_abs_triangle_K_difference_vs_archived']=max(x['max_abs_K_difference_vs_archived'] for x in krows)
out['max_L1_column_triangle_K_difference_vs_archived']=max(x['max_L1_column_K_difference_vs_archived'] for x in krows)
out['max_pairwise_triangle_K_difference_L1_column']=max(float(np.max(np.sum(np.abs(Kgl[i]-Kgl[j]),axis=0))) for i in range(len(Kgl)) for j in range(i))
# Check the one common affine plane implied across all 18 vertices.
Afit=np.column_stack([np.ones(len(Q)),Q]); coef=np.linalg.lstsq(Afit,GX,rcond=None)[0]; resid=GX-Afit@coef
out['max_global_affine_plane_vertex_error']=float(np.max(np.abs(resid)))
np.savez_compressed(WIT_OUT,q=Q,stage3_flux=GX,stage3_rc=g_rc,stage3_row_dual=g_y,stage3_col_lower=np.stack([z['lo'] for z in s3sol]),stage3_col_upper=np.stack([z['up'] for z in s3sol]),stage3_row_lower=np.stack([z['rl'] for z in s3sol]),stage3_row_upper=np.stack([z['ru'] for z in s3sol]),triangle_K=Kgl,global_affine_coefficients=coef)
out.pop('glpk_stage3_fluxes',None)
out['active_mask_caveat']='Reduced-cost masks differ, but this audit separately checks GLPK KKT residuals, all cross-vertex complementary-slackness products, and the GLPK-derived rank matrix. A mask mismatch alone is not conclusive; assess these checks together.'
# Strict comparison tolerances are reported, not hidden.
for key in ['stage1_flux_inf','stage2_flux_inf','stage3_flux_inf','stage1_mu_abs','stage2_s2_abs','stage3_objective_abs']:
 vals=[v[key] for v in out['vertices']];out.setdefault('max_abs_differences',{})[key]=max(vals)
# Stages 1 and 2 may have nonunique optimizer faces; compare their optimal
# values, not arbitrary flux representatives. Stage 3 is the selected unique flux.
out['match_criterion']='Stage-1 growth value, stage-2 pFBA value, stage-3 tie-break objective and selected flux; stage-1/2 flux representatives are diagnostic only because those faces may be nonunique.'
out['cross_backend_match_at_1e-6']=(out['max_abs_differences']['stage1_mu_abs']<1e-6 and out['max_abs_differences']['stage2_s2_abs']<1e-6 and out['max_abs_differences']['stage3_objective_abs']<1e-6 and out['max_abs_differences']['stage3_flux_inf']<1e-6)
out['wall_seconds']=time.time()-t0
OUT.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='vertices'},indent=2))
