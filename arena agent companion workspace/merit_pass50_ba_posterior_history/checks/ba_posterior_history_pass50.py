"""Bayes decoding, aligned history effects, and fresh-source distinction."""
import numpy as np
from itertools import product
p=np.array([.4,.6]);d=np.array([[0.,2.],[1.,0.]]);lam=1.;q=p.copy()
def step(q):
 A=np.exp(-d/lam)*q[None,:];W=A/A.sum(axis=1,keepdims=True);return p@W,W
qs=[q];Ws=[];Bs=[]
for _ in range(4):
 new,W=step(q);B=(p[:,None]*W/new[None,:]).T
 assert np.allclose(B.sum(axis=1),1)
 assert np.allclose(new[:,None]*B,(p[:,None]*W).T)
 assert np.allclose(new@B,p)
 Ws.append(W);Bs.append(B);qs.append(new);q=new
# Reverse traversal of stored timeline yields W0 W1 W2 applied to effect.
a=np.array([.2,.9]);value=a.copy()
for W in reversed(Ws[:3]):value=W@value
assert np.allclose(value,Ws[0]@Ws[1]@Ws[2]@a)
# Conditional distribution over independent fresh samples factorizes.
y=(0,1,1);total=sum(np.prod([p[x[j]]*Ws[j][x[j],y[j]] for j in range(3)]) for x in product(range(2),repeat=3))
for x in product(range(2),repeat=3):
 joint=np.prod([p[x[j]]*Ws[j][x[j],y[j]] for j in range(3)])
 post=np.prod([Bs[j][y[j],x[j]] for j in range(3)])
 assert np.isclose(joint/total,post)
q2_BA=p@Ws[1];q2_sequential=qs[1]@Ws[1]
assert np.linalg.norm(q2_BA-q2_sequential,1)>1e-3
print('Four exact Bayesian decoders normalize and recover fixed source law')
print('History-reversed pullbacks reproduce ordered sequential-channel composition')
print('Three fresh-source epochs have product posterior')
print('BA second output:',q2_BA,'sequential-label second output:',q2_sequential)
print('Selected history synchronization does not establish physical predictor feedback.')
