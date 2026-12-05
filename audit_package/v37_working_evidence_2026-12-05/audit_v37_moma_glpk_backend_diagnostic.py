#!/usr/bin/env python3
"""Independent raw-JSON/GLPK check of selected discordant MOMA path rows.

Tests whether the deposited-vs-fresh HiGHS discrepancies on selected rows
are solver/backend sensitive. Uses the pinned model and gene-bound semantics,
solves each L1-MOMA LP independently with GLPK 5.0, and reports per-stage
optimal objective, flux-vector distances, and row metrics. Not a full 160-row
reproduction or proof of exact optimal-face multiplicity.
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
 parm=glp.glp_smcp();glp.glp_init_smcp(parm);parm.msg_lev=glp.GLP_MSG_OFF;parm.presolve=glp.GLP_ON;parm.tol_bnd=1e-9;parm.tol_dj=1e-9
 rc=glp.glp_simplex(p,parm);status=glp.glp_get_status(p)
 if rc!=0 or status!=glp.GLP_OPT:
  glp.glp_delete_prob(p);raise RuntimeError(f'GLPK MOMA failed rc={rc} status={status}')
 v=np.array([glp.glp_get_col_prim(p,j+1) for j in range(R)]);obj=glp.glp_get_obj_val(p)
 glp.glp_delete_prob(p);return v,float(obj)

def highs_moma(lb,ub,ref):
 v=eng.solve_moma(lb,ub,ref)
 if v is None:raise RuntimeError('HiGHS MOMA failed')
 return v,float(np.abs(v-ref).sum())

def run_pair(g1,g2):
 seq=[]
 def both(label,genes,ref):
  lb,ub=ko_bounds(genes); vh,oh=highs_moma(lb,ub,ref); vg,og=glpk_moma(lb,ub,ref)
  rec={'stage':label,'objective_highs':oh,'objective_glpk':og,'objective_absdiff':abs(oh-og),'flux_l1_between_solvers':float(np.abs(vh-vg).sum()),'flux_maxabs_between_solvers':float(np.max(np.abs(vh-vg))),'highs_ref_distance':oh,'glpk_ref_distance':og}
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

# All unique high-discordance rows plus one near-identical control; strict exact IDs.
dep=pd.read_csv(DEP); discord=[('b3738','b0721'),('b3731','b2277'),('b3736','b2286'),('b0116','b3731'),('b3738','b0721')]
# Include a row with almost zero reported discrepancies as a control.
rec=dep.assign(score=dep.absdiff_chi_fresh+dep.absdiff_h_ifirst_fresh+dep.absdiff_h_jfirst_fresh).sort_values('score')
ctrl=next((str(r.g1),str(r.g2)) for r in rec.itertuples() if (str(r.g1),str(r.g2)) not in discord)
selected=list(dict.fromkeys(discord+[ctrl])); t0=time.time();results=[]
for pair in selected:
 print('solving',pair,flush=True);results.append(run_pair(*pair))
arch=pd.read_csv(PATH); by={(str(r.g1),str(r.g2)):r for r in arch.itertuples()}
for x in results:
 d=by[(x['g1'],x['g2'])]
 x['deposited_metrics']={'chi':float(d.chi),'h_ifirst':float(d.h_loop_ifirst),'h_jfirst':float(d.h_loop_jfirst),'h_asym':float(d.h_loop_asym)}
 x['fresh_highs_metrics']={k:v for k,v in x['metrics'].items() if k.endswith('_highs')}
 x['backend_delta_vs_deposited']={'chi_highs':x['metrics']['chi_between_double_states_highs']-float(d.chi),'chi_glpk':x['metrics']['chi_between_double_states_glpk']-float(d.chi),'h_ifirst_highs':x['metrics']['h_ifirst_highs']-float(d.h_loop_ifirst),'h_ifirst_glpk':x['metrics']['h_ifirst_glpk']-float(d.h_loop_ifirst),'h_jfirst_highs':x['metrics']['h_jfirst_highs']-float(d.h_loop_jfirst),'h_jfirst_glpk':x['metrics']['h_jfirst_glpk']-float(d.h_loop_jfirst),'h_asym_highs':x['metrics']['h_asym_highs']-float(d.h_loop_asym),'h_asym_glpk':x['metrics']['h_asym_glpk']-float(d.h_loop_asym)}
out={'status':'Selected-row independent raw-JSON GLPK 5.0 backend comparison for the MOMA sequence; raw-JSON stoichiometry, pinned gene-bound logic, same freshly computed WT pFBA reference.','n_selected_pairs':len(results),'rows':results,'solver':'GLPK 5.0 simplex, tol_bnd=tol_dj=1e-9; source HiGHS with pinned LPEngine, SciPy/HiGHS versions recorded in prior rerun JSON.','wt_reference':{'biomass':float(mu_wt),'pFBA_L1':float(s2_wt)},'model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'engine_sha256':hashlib.sha256(ENGINE.read_bytes()).hexdigest(),'path_sha256':hashlib.sha256(PATH.read_bytes()).hexdigest(),'runtime_seconds':time.time()-t0,'caveats':['Selected diagnostic only, not the full 160-row rerun.','Backend differences under near-degenerate LPs are evidence of numerical/backend sensitivity, not proof of exact non-unique optima.','No manuscript, PDF, checksums or freeze edited; Dropbox not accessed.']}
OUT.write_text(json.dumps(out,indent=2)+'\n');print('WROTE',OUT);print(json.dumps(out,indent=2))
