"""Numerical child-bound probe; not a certificate."""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
W=Path('/home/user/selector_gap_work');src=(W/'face_branch_search.py').read_text().split('# Experimental only:')[0];n={'__file__':str(W/'face_branch_search.py')};exec(compile(src,'numeric_branch_probe','exec'),n);models=n['models'];flux=n['flux'];R=n['R'];M=n['M'];S=n['S'];hstack=n['hstack'];csr=n['csr_matrix'];extra=json.loads((W/'face_repaired_competitors.json').read_text());optima=json.loads((W/'verified_exact_first_stage_optima.json').read_text());leaves=json.loads((W/'near6_face_branch_intervals.json').read_text())['leaves'];probes=json.loads((W/'near6_worst_leaf_probe.json').read_text())['results'];out=[]
for m in models:
 rows=[r for r in extra if r['key']==m['key'] and r['status']=='OK'];m['Y']=np.vstack([m['Y'],np.array([[float(v) for v in flux(r['nonzero_fluxes'])] for r in rows])]);m['n']=len(m['Y']);m['num']=(m['n']+2)*R+1;m['Aeq']=hstack([S,csr((M,(m['n']+1)*R+1))],format='csr')
for probe in probes:
 leaf=next(r for r in leaves if r['number']==probe['leaf']);m=models[leaf['order']];m['U']=float(F(optima[leaf['order']]['exact_optimum']))+1.000001e-6;m['L']=np.nextafter(np.array(leaf['lower_ticks'],float)/leaf['grid'],-np.inf);m['H']=np.nextafter(np.array(leaf['upper_ticks'],float)/leaf['grid'],np.inf);gap,j,k,point=probe['result']['candidate']
 for side in ('L','R'):
  res=n['solve'](m,[(j,side,point)]);print('leaf',leaf['number'],'split',j,side,'result',res,flush=True);out.append({'leaf':leaf['number'],'order':leaf['order'],'index':j,'side':side,'point':point,'result':res});(W/'near6_split_children_probe.json').write_text(json.dumps({'status':'numeric only','results':out},indent=2)+'\n')
