#!/usr/bin/env python3
"""HiGHS basis audit for the 3-stage V6 lex-pFBA map near four corners.

Runs the exact three sequential LPs and records basis signatures. A repeated
basis is a necessary but not alone sufficient local affine certificate; we
also record degenerate nonbasic reduced costs. This script deliberately avoids
calling a sampled basis a proof without strictness/margin checks.
"""
from pathlib import Path
import sys,json,hashlib,time
import numpy as np,pandas as pd,scipy.sparse as sp,highspy,cobra
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path(__file__).resolve().parent; BASE=ROOT/'revision_reproducibility'
sys.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
weights=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions))
eng=LPEngine(model,weights,cb);R=eng.R;bio_idx=eng.index[list(co.keys())[0].id]
ig,io=eng.index['EX_glc__D_e'],eng.index['EX_o2_e']

def highs_lp(c,col_lb,col_ub,Aub=None,bub=None):
 Aeq=eng.A_eq.tocsr(); mats=[Aeq];rl=[eng.b_eq0.copy()];ru=[eng.b_eq0.copy()]
 if Aub is not None:
  Aub=Aub.tocsr();mats.append(Aub);rl.append(np.full(Aub.shape[0],-highspy.kHighsInf));ru.append(np.asarray(bub,float))
 A=sp.vstack(mats,format='csr')
 lp=highspy.HighsLp();lp.num_col_=len(c);lp.num_row_=A.shape[0]
 lp.col_cost_=np.asarray(c,float);lp.col_lower_=np.asarray(col_lb,float);lp.col_upper_=np.asarray(col_ub,float)
 lp.row_lower_=np.concatenate(rl);lp.row_upper_=np.concatenate(ru)
 lp.a_matrix_.format_=highspy.MatrixFormat.kRowwise
 lp.a_matrix_.start_=A.indptr.astype(np.int32);lp.a_matrix_.index_=A.indices.astype(np.int32);lp.a_matrix_.value_=A.data.astype(float)
 h=highspy.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('log_to_console',False);h.setOptionValue('presolve','off');h.setOptionValue('solver','simplex');h.setOptionValue('simplex_strategy',1);h.setOptionValue('primal_feasibility_tolerance',1e-7);h.setOptionValue('dual_feasibility_tolerance',1e-7)
 h.passModel(lp);h.run()
 if h.getModelStatus()!=highspy.HighsModelStatus.kOptimal: raise RuntimeError(f'HiGHS failed: {h.getModelStatus()}')
 sol=h.getSolution();basis=h.getBasis();
 # status arrays encode the full primal basis; hash exact category values.
 cs=np.array([int(x) for x in basis.col_status],dtype=np.int8);rs=np.array([int(x) for x in basis.row_status],dtype=np.int8)
 sig=hashlib.sha256(cs.tobytes()+rs.tobytes()).hexdigest()[:16]
 nonbasic=np.array([x!=highspy.HighsBasisStatus.kBasic for x in basis.col_status])
 rc=np.abs(np.asarray(sol.col_dual,float)[nonbasic])
 rc_all=np.asarray(sol.col_dual,float)
 # Direct bound-dual contribution from q's -q lower bound on v and +q
 # upper bound on reverse split r. For stages 2/3 this is NOT the total
 # derivative: their upstream mu/s2 pin right-hand sides also vary with q.
 q_grad={'glc':float(-rc_all[ig]+rc_all[2*R+ig]),'o2':float(-rc_all[io]+rc_all[2*R+io])}
 return {'x':np.asarray(sol.col_value,float),'objective':float(h.getObjectiveValue()),'basis_sig':sig,'q_grad_objective':q_grad,
  'n_basic_cols':int(np.sum(~nonbasic)),'n_nonbasic_cols':int(np.sum(nonbasic)),
  'n_nonbasic_abs_rc_le_1e-9':int(np.sum(rc<=1e-9)),
  'min_nonbasic_abs_rc':float(rc.min()) if rc.size else None,
  'n_basic_rows':int(sum(x==highspy.HighsBasisStatus.kBasic for x in basis.row_status)),
  'n_zero_row_duals_le_1e-9':int(np.sum(np.abs(sol.row_dual)<=1e-9))}

