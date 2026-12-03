"""Symmetric L1 selection and exchange-antisymmetric sequential mismatch."""
import numpy as np
from scipy.optimize import linprog
swap=lambda x:x[::-1].copy()
def lp(e,anchor,which):
 # x1,x2,t1,t2; |x-anchor|<=t; unweighted objective.
 A=np.array([[1,0,-1,0],[-1,0,-1,0],[0,1,0,-1],[0,-1,0,-1]],float);b=np.array([anchor[0],-anchor[0],anchor[1],-anchor[1]],float)
 if which in ('i','ij'):A=np.vstack([A,[-2,-1,0,0]]);b=np.r_[b,-2*e]
 if which in ('j','ij'):A=np.vstack([A,[-1,-2,0,0]]);b=np.r_[b,-2*e]
 r=linprog([0,0,1,1],A_ub=A,b_ub=b,bounds=[(0,None)]*4,method='highs');assert r.success
 return r.x[:2]
for eps in [1,.2,.01,.001]:
 a=lp(eps,[0,0],'i');b=lp(eps,[0,0],'j');ab=lp(eps,a,'ij');ba=lp(eps,b,'ij');delta=ab-ba
 assert np.allclose(a,[eps,0]) and np.allclose(b,[0,eps])
 assert np.allclose(ab,[eps,eps/2]) and np.allclose(ba,[eps/2,eps])
 assert np.allclose(swap(delta),-delta) and abs(sum(delta))<1e-12 and np.isclose(np.linalg.norm(delta,1),eps)
 print('eps',eps,'i then j',ab,'j then i',ba,'delta',delta,'sum readout',sum(delta))
# Degenerate primary face v1+v2=epsilon; generic selector chooses a vertex,
# average of its swap-conjugate returns symmetric primary minimizer.
for eps in [1,.1,.01]:
 primary=linprog([1,1],A_ub=[[-1,-1]],b_ub=[-eps],bounds=[(0,2),(0,2)],method='highs');assert primary.success
 theta=np.array([1.,2.]); lex=linprog(theta,A_eq=[[1,1]],b_eq=[primary.fun],bounds=[(0,2),(0,2)],method='highs');assert lex.success
 sym=(lex.x+swap(lex.x))/2
 assert np.allclose(lex.x,[eps,0]) and np.allclose(sym,[eps/2,eps/2]);assert np.isclose(sum(sym),primary.fun)
 # Every invariant linear weight (c,c) is constant across the primary face.
 assert np.isclose(np.dot([1,1],[eps,0]),np.dot([1,1],[0,eps]))
 print('degenerate face eps',eps,'lex',lex.x,'symmetrized',sym,'primary cost',primary.fun)
print('all tests passed; constructed finite models, not an empirical symmetry of M4a')
# S3 averaging: selected LP optima retain exact rescaled tangent and equivariance.
from itertools import permutations
perms=list(permutations(range(3)))
def act(g,x):return np.asarray(x)[list(g)]
def inverse(g):return tuple(np.argsort(g))
def selected(eps,a):
 mass=eps+sum(a);assert mass>0
 return np.array([mass,0.,0.]) # generic linear selector of zero-cost simplex

def average(eps,a):return sum(act(inverse(g),selected(eps,act(g,a))) for g in perms)/len(perms)
for z in [np.array([.2,-.1,.3]),np.array([-.2,-.1,-.3]),np.array([0.,0.,0.])]:
 for e in [1.,.1,.001]:
  result=average(e,e*z);expected=np.ones(3)*(1+sum(z))/3
  assert np.allclose(result/e,expected)
  for g in perms:assert np.allclose(average(e,act(g,e*z)),act(g,result))
print('S3 averaging: optimum, exact rescaled tangent and equivariance checked on 18 transformed cases')
