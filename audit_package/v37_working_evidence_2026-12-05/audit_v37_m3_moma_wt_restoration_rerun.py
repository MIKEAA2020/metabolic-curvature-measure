#!/usr/bin/env python3
"""Fresh source-faithful MOMA path rerun with explicit final WT-bounds step.

Recomputes each deposited ordered row in m3_path.csv using the pinned
c796b890 LP engine and generator semantics. The final WT-bounds L1-MOMA
step is explicitly solved from each terminal single-KO state.
"""
from pathlib import Path
import hashlib, importlib.machinery, importlib.util, json, sys, time
import numpy as np
import pandas as pd
import scipy
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients

ROOT=Path('/home/user'); A=ROOT/'audit_package'
DATA=A/'multiplicity_inputs/m1_m3'
MODEL=A/'m1_detector_inputs/data__bigg_models__iML1515.json'
ENGINE=A/'prediction_test/gse4706/model_source/lp_engine.py'
PATH=DATA/'m3_path.csv'; PAIRS=DATA/'m3_pairs.csv'
loader=importlib.machinery.SourceFileLoader('pinned_m3_lp_engine',str(ENGINE))
spec=importlib.util.spec_from_loader(loader.name,loader); mod=importlib.util.module_from_spec(spec); loader.exec_module(mod)
LPEngine=mod.LPEngine; gpr_dnf=mod.gpr_dnf; disabled_reactions=mod.disabled_reactions

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def l1(a,b): return float(np.abs(a-b).sum())
def maxabs(a,b): return float(np.max(np.abs(a-b)))

model=load_json_model(str(MODEL)); co=linear_reaction_coefficients(model)
cb=np.zeros(len(model.reactions))
for r,c in co.items(): cb[model.reactions.index(r)]=c
bio_id=list(co.keys())[0].id
rng=np.random.default_rng(20240901)
weights=rng.uniform(.5,1.5,len(model.reactions))
eng=LPEngine(model,weights,cb); bio_idx=eng.index[bio_id]; dnf=gpr_dnf(model)

def ko_bounds(dis_idx):
 lb=eng.lb0.copy(); ub=eng.ub0.copy()
 for i in dis_idx: lb[i]=0.; ub[i]=0.
 return lb,ub

def single_bounds(g):
 idx=[eng.index[r] for r in disabled_reactions(dnf,[g])]
 return ko_bounds(idx)

def pair_bounds(g1,g2):
 ko={g1,g2}; touched=set()
 for rid,clauses in dnf.items():
  if any(g in cl for cl in clauses for g in ko): touched.add(rid)
 disabled=[]
 for rid in touched:
  clauses=dnf[rid]
  if clauses and all(cl & ko for cl in clauses): disabled.append(rid)
 return ko_bounds([eng.index[r] for r in disabled])

wt=eng.solve_lex(eng.lb0,eng.ub0,bio_idx)
if wt is None: raise RuntimeError('WT lex solve failed')
v_wt,mu_wt,s2_wt=wt
base=pd.read_csv(PATH)
# Keep exactly the deposited ordered rows, including reverse-order records.
single_cache={}; out=[]; t0=time.time()
for row in base.itertuples(index=False):
 g1,g2=str(row.g1),str(row.g2)
 if g1 not in single_cache:
  lb,ub=single_bounds(g1); single_cache[g1]=eng.solve_moma(lb,ub,v_wt)
 if g2 not in single_cache:
  lb,ub=single_bounds(g2); single_cache[g2]=eng.solve_moma(lb,ub,v_wt)
 si,sj=single_cache[g1],single_cache[g2]
 if si is None or sj is None: raise RuntimeError(f'single KO MOMA failed: {g1},{g2}')
 lb_ij,ub_ij=pair_bounds(g1,g2)
 sij_i=eng.solve_moma(lb_ij,ub_ij,si); sij_j=eng.solve_moma(lb_ij,ub_ij,sj)
 if sij_i is None or sij_j is None: raise RuntimeError(f'double KO MOMA failed: {g1},{g2}')
 # Source generator's sequential endpoint states (after entering opposite single KO bounds).
 lb_j,ub_j=single_bounds(g2); s3_i=eng.solve_moma(lb_j,ub_j,sij_i)
 lb_i,ub_i=single_bounds(g1); s3_j=eng.solve_moma(lb_i,ub_i,sij_j)
 if s3_i is None or s3_j is None: raise RuntimeError(f'terminal single KO MOMA failed: {g1},{g2}')
 # Explicit final genotype restoration to WT bounds, with prior flux as MOMA reference.
 s4_i=eng.solve_moma(eng.lb0,eng.ub0,s3_i); s4_j=eng.solve_moma(eng.lb0,eng.ub0,s3_j)
 if s4_i is None or s4_j is None: raise RuntimeError(f'WT-restoration MOMA failed: {g1},{g2}')
 vals={'g1':g1,'g2':g2,'chi_fresh':l1(sij_i,sij_j),
       'h_ifirst_fresh':l1(s3_i,v_wt),'h_jfirst_fresh':l1(s3_j,v_wt),
       'h_asym_fresh':l1(s3_i,s3_j),
       'restoration_step_i_l1':l1(s4_i,s3_i),'restoration_step_j_l1':l1(s4_j,s3_j),
       'restored_i_vs_wt_l1':l1(s4_i,v_wt),'restored_j_vs_wt_l1':l1(s4_j,v_wt),
       'restore_i_maxabs_from_endpoint':maxabs(s4_i,s3_i),'restore_j_maxabs_from_endpoint':maxabs(s4_j,s3_j),
       'terminal_i_feasible_under_wt_bounds':bool(np.all(s3_i>=eng.lb0-1e-8)&np.all(s3_i<=eng.ub0+1e-8)),
       'terminal_j_feasible_under_wt_bounds':bool(np.all(s3_j>=eng.lb0-1e-8)&np.all(s3_j<=eng.ub0+1e-8)),
       'g1':g1,'g2':g2}
 out.append(vals)
 if len(out)%20==0: print(f'{len(out)}/{len(base)} rows in {time.time()-t0:.1f}s',flush=True)

