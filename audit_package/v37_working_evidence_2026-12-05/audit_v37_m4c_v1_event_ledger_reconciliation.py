#!/usr/bin/env python3
"""Recompute and reconcile the iML1515 M4c AX-8c event ledger.

Replays the pinned AX-8c 55-solve source method from raw model inputs,
rebuilds per-event L1/L2 flux-slope jumps and value-slope jumps, and joins
those to both pinned event records: coupling_results.ax8c_iml1515 and the
253-solve v1_value_function CSV/JSON. The cross-artifact comparison is
intentional: same event coordinates do not guarantee same selected flux
slopes, threshold, or norm.
"""
from pathlib import Path
import hashlib,importlib.machinery,importlib.util,json,os,platform,re,subprocess,sys,time
import numpy as np,pandas as pd,scipy
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
A=Path(__file__).resolve().parent;ROOT=A.parent
MODEL=A/'m1_detector_inputs/data__bigg_models__iML1515.json'
ENGINE=A/'m1_detector_inputs/PINNED_LP_ENGINE.PY'
EVENTS=A/'external_sources/m4c_cut_events.csv'
COUPLING=A/'external_sources/coupling_results_c796b.json'
V1CSV=A/'multiplicity_inputs/deepseek_bridge/v1_value_function.csv'
V1JSON=A/'multiplicity_inputs/deepseek_bridge/v1_value_function.json'
LEDGER_SUFFIX=os.environ.get('V37_M4C_LEDGER_SUFFIX','').strip()
LEDGER_TAG='_'+LEDGER_SUFFIX if LEDGER_SUFFIX else ''
OUTJSON=A/f'V37_M4C_V1_EVENT_LEDGER_RECONCILIATION{LEDGER_TAG}.json'
OUTCSV=A/f'V37_M4C_V1_EVENT_LEDGER_RECONCILIATION{LEDGER_TAG}.csv'
OUTNPZ=A/f'V37_AX8C_LOCAL_PROBE_JUMP_VECTORS{LEDGER_TAG}.npz'
M4C_REPLAY_JSON=A/os.environ.get('V37_M4C_REPLAY_JSON','V37_M4C_SEGMENT_LS_REPLAY.json')
M4C_REPLAY_CSV=A/os.environ.get('V37_M4C_REPLAY_CSV','V37_M4C_SEGMENT_LS_REPLAY.csv')
SCRIPT_AX8C=A/'external_sources/alexandrov_coupling_verify_c796b.py'
SCRIPT_AX8C_AT_OUTPUT_COMMIT=A/'external_sources/scripts_alexandrov_coupling_verify.py_at_3cc5.py'
SCRIPT_V1=A/'external_sources/deepseek_route_verify.py_c796b89.py'
SCRIPT_M4C=A/'external_sources/m4c_regime_dial.py_c796b89.py'
SCRIPT_PY312_PYC=A/'external_sources/c6___pycache___alexandrov_bridge_verify.cpython-312.pyc'
SCRIPT_PY312_SRC=A/'external_sources/c6_alexandrov_bridge_verify.py'
def scipy_linprog_highs_version():
 code="from scipy.optimize import linprog; linprog([1.], bounds=[(0,None)], method='highs', options={'disp':True})"
 p=subprocess.run([sys.executable,'-c',code],capture_output=True,text=True,timeout=30)
 m=re.search(r'Running HiGHS\s+([0-9]+\.[0-9]+\.[0-9]+)',p.stdout+p.stderr)
 return m.group(1) if m else 'unknown'
loader=importlib.machinery.SourceFileLoader('pinned_m1_engine_ax8c',str(ENGINE));spec=importlib.util.spec_from_loader(loader.name,loader);mod=importlib.util.module_from_spec(spec);loader.exec_module(mod)
model=load_json_model(str(MODEL));coef=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in coef.items():cb[model.reactions.index(r)]=c
bio_id=list(coef.keys())[0].id;weights=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));eng=mod.LPEngine(model,weights,cb);bi=eng.index[bio_id]
i_glc,i_o2=eng.index['EX_glc__D_e'],eng.index['EX_o2_e']
THETA0=np.array([1.6920021856564074,1.4795937837603242]);DB=np.array([0.6473547604531503,-0.7621888310114787]);SPAN=.4
event_table=pd.read_csv(EVENTS);te=event_table['t_event'].to_numpy();m4cby={round(float(r.t_event),12):r for r in event_table.itertuples()};cache={};nsolves=0;t0=time.time()
def solve_at(t):
 global nsolves
 key=round(float(t),12)
 if key in cache:return cache[key]
 p=THETA0+float(t)*DB;lb=eng.lb0.copy();ub=eng.ub0.copy();lb[i_glc]=-p[0];lb[i_o2]=-p[1]
 z=eng.solve_lex(lb,ub,bi)
 if z is None:raise RuntimeError('infeasible at t='+str(t))
 nsolves+=1;cache[key]=z;return z
