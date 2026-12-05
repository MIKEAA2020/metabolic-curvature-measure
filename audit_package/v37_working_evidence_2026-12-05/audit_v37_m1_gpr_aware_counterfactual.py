#!/usr/bin/env python3
"""Counterfactual GPR-aware capacity sweeps for tktA and pfkA.

The pinned M1 generator co-scales all bounds of every reaction associated
with the named gene. This isolated audit reproduces that deposited protocol
and compares it with an explicitly declared fuzzy-GPR capacity semantics:
AND=min, OR=max, non-target genes at capacity 1, target gene at c. This is a
sensitivity analysis, not an authorized replacement of the deposited sweep.
"""
from pathlib import Path
import hashlib, importlib.machinery, importlib.util, json, platform, time
import numpy as np, pandas as pd, scipy
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path('/home/user'); A=ROOT/'audit_package'
MODEL=A/'m1_detector_inputs/data__bigg_models__iML1515.json'
ENGINE=A/'m1_detector_inputs/PINNED_LP_ENGINE.PY'
INPUT=A/'audit1_working/branch_reconstruction/source/download/m1_m3'
OUTJSON=A/'V37_M1_TKTA_PFKA_GPR_AWARE_COUNTERFACTUAL.json'
OUTCSV=A/'V37_M1_TKTA_PFKA_GPR_AWARE_COUNTERFACTUAL.csv'
OUTNPZ=A/'V37_M1_TKTA_PFKA_GPR_AWARE_COUNTERFACTUAL.npz'
TOL_M=1e-6; TOL_M5=1e-5; TOL_B=1e-7
loader=importlib.machinery.SourceFileLoader('pinned_m1_lp_engine',str(ENGINE)); spec=importlib.util.spec_from_loader(loader.name,loader);mod=importlib.util.module_from_spec(spec);loader.exec_module(mod)
model=load_json_model(str(MODEL)); co=linear_reaction_coefficients(model)
cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
bio_id=list(co.keys())[0].id; rng=np.random.default_rng(20240901); weights=rng.uniform(.5,1.5,len(model.reactions))
eng=mod.LPEngine(model,weights,cb); bio_idx=eng.index[bio_id]; dnf=mod.gpr_dnf(model); genes_by_name={g.name:g for g in model.genes}
values=np.linspace(.02,0.,121); rxn_ids=np.array(eng.rxn_ids); t0=time.time()

def apply_original(gene, c, lb, ub):
 g=genes_by_name[gene]
 for r in g.reactions:
  i=eng.index[r.id];lb[i]=c*eng.lb0[i];ub[i]=c*eng.ub0[i]

def apply_gpr_capacity(gene,c,lb,ub):
 gid=genes_by_name[gene].id
 cap_gene={gid:float(c)}
 for rid,clauses in dnf.items():
  if not clauses:cap=1.0
  else:
   cap=max((min(cap_gene.get(g,1.0) for g in clause) for clause in clauses),default=0.0)
  i=eng.index[rid]
  lb[i]=cap*eng.lb0[i];ub[i]=cap*eng.ub0[i]

def event_stats(V,S,B):
 valid=np.all(np.isfinite(V),axis=1);D2=np.abs(V[2:]-2*V[1:-1]+V[:-2]).sum(axis=1)
 evS=(S[:-2]!=S[2:]).any(axis=1);evB=(B[:-2]!=B[2:]).any(axis=1);trip=valid[:-2]&valid[1:-1]&valid[2:];ev=(evS|evB)&trip
 changed=(S[:-2]!=S[2:])|(B[:-2]!=B[2:]);material=np.zeros(len(D2),bool)
 for j in np.where(ev)[0]:
  rr=np.where(changed[j])[0]
  if rr.size and np.any(np.abs(V[j:j+3,rr])>=TOL_M5):material[j]=True
 total=float(D2[trip].sum());mass=float(D2[ev].sum()/total) if total>0 else None;matmass=float(D2[material].sum()/total) if total>0 else None
 return {'n_events_S_or_B':int(ev.sum()),'n_S_only':int((evS&~evB&trip).sum()),'n_B_only':int((evB&~evS&trip).sum()),'n_material_events_using_1e-5_flux':int(material.sum()),'D2_total':total,'D2_mass_fraction_events':mass,'D2_mass_fraction_material_events':matmass,'event_centers_grid_index_1based':(np.where(ev)[0]+2).astype(int).tolist(),'material_event_centers_grid_index_1based':(np.where(material)[0]+2).astype(int).tolist()}

