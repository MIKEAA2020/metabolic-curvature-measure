#!/usr/bin/env python3
"""All-row raw-JSON GLPK versus pinned HiGHS MOMA path backend audit.

Tests solver sensitivity across every deposited ordered path row. Uses the
pinned model and gene-bound semantics, solves each L1-MOMA LP independently
with GLPK 5.0, applies automatic matrix scaling with presolve disabled, and
reports per-stage objective/feasibility checks, flux-vector distances, and
row metrics. This is not an exact rational optimal-face proof or historical
solver identification.
"""
from pathlib import Path
import json, hashlib, time, sys
import numpy as np, pandas as pd
import swiglpk as glp
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
import importlib.machinery, importlib.util
ROOT=Path('/home/user'); A=ROOT/'audit_package'
MODEL=A/'m1_detector_inputs/data__bigg_models__iML1515.json'
ENGINE=A/'prediction_test/gse4706/model_source/lp_engine.py'
PATH=A/'multiplicity_inputs/m1_m3/m3_path.csv'
DEP=A/'V37_M3_MOMA_WT_RESTORATION_RERUN.csv'
OUT=A/'V37_M3_MOMA_GLPK_BACKEND_DIAGNOSTIC.json'
PROBE_OUT=A/'V37_M3_MOMA_GLPK_BACKEND_PROBE.json'

# Precisely reproduce the pinned HiGHS model/order, WT reference and KO semantics.
loader=importlib.machinery.SourceFileLoader('pinned_engine',str(ENGINE));spec=importlib.util.spec_from_loader(loader.name,loader);mod=importlib.util.module_from_spec(spec);loader.exec_module(mod)
model=load_json_model(str(MODEL)); co=linear_reaction_coefficients(model)
cb=np.zeros(len(model.reactions))
for r,c in co.items(): cb[model.reactions.index(r)]=c
bio_id=list(co.keys())[0].id
weights=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions))
eng=mod.LPEngine(model,weights,cb); bio_idx=eng.index[bio_id]; dnf=mod.gpr_dnf(model)
wt=eng.solve_lex(eng.lb0,eng.ub0,bio_idx)
if wt is None: raise RuntimeError('WT reference solve failed')
v_wt,mu_wt,s2_wt=wt
R=eng.R; rxn_ids=eng.rxn_ids
# Raw JSON matrix must align with the pinned model reaction order.
raw=json.loads(MODEL.read_text()); rawids=[r['id'] for r in raw['reactions']]
if rawids!=rxn_ids: raise RuntimeError('raw JSON reaction order differs from COBRA model order')
metids=[m['id'] for m in raw['metabolites']]; mi={m:i for i,m in enumerate(metids)}; ri={r:i for i,r in enumerate(rxn_ids)}
Srows=[]
for m in metids:
 entries=[]
 for r in raw['reactions']:
  c=r['metabolites'].get(m)
  if c is not None and float(c)!=0: entries.append((ri[r['id']],float(c)))
 Srows.append(entries)
M=len(Srows)

def bounds_for(gset):
 return mod.disabled_reactions(dnf,list(gset))
def ko_bounds(gset):
 lb=eng.lb0.copy(); ub=eng.ub0.copy()
 for rid in bounds_for(gset): lb[eng.index[rid]]=0.;ub[eng.index[rid]]=0.
 return lb,ub

def set_bnds(prob,j,lo,hi):
 if lo==hi: glp.glp_set_col_bnds(prob,j,glp.GLP_FX,float(lo),float(hi))
 elif np.isneginf(lo) and np.isposinf(hi): glp.glp_set_col_bnds(prob,j,glp.GLP_FR,0,0)
 elif np.isneginf(lo): glp.glp_set_col_bnds(prob,j,glp.GLP_UP,0,float(hi))
 elif np.isposinf(hi): glp.glp_set_col_bnds(prob,j,glp.GLP_LO,float(lo),0)
 else: glp.glp_set_col_bnds(prob,j,glp.GLP_DB,float(lo),float(hi))

