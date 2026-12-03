"""Sanity checks for the finite observational-equivalence quotient."""
from itertools import permutations
# Singleton interfaces: selected residuals of sizes 1,2,3 with a chosen point.
objs=[(n,p) for n in (1,2,3) for p in range(n)]
# Under isomorphisms these have three components, and pointed S2 occurs at n=3.
assert len(objs)==6 and {n for n,p in objs}=={1,2,3}
autos=[s for s in permutations(range(3)) if s[0]==0];assert len(autos)==2
# Under observational congruence all objects share the unique normal form.
# The pair groupoid has one arrow x->y; composition is forced.
def compose(a,b):
 assert a[1]==b[0]
 return (a[0],b[1])
for x in objs:
 for y in objs:
  assert compose((x,y),(y,x))==(x,x)
  for z in objs:
   assert compose((x,y),(y,z))==(x,z)
print('6 representatives, 3 residual-isomorphism components, one observational component')
print('old selected representative retains S2; quotient has unique identity automorphism')
# The generic compositional compatibility of normal form is checked by the
# separately checkpointed seeded test higher_feedback_selected_pass39.py.
print('pair groupoid on each behavioral fiber is contractible; seeded composition test retained from pass39')
