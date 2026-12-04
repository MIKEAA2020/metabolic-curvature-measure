"""Independent exact-arithmetic tests for Hy4's two localized findings.
Matrices are rational. No edits to manuscript. SymPy version printed.
"""
import sympy as s
print('SymPy',s.__version__)
x,h=s.symbols('x h',real=True)
X=s.Matrix([[0,0,0],[0,0,-1],[0,1,0]])
Y=s.Matrix([[0,0,1],[0,0,0],[-1,0,0]])
Z=s.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
I=s.eye(3);cplus=s.Rational(9,10);cminus=s.Rational(-2,5)
for c in (cplus,cminus):
 A=Y+c*x*Z;full=A.diff(x)+X*A-A*X;missing=(full-(c*Z+X*Y-Y*X)).applyfunc(s.simplify)
 assert missing==c*x*(X*Z-Z*X)
 print('c=',c,'missing c*x*[X,Z]=');print(missing)
# Counterclockwise closed square from (-h,0); exact 2-jet multiplication.
def trunc(a):return a.applyfunc(lambda z:s.series(z,h,0,3).removeO().expand())
def expjet(A,dt):
 Q=-A*dt
 return trunc(I+Q+Q*Q/2)
terms=[(Y-cminus*h*Z,-h),(X,2*h),(Y+cminus*h*Z,h),(Y+cplus*h*Z,h),(X,-2*h),(Y-cplus*h*Z,-h)]
U=I
for A,dt in terms:U=trunc(expjet(A,dt)*U)
leading=I-2*h*h*((cplus+cminus)*Z+2*(X*Y-Y*X))
assert trunc(U-leading)==s.zeros(3)
print('Exact ordered matrix holonomy 2-jet equals stated leading expression:',True)
# Classical deterministic maps represented by CPTP measure-and-prepare channels:
q0=[0,0,2];q1=[0,1,1]
def E(q,M):
 O=s.zeros(3)
 for j,i in enumerate(q):O[i,i]+=M[j,j]
 return O
def Estar(q,M):return s.diag(*(M[i,i] for i in q))
B=s.diag(1,0,0);Q=Estar(q1,Estar(q0,B));R=Estar(q0,Estar(q1,B))
print('adapter E1* E0* effect=',Q,'actual E0* E1* effect=',R)
assert Q==I and R==s.diag(1,1,0)
assert E(q0,E(q0,I))==E(q0,I) and E(q1,E(q1,I))==E(q1,I)
state=s.diag(0,0,1)
print('state |2> adapter',s.trace(Q*state),'actual',s.trace(R*state));assert s.trace(Q*state)==1 and s.trace(R*state)==0
print('D may be completed with D(0)=1,D(1)=1; for n=2 only D(0) matters.')