def set_row(prob,row,items):
 inds=glp.intArray(len(items)+1); vals=glp.doubleArray(len(items)+1)
 for k,(j,c) in enumerate(items,1): inds[k]=int(j);vals[k]=float(c)
 glp.glp_set_mat_row(prob,row,len(items),inds,vals)

def glpk_moma(lb,ub,ref):
 # Variables [v, p, m], v-ref = p-m; objective sum(p+m).
 n=3*R; p=glp.glp_create_prob();glp.glp_set_obj_dir(p,glp.GLP_MIN);glp.glp_add_cols(p,n)
 for j in range(R):
  set_bnds(p,j+1,lb[j],ub[j]);glp.glp_set_obj_coef(p,j+1,0.)
  set_bnds(p,R+j+1,0.,5000.);glp.glp_set_obj_coef(p,R+j+1,1.)
  set_bnds(p,2*R+j+1,0.,5000.);glp.glp_set_obj_coef(p,2*R+j+1,1.)
 glp.glp_add_rows(p,M+R)
 for i,items in enumerate(Srows,1):
  glp.glp_set_row_bnds(p,i,glp.GLP_FX,0.,0.)
  set_row(p,i,[(j+1,c) for j,c in items])
 for k in range(R):
  row=M+k+1;glp.glp_set_row_bnds(p,row,glp.GLP_FX,float(ref[k]),float(ref[k]))
  set_row(p,row,[(k+1,1.),(R+k+1,-1.),(2*R+k+1,1.)])
 glp.glp_scale_prob(p,glp.GLP_SF_AUTO)
 parm=glp.glp_smcp();glp.glp_init_smcp(parm);parm.msg_lev=glp.GLP_MSG_OFF;parm.presolve=glp.GLP_OFF;parm.tol_bnd=1e-9;parm.tol_dj=1e-9
 rc=glp.glp_simplex(p,parm);status=glp.glp_get_status(p)
 if rc!=0 or status!=glp.GLP_OPT:
  glp.glp_delete_prob(p);raise RuntimeError(f'GLPK MOMA failed rc={rc} status={status}')
 v=np.array([glp.glp_get_col_prim(p,j+1) for j in range(R)]);pv=np.array([glp.glp_get_col_prim(p,R+j+1) for j in range(R)]);mv=np.array([glp.glp_get_col_prim(p,2*R+j+1) for j in range(R)]);obj=glp.glp_get_obj_val(p)
 link_res=max(abs(glp.glp_get_row_prim(p,M+k+1)-float(ref[k])) for k in range(R))
 link_reconstructed=float(np.max(np.abs(v-pv+mv-np.asarray(ref))))
 cone_violation=float(np.max(np.abs(v-np.asarray(ref))-pv-mv))
 direct_cost=float(pv.sum()+mv.sum())
 glp.glp_delete_prob(p);return v,float(obj),{'row_residual':float(link_res),'reconstructed_residual':link_reconstructed,'cone_violation':cone_violation,'direct_cost':direct_cost,'min_positive_aux':float(min(pv.min(),mv.min())),'max_positive_aux':float(max(pv.max(),mv.max()))}

def primal_residuals(v,lb,ub):
 sr=max((abs(sum(c*float(v[j]) for j,c in row)) for row in Srows),default=0.)
 bv=max(float(np.max(np.maximum(lb-v,0.))),float(np.max(np.maximum(v-ub,0.))))
 return float(sr),float(bv)

def highs_moma(lb,ub,ref):
 v=eng.solve_moma(lb,ub,ref)
 if v is None:raise RuntimeError('HiGHS MOMA failed')
 return v,float(np.abs(v-ref).sum())

