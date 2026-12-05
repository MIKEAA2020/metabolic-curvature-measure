#!/usr/bin/env python3
"""Check selected MOMA stages for alternate flux optima on one discordant row."""
from pathlib import Path
import hashlib,json,importlib.machinery,importlib.util
import numpy as np, scipy
from scipy.optimize import linprog
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path('/home/user');A=ROOT/'audit_package';MODEL=A/'m1_detector_inputs/data__bigg_models__iML1515.json';ENGINE=A/'prediction_test/gse4706/model_source/lp_engine.py'
loader=importlib.machinery.SourceFileLoader('moma_face_engine',str(ENGINE));spec=importlib.util.spec_from_loader(loader.name,loader);mod=importlib.util.module_from_spec(spec);loader.exec_module(mod)
model=load_json_model(str(MODEL));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
weights=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));eng=mod.LPEngine(model,weights,cb);bi=eng.index[list(co.keys())[0].id];dnf=mod.gpr_dnf(model);R=eng.R
wt=eng.solve_lex(eng.lb0,eng.ub0,bi)[0]
def bounds_single(g):
 idx=[eng.index[r] for r in mod.disabled_reactions(dnf,[g])];lb=eng.lb0.copy();ub=eng.ub0.copy()
 for j in idx:lb[j]=0;ub[j]=0
 return lb,ub
def bounds_pair(g1,g2):
 ko={g1,g2}; touched={rid for rid,clauses in dnf.items() if any(g in cl for cl in clauses for g in ko)}
 dis=[rid for rid in touched if dnf[rid] and all(cl & ko for cl in dnf[rid])]
 lb=eng.lb0.copy();ub=eng.ub0.copy()
 for rid in dis:j=eng.index[rid];lb[j]=0;ub[j]=0
 return lb,ub

def face_range(label,lb,ub,ref,v):
 c=np.r_[np.zeros(R),np.ones(2*R)]; opt=float(np.abs(v-ref).sum());tol=1e-9
 b_eq=np.r_[np.zeros(eng.M),ref];vb=np.column_stack((np.r_[lb,np.zeros(2*R)],np.r_[ub,np.full(2*R,5000.)]))
 Aub=np.r_[np.zeros(R),np.ones(2*R)].reshape(1,-1);bub=np.array([opt+tol]);
 ids=np.argsort(-np.abs(v))[:8]; ranges=[]
 for idx in ids:
  obj=np.zeros(3*R);obj[idx]=1
  lo=linprog(obj,A_ub=Aub,b_ub=bub,A_eq=eng.A_eq,b_eq=b_eq,bounds=vb,method='highs',options={'presolve':True})
  hi=linprog(-obj,A_ub=Aub,b_ub=bub,A_eq=eng.A_eq,b_eq=b_eq,bounds=vb,method='highs',options={'presolve':True})
  if lo.success and hi.success:
   low=float(lo.x[idx]);high=float(hi.x[idx]);obj_lo=float(np.abs(lo.x[:R]-ref).sum());obj_hi=float(np.abs(hi.x[:R]-ref).sum());ranges.append({'reaction':eng.rxn_ids[idx],'returned_flux':float(v[idx]),'min_on_primary_face':low,'max_on_primary_face':high,'range':high-low,'objective_excess_at_min':obj_lo-opt,'objective_excess_at_max':obj_hi-opt})
 ranges.sort(key=lambda x:-x['range'])
 return {'stage':label,'primary_L1_objective':opt,'objective_face_slack':tol,'tested_reactions':len(ranges),'largest_flux_ranges':ranges[:5]}

# Largest chi discrepancy in deposited-vs-fresh all-row rerun.
g1,g2='b3738','b0721'
stages=[]
state={}
for g in [g1,g2]:lb,ub=bounds_single(g);state[g]=eng.solve_moma(lb,ub,wt)
lp,up=bounds_pair(g1,g2)
double1=eng.solve_moma(lp,up,state[g1]);double2=eng.solve_moma(lp,up,state[g2])
l1,u1=bounds_single(g2);term1=eng.solve_moma(l1,u1,double1)
l2,u2=bounds_single(g1);term2=eng.solve_moma(l2,u2,double2)
for label,lb,ub,ref,v in [('single_'+g1,*bounds_single(g1),wt,state[g1]),('single_'+g2,*bounds_single(g2),wt,state[g2]),('double_from_'+g1,lp,up,state[g1],double1),('double_from_'+g2,lp,up,state[g2],double2),('terminal_from_'+g1,l1,u1,double1,term1),('terminal_from_'+g2,l2,u2,double2,term2)]:
 stages.append(face_range(label,lb,ub,ref,v))
out={'status':'Selected-coordinate optimal-face test for the deposited row with largest chi discrepancy; exploratory certificate under current solver tolerances.','pair':[g1,g2],'runtime_versions':{'scipy':scipy.__version__},'stages':stages,'interpretation':'A nontrivial flux-coordinate range while keeping the primary L1 objective within stated slack demonstrates alternative flux vectors on/near that MOMA optimal face; it would support nonuniqueness as a source of endpoint sensitivity for this row, but not explain every archive discrepancy. A no-range result is limited to the tested coordinates and tolerance.','input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [MODEL,ENGINE]}}
(A/'V37_M3_MOMA_OPTIMAL_FACE_DIAGNOSTIC.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
