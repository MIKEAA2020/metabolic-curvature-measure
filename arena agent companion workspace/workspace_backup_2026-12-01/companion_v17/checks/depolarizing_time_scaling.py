import numpy as np
r=.5; gamma=.7; t=1.3
limit_mix=np.exp(-gamma*r*t);limit_survive=np.exp(-gamma*(1-r)*t)
print('r',r,'gamma',gamma,'t',t,'predicted mix factor',limit_mix,'survival',limit_survive)
for n in [20,100,500,2000]:
 p=gamma*t/n;q=1-p*(1-r);mu=(1-p)/q
 print('N',n,'mu**N',mu**n,'q**N',q**n,'errors',abs(mu**n-limit_mix),abs(q**n-limit_survive))
assert abs(mu**n-limit_mix)<.001 and abs(q**n-limit_survive)<.001
p=.2;q=1-p*(1-r);mu=(1-p)/q
print('fixed p',p,'q',q,'mu',mu,'N1000 mix',mu**1000,'survival',q**1000)
assert mu**1000<1e-20 and q**1000<1e-20
# Proper rank-two P with nontrivial internal Hamiltonian: zero leakage and nonfrozen projected dynamics.
H=np.array([[0,1,0],[1,0,0],[0,0,0]],complex); P=np.diag([1.,1.,0.]);psi=np.array([1.,0.,0.]);t=.7
from scipy.linalg import expm
K=P@expm(-1j*H*t/100)@P; state=np.linalg.matrix_power(K,100)@psi
print('rank2 P: success',np.vdot(state,state).real,'internal amplitude |1|',abs(state[1]),'expected',np.sin(t));assert abs(abs(state[1])-np.sin(t))<1e-12 and abs(np.vdot(state,state).real-1)<1e-12
