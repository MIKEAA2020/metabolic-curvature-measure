"""Exact dependent-martingale enumeration and heavy-tail prefix bound sanity check."""
from fractions import Fraction as Q
from itertools import product
from scipy.stats import t
# epsilon_1 +/-1; later step epsilon_2 times 1 or 2 depending on first step:
# martingale differences are dependent but conditionally mean zero.
paths=[]
for z1,z2 in product((-1,1), repeat=2):
 m1=Q(z1,10);m2=m1+Q(z2*(1 if z1==1 else 2),10)
 paths.append((m1,m2))
V=sum(m2*m2 for _,m2 in paths)/4
g=Q(3,20)
prob=Q(sum(max(m1,m2)>=g for m1,m2 in paths),4)
bound=V/(V+g*g)
assert prob<=bound
# Conditional variance depends on first increment, so increments are not independent.
print('dependent martingale paths:',paths,'V:',V,'crossing:',prob,'bound:',bound)
# Infinite variance Student-t nu=1.5; only marginal tails enter.
K=10; a=.0352; scale=.01; gap=1-K*a; weight=gap/K
one=t.sf(weight/scale,df=1.5); bound=min(1,K*one)
assert gap>0 and 0<bound<1
print('illustrative df=1.5 (infinite variance): gap',gap,'weight',weight,'tail union bound',bound)
print('example uses specified marginals, not a validation of physical safety')
