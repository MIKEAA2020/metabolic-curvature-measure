import numpy as np
from scipy.spatial.transform import Rotation
rng=np.random.default_rng(1922)
err=0.0
for _ in range(2000):
    a,b=rng.uniform(-20,20,2)
    axis=rng.normal(size=3);axis/=np.linalg.norm(axis)
    other=rng.normal(size=3);other-=axis*np.dot(axis,other);other/=np.linalg.norm(other)
    A=Rotation.from_rotvec(a*axis).as_matrix();B=Rotation.from_rotvec(b*other).as_matrix()
    t=np.sin(a/2)**2*np.sin(b/2)**2
    expected=4*np.sqrt(2)*np.sqrt(t*(1-t))
    err=max(err,abs(np.linalg.norm(A@B-B@A)-expected))
print('2000 orthogonal-axis rotations; max absolute error',err)
assert err<1e-12
# Curvature makes abelian holonomy distinguish contractible loops of different area.
print('Abelian counterexample: exp(i area) differs for disk areas 1 and 2')
assert abs(np.exp(1j)-np.exp(2j)) > 0.1
