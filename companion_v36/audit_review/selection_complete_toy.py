"""Enumerate KKT complementarity branches for the v33 nested-intervention witness.
Numerical cross-check only; the closed-form proof in the manuscript is exact.
"""
import itertools,json
import numpy as np
from scipy.optimize import linprog
# Variables (x1,x2,y1,y2,t1,t2,lambda1,lambda2,alpha1,alpha2,beta1,beta2)
n=12
V=lambda **d: np.array([d.get(str(i),0.) for i in range(n)])
# B=-I, b=(-1/2,-1/2). First optimal face x1+x2=1, x>=0.
eq=[(V(**{'0':1,'1':1}),1.),
    (V(**{'6':-1,'8':1,'10':-1}),0.),
    (V(**{'7':-1,'9':1,'11':-1}),0.),
    (V(**{'8':1,'10':1}),1.),(V(**{'9':1,'11':1}),1.)]
ub=[(V(**{'2':-1}),-.5),(V(**{'3':-1}),-.5),
    (V(**{'2':1,'0':-1,'4':-1}),0.),(V(**{'3':1,'1':-1,'5':-1}),0.),
    (V(**{'0':1,'2':-1,'4':-1}),0.),(V(**{'1':1,'3':-1,'5':-1}),0.)]
# Complementarity: multiplier index, slack zero equation.
pairs=[(6,ub[0]),(7,ub[1]),(8,ub[2]),(9,ub[3]),(10,ub[4]),(11,ub[5])]
bounds=[(0,None),(0,None),(None,None),(None,None),(None,None),(None,None)]+[(0,None)]*6
records=[]
for sign in (1,-1):
 best=None; count=0
 for bits in itertools.product((0,1),repeat=6):
  branch=eq.copy()
  for bit,(i,slack) in zip(bits,pairs):branch.append((V(**{str(i):1}),0.) if bit==0 else slack)
  obj=np.zeros(n);obj[2]=sign;obj[3]=-sign
  out=linprog(obj,A_ub=np.stack([a for a,b in ub]),b_ub=np.array([b for a,b in ub]),A_eq=np.stack([a for a,b in branch]),b_eq=np.array([b for a,b in branch]),bounds=bounds,method='highs')
  if out.status==2:continue
  if not out.success:raise RuntimeError((bits,out.message))
  count+=1; q=out.x[2]-out.x[3]
  if best is None or sign*q<sign*best[0]:best=(q,out.x[:6].tolist(),bits)
 assert abs(best[0]-(-.5 if sign==1 else .5))<1e-8
 records.append({'objective':'min' if sign==1 else 'max','value':best[0],'witness_x_y_t':best[1],'branch':best[2],'feasible_branches':count,'branches_examined':64})
print(json.dumps(records,indent=2));print('PASS numerical KKT branch enumeration; reverse readout is 0 by the separate exact argument; no genome-scale result.')
