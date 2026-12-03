"""Selected numerical checks for POVM descent, effect pullback, and IFS."""
import numpy as np
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]).astype(complex);H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
a,b,mu=.2,1.,.5
Es=[(I+a*X)/4,(I-a*X)/4,(I+b*Z)/4,(I-b*Z)/4]
def measure(r):return np.array([np.trace(e@r).real for e in Es])
def E(r):return mu*H@r@H+(1-mu)*I/2
rho=(I+X)/2;sigma=(I-X)/2
tv=lambda p,q: np.abs(p-q).sum()/2
assert np.isclose(tv(measure(E(rho)),measure(E(sigma)))/tv(measure(rho),measure(sigma)),mu*b/a)
assert np.isclose(np.abs(np.linalg.eigvalsh(E(rho)-E(sigma))).sum()/2,mu)
print('Strict quantum trace contraction .5; descended TV expansion ratio',mu*b/a)
# Original projected depolarizing model with arbitrary POVM and dual identity.
rng=np.random.default_rng(46046);mu=.63
A=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));state=A@A.conj().T;state/=np.trace(state)
w=measure(I/2);v=rng.random(4)
psi=lambda r:mu*r+(1-mu)*I/2
assert np.allclose(measure(psi(state)),mu*measure(state)+(1-mu)*w)
M=sum(x*e for x,e in zip(v,Es));dual=mu*M+(1-mu)*np.trace(M).real*I/2
fp=mu*v+(1-mu)*(v@w)*np.ones(4)
assert np.allclose(dual,sum(x*e for x,e in zip(fp,Es)))
# Cantor branch interval images and exact event loss.
x=.27;assert np.isclose(x/3, (1/3)*x) and np.isclose(x/3+2/3, (1/3)*x+2/3)
assert 1/3<2/3
k=2;assert mu+(1-mu)/k<1
print('Arbitrary POVM: projected-model forward and backward square verified')
print('Selected reset branches have disjoint first-level Cantor intervals; RAF event error positive')
print('These checks do not identify predictive or biological semantics.')