single_solution_cache={}
def run_pair(g1,g2):
 seq=[]
 def both(label,genes,ref):
  lb,ub=ko_bounds(genes)
  if label.startswith('single_'):
   gene=next(iter(genes))
   if gene in single_solution_cache:
    vh,oh,vg,og,glpkdiag=single_solution_cache[gene]
   else:
    vh,oh=highs_moma(lb,ub,ref); vg,og,glpkdiag=glpk_moma(lb,ub,ref)
    single_solution_cache[gene]=(vh.copy(),oh,vg.copy(),og,glpkdiag)
  else:
   vh,oh=highs_moma(lb,ub,ref); vg,og,glpkdiag=glpk_moma(lb,ub,ref)
  srh,bvh=primal_residuals(vh,lb,ub);srg,bvg=primal_residuals(vg,lb,ub)
  rec={'stage':label,'objective_highs':oh,'objective_glpk':og,'objective_absdiff':abs(oh-og),'flux_l1_between_solvers':float(np.abs(vh-vg).sum()),'flux_maxabs_between_solvers':float(np.max(np.abs(vh-vg))),'highs_ref_distance':oh,'glpk_ref_distance':og,'glpk_objective_vs_flux_l1_absdiff':float(abs(og-np.abs(vg-ref).sum())),'glpk_primal_auxiliary_checks':glpkdiag,'highs_stoich_residual_inf':srh,'glpk_stoich_residual_inf':srg,'highs_bound_violation':bvh,'glpk_bound_violation':bvg}
  seq.append(rec);return vh,vg
 hi1,gl1=both('single_'+g1,{g1},v_wt);hi2,gl2=both('single_'+g2,{g2},v_wt)
 # double KO started from each single
 hid1,gld1=both('double_from_'+g1,{g1,g2},hi1);hid2,gld2=both('double_from_'+g2,{g1,g2},hi2)
 # terminal states in opposite single KO bounds
 hit1,glt1=both('terminal_g2_bounds_from_'+g1,{g2},hid1);hit2,glt2=both('terminal_g1_bounds_from_'+g2,{g1},hid2)
 metrics={
  'chi_between_double_states_highs':float(np.abs(hid1-hid2).sum()),'chi_between_double_states_glpk':float(np.abs(gld1-gld2).sum()),
  'h_ifirst_highs':float(np.abs(hit1-v_wt).sum()),'h_ifirst_glpk':float(np.abs(glt1-v_wt).sum()),
  'h_jfirst_highs':float(np.abs(hit2-v_wt).sum()),'h_jfirst_glpk':float(np.abs(glt2-v_wt).sum()),
  'h_asym_highs':float(np.abs(hit1-hit2).sum()),'h_asym_glpk':float(np.abs(glt1-glt2).sum()),
  'terminal_i_solver_distance':float(np.abs(hit1-glt1).sum()),'terminal_j_solver_distance':float(np.abs(hit2-glt2).sum())}
 return {'g1':g1,'g2':g2,'stages':seq,'metrics':metrics}

# By default process all deposited ordered rows. A narrow probe mode is only
# for follow-up diagnostics and writes a separate result file.
arch=pd.read_csv(PATH); pairs=list(zip(arch.g1.astype(str),arch.g2.astype(str)))
if '--probe' in sys.argv:
 pairs=[('b0048','b1606'),('b3738','b0721'),('b3731','b2277')]
t0=time.time();results=[]
for k,pair in enumerate(pairs,1):
 if k%10==0: print(f'solving ordered row {k}/{len(pairs)}',flush=True)
 results.append(run_pair(*pair))
