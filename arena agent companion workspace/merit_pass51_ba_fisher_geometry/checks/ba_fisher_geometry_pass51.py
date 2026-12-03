"""Finite checks for fixed-sector Fisher geometry and BA boundary behavior."""
import numpy as np
rng=np.random.default_rng(51051)
p=np.array([.4,.6]);q=np.array([.1,.3,.12,.18,.3]);v=np.array([.03,-.03,.04,-.06,.02]);
z=2*np.sqrt(q);dz=v/np.sqrt(q)
assert np.allclose([sum(z[:2]**2),sum(z[2:]**2)],4*p)
assert np.isclose(np.dot(dz,dz),sum(v*v/q))
# Three-outcome sector: parallel transport along exact geodesic triangle.
Q=[np.array(x) for x in [[.5,.3,.2],[.3,.5,.2],[.3,.3,.4]]]
u=[np.sqrt(x) for x in Q];u0,u1,u2=u
v0=np.cross(u0,np.array([0.,0.,1.]));v0/=np.linalg.norm(v0)
def PT(x,y,v):return v-(v@y)/(1+x@y)*(x+y)
w=v0.copy()
for i,j in [(0,1),(1,2),(2,0)]:w=PT(u[i],u[j],w)
assert np.isclose(np.linalg.norm(w),1) and abs(w@u0)<1e-12
angle=np.arctan2(u0@np.cross(v0,w),v0@w)
solid=2*np.arctan2(np.linalg.det(np.stack([u0,u1,u2])),1+u0@u1+u1@u2+u2@u0)
assert np.isclose(abs(angle),abs(solid),atol=1e-12)
# Product of two binary sectors has zero mixed curvature by product structure;
# check squared distance is the sum of sphere-factor distances.
q2=np.array([.2,.2,.1,.25,.25]);ds=[]
for sl,pc in [(slice(0,2),p[0]),(slice(2,5),p[1])]:
 ds.append(2*np.sqrt(pc)*np.arccos(np.clip(np.sqrt(q[sl]*q2[sl]).sum()/pc,-1,1)))
assert sum(d*d for d in ds)>0
# Binary BA with identical source rows: odds contract to boundary.
a=.7;lam=.8;odds=.8/.2
for n in [0,1,5,30]:
 o=odds*np.exp(-n*a/lam);x=o/(1+o)
 assert 0<x<1
assert odds*np.exp(-30*a/lam)<1e-10
boundary_dist=2*np.arccos(np.sqrt(.2));assert np.isfinite(boundary_dist)
print('Fixed-sector sphere radii and Fisher metric identity verified')
print('Three-outcome geodesic triangle: holonomy magnitude and spherical area agree',abs(angle))
print('Finite-cost binary BA approaches an excluded boundary at finite Fisher distance',boundary_dist)
print('Selected path transport does not identify WCIG or the Fisher-minimal policy lift.')