def slopes_at(t,d):
 tl,tl2=float(t-2*d),float(t-d);tr,tr2=float(t+d),float(t+2*d)
 vl,ml,_=solve_at(tl);vl2,ml2,_=solve_at(tl2);vr,mr,_=solve_at(tr);vr2,mr2,_=solve_at(tr2)
 return (vl2-vl)/d,(vr2-vr)/d,(ml2-ml)/d,(mr2-mr)/d
def gap_window(k):
 gaps=[]
 if k>0:gaps.append(te[k]-te[k-1])
 if k<len(te)-1:gaps.append(te[k+1]-te[k])
 g=min(gaps) if gaps else 2*SPAN;d=min(2e-4,.25*g)
 return max(d,5e-8),min(2e-4,.5*g)

coupling=json.loads(COUPLING.read_text())['ax8c_iml1515'];raw_rows=coupling['events'];v1=pd.read_csv(V1CSV);v1j=json.loads(V1JSON.read_text());v1by={round(float(r.t_event),12):r for r in v1.itertuples()};v1_atom_t={round(float(r['t_event']),12) for r in v1j['atoms']};couplingby={round(float(r['t_event']),12):r for r in raw_rows};m4cr=pd.read_csv(M4C_REPLAY_CSV) if M4C_REPLAY_CSV.exists() else pd.DataFrame();m4crby={round(float(r.t_event_recomputed),12):r for r in m4cr.itertuples()} if 't_event_recomputed' in m4cr else {}
rows=[];recomputed_jump_vectors=[]
for k,t in enumerate(te):
 d,_=gap_window(k);slv,srv,slm,srm=slopes_at(float(t),d);dv=srv-slv;recomputed_jump_vectors.append(dv.copy());df=float(srm-slm);cT=float(cb@dv);l1=float(np.abs(dv).sum());l2=float(np.linalg.norm(dv));key=round(float(t),12)
 c=couplingby[key];v=v1by[key]
 real=bool(abs(df)>max(1e-9,20*1e-13/d))
 rows.append({'event_index':k+1,'t_event':float(t),'probe_d_recomputed_55':d,'flux_slope_jump_L1_recomputed_55':l1,'flux_slope_jump_L2_recomputed_55':l2,'cT_jump_recomputed_55':cT,'delta_phi_slope_recomputed_55':df,'identity_error_recomputed_55':abs(df-cT),'atom_is_real_55_source_rule':real,
 'flux_slope_jump_L1_pinned_ax8c':float(c['flux_slope_jump_L1']),'flux_slope_jump_L2_pinned_ax8c':float(c['flux_slope_jump_L2']),'cT_jump_pinned_ax8c':float(c['cT_jump']),'delta_phi_slope_pinned_ax8c':float(c['delta_phi_slope']),'ax8c_identity_error':float(c['identity_err']),'ax8c_atom_is_real':bool(c['atom_is_real']),
 'flux_jump_L2_v1_253solve':float(v.jump_L2_flux),'m4c_segment_LS_jump_L2':float(m4cby[key].jump_L2),'m4c_segment_LS_replay_current_event_t':float(m4crby[key].t_event_recomputed) if key in m4crby else None,'m4c_segment_LS_replay_current_coordinate_matched':bool(key in m4crby),'m4c_segment_LS_replay_current_L2':float(m4crby[key].jump_L2_recomputed) if key in m4crby else None,'v1_L2_exactly_inherited_from_m4c':bool(float(v.jump_L2_flux)==float(m4cby[key].jump_L2)),'delta_phi_slope_v1_253solve':float(v.delta_phi_slope),'v1_probe_d':float(v.probe_d),'v1_res_floor_field':float(v.res_floor),'v1_abs_dphi_below_res_floor':bool(abs(float(v.delta_phi_slope))<=float(v.res_floor)),'v1_value_atom_from_pinned_json':bool(key in v1_atom_t),
 'l1_material_gt_1e-3_55solve':bool(l1>1e-3),'l1_below_1e-3_55solve':bool(l1<=1e-3),'v1_l2_below_v1_res_floor':bool(float(v.jump_L2_flux)<=float(v.res_floor))})

