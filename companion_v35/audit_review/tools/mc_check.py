#!/usr/bin/env python3
"""Monte Carlo check of lem:ito-expand / prop:brownian-chord-closure
(companion_categorical_v31):

    Var G = 5/4,  Var X2 = 1/4,  Cov(G,X2) = 0,
    G_chord = G - W2(1)/2,  Var G_chord = 2,  Cov(G_chord,X2) = 0.

Uses N paths of M Euler steps with the exact Ito integrands. Pure stdlib (~1 min). Read-only.
"""
import math, random

N, M = 200_000, 200
dt = 1.0 / M


def main():
    random.seed(7)
    g_l, gc_l, x2_l = [], [], []
    for _ in range(N):
        w1 = w2 = 0.0
        g = x2 = 0.0
        for i in range(M):
            t = (i + 0.5) * dt
            dW1 = random.gauss(0, math.sqrt(dt))
            dW2 = random.gauss(0, math.sqrt(dt))
            g  += -math.sin(2*math.pi*t)*dW1 + (math.cos(2*math.pi*t) - 0.5)*dW2
            x2 += 0.5 * (w1*dW2 - w2*dW1)          # zero cross-variation: Ito == Stratonovich
            w1 += dW1; w2 += dW2
        g_l.append(g); gc_l.append(g - 0.5*w2); x2_l.append(x2)

    def var(v):
        m = sum(v)/len(v)
        return sum((x-m)**2 for x in v)/len(v)

    def cov(a, b):
        ma, mb = sum(a)/len(a), sum(b)/len(b)
        return sum((x-ma)*(y-mb) for x, y in zip(a, b))/len(a)

    print(f"Var G        = {var(g_l):.4f}   (theory 1.25)")
    print(f"Var G_chord  = {var(gc_l):.4f}   (theory 2)")
    print(f"Var X2       = {var(x2_l):.4f}   (theory 0.25)")
    print(f"Cov(G,X2)    = {cov(g_l, x2_l):+.4f}   (theory 0)")
    print(f"Cov(Gchord,X2)= {cov(gc_l, x2_l):+.4f}   (theory 0)")


if __name__ == '__main__':
    main()