def solve3(q):
 lb=eng.lb0.copy();ub=eng.ub0.copy();lb[ig]=-q[0];lb[io]=-q[1]
 fub=np.maximum(ub,0);rub=np.maximum(-lb,0);vlb=np.r_[lb,np.zeros(R),np.zeros(R)];vub=np.r_[ub,fub,rub]
 c1=np.zeros(3*R);c1[:R]=-eng.c_bio
 a=highs_lp(c1,vlb,vub);mu=float(a['x'][bio_idx]);mu_tol=1e-9*max(1.,abs(mu))
 vlb2=vlb.copy();vlb2[bio_idx]=max(vlb2[bio_idx],mu-mu_tol)
 c2=np.r_[np.zeros(R),np.ones(2*R)]
 b=highs_lp(c2,vlb2,vub);s2=b['objective'];pin=1e-9*max(1.,abs(s2))
 c3=np.zeros(3*R);c3[:R]=eng.w
 d=highs_lp(c3,vlb2,vub,Aub=eng.A_ub,bub=np.array([s2+pin]))
 return mu,s2,np.asarray(d['x'][:R]),[a,b,d]

# use the exact smallest-radius probe points plus each corner itself
pts=pd.read_csv(ROOT/'v6_local_flux_map_probe_points.csv')
pts=pts[pts.eps==1e-3]
items=[]
for k in sorted(pts.anchor_k.unique()):
 q=pts[pts.anchor_k==k]
 anchor=q[['anchor_q_glc','anchor_q_o2']].iloc[0].to_numpy(float)
 items.append((int(k),'anchor',anchor))
 for _,r in q.iterrows():items.append((int(k),f"{r.side}_{r.ray}",np.array([r.q_glc,r.q_o2],float)))
rows=[];start=time.time()
for k,label,q in items:
 mu,s2,v,stages=solve3(q)
 # compare stage 3 selected flux against scipy's exact locked implementation at q
 lb=eng.lb0.copy();ub=eng.ub0.copy();lb[ig]=-q[0];lb[io]=-q[1]
 ref=eng.solve_lex(lb,ub,bio_idx)
 err=float(np.max(np.abs(v-ref[0])))
 record={'anchor_k':k,'point':label,'q_glc':q[0],'q_o2':q[1],'mu':mu,'s2':s2,'maxabs_vs_scipy_flux':err}
 for ix,stage in enumerate(stages,1):
  for key in ['basis_sig','n_basic_cols','n_nonbasic_cols','n_nonbasic_abs_rc_le_1e-9','min_nonbasic_abs_rc','n_basic_rows','n_zero_row_duals_le_1e-9']:
   record[f's{ix}_{key}']=stage[key]
  sign=-1.0 if ix==1 else 1.0
  record[f's{ix}_direct_bound_qglc_dual_contribution']=sign*stage['q_grad_objective']['glc']
  record[f's{ix}_direct_bound_qo2_dual_contribution']=sign*stage['q_grad_objective']['o2']
 rows.append(record)
 print(f"anchor {k} {label}: basis {[x['basis_sig'] for x in stages]} scipy_err={err:.2e}",flush=True)
df=pd.DataFrame(rows);df.to_csv(ROOT/'v6_lex_basis_local_probe.csv',index=False)
summary=[]
for k,g in df.groupby('anchor_k'):
 d={'anchor_k':int(k),'n_points':int(len(g)),'n_distinct_basis_signatures_by_stage':{f's{i}':int(g[f's{i}_basis_sig'].nunique()) for i in (1,2,3)},'max_scipy_flux_difference':float(g.maxabs_vs_scipy_flux.max()),'degeneracy_counts':{f's{i}_points_nonbasic_zero_rc':int((g[f's{i}_n_nonbasic_abs_rc_le_1e-9']>0).sum()) for i in (1,2,3)}}
 summary.append(d)
out={'description':'Highs 1.16 simplex basis audit at each anchor and six nearby points (four path-side rays and two +/-10-degree perturbations per side) at radius 1e-3. Full certification requires strict basis/optimality margins over a neighborhood; zero reduced costs flag degeneracy and block a strict local certificate.','solver':'highspy 1.16.0; presolve off; dual simplex; three sequential LPs follow LPEngine formulas','n_points':len(items),'wall_seconds':time.time()-start,'summary':summary}
(ROOT/'v6_lex_basis_local_probe.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