by={(str(r.g1),str(r.g2)):r for r in arch.itertuples()}
for x in results:
 d=by[(x['g1'],x['g2'])]
 x['deposited_metrics']={'chi':float(d.chi),'h_ifirst':float(d.h_loop_ifirst),'h_jfirst':float(d.h_loop_jfirst),'h_asym':float(d.h_loop_asym)}
 x['backend_delta_vs_deposited']={'chi_highs':x['metrics']['chi_between_double_states_highs']-float(d.chi),'chi_glpk':x['metrics']['chi_between_double_states_glpk']-float(d.chi),'h_ifirst_highs':x['metrics']['h_ifirst_highs']-float(d.h_loop_ifirst),'h_ifirst_glpk':x['metrics']['h_ifirst_glpk']-float(d.h_loop_ifirst),'h_jfirst_highs':x['metrics']['h_jfirst_highs']-float(d.h_loop_jfirst),'h_jfirst_glpk':x['metrics']['h_jfirst_glpk']-float(d.h_loop_jfirst),'h_asym_highs':x['metrics']['h_asym_highs']-float(d.h_loop_asym),'h_asym_glpk':x['metrics']['h_asym_glpk']-float(d.h_loop_asym)}
summary={}
for field,depcol in [('chi','chi'),('h_ifirst','h_ifirst'),('h_jfirst','h_jfirst'),('h_asym','h_asym')]:
 if field=='chi': arr={b:np.array([r['metrics']['chi_between_double_states_'+b] for r in results],float) for b in ['highs','glpk']}
 else: arr={b:np.array([r['metrics'][field+'_'+b] for r in results],float) for b in ['highs','glpk']}
 target=np.array([r['deposited_metrics'][depcol] for r in results],float)
 summary[field]={'deposited_median':float(np.median(target)),'backend':{}}
 for backend,x in arr.items():
  delta=np.abs(x-target);summary[field]['backend'][backend]={'median_abs_error':float(np.median(delta)),'p95_abs_error':float(np.quantile(delta,.95)),'max_abs_error':float(delta.max()),'n_error_gt_1e-6':int(np.sum(delta>1e-6)),'n_error_gt_1':int(np.sum(delta>1)),'pearson_with_deposited':float(np.corrcoef(x,target)[0,1]) if np.std(x)>0 and np.std(target)>0 else None}
 if field=='chi':
  for cutoff in [1e-9,1e-6,1e-5,1e-3,1.0]:
   pos=target>cutoff;summary[field].setdefault('threshold_counts',{})[str(cutoff)]={'deposited':int(pos.sum()),**{b:int(np.sum(x>cutoff)) for b,x in arr.items()},'label_flips_vs_deposited':{b:int(np.sum((x>cutoff)!=pos)) for b,x in arr.items()}}
out={'status':'Probe-row objective/feasibility diagnostic.' if '--probe' in sys.argv else 'All-row independent raw-JSON GLPK 5.0 versus pinned HiGHS backend comparison for the ordered MOMA path sequence; raw-JSON stoichiometry, pinned gene-bound logic, same freshly computed WT pFBA reference.','n_ordered_rows':len(results),'n_unique_unordered_pairs':int(pd.Series([tuple(sorted((x['g1'],x['g2']))) for x in results]).nunique()),'n_cached_single_gene_solutions':len(single_solution_cache),'summary_vs_deposited':summary,'rows':results,'solver':'GLPK 5.0 simplex with automatic matrix scaling, presolve off, tol_bnd=tol_dj=1e-9; pinned LPEngine via SciPy/HiGHS for comparison.','wt_reference':{'biomass':float(mu_wt),'pFBA_L1':float(s2_wt)},'model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'engine_sha256':hashlib.sha256(ENGINE.read_bytes()).hexdigest(),'path_sha256':hashlib.sha256(PATH.read_bytes()).hexdigest(),'runtime_seconds':time.time()-t0,'caveats':['Backend agreement on optimal objectives is numerical, not an exact rational certificate.','Backend differences under flat MOMA objectives demonstrate solver-sensitive returned flux vectors, not proof that the archive used either backend.','This checks all ordered rows against the deposited table using one WT reference freshly reconstructed by the pinned HiGHS engine; archival WT-reference/runtime provenance is not identified.','No manuscript, PDF, checksums or freeze edited; Dropbox not accessed.']}
target=PROBE_OUT if '--probe' in sys.argv else OUT
target.write_text(json.dumps(out,indent=2)+'\n');print('WROTE',target);print('SUMMARY',json.dumps(summary,indent=2))
