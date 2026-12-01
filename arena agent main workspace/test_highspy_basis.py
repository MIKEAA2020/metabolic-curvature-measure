import sys
from pathlib import Path
import numpy as np, scipy.sparse as sp, highspy, cobra
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path('/home/user/revision_reproducibility')
sys.path.insert(0,str(ROOT/'scripts'))
from lp_engine import LPEngine
m=cobra.io.load_json_model(str(ROOT/'data/bigg_models/iJO1366.json'));co=linear_reaction_coefficients(m);cb=np.zeros(len(m.reactions))
for r,c in co.items():cb[m.reactions.index(r)]=c
w=np.random.default_rng(20240901).uniform(.5,1.5,len(m.reactions));e=LPEngine(m,w,cb);R=e.R;bio=e.index[list(co.keys())[0].id]
q=np.array([3.4,15.]);lb=e.lb0.copy();ub=e.ub0.copy();lb[e.index['EX_glc__D_e']]=-q[0];lb[e.index['EX_o2_e']]=-q[1]
fub=np.maximum(ub,0);rub=np.maximum(-lb,0);vlb=np.r_[lb,np.zeros(R),np.zeros(R)];vub=np.r_[ub,fub,rub]

def solve(c,lb,ub,Aub=None,bub=None):
 Aeq=e.A_eq.tocsr(); mats=[Aeq]; rowlo=[e.b_eq0];rowup=[e.b_eq0]
 if Aub is not None:mats.append(Aub.tocsr());rowlo.append(np.full(Aub.shape[0],-highspy.kHighsInf));rowup.append(bub)
 A=sp.vstack(mats,format='csr');
 lp=highspy.HighsLp();lp.num_col_=len(c);lp.num_row_=A.shape[0];lp.col_cost_=np.asarray(c,float);lp.col_lower_=np.asarray(lb,float);lp.col_upper_=np.asarray(ub,float);lp.row_lower_=np.concatenate(rowlo);lp.row_upper_=np.concatenate(rowup);lp.a_matrix_.format_=highspy.MatrixFormat.kRowwise;lp.a_matrix_.start_=A.indptr.astype(np.int32);lp.a_matrix_.index_=A.indices.astype(np.int32);lp.a_matrix_.value_=A.data.astype(float)
 h=highspy.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('presolve','off');h.setOptionValue('solver','simplex');h.setOptionValue('simplex_strategy',1);h.passModel(lp);h.run();s=h.getSolution();b=h.getBasis();info=h.getInfo();print('status',h.getModelStatus(),'basisvalid',b.valid,'iterations',info.simplex_iteration_count,'obj',h.getObjectiveValue());print('status enums',set(map(str,b.col_status)),set(map(str,b.row_status)));print('min abs rc nonbasic',min(abs(s.col_dual[i]) for i,x in enumerate(b.col_status) if x!=highspy.HighsBasisStatus.kBasic));print('n basic',sum(x==highspy.HighsBasisStatus.kBasic for x in b.col_status),sum(x==highspy.HighsBasisStatus.kBasic for x in b.row_status));return h
c1=np.zeros(3*R);c1[:R]=-e.c_bio
h=solve(c1,vlb,vub);print('mu scipy',e.solve_lex(lb,ub,bio)[1])
