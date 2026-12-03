"""Sanity checks: section obstruction, dephased composition, RAF monoid."""
import numpy as np
f=[0,0,1];env=[np.array([1.,0.]),np.array([0.,1.]),np.array([1.,1.])/np.sqrt(2)]
K=[]
for a in range(2):
 k=np.zeros((2,3),complex)
 for x in range(3):k[f[x],x]=env[x][a]
 K.append(k)
assert np.allclose(sum(k.conj().T@k for k in K),np.eye(3))
E=lambda rho:sum(k@rho@k.conj().T for k in K)
plus=np.ones((2,2),complex)/2
for i in (0,1):
 V=np.zeros((3,2),complex);V[i,0]=1;V[2,1]=1
 result=E(V@plus@V.conj().T)
 dist=np.linalg.svd(result-plus,compute_uv=False).sum()/2
 assert np.allclose(dist,(1-1/np.sqrt(2))/2)
 print('section',i,'off-diagonal retention',round(2*result[0,1].real,9),'trace error',round(dist,9))
def detmap(fun,dimout,rho):
 out=np.zeros((dimout,dimout),complex)
 for i,j in enumerate(fun):out[j,j]+=rho[i,i]
 return out
# A composite of deterministic dephasing channels equals the corresponding
# composite map; the identity function yields dephasing rather than identity.
rho=np.array([[.5,.3],[.3,.5]],complex);s=[0,2];assert np.allclose(detmap(f,2,detmap(s,3,rho)),np.diag(np.diag(rho)))
assert not np.allclose(detmap([0,1],2,rho),rho)
print('dephased deterministic embedding composes, but its full-matrix identity is dephasing')
D=[0,0,1,3,3,4];x=np.ones((6,6),complex)/6
E1=lambda a:detmap(D,6,a)
y=E1(x);y2=E1(y);y3=E1(y2)
assert np.allclose(y2,y3) and not np.allclose(y,y2)
print('two-step RAF-like pruning relation E^2=E^3; E^0 is the genuine identity channel')
# Exhaust every deflationary map on the Boolean lattice of two reactions;
# check its power equalities and the corresponding honest-channel assignment.
from itertools import product
choices=[[t for t in range(4) if t & ~s == 0] for s in range(4)]
tested=0
for values in product(*choices):
 powers=[tuple(range(4))]
 for step in range(6):powers.append(tuple(values[x] for x in powers[-1]))
 if values==tuple(range(4)):continue
 rho=np.ones((4,4),complex)/4
 channels=[rho]
 for step in range(6):channels.append(detmap(values,4,channels[-1]))
 for i in range(7):
  for j in range(7):
   if powers[i]==powers[j]:assert np.allclose(channels[i],channels[j])
 tested+=1
print('exhaustive nonidentity deflationary maps on 2^2:',tested,'preserve tested power relations')
P=np.array([[.2,.6],[.8,.4]])
Q=np.array([[.4,.2],[.6,.8]])
def stochastic(A,r):return np.diag(A@np.diag(r))
assert np.allclose(stochastic(Q,stochastic(P,rho[:2,:2])),stochastic(Q@P,rho[:2,:2]))
print('stochastic dephased composition matches matrix multiplication')