fresh=pd.DataFrame(out)
for col,ref in [('chi_fresh','chi'),('h_ifirst_fresh','h_loop_ifirst'),('h_jfirst_fresh','h_loop_jfirst'),('h_asym_fresh','h_loop_asym')]:
 fresh['absdiff_'+col]=np.abs(fresh[col].to_numpy()-base[ref].to_numpy())
# Numerical tolerance is compared to deposited decimal CSV values; reruns are same source/model/solver stack.
try:
 import highspy
 highs_version=highspy.Highs().version()
except Exception:
 highs_version='unavailable'
diff_cols=['absdiff_chi_fresh','absdiff_h_ifirst_fresh','absdiff_h_jfirst_fresh','absdiff_h_asym_fresh']
repro_counts={}
for c in diff_cols:
 repro_counts[c.replace('absdiff_','')]={'n_gt_1e-6':int((fresh[c]>1e-6).sum()),'n_gt_1':int((fresh[c]>1).sum()),'median_abs_diff':float(fresh[c].median()),'p95_abs_diff':float(fresh[c].quantile(.95))}
summary={
 'status':'Fresh all-row source-faithful rerun of the 160 ordered deposited MOMA path records, plus explicit MOMA solve under restored WT bounds.',
 'runtime_versions':{'python':sys.version.split()[0],'scipy':scipy.__version__,'highs':highs_version},
 'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a',
 'rows':int(len(fresh)),'unique_unordered_pairs':int(pd.Series([tuple(sorted(x)) for x in zip(fresh.g1,fresh.g2)]).nunique()),
 'wt_reference':{'biomass_reaction':bio_id,'growth':float(mu_wt),'pFBA_L1':float(s2_wt),'max_abs_flux_vs_wt_reference_saved_csv_only':'not applicable; WT vector freshly solved'},
 'reproduction_differences_vs_deposited_csv':{col.replace('absdiff_',''):float(fresh[col].max()) for col in fresh.columns if col.startswith('absdiff_')},
 'reproduction_difference_counts':repro_counts,
 'restoration_step':{'all_terminal_states_within_wt_bounds':bool(fresh.terminal_i_feasible_under_wt_bounds.all() and fresh.terminal_j_feasible_under_wt_bounds.all()),
   'max_L1_change_i':float(fresh.restoration_step_i_l1.max()),'max_L1_change_j':float(fresh.restoration_step_j_l1.max()),
   'max_abs_flux_change_i':float(fresh.restore_i_maxabs_from_endpoint.max()),'max_abs_flux_change_j':float(fresh.restore_j_maxabs_from_endpoint.max()),
   'max_abs_difference_fresh_h_ifirst_vs_deposited':float(fresh.absdiff_h_ifirst_fresh.max()),
   'max_abs_difference_fresh_h_jfirst_vs_deposited':float(fresh.absdiff_h_jfirst_fresh.max()), 
   'max_restored_state_L1_distance_from_WT_i':float(fresh.restored_i_vs_wt_l1.max()),'max_restored_state_L1_distance_from_WT_j':float(fresh.restored_j_vs_wt_l1.max()),
   'interpretation':'Each terminal single-KO state is feasible under the relaxed WT bounds. With that state as the L1-MOMA reference, it has objective zero and is retained exactly (up to solver numerical precision). Thus a final WT-genotype bounds solve does not move the state toward the WT pFBA flux; the existing h metric remains the terminal-state distance to WT. The genotype is restored, but flux-state return is not established.'},
 'inputs_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [MODEL,ENGINE,PATH,PAIRS]},
 'caveats':['Same pinned solver/model stack; this is a fresh reproducibility rerun, not independent solver/backend validation.','The restored-WT solve is mathematically degenerate in interpretation: the previous flux itself is feasible and is the unique zero-L1-distance flux, so the step preserves rather than resets state.','No manuscript, PDF, release checksum or freeze was edited; Dropbox was not accessed.']}
json_path=A/'V37_M3_MOMA_WT_RESTORATION_RERUN.json'; csv_path=A/'V37_M3_MOMA_WT_RESTORATION_RERUN.csv'
fresh.to_csv(csv_path,index=False); json_path.write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
