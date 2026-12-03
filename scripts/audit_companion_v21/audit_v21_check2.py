#!/usr/bin/env python3
"""Independent recomputations (batch 2) for the companion_categorical_v21 audit.

Covers explicit numbers and finite combinatorial claims in lines 3000-6700:
  (A) RAF enumeration for the 5- and 11-reaction networks (6/7 and 16/21, max RAF)
  (B) scalar constants quoted in the text
  (C) Prop exact-so3-comm formula (quaternion commutator)
  (D) Prop n4-correction-order first-order term
  (E) Prop claimG finite-grid exponents (1.9997, 0.9695) and the repeated-measurement law
  (F) Monte Carlo check of Lemma ito-expand variances 5/4 and 1/4 and chord variance 2
  (G) Bianchi check: constant-curvature so(3) field cannot exist on an open set
"""
import itertools
import math
import sys

import numpy as np

# ---------------------------------------------------------------- (A) RAF enumeration
RXN_11 = [
    # (reactants, products, catalyst alternatives)
    (("a", "b"), ("c",), ("d", "e")),
    (("a", "c"), ("d",), ("c",)),
    (("b", "d"), ("e",), ("c", "d")),
    (("c", "d"), ("f",), ("e",)),
    (("a", "d"), ("g",), ("c",)),
    (("f", "g"), ("h",), ("c", "e")),
    (("b", "f"), ("i",), ("d", "g")),
    (("g", "h"), ("j",), ("e", "i")),
    (("h", "i"), ("k",), ("j", "c")),
    (("j", "k"), ("l",), ("f", "g")),
    (("k", "l"), ("m",), ("h", "i")),
]
FOOD = {"a", "b"}


def food_closure(subset, rxns):
    cl = set(FOOD)
    changed = True
    while changed:
        changed = False
        for i in subset:
            if set(rxns[i][0]) <= cl and not set(rxns[i][1]) <= cl:
                cl |= set(rxns[i][1])
                changed = True
    return cl


def is_raf(subset, rxns):
    """Hordijk-Steel: nonempty, every reactant food-generated within the subset,
    and every reaction has at least one catalyst in the food closure of the subset."""
    if not subset:
        return False
    cl = food_closure(subset, rxns)
    for i in subset:
        react, _, cats = rxns[i]
        if not set(react) <= cl:
            return False
        if not (set(cats) & cl):
            return False
    return True


def enumerate_rafs(rxns):
    n = len(rxns)
    rafs = []
    for mask in range(1, 1 << n):
        subset = frozenset(i for i in range(n) if mask >> i & 1)
        if is_raf(subset, rxns):
            rafs.append(subset)
    return rafs


def hasse_covers(rafs):
    covers = 0
    for a in rafs:
        for b in rafs:
            if a < b and not any(a < c < b for c in rafs):
                covers += 1
    return covers


for label, rxns in (("5-reaction", RXN_11[:5]), ("11-reaction", RXN_11)):
    rafs = enumerate_rafs(rxns)
    full = frozenset(range(len(rxns)))
    print(f"[A] {label}: nonempty subsets {2**len(rxns)-1}, RAFs {len(rafs)}, "
          f"covers {hasse_covers(rafs)}, full set is RAF: {full in rafs}")
    if len(rxns) == 5:
        for r in sorted(rafs, key=lambda s: (len(s), sorted(s))):
            print("      RAF:", sorted(i + 1 for i in r))
    claim = {r_1, r_2} if False else None
    eight = frozenset([0, 1, 2, 3, 4, 5, 7])
    if len(rxns) == 11:
        print("      {r1,r2,r3,r4,r5,r6,r8} is RAF:", eight in rafs)

# ---------------------------------------------------------------- (B) constants
print("[B] sqrt(2)*pi^2 =", math.sqrt(2) * math.pi**2)
print("[B] 0.92^6*1.15 =", 0.92**6 * 1.15)
lip = [0.7, math.sqrt(1.15**2 + (0.03 * math.pi)**2 + 0.55**2), 0.55,
       0.65 + 0.1 * math.pi * math.sqrt(2), 0.7, 0.5 + 0.05 * math.pi, 0.55]
prod = 1.0
for l in lip:
    prod *= l
print("[B] base-control Lipschitz factors:", [round(l, 6) for l in lip], "product =", prod)
for (n, k, p) in [(2, 2, 0.5), (2, 2, 0.3), (2, 2, 0.1), (3, 4, 0.5), (3, 2, 0.5)]:
    print(f"[B] mu(n={n},k={k},p={p}) =", (1 - p) / ((1 - p) + p * k / 2**n))
a = 0.3
print("[B] mu_F = a*kappa + C_fat*a^1.5 =", a * a * a + 0.05 * a**1.5)
print("[B] (pi a^2)^2 at a=0.3:", (math.pi * a**2) ** 2)
print("[B] ratios 11.473/0.396 =", 11.473 / 0.396, " 22.216/0.396 =", 22.216 / 0.396)
print("[B] 13.33 vs sqrt2 pi^2 rel err:", abs(13.33 - math.sqrt(2) * math.pi**2) / (math.sqrt(2) * math.pi**2))
print("[B] C_fat = sqrt(5*0.002)/2 =", math.sqrt(5 * 0.002) / 2, " 0.0526/0.05 - 1 =", 0.0526 / 0.05 - 1)

# ---------------------------------------------------------------- (C) quaternion commutator
def rot(axis, ang):
    axis = np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K


