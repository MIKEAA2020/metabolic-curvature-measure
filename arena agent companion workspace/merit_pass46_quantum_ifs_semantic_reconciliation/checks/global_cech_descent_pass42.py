"""Finite one-object analogue: homwise split quotient without functorial section."""
from itertools import product
F=range(4);O=range(2);p=lambda x:x%2
fib=[(a,b) for a in F for b in F if p(a)==p(b)]
assert len(fib)==8
# Relations p(a)=p(b) impose a-b in kernel subgroup of Z/4.
relations={(a-b)%4 for a,b in fib};assert relations=={0,2}
cosets={0:frozenset({0,2}),1:frozenset({1,3})};assert len(set(cosets.values()))==2
# Every map on hom-sets has a section, but none is a group/monoid homomorphism.
sections=[]
for a,b in product(F,repeat=2):
 if p(a)!=0 or p(b)!=1:continue
 if all([a==0,(b+b)%4==a]):sections.append((a,b))
assert not sections
print('C4 -> C2: hom-set map splits, kernel-pair quotient is C2')
print('No homomorphic section exists; homwise choices need not form a functor')
print('Finite analogue illustrates the descent distinction, not the general infinity-categorical proof')