res={}; rows=[]; arrays={}
for gene in ['tktA','pfkA']:
 saved=np.load(INPUT/f'm1_kd_{gene}.npz',allow_pickle=False)
 if not np.array_equal(saved['rxn_ids'].astype(str),rxn_ids.astype(str)):raise RuntimeError(f'{gene}: saved reaction order mismatch')
 if not np.allclose(saved['t'],values,rtol=0,atol=1e-15):raise RuntimeError(f'{gene}: parameter grid mismatch')
 gene_res={'gene_id':genes_by_name[gene].id,'gpr_reactions':{},'saved_output_sha256':hashlib.sha256((INPUT/f'm1_kd_{gene}.npz').read_bytes()).hexdigest()}
 for r in genes_by_name[gene].reactions:gene_res['gpr_reactions'][r.id]=r.gene_reaction_rule
 Vout={};Gout={};Mout={}
 for mode in ['reaction_bound_coscale','fuzzy_gpr_capacity']:
  V=np.full_like(saved['V'],np.nan);growth=np.full(121,np.nan);S=np.zeros_like(saved['S']);B=np.zeros_like(saved['B']);S5=np.zeros_like(saved['S5']);B5=np.zeros_like(saved['B5']);tmode=time.time()
  fn=apply_original if mode=='reaction_bound_coscale' else apply_gpr_capacity
  for k,c in enumerate(values):
   lb=eng.lb0.copy();ub=eng.ub0.copy();fn(gene,float(c),lb,ub);sol=eng.solve_lex(lb,ub,bio_idx)
   if sol is None:continue
   v,mu,s2=sol;V[k]=v;growth[k]=mu
   mat=np.abs(v)>=TOL_M;mat5=np.abs(v)>=TOL_M5;at=(np.abs(v-lb)<=TOL_B)|(np.abs(v-ub)<=TOL_B)
   S[k]=mat;B[k]=mat&at;S5[k]=mat5;B5[k]=mat5&at
  if not np.isfinite(growth).all():raise RuntimeError(f'{gene}/{mode}: infeasible rows')
  Vout[mode]=V;Gout[mode]=growth;Mout[mode]=(S,B,S5,B5)
  if mode=='reaction_bound_coscale':
   eV=np.abs(V-saved['V']);emax=float(eV.max());el1=np.abs(V-saved['V']).sum(axis=1)
   exactS=bool(np.array_equal(S,saved['S']));exactB=bool(np.array_equal(B,saved['B']));
   gene_res['baseline_reproduction']={'max_abs_flux_error_vs_saved':emax,'max_row_L1_flux_error_vs_saved':float(el1.max()),'growth_max_abs_error_vs_saved':float(np.max(np.abs(growth-saved['growth']))),'S_masks_exact':exactS,'B_masks_exact':exactB,'n_gridpoints_exact_flux':int(np.sum(np.max(np.abs(V-saved['V']),axis=1)==0))}
  stats={}
  for tol,si,bi in [('1e-6',S,B),('1e-5',S5,B5)]:
   stats[tol]=event_stats(V,si,bi);gene_res.setdefault('event_summaries',{}).setdefault(mode,{})[tol]=stats[tol]
  gene_res.setdefault('runtime_seconds',{})[mode]=time.time()-tmode
  ev1=set(stats['1e-6']['event_centers_grid_index_1based']);ev5=set(stats['1e-5']['event_centers_grid_index_1based'])
  for k,c in enumerate(values):
   rows.append({'gene':gene,'grid_index':k,'capacity':float(c),'mode':mode,'growth':float(growth[k]),'event_center_1e-6':(k+1) in ev1,'event_center_1e-5':(k+1) in ev5,'flux_L1_from_original':float(np.abs(V[k]-saved['V'][k]).sum()),'flux_maxabs_from_original':float(np.max(np.abs(V[k]-saved['V'][k])) )})
 arrays[f'{gene}_original_V']=saved['V'];arrays[f'{gene}_coscale_V']=Vout['reaction_bound_coscale'];arrays[f'{gene}_gpr_V']=Vout['fuzzy_gpr_capacity'];arrays[f'{gene}_original_growth']=saved['growth'];arrays[f'{gene}_coscale_growth']=Gout['reaction_bound_coscale'];arrays[f'{gene}_gpr_growth']=Gout['fuzzy_gpr_capacity']
 # Full trajectory contrast, using the baseline rerun (validated against the saved array).
 dV=Vout['fuzzy_gpr_capacity']-Vout['reaction_bound_coscale'];gene_res['counterfactual_vs_current']={'max_abs_flux_difference':float(np.abs(dV).max()),'max_gridpoint_L1_difference':float(np.abs(dV).sum(axis=1).max()),'median_gridpoint_L1_difference':float(np.median(np.abs(dV).sum(axis=1))),'n_gridpoints_with_any_flux_difference_gt_1e-6':int(np.sum(np.max(np.abs(dV),axis=1)>1e-6)),'growth_max_abs_difference':float(np.max(np.abs(Gout['fuzzy_gpr_capacity']-Gout['reaction_bound_coscale']))),'n_gridpoints_growth_diff_gt_1e-8':int(np.sum(np.abs(Gout['fuzzy_gpr_capacity']-Gout['reaction_bound_coscale'])>1e-8))}
 res[gene]=gene_res

meta={'status':'Isolated sensitivity/counterfactual; original reaction-bound co-scaling rerun is checked against deposited flux arrays; fuzzy GPR-aware capacity semantics are an explicitly defined alternative, not a replacement decision.','fuzzy_GPR_rule':'For each reaction, capacity = max over OR clauses of the min target/non-target gene capacities within the AND clause; target gene capacity is c and every other gene is 1. A reaction with no GPR has capacity 1. Scale both reaction bounds by this capacity.','thresholds':{'material_flux_main':TOL_M,'material_flux_robustness':TOL_M5,'binding_abs':TOL_B},'n_gridpoints':121,'parameter_grid':'linspace(0.02,0.0,121)','genes':res,'model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'engine_sha256':hashlib.sha256(ENGINE.read_bytes()).hexdigest(),'generator_source_sha256':hashlib.sha256((A/'m1_detector_inputs/scripts__m1_active_set_curvature.py').read_bytes()).hexdigest(),'runtime':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'seconds':time.time()-t0},'limitations':['This tests only tktA and pfkA, not all 10 knockdown sweeps or all downstream cross-gene event analyses.','Fuzzy min/max GPR capacities are a declared partial-capacity convention, not uniquely dictated by Boolean GPRs; alternative enzyme-capacity models could differ.','No manuscript/PDF/checksum/freeze edits; no Dropbox access.']}
OUTJSON.write_text(json.dumps(meta,indent=2)+'\n');pd.DataFrame(rows).to_csv(OUTCSV,index=False);np.savez_compressed(OUTNPZ,capacity=values,rxn_ids=rxn_ids,**arrays)
print(json.dumps(meta,indent=2));print('wrote',OUTJSON,OUTCSV,OUTNPZ)