rng = np.random.default_rng(1)
worst = 0.0
for _ in range(2000):
    aa, bb = rng.uniform(-3, 3, 2)
    R1, R2 = rot([1, 0, 0], aa), rot([0, 1, 0], bb)
    t = math.sin(aa / 2) ** 2 * math.sin(bb / 2) ** 2
    lhs = np.linalg.norm(R1 @ R2 - R2 @ R1, "fro")
    worst = max(worst, abs(lhs - 4 * math.sqrt(2) * math.sqrt(t * (1 - t))))
print("[C] max |formula - numeric| over 2000 random angle pairs:", worst)
aa = bb = 1e-3
print("[C] small-angle check ||[R1,R2]|| - sqrt2|ab| at a=b=1e-3:",
      abs(np.linalg.norm(rot([1, 0, 0], aa) @ rot([0, 1, 0], bb) - rot([0, 1, 0], bb) @ rot([1, 0, 0], aa), "fro") - math.sqrt(2) * aa * bb))

# ---------------------------------------------------------------- (D) correction-order term
def Z(th):
    return rot([0, 0, 1], th)


def X(th):
    return rot([1, 0, 0], th)


worst = 0.0
for _ in range(500):
    A, B = rng.uniform(-2, 2, 2)
    c = 1e-6
    Rc = Z(A + c) @ X(B + c) @ Z(-c) @ X(-c) @ (Z(A) @ X(B)).T
    y = math.atan2(-Rc[2, 0], Rc[0, 0])
    worst = max(worst, abs(y / c - math.sin(B) * math.cos(A)))
print("[D] max |y(c)/c - sinB cosA| over 500 random (A,B):", worst)

# ---------------------------------------------------------------- (E) Claim G exponents
taus = np.logspace(-3, 1, 30)
sel = taus <= 0.1
print("[E] number of grid points with tau<=0.1:", int(sel.sum()))
Dq = np.sin(taus) ** 2
Dc = 0.5 * (1 - np.exp(-4 * taus))
for name, D in (("quantum", Dq), ("classical", Dc)):
    slope = np.polyfit(np.log(taus[sel]), np.log(D[sel]), 1)[0]
    print(f"[E] fitted exponent {name}: {slope:.4f}")
for N in (10, 100, 1000):
    t = 1.0
    DN = (1 - math.cos(2 * t / N) ** N) / 2
    print(f"[E] D_N(t=1) N={N}: {DN:.6e}  t^2/N = {t*t/N:.6e}")

# ---------------------------------------------------------------- (F) Brownian area variances
rng = np.random.default_rng(7)
npaths, steps = 24000, 1500
dt = 1.0 / steps
dW = rng.normal(0.0, math.sqrt(dt), size=(npaths, steps, 2))
W = np.concatenate([np.zeros((npaths, 1, 2)), np.cumsum(dW, axis=1)], axis=1)  # W[:,k]
tt = np.arange(steps) * dt
c, s = np.cos(2 * math.pi * tt), np.sin(2 * math.pi * tt)
# G = 1/2 int (cos dW2 - sin dW1) + pi int (W1 cos + W2 sin) dt  (left-endpoint W)
G = 0.5 * (np.sum(c * dW[:, :, 1], axis=1) - np.sum(s * dW[:, :, 0], axis=1)) \
    + math.pi * np.sum(W[:, :-1, 0] * c + W[:, :-1, 1] * s, axis=1) * dt
X2 = 0.5 * np.sum(W[:, :-1, 0] * dW[:, :, 1] - W[:, :-1, 1] * dW[:, :, 0], axis=1)
Gc = G - 0.5 * W[:, -1, 1]
print(f"[F] Var G = {G.var():.4f} (5/4 = 1.25), Var X2 = {X2.var():.4f} (1/4), "
      f"Cov = {np.cov(G, X2)[0,1]:.4f}, Var G_chord = {Gc.var():.4f} (2)")
print("[F] mean G, mean X2:", round(G.mean(), 4), round(X2.mean(), 4), "(the Itô area has mean 0; Stratonovich has pi/4)")

# ---------------------------------------------------------------- (G) Bianchi check for constant curvature
lx = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)
ly = np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]], float)
lz = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float)
c = 0.7
x, y, z = 0.9, -1.3, 0.4
Ax = 0 * lz
Ay = c * x * lz
Az = c * y * lx + c * x * ly
A = [Ax, Ay, Az]
F = {(0, 1): c * lz, (0, 2): c * ly, (1, 2): c * lx}  # the "originally listed" constant curvature
# dF = 0 (constant), so Bianchi would require sum_cyc [A_i, F_jk] = 0.
# Analytically: [A_y, F_xz] + [A_z, F_xy] = c^2 x [l_z, l_y] + c^2 y [l_x, l_z] + c^2 x [l_y, l_z] = -c^2 y l_y,
# nonzero off the plane y = 0: the listed constant field is not the curvature of this connection.
bianchi = (A[0] @ F[(1, 2)] - F[(1, 2)] @ A[0]) + (A[1] @ F[(0, 2)] - F[(0, 2)] @ A[1]) \
    + (A[2] @ F[(0, 1)] - F[(0, 1)] @ A[2])
print("[G] cyclic sum [A_i, F_jk] for the listed constant field at (x,y,z)=(0.9,-1.3,0.4):")
print(np.round(bianchi, 4))
print("[G] predicted -c^2*y*ly =", np.round(-c * c * y * ly, 4))
sys.exit(0)
