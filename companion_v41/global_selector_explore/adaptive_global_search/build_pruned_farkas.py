"""Generate HiGHS dual-ray candidates for two unresolved branch cases.
No solver status/ray is a certificate until exact residual checking.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np,highspy as hs
from scipy.sparse import vstack,csr_matrix
OUT=Path(__file__).resolve().parent;P=OUT.parent;ROOT=P.parent;src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0];N={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'candidate_setup','exec'),N)
R,M,models,aa=N['R'],N['M'],N['models'],N['aa'];engine=N['ns'];base=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];candidates=json.loads((OUT/'infeasible_branch_candidates.json').read_text())['results'];A=vstack([engine['Aeq'],engine['Aub'],csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:])],format='csc')
for rec in candidates:
 if rec['step'] not in (6,13):continue
 rev=rec['order'];z=base[rev];L=[F(v,z['grid']) for v in z['lower_ticks']];H=[F(v,z['grid']) for v in z['upper_ticks']]
 for j,side,v in rec['path']:
  p=F.from_float(float(v))
  if side=='L':H[j]=min(H[j],p)
  else:L[j]=max(L[j],p)
 assert all(a<=b for a,b in zip(L,H));lower=np.r_[np.nextafter(np.array(list(map(float,L))),-np.inf),np.zeros(R)];upper=np.r_[np.nextafter(np.array(list(map(float,H))),np.inf),np.full(R,models[rev]['U'])];rl=np.r_[np.zeros(M),np.full(2*R+1,-hs.kHighsInf)];ru=np.r_[np.zeros(M),aa,-aa,models[rev]['U']];lp=hs.HighsLp();lp.num_col_=2*R;lp.num_row_=M+2*R+1;lp.col_cost_=np.zeros(2*R);lp.col_lower_=lower;lp.col_upper_=upper;lp.row_lower_=rl;lp.row_upper_=ru;lp.a_matrix_.format_=hs.MatrixFormat.kColwise;lp.a_matrix_.start_=A.indptr.astype(np.int32);lp.a_matrix_.index_=A.indices.astype(np.int32);lp.a_matrix_.value_=A.data
 h=hs.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('threads',1);h.setOptionValue('presolve','off');h.setOptionValue('primal_feasibility_tolerance',1e-9);h.passModel(lp);h.run();status=h.getModelStatus();raystatus,exists,ray=h.getDualRay();print('step',rec['step'],'status',status,'ray',exists,'ray status',raystatus,flush=True)
 if exists:np.savez_compressed(OUT/('branch_farkas_ray_step'+str(rec['step'])+'.npz'),ray=ray)
