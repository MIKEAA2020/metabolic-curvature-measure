"""Plain signed-flux FBA: pinned iML anaerobic fabZ knockout.
Compare Boolean and string-match GPR knockouts with a common WT.
"""
import ast,contextlib,io,runpy
import numpy as np
from scipy.optimize import linprog
with contextlib.redirect_stdout(io.StringIO()):d=runpy.run_path('/home/user/companion_v22/anaerobic_boolean_pfba_recheck.py')
r,S,c,b=d['load']('iML1515');g='b0180'
for tol in [1e-7,1e-9]:
 def solve(mode):
  bounds=b.copy()
  for i,x in enumerate(r):
   rule=x.get('gene_reaction_rule','')
   if mode!='wt' and g in rule and (mode=='substring' or not d['expr'](ast.parse(rule,mode='eval'),g)):bounds[i]=(0,0)
  q=linprog(-c,A_eq=S,b_eq=np.zeros(S.shape[0]),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol})
  if not q.success:raise RuntimeError(q.message)
  return q
 wt=solve('wt');print('tol',tol,'WT growth',-wt.fun,'WT_mass_inf',np.linalg.norm(S@wt.x,np.inf))
 vals=[]
 for mode in ['proper','substring']:
  z=solve(mode);dv=z.x-wt.x;mask=np.abs(dv)>1e-6;score=np.sum(dv[mask]**2);vals.append((z,score));print(mode,'growth',-z.fun,'plain kV',score,'changed',mask.sum(),'KO_mass_inf',np.linalg.norm(S@z.x,np.inf))
 print('selected plain KO flux L1 distance',np.abs(vals[0][0].x-vals[1][0].x).sum(),'score diff',vals[0][1]-vals[1][1]);
 for mode,(z,_) in zip(['proper','substring'],vals):
  ix=np.argsort(-np.abs(z.x))[:5];print(mode,'largest |flux|:', [(r[i]['id'],float(z.x[i])) for i in ix])
 extras=[i for i,x in enumerate(r) if g in x.get('gene_reaction_rule','') and d['expr'](ast.parse(x['gene_reaction_rule'],mode='eval'),g)]
 print('proper selected flux in extra-deleted reactions:',[(r[i]['id'],float(vals[0][0].x[i])) for i in extras if abs(vals[0][0].x[i])>1e-8])
 full_bounds=b.copy()
 for i in extras:full_bounds[i]=(0.,0.)
 for i in range(len(r)):
  rule=r[i].get('gene_reaction_rule','')
  if g in rule:full_bounds[i]=(0.,0.)
 v=vals[0][0].x;lo=np.array([x[0] for x in full_bounds]);hi=np.array([x[1] for x in full_bounds]);print('proper KO bound violation under substring',max(0.,float(np.max(lo-v)),float(np.max(v-hi))))
print('Numerical selected vertices only; no proof of uniqueness and no restoration of historical raw fluxes.')
