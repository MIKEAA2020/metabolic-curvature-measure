"""Generate numerical outer-LP dual candidates on exact leaf boxes.
Numerical solver results are not certified until exact residual checking.
"""
from pathlib import Path
import json,numpy as np
from fractions import Fraction as F
WORK=Path('/home/user/selector_gap_work');OUT=Path('/home/user/companion_v41/global_selector_explore/adaptive_global_search');P=OUT.parent;ROOT=P.parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0]
old="bounds=list(zip(L,H))+[(0,None)]*((n+1)*R+1);ans=linprog";new="zmax=np.maximum(abs(Y-L[None,:]),abs(Y-H[None,:]));smax=float(np.min(zmax.sum(axis=1)));bounds=list(zip(L,H))+[(0,model['U'])]*R+[(0,float(v)) for v in zmax.ravel()]+[(0,smax)];ans=linprog";assert old in src;src=src.replace(old,new).replace("'dual_feasibility_tolerance':7.5e-7}","'dual_feasibility_tolerance':7.5e-7,'presolve':False}")
old="return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}";new="""\n np.savez_compressed(WORK/('near75e8_face_branch_dual_'+str(model['leaf'])+'.npz'),inequality_marginals=ans.ineqlin.marginals,equality_marginals=ans.eqlin.marginals)
 return {'status':'optimal','upper':model['const']-float(ans.fun)}
""";assert old in src;src=src.replace(old,new);ns={'__file__':str(P/'branch_global_search.py'),'OUT':OUT,'WORK':WORK};exec(compile(src,'numeric_candidate','exec'),ns)
extra=json.loads((WORK/'face_repaired_competitors.json').read_text())
for m in ns['models']:
 rows=[r for r in extra if r['key']==m['key'] and r['status']=='OK']
 add=np.array([[float(v) for v in ns['flux'](r['nonzero_fluxes'])] for r in rows]);m['Y']=np.vstack([m['Y'],add]);m['n']=len(m['Y']);m['num']=(m['n']+2)*ns['R']+1;m['Aeq']=ns['hstack']([ns['S'],ns['csr_matrix']((ns['M'],(m['n']+1)*ns['R']+1))],format='csr')
optima=json.loads((WORK/'verified_exact_first_stage_optima.json').read_text());results=[]
for leaf in json.loads((WORK/'near75e8_face_branch_intervals.json').read_text())['leaves']:
 if leaf['contradiction']:continue
 m=ns['models'][leaf['order']];m['U']=float(F(optima[leaf['order']]['exact_optimum']))+7.500001e-7;m['leaf']=leaf['number'];m['L']=np.nextafter(np.array(leaf['lower_ticks'],float)/leaf['grid'],-np.inf);m['H']=np.nextafter(np.array(leaf['upper_ticks'],float)/leaf['grid'],np.inf);r=ns['solve'](m,[]);print('leaf',leaf['number'],'order',leaf['order'],'candidate',r,flush=True);results.append({'leaf':leaf['number'],'order':leaf['order'],**r});(WORK/'near75e8_face_branch_dual_numeric_results.json').write_text(json.dumps(results,indent=2)+'\n')
 if r['status']!='optimal':raise RuntimeError((leaf['number'],r))
print('Numerical candidates only; independent exact verification required.')
