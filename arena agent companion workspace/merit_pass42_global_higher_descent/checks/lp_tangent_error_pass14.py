"""Exact finite example: parametric LP tangent and adjustment error budget."""
from fractions import Fraction as Q
# min w1+w2 subject to w1-w2=eps*z, w1,w2>=0, output w1.
# Optimal basic candidates yield w1=eps*max(z,0), with slope bound 1.
def P(z):return max(Q(0),z)
for num in range(-40,41):
 for den in (1,2,3,5):
  z=Q(num,den); w1=P(z); w2=P(-z)
  assert w1-w2==z and w1>=0 and w2>=0
  assert w1+w2==abs(z)
for a in [Q(-2),Q(-1,2),Q(0),Q(1,2),Q(2)]:
 for b in [Q(-2),Q(-1,2),Q(0),Q(1,2),Q(2)]:
  assert abs(P(a)-P(b))<=abs(a-b)
# Perturbed rescaled first outputs and second output values.
i,j=Q(1,2),Q(-1); ei,ej,eij=Q(1,10),Q(1,5),Q(1,20)
ia,ja=i+ei,j+ej
obs=(P(ia)+eij)-(P(ja)-eij)
target=P(i)-P(j);err=abs(obs-target);bound=ei+ej+2*eij
assert err<=bound
print('LP tangent P(z)=max(z,0); candidate slopes 1 and 0; Lipschitz bound 1')
print('perturbed mismatch:',obs,'target:',target,'error:',err,'budget:',bound)
for eps in (Q(1,10),Q(1,100),Q(1,1000)):
 print('epsilon:',eps,'normalized fixed endpoint error:',Q(1,10000)/eps)
print('exact arithmetic sanity checks only; no M4 solver certificate')
