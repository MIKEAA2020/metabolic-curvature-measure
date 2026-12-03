"""Checks for exact sector-preserving quantum/IFS repair and its scope."""
import numpy as np
q=.37
P0=np.diag([1,1,0]).astype(complex);P1=np.diag([0,0,1]).astype(complex)
t0=np.diag([.3,.7,0]).astype(complex);t1=P1.copy();I=np.eye(3);K=np.diag([2,2,5]).astype(complex)
Ps=[P0,P1];ts=[t0,t1]
def R(A):return sum(np.trace(P@A)*t for P,t in zip(Ps,ts))
def T(A):return q*A+(1-q)*R(A)
def trdist(A,B):return .5*np.abs(np.linalg.eigvalsh(A-B)).sum()
psi=np.array([np.sqrt(.7),0,np.sqrt(.3)],complex);phi=np.array([0,np.sqrt(.7),1j*np.sqrt(.3)],complex)
a=np.outer(psi,psi.conj());b=np.outer(phi,phi.conj())
assert all(np.isclose(np.trace(P@a),np.trace(P@b)) for P in Ps)
assert np.isclose(trdist(T(a),T(b)),q*trdist(a,b))
assert np.isclose(np.trace(K@T(a)),np.trace(K@a))
assert np.allclose(R(R(a)),R(a))
assert np.allclose(T(t0),t0) and np.allclose(T(t1),t1)
assert np.isclose(trdist(T(t0),T(t1)),1)
for time in [.2,1.,2.7]:
 U=np.diag(np.exp(-1j*time*np.array([2,2,5])));assert np.allclose(T(U@a@U.conj().T),U@T(a)@U.conj().T)
for n in range(1,10):
 z=a.copy()
 for _ in range(n):z=T(z)
 assert np.allclose(z,q**n*a+(1-q**n)*R(a))
# basis PVM with first two outcomes in sector 0 and third in sector 1
m=lambda z:np.real(np.diag(z));r0=np.array([.3,.7]);p=m(a)
f=np.r_[q*p[:2]+(1-q)*sum(p[:2])*r0,p[2]]
assert np.allclose(m(T(a)),f)
v=np.array([.2,.8,.6]);fv=np.r_[q*v[:2]+(1-q)*(r0@v[:2])*np.ones(2),v[2]]
assert np.isclose(v@m(T(a)),fv@m(a))
# Projected depolarization is covariant but does not conserve non-scalar K.
mu=.6; dep=lambda z:mu*z+(1-mu)*I/3
assert not np.isclose(np.trace(K@dep(a)),np.trace(K@a))
assert np.isclose((1-mu)*np.linalg.norm(K-np.trace(K)*I/3,ord=2),.8)
print('Sector weights and charge preserved; same-sector trace factor',q,'global factor 1')
print('Quantum and classical forward/backward sector interfaces agree')
print('Covariant depolarization nevertheless changes a non-scalar charge; sharp worst-case defect .8')
print('Selected algebraic check does not identify a mechanical Noether momentum or physical model.')
