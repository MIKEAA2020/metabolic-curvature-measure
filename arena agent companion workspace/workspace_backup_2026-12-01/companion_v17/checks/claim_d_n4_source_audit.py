from pathlib import Path
import ast,hashlib
import numpy as np
from scipy.stats import t as student_t
p=Path(__file__).resolve().parents[1]/'evidence/stochastic_pass7/claims_ae_n4_nonabelian.py';tree=ast.parse(p.read_text());names=['claim_d_n4','kappa_V'];nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names];env={'np':np,'student_t':student_t};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),env)
r=env['claim_d_n4']();print('sha256',hashlib.sha256(p.read_bytes()).hexdigest(),'archived K_pred',r['predicted'],'K_obs',r['observed'])
rng=np.random.default_rng(20240913);eta=student_t.rvs(df=3,scale=.01,size=80,random_state=rng);f=.3**3+.05*.3**1.5+eta;L=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]]);P=np.eye(3); actual=[];false=[];rad=[];orth=[]
for x in f:
 P=P@(np.eye(3)-x*L); theta=np.arctan2(P[1,0],P[0,0]);actual.append(abs(theta));false.append(np.arccos(np.clip((np.trace(P)-1)/2,-1,1)));rad.append(np.hypot(P[0,0],P[1,0]));orth.append(np.linalg.norm(P.T@P-np.eye(3)))
print('true phase threshold first',1+np.flatnonzero(np.array(actual)>1)[0],'trace-formula threshold first',1+np.flatnonzero(np.array(false)>1)[0]);print('at k30 actual phase',actual[29],'trace expression',false[29],'radius',rad[29],'orth error',orth[29],'det',rad[29]**2,'sum F',sum(f[:30]),'sum atan F',sum(np.arctan(f[:30])))
assert np.max(np.abs(np.array(false)-r['extra']['rotation_angle_k'][1:]))<1e-12
assert orth[29]>.01 and abs(actual[29]-false[29])>.01