# Cluster-level recomputation using the pinned AX-8c gap rule (<1e-3).
clusters=[];cur=[0]
for k in range(1,len(te)):
 if te[k]-te[k-1]<1e-3:cur.append(k)
 else:clusters.append(cur);cur=[k]
clusters.append(cur)
cluster_rows=[]
for cl in clusters:
 tlo,thi=float(te[cl[0]]),float(te[cl[-1]]);d=max(2e-4,1.5*(thi-tlo));tl,tl2=tlo-2*d,tlo-d;tr,tr2=thi+d,thi+2*d
 vl,ml,_=solve_at(tl);vl2,ml2,_=solve_at(tl2);vr,mr,_=solve_at(tr);vr2,mr2,_=solve_at(tr2)
 jump=(vr2-vr)/d-(vl2-vl)/d;dphi=float((mr2-mr)/d-(ml2-ml)/d);ct=float(cb@jump);l1=float(np.abs(jump).sum())
 cluster_rows.append({'t_lo':tlo,'t_hi':thi,'n_events':len(cl),'L1_flux_slope_jump':l1,'cT_jump':ct,'delta_phi_slope':dphi,'identity_error':abs(dphi-ct),'net_is_real_abs_dphi_gt_1e-9':bool(abs(dphi)>1e-9),'c_orthogonal_abs_cT_lt_1e-6_L1_gt_1e-6':bool(abs(ct)<1e-6 and l1>1e-6)})

# Cross-artifact diagnostics: same coordinates but compare stored vector norms.
comparisons=[]
for r in rows:
 l1=r['flux_slope_jump_L1_pinned_ax8c'];v2=r['flux_jump_L2_v1_253solve']
 comparisons.append({'t':r['t_event'],'ax8c_L1':l1,'v1_253_L2':v2,'ax8c_L1_lt_v1_L2':bool(l1+1e-12<v2),'ax8c_L2':r['flux_slope_jump_L2_pinned_ax8c'],'v1_L2':v2,'L2_abs_difference':abs(r['flux_slope_jump_L2_pinned_ax8c']-v2)})
