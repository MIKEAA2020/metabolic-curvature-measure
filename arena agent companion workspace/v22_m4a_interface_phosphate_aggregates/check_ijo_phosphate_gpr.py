"""Rebuild one pinned iJO phosphate condition; test full Boolean GPR vs substring knockout.
Sparse signed-variable LP, scipy HiGHS; floating point, not an exact certificate.
"""
import json,re,ast,hashlib
from pathlib import Path
import numpy as np
from scipy import __version__ as scipy_version
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
p=Path('/home/user/external_audits/v21_joint_pending/glm_full/iJO1366.json');m=json.loads(p.read_text());r=m['reactions'];rx={a['id']:i for i,a in enumerate(r)};mets={a['id']:i for i,a in enumerate(m['metabolites'])}
i=[];j=[];v=[]
for k,a in enumerate(r):
 for met,c in a['metabolites'].items(): i.append(mets[met]);j.append(k);v.append(c)
S=coo_matrix((v,(i,j)),shape=(len(mets),len(r))).tocsr(); c=np.array([-x.get('objective_coefficient',0) for x in r],float)
b0=[(x['lower_bound'],x['upper_bound']) for x in r]
for x in r:
 if x['id'].startswith('EX_'):
  k=rx[x['id']]; b0[k]=(0,b0[k][1])
minerals=['EX_nh4_e','EX_so4_e','EX_k_e','EX_na1_e','EX_mg2_e','EX_ca2_e','EX_cl_e','EX_fe2_e','EX_fe3_e','EX_cu2_e','EX_mn2_e','EX_zn2_e','EX_cobalt2_e','EX_mobd_e','EX_ni2_e','EX_sel_e']
for name in minerals:
 if name in rx:k=rx[name];b0[k]=(-1000,b0[k][1])
for name,val in [('EX_glc__D_e',-10),('EX_o2_e',-20),('EX_pi_e',-.1)]:
 k=rx[name];b0[k]=(val,b0[k][1])
def evaluate(node,gene):
 if isinstance(node,ast.Expression):return evaluate(node.body,gene)
 if isinstance(node,ast.Name):return node.id!=gene
 if isinstance(node,ast.BoolOp):
  vals=[evaluate(x,gene) for x in node.values]
  if isinstance(node.op,ast.And):return all(vals)
  if isinstance(node.op,ast.Or):return any(vals)
 raise ValueError(ast.dump(node))
def run(gene,mode):
 bounds=b0.copy(); disabled=[];over=[]
 for a in r:
  rule=a.get('gene_reaction_rule','')
  if not rule or not re.search(r'\b'+gene+r'\b',rule):continue
  proper=not evaluate(ast.parse(rule,mode='eval'),gene)
  if not proper:over.append(a['id'])
  if mode=='substring' or proper:bounds[rx[a['id']]]=(0,0);disabled.append(a['id'])
 result=linprog(c,A_eq=S,b_eq=np.zeros(len(mets)),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 if not result.success:print(gene,mode,'FAILED',result.status,result.message);return
 print(gene,mode,'growth',f'{-result.fun:.12g}','disabled',len(disabled),'overdeleted_if_substring',over,'balance_inf',f'{np.linalg.norm(S@result.x,np.inf):.3g}')
print('model_sha256',hashlib.sha256(p.read_bytes()).hexdigest(),'scipy',scipy_version,'primal_dual_tolerance 1e-9')
run('none','proper')
for gene in ['b0776','b0180','b3412']:
 run(gene,'proper');run(gene,'substring')
print('This compares growth objectives only, not pFBA score, archived prepatch rows, or exact LP certification.')
