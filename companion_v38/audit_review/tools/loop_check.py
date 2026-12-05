#!/usr/bin/env python3
"""Reproduce the two published small-loop coefficients of companion_categorical_v31.

  rem:fisher-invisible-curvature : [H1,H2] = 3/4 * d_y   at (x,y,t1,t2)=(1/3,1/3,1/3,0)
  ex:fisher-readout-v23          : [H1,H2] = 104/225*d_y at (x,y,t1,t2)=(1/4,1/10,1/4,0)

Integrates the Fisher-minimal lift of prop:kkt around small theta-squares with
classical RK4 and reports dy/a^2 for both loop orders (the mean is the bracket).
Also shows the sign flips under loop reversal. Pure stdlib. Read-only.
"""

def ydot(t1, t2, y, which):
    """Vertical velocity of the Fisher-minimal lift on {x = t1 + t2*y}, simplex coords."""
    x = t1 + t2 * y
    p3 = 1 - x - y
    if not (x > 0 and y > 0 and p3 > 0):
        return float('nan')
    a = 1/x + 1/p3; b = 1/p3; d = 1/y + 1/p3
    det = a*d - b*b
    Jy1, Jy2 = 1.0, -t2                      # Dc = (1, -t2)
    v1 = ( d*Jy1 - b*Jy2) / det              # G^-1 Jy
    v2 = (-b*Jy1 + a*Jy2) / det
    s = Jy1*v1 + Jy2*v2                      # Jy G^-1 Jy^T
    Jt = (-1.0, -y)                          # d c / d theta
    return -(v2 / s) * Jt[which]


def leg(t1, t2, y, which, length, N=400):
    h = length / N
    for _ in range(N):
        k1 = ydot(t1, t2, y, which)
        if which == 0:
            k2 = ydot(t1+h/2, t2, y+h*k1/2, which)
            k3 = ydot(t1+h/2, t2, y+h*k2/2, which)
            k4 = ydot(t1+h,   t2, y+h*k3,   which)
            t1 += h
        else:
            k2 = ydot(t1, t2+h/2, y+h*k1/2, which)
            k3 = ydot(t1, t2+h/2, y+h*k2/2, which)
            k4 = ydot(t1, t2+h,   y+h*k3,   which)
            t2 += h
        y += (h/6) * (k1 + 2*k2 + 2*k3 + k4)
    return t1, t2, y


def loop(t1, t2, y, a, order):
    legs = [(0, a), (1, a), (0, -a), (1, -a)] if order == '12' else [(1, a), (0, a), (1, -a), (0, -a)]
    for w, L in legs:
        t1, t2, y = leg(t1, t2, y, w, L)
    return y


def main():
    cases = [(1/3, 1/3, 0.75, 'rem:fisher-invisible-curvature'),
             (0.25, 0.10, 104/225, 'ex:fisher-readout-v23')]
    for t1, y0, claim, where in cases:
        x = t1
        print(f"\n{where}: base (x,y)=({x:g},{y0:g}), published coefficient {claim:.6f}")
        for a in (0.02, 0.01):
            d12 = loop(t1, 0.0, y0, a, '12') - y0
            d21 = loop(t1, 0.0, y0, a, '21') - y0
            print(f"  a={a:<5}  [+12] dy/a^2 = {d12/a**2:+.6f}   "
                  f"[+21] dy/a^2 = {d21/a**2:+.6f}   mean = {(d12-d21)/2/a**2:+.6f}")
        print(f"  formula y(1-x-y)/(x(1-x)^2) = {y0*(1-x-y0)/(x*(1-x)**2):.6f}")
        print("  (sign flips between the two loop orders: orientation convention is load-bearing)")


if __name__ == '__main__':
    main()
