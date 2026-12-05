#!/usr/bin/env python3
"""Check prop:exact-so3-comm of companion_categorical_v31:
   ||R1R2 - R2R1||_F = 4*sqrt(2)*sqrt(t(1-t)),  t = sin^2(a/2) sin^2(b/2),
for rotations about orthogonal axes, plus the small-angle coefficient sqrt(2)|ab|.
Pure stdlib. Read-only.
"""
import math, random


def Rx(t): return [[1,0,0],[0,math.cos(t),-math.sin(t)],[0,math.sin(t),math.cos(t)]]
def Ry(t): return [[math.cos(t),0,math.sin(t)],[0,1,0],[-math.sin(t),0,math.cos(t)]]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def sub(A,B): return [[A[i][j]-B[i][j] for j in range(3)] for i in range(3)]
def fro(A): return math.sqrt(sum(A[i][j]**2 for i in range(3) for j in range(3)))


def main():
    random.seed(1)
    worst = 0.0
    for _ in range(3000):
        a, b = random.uniform(-1.2, 1.2), random.uniform(-1.2, 1.2)
        num = fro(sub(mm(Ry(a), Rx(b)), mm(Rx(b), Ry(a))))
        t = math.sin(a/2)**2 * math.sin(b/2)**2
        worst = max(worst, abs(num - 4*math.sqrt(2)*math.sqrt(max(t*(1-t), 0))))
    print(f"max |numeric - 4*sqrt2*sqrt(t(1-t))| over 3000 random (a,b): {worst:.3e}")

    for a in (0.01, 0.005):
        num = fro(sub(mm(Ry(a), Rx(a)), mm(Rx(a), Ry(a))))
        pred = math.sqrt(2)*a*a
        print(f"a=b={a}: ||[R1,R2]||_F={num:.6e}   sqrt2*a^2={pred:.6e}   ratio={num/pred:.8f}")

    print(f"sqrt2*pi^2 = {math.sqrt(2)*math.pi**2:.6f}   (fig:n4 caption quotes 13.96)")


if __name__ == '__main__':
    main()