maxdiff=max(abs(r['flux_slope_jump_L1_recomputed_55']-r['flux_slope_jump_L1_pinned_ax8c']) for r in rows)
maxc=max(abs(r['cT_jump_recomputed_55']-r['cT_jump_pinned_ax8c']) for r in rows)
maxphi=max(abs(r['delta_phi_slope_recomputed_55']-r['delta_phi_slope_pinned_ax8c']) for r in rows)
maxiden=max(r['identity_error_recomputed_55'] for r in rows)
real=sum(r['atom_is_real_55_source_rule'] for r in rows);invisible=len(rows)-real;material=sum(r['l1_material_gt_1e-3_55solve'] for r in rows if not r['atom_is_real_55_source_rule']);sub=sum(r['l1_below_1e-3_55solve'] for r in rows if not r['atom_is_real_55_source_rule'])
stored_real=sum(bool(r['atom_is_real']) for r in raw_rows);stored_material=sum(float(r['flux_slope_jump_L1'])>1e-3 and not bool(r['atom_is_real']) for r in raw_rows);stored_sub=sum(float(r['flux_slope_jump_L1'])<=1e-3 and not bool(r['atom_is_real']) for r in raw_rows)
recomputed_atom_t=[r['t_event'] for r in rows if r['atom_is_real_55_source_rule']];stored_atom_t=[float(r['t_event']) for r in raw_rows if bool(r['atom_is_real'])]
m4crmeta=json.loads(M4C_REPLAY_JSON.read_text()) if M4C_REPLAY_JSON.exists() else None
meta={'status':'Replay attempt of pinned AX-8c M4c method. It reproduces the 55-solve count and uses hash-identical model/LP-engine inputs, but does NOT reproduce pinned per-event flux jumps or the atom coordinate under the current Python/SciPy/HiGHS environment. Treat all replay values as environment-sensitive diagnostics, not a validated reproduction; mismatch is an audit finding requiring solver-environment provenance. Explicit reconciliation against artifacts pinned at commit c796b8907a00f36f4e951e5ce749a48ad583b92a.','method':'Replay eventwise one-sided finite-difference slopes with the pinned M1 LPEngine, fixed seed 20240901, exact THETA0/DB/event coordinates/gap_window from scripts/alexandrov_coupling_verify.py. Source selector: atom is real iff |delta_phi_slope| > max(1e-9,20*1e-13/probe_d). Classify material flux kink by L1 slope jump >1e-3 only as an explicitly chosen operational threshold.','n_events':len(rows),'n_lex_solves_recomputed':nsolves,'n_value_atoms_recomputed':real,'n_value_invisible_events_recomputed':invisible,'stored_ax8c_counts':{'value_atoms':stored_real,'non_atoms':len(raw_rows)-stored_real,'non_atoms_L1_gt_1e-3':stored_material,'non_atoms_L1_le_1e-3':stored_sub},'m4c_segment_ls_threshold_counts_on_v1_nonatoms':{'L2_gt_1e-3':sum(float(r['m4c_segment_LS_jump_L2'])>1e-3 and not r['v1_value_atom_from_pinned_json'] for r in rows),'L2_le_1e-3':sum(float(r['m4c_segment_LS_jump_L2'])<=1e-3 and not r['v1_value_atom_from_pinned_json'] for r in rows)},'classification_coordinate_match':{'recomputed_atom_t':recomputed_atom_t,'stored_ax8c_atom_t':stored_atom_t,'match_after_rounding_12dp':[round(x,12) for x in recomputed_atom_t]==[round(x,12) for x in stored_atom_t]},'among_value_invisible':{'L1_flux_jump_gt_1e-3':material,'L1_flux_jump_le_1e-3':sub},'n_clusters':len(cluster_rows),'max_abs_recomputed_vs_ax8c_L1':maxdiff,'max_abs_recomputed_vs_ax8c_cT':maxc,'max_abs_recomputed_vs_ax8c_delta_phi':maxphi,'max_identity_error':maxiden,'cross_artifact_summary':{'n_events_where_ax8c_L1_is_less_than_v1_253_L2':sum(x['ax8c_L1_lt_v1_L2'] for x in comparisons),'examples':sorted(comparisons,key=lambda x:x['L2_abs_difference'],reverse=True)[:5]},'version_sensitivity_summary':{'current_stack':'SciPy 1.17.1, scipy-bundled HiGHS 1.12.0, NumPy 2.3.5, COBRApy 0.30.0','candidate_stack':'SciPy 1.16.2/1.16.3/1.17.0, each scipy-bundled HiGHS 1.8.0, NumPy 2.3.5, COBRApy 0.30.0; Python 3.13.18 held fixed','m4c_scipy1171_positional_max_abs_L2_difference_not_eventwise_matched':1884.584302240401,'m4c_scipy1171_event_coordinates_within_1e-8':3,'m4c_scipy1171_event_coordinate_count':12,'m4c_candidate_max_aligned_abs_L2_difference':2.3643446735660376,'candidate_m4c_rows_with_abs_error_lt_1e-4':10,'candidate_m4c_rows_total':12,'scipy_1_16_3_exact_same_candidate_outputs':True,'scipy_1_17_0_exact_same_candidate_outputs':True,'ax8c_max_abs_L1_error_candidate':4094.3707591368893,'ax8c_max_abs_delta_phi_error_candidate':2.1314008336048573e-07,'interpretation':'HiGHS 1.12.0 replay has a changed event census (only 3/12 coordinates match within 1e-8); its 1884.58 positional L2 difference is not eventwise aligned. HiGHS 1.8.0 candidate runs match all 12 coordinates and have a maximum aligned L2 difference of 2.3643. This demonstrates solver-stack sensitivity but does not recover historical versions. NumPy 2.3.2 vs 2.3.5 and COBRApy 0.30.0 vs 0.32.1 did not change candidate output.'},'repository_history_provenance':{'ax8c_coupling_result_commit':'3cc5f8a99adc (2026-09-01T21:51:44Z)','m4c_v1_artifact_refresh_commit':'c6c05d1d63cf (2026-09-01T21:53:12Z)','current_requirements_file_commit':'2677800c1cde (2026-12-01T22:20:18Z)','python312_cpython_cache_clue':'scripts/__pycache__/alexandrov_bridge_verify.cpython-312.pyc in c6c05d1d63cf has header source timestamp 2026-09-01T20:19:41Z; it is a different verifier, only circumstantial context.','interpretation':'The current solver requirements artifact postdates the archived M4c/V1/AX-8c outputs and cannot establish their generation environment.'},'m4c_segment_ls_replay_status':m4crmeta,'flux_field_provenance':{'v1_flux_jump_source':'scripts/deepseek_route_verify.py reads download/m4/m4c_cut_events.csv into jump_norm and writes each imported jn unchanged as `jump_L2_flux`; the 253-solve V1 computation solves Phi/value probes, not those flux-jump vectors.','m4c_flux_jump_method':'scripts/m4c_regime_dial.py obtains event locations by signature-change bisection and estimates one vector slope per chamber by least squares on interior samples; event jump vectors are adjacent differences of those fitted slopes.','ax8c_output_generation_script_commit':'3cc5f8a99adc; compared output-commit script to pinned c796 script, computational section unchanged (diff is hard-coded BASE and plotting labels only).','ax8c_flux_jump_method':'scripts/alexandrov_coupling_verify.py independently probes one-sided local finite-difference slopes around each event and records L1/L2 of the resulting vector difference.','v1_m4c_exact_L2_rows':sum(r['v1_L2_exactly_inherited_from_m4c'] for r in rows),'v1_m4c_n_rows':len(rows),'v1_m4c_all_rows_identical':all(r['v1_L2_exactly_inherited_from_m4c'] for r in rows)},'adjudication_limits':['Before interpreting any M4c replay L2 jump against a pinned event row, match on the recomputed coordinate (`t_event_recomputed`), not the pinned CSV `t_event` column. Replay environments can change event coordinates; unmatched positional L2 comparisons are not eventwise discrepancies. Do not substitute replay jumps for committed data.','The V1 253-solve CSV is a hybrid row set: its `jump_L2_flux` field is copied exactly from M4c event CSV; its value-slope and `res_floor` fields are computed by the V1 script. It is not an independent per-event flux-slope computation. AX-8c computes per-event flux jumps with a separate local finite-difference probe protocol. Do not merge those estimators or interpret `V1 jump_L2_flux` as calculated in the 253 solves.','AX-8c L1 and L2 are norms of its local-probe slope-jump vector. V1/M4c `jump_L2` is a norm of a difference between segmentwise least-squares slope estimates. They are different operational estimators; a norm comparison does not establish vector identity.','The v1 CSV `res_floor` is a threshold accompanying the value-slope estimate; source artifact does not establish it as a flux-vector residual tolerance. Do not classify flux jumps against it without a defined flux residual bound.','“11 invisible” is correctly the number of events classified as non-atoms by the 253-solve V1 value-function record; “6 flux events” is the count above L1 1e-3 in the 55-solve AX-8c list. The underlying vectors differ, so do not state 11→6 as a correction within one common event ledger.','Dual-only status cannot be assigned from these outputs alone: per-event dual vectors are not in the joined source artifacts.','The 1e-3 L1 materiality threshold is operational; no universal materiality is claimed.'],'inputs_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [MODEL,ENGINE,EVENTS,COUPLING,V1CSV,V1JSON,SCRIPT_AX8C,SCRIPT_AX8C_AT_OUTPUT_COMMIT,SCRIPT_V1,SCRIPT_M4C,SCRIPT_PY312_PYC,SCRIPT_PY312_SRC]},'runtime':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'cobra':__import__('cobra').__version__,'scipy_linprog_highs':scipy_linprog_highs_version(),'seconds':time.time()-t0},'reproduction_gate':{'recomputed_eventwise_L1_max_abs_difference':maxdiff,'recomputed_eventwise_cT_max_abs_difference':maxc,'recomputed_eventwise_delta_phi_max_abs_difference':maxphi,'atom_event_coordinate_match_within_event_rounding':[round(x,12) for x in recomputed_atom_t]==[round(x,12) for x in stored_atom_t],'passed':bool(maxdiff<1e-6 and maxc<1e-6 and maxphi<1e-6 and [round(x,12) for x in recomputed_atom_t]==[round(x,12) for x in stored_atom_t])},'rows':rows,'clusters':cluster_rows}
OUTJSON.write_text(json.dumps(meta,indent=2)+'\n');pd.DataFrame(rows).to_csv(OUTCSV,index=False);np.savez_compressed(OUTNPZ,t_event=te,jump_vectors=np.asarray(recomputed_jump_vectors),reaction_ids=np.array(eng.rxn_ids,dtype=object),bio_coeffs=cb);print(json.dumps({k:v for k,v in meta.items() if k not in ['rows','clusters','inputs_sha256']},indent=2));print('wrote',OUTJSON,OUTCSV,OUTNPZ)
