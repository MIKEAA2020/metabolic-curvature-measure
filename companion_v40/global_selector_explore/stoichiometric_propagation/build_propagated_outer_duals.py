"""Numerical LP multiplier candidates for the exact propagated intervals.
Candidates alone certify nothing; run the independent rational verifier.
"""
from pathlib import Path
import json,numpy as np
ROOT=Path(__file__).resolve().parents[2];P=ROOT/'global_selector_explore';OUT=Path(__file__).resolve().parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0]
old="bounds=list(zip(L,H))+[(0,None)]*((n+1)*R+1);ans=linprog";new="zmax=np.maximum(abs(Y-L[None,:]),abs(Y-H[None,:]));smax=float(np.min(zmax.sum(axis=1)));bounds=list(zip(L,H))+[(0,model['U'])]*R+[(0,float(v)) for v in zmax.ravel()]+[(0,smax)];ans=linprog";assert old in src;src=src.replace(old,new).replace("'dual_feasibility_tolerance':1e-9}","'dual_feasibility_tolerance':1e-9,'presolve':False}")
old="return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}";new="""\n np.savez_compressed(OUT/('propagated_outer_dual_'+model['key']+'.npz'),inequality_marginals=ans.ineqlin.marginals,equality_marginals=ans.eqlin.marginals)
 return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}
""";assert old in src;src=src.replace(old,new);ns={'__file__':str(P/'branch_global_search.py'),'OUT':OUT};exec(compile(src,'numeric_candidate','exec'),ns)
for z in json.loads((OUT/'exact_propagated_intervals.json').read_text())['results']:
 rev=int(z['key'][-1]);m=ns['models'][rev];m['L']=np.nextafter(np.array(z['lower_ticks'],dtype=float)/z['grid'],-np.inf);m['H']=np.nextafter(np.array(z['upper_ticks'],dtype=float)/z['grid'],np.inf);r=ns['solve'](m,[]);print(z['key'],'numerical',r,flush=True)
 if r['status']!='optimal':raise RuntimeError(r)
print('Numerical candidate only: no certified global bound without rational check.')
