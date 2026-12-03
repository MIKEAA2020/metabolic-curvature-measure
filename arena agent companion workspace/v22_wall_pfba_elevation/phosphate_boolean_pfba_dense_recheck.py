"""Independent archived-medium pFBA comparison, Boolean vs substring GPR.
Two-stage split LP with HiGHS. Floating-point outputs are not certificates;
flux-distance depends on selected vertices. Model JSON files are pinned by hash.
"""
import ast, hashlib, json, re
from pathlib import Path
import numpy as np
from scipy import __version__ as scipy_version
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix
root=Path('/home/user/external_audits/v21_joint_pending/glm_full')
iml=['EX_nh4_e','EX_pi_e','EX_so4_e','EX_k_e','EX_na1_e','EX_mg2_e','EX_ca2_e','EX_cl_e','EX_fe2_e','EX_fe3_e','EX_cu2_e','EX_mn2_e','EX_zn2_e','EX_cobalt2_e','EX_mobd_e','EX_ni2_e','EX_sel_e']
ijo=['EX_nh4_e','EX_so4_e','EX_mg2_e','EX_ca2_e','EX_cl_e','EX_k_e','EX_na1_e','EX_fe2_e','EX_mn2_e','EX_zn2_e','EX_cobalt2_e','EX_cu2_e','EX_mobd_e','EX_ni2_e','EX_sel_e']
def expr(n,g):
 if isinstance(n,ast.Expression):return expr(n.body,g)
 if isinstance(n,ast.Name):return n.id!=g
 if isinstance(n,ast.BoolOp):
  v=[expr(x,g) for x in n.values]
  if isinstance(n.op,ast.And):return all(v)
  if isinstance(n.op,ast.Or):return any(v)
 raise ValueError(ast.dump(n))
def load(name):
 path=root/(name+'.json'); model=json.loads(path.read_text()); r=model['reactions'];idx={x['id']:i for i,x in enumerate(r)};mi={x['id']:i for i,x in enumerate(model['metabolites'])};ii=[];jj=[];vv=[]
 for j,x in enumerate(r):
  for k,v in x['metabolites'].items():ii.append(mi[k]);jj.append(j);vv.append(v)
 S=coo_matrix((vv,(ii,jj)),shape=(len(mi),len(r))).tocsr();obj=np.array([x.get('objective_coefficient',0) for x in r],float)
 b=[(x['lower_bound'],x['upper_bound']) for x in r]
 # Both patch sources close uptake in EX reactions. Confirm boundary IDs against archive if extending.
 for x in r:
  if x['id'].startswith('EX_'):k=idx[x['id']];b[k]=(0,b[k][1])
 for ex in (iml if name=='iML1515' else ijo):
  if ex in idx:k=idx[ex];b[k]=((-10 if name=='iML1515' else -1000),b[k][1])
 for ex,low in [('EX_glc__D_e',-10),('EX_o2_e',-20),('EX_pi_e',-.1)]:k=idx[ex];b[k]=(low,b[k][1])
 print('\nMODEL',name,'sha256',hashlib.sha256(path.read_bytes()).hexdigest(),'objective',[(r[i]['id'],x) for i,x in enumerate(obj) if x])
 return r,S,obj,b
def solve(r,S,c,b,g,mode,tol):
 n=len(r); bounds=b.copy();disabled=[]
 for j,a in enumerate(r):
  rule=a.get('gene_reaction_rule','')
  if g and rule and g in rule and (mode=='substring' or not expr(ast.parse(rule,mode='eval'),g)):
   bounds[j]=(0,0);disabled.append(a['id'])
 lb=np.array([x[0] for x in bounds]);ub=np.array([x[1] for x in bounds]); split=list(zip(np.maximum(lb,0),np.maximum(ub,0)))+list(zip(np.maximum(-ub,0),np.maximum(-lb,0)))
 A=np.hstack([S.toarray(),-S.toarray()]);obj=np.r_[c,-c];opt={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol}
 z=linprog(-obj,A_eq=A,b_eq=np.zeros(S.shape[0]),bounds=split,method='highs',options=opt)
 if not z.success:raise RuntimeError(('stage1',z.message))
 value=-z.fun
 # Same inequality constraint as archived split scripts: objective >= stage-1 optimum.
 y=linprog(np.ones(2*n),A_eq=A,b_eq=np.zeros(S.shape[0]),A_ub=csr_matrix(-obj.reshape(1,-1)),b_ub=np.array([-value]),bounds=split,method='highs',options=opt)
 if not y.success:raise RuntimeError(('stage2',y.message))
 v=y.x[:n]-y.x[n:]
 return {'growth':value,'pFBA_L1':float(y.fun),'v':v,'disabled':disabled,'residual':float(np.linalg.norm(S@v,np.inf)),'objective_gap':float(value-c@v),'bounds_violation':float(max(np.max(lb-v),np.max(v-ub),0))}
print('SciPy',scipy_version,'threshold for score |dv| > 1e-6; two-stage split LP.')
for name,genes in [('iJO1366',['b0180','b3412','b0776']),('iML1515',['b0778','b0180','b3412'])]:
 r,S,c,b=load(name)
 for tol in [1e-7,1e-9]:
  wt=solve(r,S,c,b,None,'proper',tol)
  print('tol',tol,'WT growth',format(wt['growth'],'.12g'),'pFBA L1',format(wt['pFBA_L1'],'.12g'),'residual',format(wt['residual'],'.3g'))
  for gene in genes:
   vals=[]
   for mode in ['proper','substring']:
    o=solve(r,S,c,b,gene,mode,tol);dv=o['v']-wt['v'];score=float(np.sum(dv[np.abs(dv)>1e-6]**2));vals.append((mode,o,score))
    print(gene,mode,'growth',format(o['growth'],'.12g'),'pFBA_L1',format(o['pFBA_L1'],'.12g'),'score',format(score,'.12g'),'changed',int(np.sum(np.abs(dv)>1e-6)),'disabled',len(o['disabled']),'mass_inf',format(o['residual'],'.3g'),'bounds_inf',format(o['bounds_violation'],'.3g'),'objective_gap',format(o['objective_gap'],'.3g'))
   print('  selector_distance_L1',format(float(np.abs(vals[0][1]['v']-vals[1][1]['v']).sum()),'.12g'),'score_diff',format(vals[0][2]-vals[1][2],'.12g'))
print('\nScope: one sampled condition and implementation, no uniqueness or exact optimality proof; reference and knockout selection matter.')
