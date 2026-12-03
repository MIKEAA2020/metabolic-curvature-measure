"""Small exact checks of naturality, power orders and convex fixed points."""
import math
import numpy as np
for n in range(1,16):
 for k in range(-20,21):
  def f(x):return (x+k)%n
  m=next(j for j in range(1,n+1) if (j*k)%n==0)
  assert m==n//math.gcd(n,k)
  for divisor in range(1,n+1):
   if n%divisor:continue
   # Equivariant reduction Z/n -> Z/divisor.
   for x in range(n):assert f(x)%divisor == (x%divisor+k)%divisor
print('periodic power orders and naturality under cyclic reductions checked')
# Concrete non-affine contraction, fixed point found numerically.
def T(x):return .4*np.tanh(x)+.1
x=0.
for _ in range(200):x=T(x)
assert abs(T(x)-x)<1e-14 and abs(x)<=1
# Straight segments in convex interval connect endpoints and verify homotopy equalizer witness.
for y in np.linspace(-1,1,51):
 path=(1-np.linspace(0,1,101))*y+np.linspace(0,1,101)*T(y)
 assert np.max(abs(path))<=1 and abs(path[-1]-T(y))<1e-14
print('convex contraction and explicit equalizer-path witnesses checked')
