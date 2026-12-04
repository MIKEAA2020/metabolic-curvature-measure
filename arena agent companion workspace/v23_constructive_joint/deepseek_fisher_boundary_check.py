"""Symbolically derive Fisher-minimal bracket and boundary sensitivity on one explicit path.
Fisher simplex p=(x,y,1-x-y), active c=x-theta1-theta2*y, theta2=0.
Convention is bracket [H1,H2]=D H2 H1 - D H1 H2; absolute pairings remove sign.
"""
import sympy as s
x,y,t=s.symbols('x y t',positive=True);p3=1-x-y
G=s.Matrix([[1/x+1/p3,1/p3],[1/p3,1/y+1/p3]]);J=s.Matrix([[1,-t]]);v=s.simplify(G.inv()*J.T*(J*G.inv()*J.T).inv());v1=v;v2=y*v
F=s.simplify((v2.jacobian([x,y])*v1-v1.jacobian([x,y])*v2-v1.diff(t)).subs(t,0));print('bracket theta2=0',F.applyfunc(s.factor));assert s.simplify(F[0])==0
assert s.simplify(F[1].subs({x:s.Rational(1,3),y:s.Rational(1,3)})-s.Rational(3,4))==0
x0=s.Rational(1,4);Fy=s.simplify(F[1].subs(x,x0));norm=s.simplify(Fy/(2*s.sqrt(y*(1-y))*s.asin(s.sqrt(y))));lim=s.simplify(s.limit(norm,y,0,dir='+'));print('unique-nearest y-face bracket',Fy,'limit boundary sensitivity',lim);assert lim==s.Rational(8,3)
for n in [2,4,6,8]:
 z=10**(-n);print('p_min',z,'sensitivity',float(norm.subs(y,z)))
print('For p1=1/4, theta2=0, p2→0, oriented worst sign: sensitivity tends to 8/3, not 1/p2. Fixed x is a selected local family; no biological claim.')
