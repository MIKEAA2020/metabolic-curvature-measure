#!/usr/bin/env python3
"""Sensitivity of selected MOMA flux ranges to primary-objective slack."""
from pathlib import Path
import hashlib,json,importlib.machinery,importlib.util
import numpy as np, scipy
from scipy.optimize import linprog
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path('/home/user');A=ROOT/'audit_package';MODEL=A/'m1_detector_inputs/data__bigg_models__iML1515.json';ENGINE=A/'prediction_test/gse4706/model_source/lp_engine.py'
loader=importlib.machinery.SourceFileLoader('moma_slack_engine',str(ENGINE));spec=importlib.util.spec_from_loader(loader.name,loader);mod=importlib.util.module_from_spec(spec);loader.exec_module(mod)
model=load_json_model(str(MODEL));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
weights=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));eng=mod.LPEngine(model,weights,cb);bi=eng.index[list(co.keys())[0].id];R=eng.R;dnf=mod.gpr_dnf(model)
wt=eng.solve_lex(eng.lb0,eng.ub0,bi)[0]
def bsingle(g):
 lb=eng.lb0.copy();ub=eng.ub0.copy()
 for rid in mod.disabled_reactions(dnf,[g]):j=eng.index[rid];lb[j]=0;ub[j]=0
 return lb,ub
def bpair(a,b):
 ko={a,b};touched={rid for rid,cls in dnf.items() if any(g in cl for cl in cls for g in ko)}
 dis=[rid for rid in touched if dnf[rid] and all(cl & ko for cl in dnf[rid])]
 lb=eng.lb0.copy();ub=eng.ub0.copy()
 for rid in dis:j=eng.index[rid];lb[j]=0;ub[j]=0
 return lb,ub

def solve_and_ranges(label,lb,ub,ref):
 v=eng.solve_moma(lb,ub,ref)
 if v is None:raise RuntimeError(label+' base solve failed')
 opt=float(np.abs(v-ref).sum());idx=eng.index['MALt2_3pp']
 beq=np.r_[np.zeros(eng.M),ref]
 vb=np.column_stack((np.r_[lb,np.zeros(2*R)],np.r_[ub,np.full(2*R,5000.)]))
 Aobj=np.r_[np.zeros(R),np.ones(2*R)].reshape(1,-1)
 obj=np.zeros(3*R);obj[idx]=1
 results=[]
 for slack in [0.,1e-12,1e-10,1e-9,1e-8,1e-7]:
  lo=linprog(obj,A_ub=Aobj,b_ub=np.array([opt+slack]),A_eq=eng.A_eq,b_eq=beq,bounds=vb,method='highs',options={'presolve':True})
  hi=linprog(-obj,A_ub=Aobj,b_ub=np.array([opt+slack]),A_eq=eng.A_eq,b_eq=beq,bounds=vb,method='highs',options={'presolve':True})
  if lo.success and hi.success:
   vlo=float(lo.x[idx]);vhi=float(hi.x[idx]);clo=float(np.abs(lo.x[:R]-ref).sum());chi=float(np.abs(hi.x[:R]-ref).sum())
   results.append({'slack':slack,'status':'both feasible','min_flux':vlo,'max_flux':vhi,'range':vhi-vlo,'objective_excess_min':clo-opt,'objective_excess_max':chi-opt})
  else:results.append({'slack':slack,'status':'failed','min_status':int(lo.status),'max_status':int(hi.status),'min_message':lo.message,'max_message':hi.message})
 return {'stage':label,'reaction':'MALt2_3pp','returned_flux':float(v[idx]),'primary_objective':opt,'slack_curve':results}

# Discordant row with the largest chi difference: b3738 -> b0721.
g1,g2='b3738','b0721';li,ui=bsingle(g1);lj,uj=bsingle(g2)
si=eng.solve_moma(li,ui,wt);lp,up=bpair(g1,g2);sij=eng.solve_moma(lp,up,si)
out={'status':'Selected-coordinate MOMA near-optimal range versus primary-objective slack for a deposited/fresh discordant pair.','pair':[g1,g2],'runtime_versions':{'scipy':scipy.__version__},'stages':[solve_and_ranges('single_KO_b3738',li,ui,wt),solve_and_ranges('double_KO_from_b3738',lp,up,si)],'interpretation':'Ranges at positive slack are epsilon-optimal, not exact equal-optimum certificates. Zero-slack results show what this current HiGHS feasibility tolerance accepts at the nominal optimum. Interpret objective excess together with the solver feasibility tolerance; this is a local diagnostic, not a census of all MOMA rows.','input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [MODEL,ENGINE]}}
(A/'V37_M3_MOMA_FACE_SLACK_SENSITIVITY.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
