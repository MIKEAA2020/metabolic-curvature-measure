"""Fixed-anchor restoration baseline for the same pinned model."""
from pathlib import Path
code=Path('metabolic_loop_test.py').read_text().split('\nout=[]\n')[0];exec(compile(code,'model_setup','exec'))
lb,ub,_=bounds((),0)
for method in ['L1','L2']:
 v,d=project(wt,lb,ub,method);print(method,'restored WT-anchor L1 deviation',np.linalg.norm(v-wt,1),'L2 deviation',np.linalg.norm(v-wt,2),'biomass diff',v[bio]-wt[bio],'diagnostics',d)
print('Exact projection has zero objective at the feasible WT reference and hence fixes it; numerical discrepancies report solver tolerance.')
