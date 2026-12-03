"""Finite-difference and loop tests for the explicitly constructed SO(3) connection."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
Lx=np.array([[0,0,0],[0,0,-1],[0,1,0.]],float);Ly=np.array([[0,0,1],[0,0,0],[-1,0,0.]],float);Lz=np.array([[0,-1,0],[1,0,0],[0,0,0.]],float);c=.8
assert np.allclose(Lz@Lx-Lx@Lz,Ly)
def A(r):
 x,y,z=r;return np.array([np.zeros((3,3)),c*x*Lz,c*y*Lx+c*x*Ly])
r=np.array([.4,-.3,.7]);h=1e-6;der=np.array([(A(r+np.eye(3)[i]*h)-A(r-np.eye(3)[i]*h))/(2*h) for i in range(3)]); aa=A(r)
for i,j,want in [(0,1,c*Lz),(0,2,c*Ly),(1,2,c*Lx+c*c*r[0]*r[1]*Ly-c*c*r[0]**2*Lx)]:
 assert np.max(abs(der[i,j]-der[j,i]+aa[i]@aa[j]-aa[j]@aa[i]-want))<1e-9
for i,j,axis in [(0,1,Lz),(0,2,Ly),(1,2,Lx)]:
 radius=.7
 def ode(t,v):
  q=np.zeros(3);dq=np.zeros(3);q[i]=radius*np.cos(t);q[j]=radius*np.sin(t);dq[i]=-radius*np.sin(t);dq[j]=radius*np.cos(t);return (-np.einsum('i,ijk->jk',dq,A(q))@v.reshape(3,3)).ravel()
 res=solve_ivp(ode,(0,2*np.pi),np.eye(3).ravel(),rtol=1e-11,atol=1e-12);error=np.linalg.norm(res.y[:,-1].reshape(3,3)-expm(-c*np.pi*radius**2*axis));print('plane',i,j,'error',error);assert error<1e-9
print('SO(3) curvature and exact coordinate-plane holonomies verified')
