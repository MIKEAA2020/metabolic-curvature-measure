"""Finite Kraus and matrix checks for exact-interface equivariant homotopy."""
import numpy as np
rng=np.random.default_rng(44044)
# Deflationary chain 0<-1<-2 and separate fixed label 3. Distinct output
# environmental vectors are not orthogonal: inter-output coherence survives.
D=np.array([0,0,1,3]); n=len(D)
e=np.array([[1,0,1,1/np.sqrt(2)],[0,1,0,1/np.sqrt(2)]],complex)
K=[]
for a in range(2):
 k=np.zeros((n,n),complex)
 for s in range(n):k[D[s],s]=e[a,s]
 K.append(k)
assert np.allclose(sum(k.conj().T@k for k in K),np.eye(n))
def E(r):return sum(k@r@k.conj().T for k in K)
def delta(r):return np.diag(np.diag(r))
def H(r,t):return (1-t)*r+t*delta(r)
a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));r=a@a.conj().T;r/=np.trace(r)
for t in np.linspace(0,1,21):
 assert np.allclose(H(E(r),t),E(H(r,t)))
 assert np.linalg.eigvalsh(H(r,t)).min()>-1e-12
assert np.allclose(E(delta(r)),delta(E(r)))
assert abs(E(r)[0,1])>1e-6 # channel not generally dephasing
p=np.array([.1,.2,.3,.4]);q=np.zeros(n)
for s in range(n):q[D[s]]+=p[s]
assert np.allclose(np.diag(E(np.diag(p))),q)
# Non-unique fixed diagonal family and stable limiting labels.
for p0 in np.linspace(0,1,11):
 fixed=np.diag([p0,0,0,1-p0]);assert np.allclose(E(fixed),fixed)
assert np.array_equal(D[D[D]],np.array([0,0,0,3]))
# Identity channel: physically distinguishable coherent and dephased states.
for n in range(2,9):
 psi=np.ones(n)/np.sqrt(n);pure=np.outer(psi,psi);mixed=np.eye(n)/n
 dist=.5*np.abs(np.linalg.eigvalsh(pure-mixed)).sum()
 assert np.isclose(dist,1-1/n)
 assert np.isclose(np.trace(pure@mixed),1/n)
print('Kraus completeness, exact event pushforward, dephasing commutation and 21 equivariant homotopy parameters verified')
print('Separate fixed labels yield a fixed probability simplex; inter-output coherences can survive')
print('Identity-channel coherence trace distance 1-1/n verified for n=2,...,8')
print('Numerical illustrations do not establish biological or predictive-quantum semantics.')
