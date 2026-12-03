"""Exact symbolic verification of a curved Fisher-minimal lift and blind margin."""
import sympy as s
x,y,t=s.symbols('x y t', real=True)
z=1-x-y
G=s.Matrix([[1/x+1/z,1/z],[1/z,1/y+1/z]])
J=s.Matrix([[1,-t]])
w=s.simplify(G.inv()*J.T/(J*G.inv()*J.T)[0])
assert s.simplify((J*w)[0]-1)==0
h1=w;h2=y*w
bracket=s.simplify(s.Matrix([
 h1[0]*s.diff(h2[i],x)+h1[1]*s.diff(h2[i],y)-s.diff(h1[i],t)
 -h2[0]*s.diff(h1[i],x)-h2[1]*s.diff(h1[i],y)
 for i in range(2)]))
assert s.simplify((J*bracket)[0])==0
point={x:s.Rational(1,3),y:s.Rational(1,3),t:0}
assert bracket.subs(point)==s.Matrix([0,s.Rational(3,4)])
assert s.simplify((J*bracket)[0]).subs(point)==0
assert (s.Matrix([[0,-1]])*bracket)[0].subs(point)==-s.Rational(3,4)
print('J times minimal lift:',s.simplify((J*w)[0]))
print('J times curvature:',s.simplify((J*bracket)[0]))
print('curvature at p=(1/3,1/3,1/3), theta_2=0:',bracket.subs(point).T)
print('vertical derivative of b-y on curvature:',(s.Matrix([[0,-1]])*bracket)[0].subs(point))
print('exact symbolic local-model verification; not an application identification')
