#!/usr/bin/env python3
"""Independent recomputation for companion_categorical_v21 audit.

(1) Rem fisher-invisible-curvature (L1904-1923): Fisher-minimal lift on the
    3-outcome simplex with active constraint c = x - th1 - th2*y; claim:
    [H1,H2] = 3/4 d_dy at (x,y,th1,th2) = (1/3,1/3,1/3,0).
"""
import sympy as sp

x, y, th1, th2 = sp.symbols('x y th1 th2', real=True)
p3 = 1 - x - y
G = sp.Matrix([[1 / x + 1 / p3, 1 / p3], [1 / p3, 1 / y + 1 / p3]])
c = x - th1 - th2 * y
Jy = sp.Matrix([sp.diff(c, x), sp.diff(c, y)]).T          # 1x2
Jth = sp.Matrix([sp.diff(c, th1), sp.diff(c, th2)]).T      # 1x2
Gi = G.inv()
S = (Jy * Gi * Jy.T)[0, 0]
# lift: ydot = -Gi Jy^T S^{-1} Jth * thdot ; columns A_i = coeff of -thdot_i
A = Gi * Jy.T / S * Jth          # 2x2, column i multiplies (-thdot_i)
A = sp.simplify(A)
H = [None, None]
# H_i = d_thi + A[0,i] d_x + A[1,i] d_y
def bracket(f, g):
    # f,g: (a_th1, a_th2, a_x, a_y) components of two vector fields
    out = []
    comps = [th1, th2, x, y]
    for k in range(4):
        s = 0
        for m in range(4):
            s += f[m] * sp.diff(g[k], comps[m]) - g[m] * sp.diff(f[k], comps[m])
        out.append(sp.expand(s))
    return out
pt = {x: sp.Rational(1, 3), y: sp.Rational(1, 3), th1: sp.Rational(1, 3), th2: 0}
# Correct lift velocity for thdot = e_i is  ydot = -Gi Jy^T S^{-1} Jth_i  with Jth = (-1, -y)
# i.e. H_1 = d_th1 + M.grad, H_2 = d_th2 + y M.grad,  M = Gi Jy^T / S
M = Gi * Jy.T / S
V1 = (sp.Integer(1), sp.Integer(0), M[0], M[1])
V2 = (sp.Integer(0), sp.Integer(1), y * M[0], y * M[1])
B = bracket(V1, V2)
print("correct-lift bracket at point:", [sp.simplify(b.subs(pt)) for b in B])
print("theta comps:", sp.simplify(B[0]), sp.simplify(B[1]))
# and the opposite (wrong-sign) lifts for comparison
V1b = (sp.Integer(1), sp.Integer(0), -M[0], -M[1])
V2b = (sp.Integer(0), sp.Integer(1), -y * M[0], -y * M[1])
Bb = bracket(V1b, V2b)
print("flipped-lift bracket at point:", [sp.simplify(b.subs(pt)) for b in Bb])
print("A at point:", sp.simplify(A.subs(pt)))
# general-theta2 check that bracket is vertical (th components vanish identically)

