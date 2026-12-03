"""Exact symbolic check of ordered second-order reset expansion."""
import sympy as s
E=s.symbols('e')
G=s.Matrix([[1,1],[0,1]])
M=s.Matrix([[0,1],[-2,0]]);M2=s.Matrix([[1,0],[2,-1]])
N=s.Matrix([[1,2],[0,-1]]);N2=s.Matrix([[0,1],[1,1]])
P=s.Matrix([[0,2],[1,0]]);P2=s.Matrix([[1,1],[0,0]])
Q=s.Matrix([[1,-1],[2,0]]);Q2=s.Matrix([[2,0],[0,-1]])
I=s.eye(2);Gi=G.inv()
Pbar,Qbar,P2bar,Q2bar=P*Gi,Q*Gi,P2*Gi,Q2*Gi
Mbar,M2bar=G*M*Gi,G*M2*Gi
c1=N+Qbar+Mbar-Pbar
c2=N2+Q2bar+M2bar+Pbar*Pbar-P2bar+N*Qbar+N*Mbar-N*Pbar+Qbar*Mbar-Qbar*Pbar-Mbar*Pbar
Up=I+E*N+E**2*N2;Um=I+E*M+E**2*M2
gp=G+E*P+E**2*P2;gq=G+E*Q+E**2*Q2
# formal inverse to second order
inv=Gi*(I-E*Pbar+E**2*(Pbar*Pbar-P2bar))
assert all(s.expand(v).coeff(E,0)==int(i==j) for i in range(2) for j,v in enumerate((gp*inv).row(i)))
h=s.expand(Up*gq*Um*inv)
for i in range(2):
 for j in range(2):
  assert s.expand(h[i,j]).coeff(E,1)==c1[i,j]
  assert s.expand(h[i,j]).coeff(E,2)==c2[i,j]
print('nonidentity G =',G.tolist());print('C1 =',c1.tolist());print('C2 =',c2.tolist());print('exact noncommuting matrix coefficient identities verified')
# Constant, nonidentity reset cancels even when the transition depends on an untraversed wall coordinate.
assert G*Gi==I
print('equal nonidentity crossing resets cancel; does not imply tangential matching')
