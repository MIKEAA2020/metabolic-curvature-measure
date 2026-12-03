"""Rank-two Zeno survival coefficient sanity check in a three-level system."""
import numpy as np
from scipy.linalg import expm
H=np.array([[0,.6,0],[.6,0,.7],[0,.7,0]],complex)
P=np.diag([1.,1.,0.]);rho=np.diag([1.,0.,0.]).astype(complex)
T=2.; integral=.7**2*(T/2-np.sin(1.2*T)/2.4)
print('analytic integral coefficient:',integral)
errors=[]
for N in (40,80,160,320,640):
 tau=T/N;K=P@expm(-1j*H*tau)@P;U=np.linalg.matrix_power(K,N)
 p=np.trace(U@rho@U.conj().T).real; err=abs(1-p-tau*integral);errors.append(err)
 print(f'N={N} survival={p:.12f} (1-p)/tau={(1-p)/tau:.9f} remainder={err:.4g}')
assert all(errors[i+1]<errors[i] for i in range(len(errors)-1))
assert errors[-1] < 3e-6
# Block-diagonal Hamiltonian has L=0 and exact unit survival.
H0=np.array([[0,.6,0],[.6,0,0],[0,0,1]],complex)
K=P@expm(-1j*H0*.2)@P;U=np.linalg.matrix_power(K,10)
assert abs(np.trace(U@rho@U.conj().T).real-1)<1e-12
print('block-diagonal no-leakage case: exact survival to floating-point tolerance')
