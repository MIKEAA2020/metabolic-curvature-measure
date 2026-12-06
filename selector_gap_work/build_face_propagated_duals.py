"""Generate LP dual candidates for whole exact first-stage optimal faces.
Numerical only: results require independent rational residual verification.
"""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
W=Path('/home/user/selector_gap_work');P=Path('/home/user/companion_v41/global_selector_explore');ROOT=P.parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0]
old="bounds=list(zip(L,H))+[(0,None)]*((n+1)*R+1);ans=linprog";new="zmax=np.maximum(abs(Y-L[None,:]),abs(Y-H[None,:]));smax=float(np.min(zmax.sum(axis=1)));bounds=list(zip(L,H))+[(0,model['U'])]*R+[(0,float(v)) for v in zmax.ravel()]+[(0,smax)];ans=linprog";assert old in src;src=src.replace(old,new).replace("'dual_feasibility_tolerance':1e-9}","'dual_feasibility_tolerance':1e-9,'presolve':False}")
old="return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}";new="""\n np.savez_compressed(W/('exact_face_propagated_dual_'+str(model['rev'])+'.npz'),inequality_marginals=ans.ineqlin.marginals,equality_marginals=ans.eqlin.marginals)
 return {'status':'optimal','upper':model['const']-float(ans.fun)}
""";assert old in src;src=src.replace(old,new);ns={'__file__':str(P/'branch_global_search.py'),'W':W};exec(compile(src,'candidate','exec'),ns)
R,M,S,models,flux,ids,met,cols,x0=[ns[k] for k in ('R','M','S','models','flux','ids','met','cols','x0')];certs=json.loads((W/'exact_optimality_rref_search.json').read_text());extra=json.loads((W/'round2_repaired_competitors.json').read_text());states=json.loads((P/'stoichiometric_propagation/exact_propagated_intervals.json').read_text())['results'];verified=json.loads((W/'verified_exact_first_stage_optima.json').read_text());out=[]
for rev,m in enumerate(models):
 z=certs[rev];st=states[rev];h=[F(z['h'].get(i,'0')) for i in ids];lm={k:F(v) for k,v in z['lambda'].items()};q=[h[j]+sum((lm.get(met[i],F(0))*c for i,c in col),F(0)) for j,col in enumerate(cols)];pair=['b1852','b2029'];bb=ns['box']([pair[rev]],F(1,8));L=[];H=[]
 for j,(l,u) in enumerate(zip(*bb)):
  lo=max(l,F(st['lower_ticks'][j],st['grid']));hi=min(u,F(st['upper_ticks'][j],st['grid']))
  if q[j]>0:lo=hi=l
  if q[j]<0:lo=hi=u
  if abs(h[j])<1:lo=max(lo,x0[j]);hi=min(hi,x0[j])
  elif h[j]==1:lo=max(lo,x0[j])
  else:hi=min(hi,x0[j])
  assert lo<=hi,(ids[j],lo,hi);L.append(lo);H.append(hi)
 rows=[r for r in extra if r['key']==m['key'] and r['status']=='OK'];Y=np.array([[float(v) for v in flux(r['nonzero_fluxes'])] for r in rows]);m['Y']=np.vstack([m['Y'],Y]);m['n']=len(m['Y']);m['num']=(m['n']+2)*R+1;m['Aeq']=ns['hstack']([S,ns['csr_matrix']((M,(m['n']+1)*R+1))],format='csr');m['L']=np.nextafter(np.array(list(map(float,L))),-np.inf);m['H']=np.nextafter(np.array(list(map(float,H))),np.inf);m['U']=float(F(verified[rev]['exact_optimum']))+1e-12;m['rev']=rev
 face=json.loads((W/'exact_face_propagated_intervals.json').read_text())['results'][rev];m['L']=np.nextafter(np.array(face['lower_ticks'],float)/face['grid'],-np.inf);m['H']=np.nextafter(np.array(face['upper_ticks'],float)/face['grid'],np.inf);r=ns['solve'](m,[]);print('rev',rev,'numeric',r,'competitors',m['n'],'fixed coordinates',sum(l==u for l,u in zip(L,H)),flush=True);out.append({'order':rev,**r})
(W/'exact_face_propagated_outer_numeric.json').write_text(json.dumps(out,indent=2)+'\n')
