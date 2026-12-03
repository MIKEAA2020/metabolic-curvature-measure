"""Exact finite margin/orientation checks for the two-dimensional coefficient."""
from fractions import Fraction as Q
# Fisher witness at the manuscript's point, b=1: h=2/3, F_y=3/4.
h=Q(2,3); pair=Q(-3,4)
k=abs(pair)/h
positive=max(Q(0),-pair)/h
negative=max(Q(0),pair)/h
assert k==Q(9,8) and max(positive,negative)==k and min(positive,negative)==0
print('Fisher example h=',h,'pair=',pair,'kappa=',k)
print('oriented erosion coefficients:',positive,negative)
# Multiple arbitrary margins, including the zero-pair case.
vals=[(Q(2),Q(-3)),(Q(5),Q(10)),(Q(3),Q(0))]
orient=[(max(-v,Q(0))/h,max(v,Q(0))/h) for h,v in vals]
assert max(max(a,b) for a,b in orient)==max(abs(v)/h for h,v in vals)
print('multi-margin orientation coefficients:',orient,'maximum:',max(max(a,b) for a,b in orient))
print('exact leading-coefficient check only, not an empirical protocol')
