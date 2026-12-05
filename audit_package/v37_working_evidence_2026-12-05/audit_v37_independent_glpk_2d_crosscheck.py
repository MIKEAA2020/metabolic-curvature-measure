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
import swiglpk as glp

ROOT=Path('/home/user')
OUT=ROOT/'audit_package/V37_INDEPENDENT_GLPK_2D_CROSSCHECK.json'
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
 if stage==3: glp.glp_set_row_bnds(p,nrows,glp.GLP_UP,0.,float(s2)+1e-9*max(1.,abs(float(s2))))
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
 objval=float(glp.glp_get_obj_val(p));glp.glp_delete_prob(p)
 return x,objval,rc

witness=np.load(WIT);Q=np.asarray(witness['q'],float);cert=json.loads((ROOT/'v6_glc_o2_lshaped_global_certificate.json').read_text())
# independent input hashes to make the rebuild reproducible
out={'status':'Independent raw-JSON rebuild cross-check using GLPK; no COBRApy/LPEngine imports.','method':'Raw BiGG JSON assembly + GLPK 5.0; no COBRApy/LPEngine imports.','model_path':str(MODEL),'model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'n_reactions':R,'n_metabolites':M,'n_vertices':len(Q),'n_stage_solves':0,'vertices':[],'solver':'GLPK 5.0 simplex; tol_bnd=tol_dj=1e-9; presolve on','independence_note':'This uses a separately written builder and a distinct simplex backend from the SciPy/HiGHS and archived LPEngine/highspy runs. It is still floating-point validation, not an exact proof.','glpk_stage3_fluxes':[]}
t0=time.time()
for i,q in enumerate(Q):
 x1,o1,_rc1=solve_stage(q,1);mu=float(x1[bio]);x2,o2,_rc2=solve_stage(q,2,mu=mu);s2=float(o2);x3,o3,rc3=solve_stage(q,3,mu=mu,s2=s2);out.setdefault('_glpk_s3_rc',[]).append(rc3.tolist());out['glpk_stage3_fluxes'].append(x3[:R].tolist())
 ref1=witness['s1_x'][i];ref2=witness['s2_x'][i];ref3=witness['s3_x'][i]
 diffs={'stage1_flux_inf':float(np.max(np.abs(x1[:R]-ref1[:R]))),'stage2_flux_inf':float(np.max(np.abs(x2[:R]-ref2[:R]))),'stage3_flux_inf':float(np.max(np.abs(x3[:R]-ref3[:R]))),'stage1_mu_abs':abs(mu-float(witness['mu'][i])),'stage2_s2_abs':abs(s2-float(witness['s2'][i]))}
 out['vertices'].append({'index':i,'q':q.tolist(),'glpk_mu':mu,'highs_mu':float(witness['mu'][i]),'glpk_s2':s2,'highs_s2':float(witness['s2'][i]),'glpk_stage3_objective':o3,'highs_stage3_objective':float(w@ref3[:R]),'stage3_objective_abs':abs(o3-float(w@ref3[:R])),'glpk_stage3_parsimony':float(np.sum(x3[R:])),'highs_stage3_parsimony':float(np.sum(ref3[R:])),**diffs})
 out['n_stage_solves']+=3
 print(f"{i+1:02d}/{len(Q)} q={q.tolist()} diff3={diffs['stage3_flux_inf']:.3g} mu={diffs['stage1_mu_abs']:.3g} s2={diffs['stage2_s2_abs']:.3g}",flush=True)
# Compare positive-bound reduced-cost masks that feed the exact active-rank
# matrices. This is a numerical cross-backend check, not an exact positivity proof.
g_rc=np.asarray(out.pop('_glpk_s3_rc'),float);active_sets=[]
for tr in cert['triangles']:
 ids=[int(np.where(np.all(np.round(Q,12)==np.round(q,12),axis=1))[0][0]) for q in tr['vertices']]
 hrc=witness['s3_rc'][ids];grc=g_rc[ids]
 hfix=(np.mean(np.maximum(hrc,0),axis=0)>1e-10)|(np.mean(np.maximum(-hrc,0),axis=0)>1e-10)
 gfix=(np.mean(np.maximum(grc,0),axis=0)>1e-10)|(np.mean(np.maximum(-grc,0),axis=0)>1e-10)
 active_sets.append({'region':tr['region'],'triangle_index':tr['triangle_index'],'highs_fixed_count':int(hfix.sum()),'glpk_fixed_count':int(gfix.sum()),'same_fixed_mask':bool(np.array_equal(hfix,gfix)),'symmetric_difference_count':int(np.sum(hfix!=gfix)),'glpk_fixed_global_column_indices':np.flatnonzero(gfix).astype(int).tolist(),'min_mean_abs_highs_positive_reduced_cost':float(np.min(np.abs(np.mean(hrc,axis=0)[hfix]))) if hfix.any() else None,'min_mean_abs_glpk_positive_reduced_cost':float(np.min(np.abs(np.mean(grc,axis=0)[gfix]))) if gfix.any() else None})
out['stage3_active_bound_mask_comparison']=active_sets
out['all_triangle_active_bound_masks_match']=all(x['same_fixed_mask'] for x in active_sets)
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
np.savez_compressed(ROOT/'audit_package/V37_INDEPENDENT_GLPK_2D_WITNESSES.npz',q=Q,stage3_flux=GX,triangle_K=Kgl,global_affine_coefficients=coef)
out['active_mask_caveat']='A mismatch is an auxiliary reduced-cost threshold-mask comparison and is not, by itself, a failure of the selected-flux or objective cross-check. The affine-map/KKT certificate should be audited independently of any shared mask heuristic.'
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
