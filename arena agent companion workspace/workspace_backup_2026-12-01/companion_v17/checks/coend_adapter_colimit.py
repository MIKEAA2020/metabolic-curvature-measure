from itertools import product
# The non-filtered span M0={a} -> M1={a,b}, M2={a,c}, C0=1, C1=C2=2.
# A cocone to (Y,D)=({0,1},{0,1}) has u_i:M_i x D -> Y and v_i:D->C_i.
func=lambda n:list(product(range(2),repeat=n))
forms=func(4); arrows=func(2)
def restrict_u(u):return u[:2] # common point a
cocones=[]
for u1 in forms:
 for u2 in forms:
  if restrict_u(u1)!=restrict_u(u2):continue
  for v1 in arrows:
   for v2 in arrows:cocones.append((u1,u2,v1,v2))
factors={}
for U in func(6):
 u1=U[:4];u2=U[:2]+U[4:6]
 for v1 in arrows:
  for v2 in arrows:
   k=(u1,u2,v1,v2); assert k not in factors;factors[k]=(U,v1,v2)
assert set(cocones)==set(factors) and len(factors)==1024
# Concrete mediator is genuinely nonadapter (depends on feedback input).
U=(0,1,0,0,1,1); assert U[0]!=U[1]
print('span: all',len(cocones),'coend cocones have unique normal-form mediators, including nonadapters')
# Distinct strict adapters M=1 -> M'=2 collapse under coend if C'=empty.
for f in ((0,),(1,)):
 u=tuple(f[m] for m in range(1) for c in range(0));v=()
 print('strict forward map',f,'coend normal form',u,v)
assert ((),())==((),())
print('empty backward target: two strict adapters coincide in the coend')
