#!/usr/bin/env python3
"""Independent recomputations (batch 3) for the companion_categorical_v21 audit,
covering lines 7660-10167 (network benchmarks, Keio arms, E14) and the deposited models.

Usage: python -I audit_v21_check3.py <iJO1366.json> <iML1515.json>
The model files are data only; nothing in them is executed.
"""
import json
import math
import sys
from fractions import Fraction

# =============================================================== (A) statistics
print("=== (A) benchmark arithmetic")


def mcc(tn, fp, fn, tp):
    den = math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    return (tp * tn - fp * fn) / den


def kappa_flips(n, E_before, gains=0, losses=0):
    """Cohen's kappa between two label sets differing by `gains` E-additions and `losses` E-removals."""
    a, b, c = E_before - losses, losses, gains          # both E, E->N, N->E
    d = n - E_before - gains                            # both N (an N turns E only via c)
    po = (a + d) / n
    pe = ((a + b) * (a + c) + (b + d) * (c + d)) / n**2
    return (po - pe) / (1 - pe)


def report(name, tn, fp, fn, tp):
    n = tn + fp + fn + tp
    sens = tp / (tp + fn)
    spec = tn / (tn + fp)
    prec = tp / (tp + fp)
    f1 = 2 * prec * sens / (prec + sens)
    print(f"[A] {name}: n={n}, essential={tp+fn}, sens={sens:.4f}, spec={spec:.4f}, "
          f"prec={prec:.4f}, F1={f1:.4f}, MCC={mcc(tn, fp, fn, tp):.4f}, "
          f"balanced acc={(sens+spec)/2:.4f}, accuracy={(tn+tp)/n:.4f}")


report("E12 historical medium (307,17,21,66)", 307, 17, 21, 66)
report("E12 glucose-only (318,6,10,77)", 318, 6, 10, 77)
report("E15 historical (58,265,3,36)", 58, 265, 3, 36)
report("E15 glucose-only with floor (196,127,6,33)", 196, 127, 6, 33)
report("E15 glucose-only unfloored (149,174,5,34)", 149, 174, 5, 34)
report("E14 holdout (98,8,2,42)", 98, 8, 2, 42)
print("[A] F1 from precision 0.783 / recall 0.960:", 2 * 0.783 * 0.960 / (0.783 + 0.960))
print("[A] kappa ratio 0.835/0.206 =", 0.835 / 0.206)
# which essential-reaction count would give kappa ~ 0.835 with these precision/recall values?
for E in (200, 250, 300, 350, 400, 450, 500):
    tp, fn = 0.960 * E, 0.040 * E
    fp = tp / 0.783 - tp
    tn = 1638 - tp - fp - fn
    po = (tp + tn) / 1638
    pe = ((tp + fp) * (tp + fn) + (tn + fp) * (tn + fn)) / 1638**2
    print(f"      E={E}: kappa={(po-pe)/(1-pe):.3f}")

# splits and base rates
print("[A] 70/30 of 1367 =", 0.3 * 1367, " essential 0.3*289 =", 0.3 * 289)
print("[A] 70/30 of 1206 =", 0.3 * 1206, " essential 0.3*130 =", 0.3 * 130)
print("[A] 289/1367 =", 289 / 1367, " 286/1516 =", 286 / 1516, " 130/1206 =", 130 / 1206,
      " 1212/1367 =", 1212 / 1367, " 125/251 =", 125 / 251, " 214/251 =", 214 / 251, " 69/251 =", 69 / 251)
print("[A] lifts: 0.805/(289/1367) =", 0.805 / (289 / 1367), " 0.700/(289/1367) =", 0.700 / (289 / 1367))
print("[A] precision-at-K profile E12: top10 7E, top100 68E, top200 161E -> increments",
      [7, 68 - 7, 161 - 68], "of", [10, 90, 100])
print("[A] (168+1079)/1366 =", (168 + 1079) / 1366, " 44+46+50 =", 44 + 46 + 50)

# p-values from r, n (t approximation) and Spearman z
from statistics import NormalDist


def p_from_r(r, n):
    t = r * math.sqrt(n - 2) / math.sqrt(1 - r * r)
    # two-sided t tail via the regularized incomplete beta (numerical integration fallback)
    df = n - 2
    x = df / (df + t * t)
    # continued fraction for the incomplete beta function
    def betacf(a, b, x):
        MAXIT, EPS, FPMIN = 500, 3e-16, 1e-300
        qab, qap, qam = a + b, a + 1.0, a - 1.0
        c, d = 1.0, 1.0 - qab * x / qap
        d = 1.0 / (d if abs(d) > FPMIN else FPMIN)
        h = d
        for m in range(1, MAXIT + 1):
            m2 = 2 * m
            aa = m * (b - m) * x / ((qam + m2) * (a + m2))
            d = 1.0 + aa * d
            d = 1.0 / (d if abs(d) > FPMIN else FPMIN)
            c = 1.0 + aa / c
            c = c if abs(c) > FPMIN else FPMIN
            h *= d * c
            aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
            d = 1.0 + aa * d
            d = 1.0 / (d if abs(d) > FPMIN else FPMIN)
            c = 1.0 + aa / c
            c = c if abs(c) > FPMIN else FPMIN
            de = d * c
            h *= de
            if abs(de - 1.0) < EPS:
                break
        return h

    def ln_gamma(z):
        return (0.5 * math.log(2 * math.pi) + (z - 0.5) * math.log(z) - z
                + 1 / (12 * z) - 1 / (360 * z**3) + 1 / (1260 * z**5))

    def betai(a, b, x):
        if x <= 0 or x >= 1:
            return 0.0 if x <= 0 else 1.0
        bt = math.exp(ln_gamma(a + b) - ln_gamma(a) - ln_gamma(b) + a * math.log(x) + b * math.log(1 - x))
        if x < (a + 1) / (a + b + 2):
            return bt * betacf(a, b, x) / a
        return 1.0 - bt * betacf(b, a, 1 - x) / b

    return betai(df / 2, 0.5, x)


for name, r, n, reported in (("E12 r=.370 n=1367", 0.370, 1367, 1.8e-45), ("E12 corr r=.603", 0.603, 1367, 2.2e-136),
                             ("E15 r=.085 n=1206", 0.085, 1206, 3.3e-3), ("E15 corr r=.230", 0.230, 1206, 6.7e-16),
                             ("E16 r=-.018 n=1325", -0.018, 1325, 0.52), ("E16 corr r=.376", 0.376, 1325, 9.6e-46)):
    print(f"[A] {name}: p={p_from_r(r, n):.3g} (reported {reported:g})")
nd = NormalDist()
for name, rho, n, reported in (("E12 rho=.390", 0.390, 1367, 6.7e-51), ("E15 rho=.228", 0.228, 1206, 9.6e-16),
                               ("E16 rho=-.070", -0.070, 1325, 0.011)):
    print(f"[A] {name}: normal-approx p={2*nd.cdf(-abs(rho)*math.sqrt(n-1)):.3g} (reported {reported:g})")

# kappa values for pure-gain / pure-loss label flips
print("[A] iJO1366 glutamate (5 losses):", round(kappa_flips(1367, 289, 0, 5), 3),
      " arginine (14 losses):", round(kappa_flips(1367, 289, 0, 14), 3),
      " ATPM mildest (9 gains):", round(kappa_flips(1367, 289, 9, 0), 3),
      " ATPM endpoint (42 gains):", round(kappa_flips(1367, 289, 42, 0), 3))
print("[A] iML1515 glutamate (7 losses):", round(kappa_flips(1516, 286, 0, 7), 3),
      " arginine (15 losses):", round(kappa_flips(1516, 286, 0, 15), 3),
      " anaerobic (6 gains):", round(kappa_flips(1516, 286, 6, 0), 3),
      " Jaccard 286/292 =", round(286 / 292, 3),
      " ATPM mildest (9 gains):", round(kappa_flips(1516, 286, 9, 0), 3),
      " ATPM endpoint (43 gains):", round(kappa_flips(1516, 286, 43, 0), 3))
print("[A] lost-label backgrounds 5+14+7+15 =", 5 + 14 + 7 + 15)
print("[A] E15 contingency E:(41,89) N:(896,180) u:(6,0) sum =", 41 + 89 + 896 + 180 + 6)

# paired classifier changes
print("[A] paired non-essential: FP->TN minus TN->FP =", (196 - 58), " reported 170-32 =", 170 - 32,
      "; essential: TP 36-5+2 =", 36 - 5 + 2, " FN 3+5-2 =", 3 + 5 - 2)

# reductions / quotas
base = 0.98237
for name, v in (("Pi -0.5", 0.518), ("Pi -0.25", 0.259), ("Pi -0.1", 0.104), ("Fe -0.01", 0.623),
                ("Fe -0.005", 0.311), ("Fe -0.0025", 0.156), ("ATPM 40", 0.695), ("ATPM 60", 0.496),
                ("ATPM 80", 0.298), ("ATPM 100", 0.099), ("O2 -2.5", 0.367), ("O2 trace", 0.231)):
    print(f"[A] {name}: reduction vs 0.98237 = {100*(1-v/base):.1f}%")
for name, v in (("iML Pi -0.25", 0.259), ("iML Pi -0.1", 0.104), ("iML Fe -0.005", 0.311), ("iML Fe -0.0025", 0.156),
                ("iML ATPM 60", 0.398), ("iML ATPM 80", 0.239), ("iML ATPM 100", 0.080)):
    print(f"[A] {name}: reduction vs 0.82180 = {100*(1-v/0.82180):.1f}%")
print("[A] fe2/0.0161:", [round(x / 0.0161, 4) for x in (0.01, 0.005, 0.0025, 0.001)],
      " quota*0.98237 =", 0.0161 * 0.98237, " quota 0.01605:", [round(x / 0.01605, 4) for x in (0.01, 0.005, 0.0025, 0.001)])
print("[A] biotin drain 2e-6 * growth:", [f"{2e-6*g:.2e}" for g in (0.08, 0.099, 0.104, 0.14, 0.156, 0.23, 0.98237)])
print("[A] 15.444/0.98237 =", 15.444 / 0.98237, " arginine 1.2595/0.98237 - 1 =", 1.2595 / 0.98237 - 1)
print("[A] comparisons: 1367*10 + 1516*7 =", 1367 * 10 + 1516 * 7, " ; iron 1367*3 + 1516*2 =", 1367 * 3 + 1516 * 2)
print("[A] E14: 22/50 =", 22 / 50, " (9+21)/50 =", 30 / 50, " ceiling 9+21 =", 30, " majority 6+23 =", 29,
      " agreement 23+22 =", 45, " 23+5 =", 28, " 4+6+23+17 =", 4 + 6 + 23 + 17)
print("[A] ATPM gain list: 9 atp + 4 cyo + 13 nuo + 2 + 2 + 2 =", 9 + 4 + 13 + 2 + 2 + 2)
print("[A] Pi-limited optima identical on both models -> P quota 0.25/0.259 =", 0.25 / 0.259, " 0.1/0.104 =", 0.1 / 0.104)

# =============================================================== (B) model checks
print("\n=== (B) deposited model checks")
ijo = json.load(open(sys.argv[1], encoding="utf-8"))
iml = json.load(open(sys.argv[2], encoding="utf-8"))
for tag, m in (("iJO1366", ijo), ("iML1515", iml)):
    ncyto = sum(1 for x in m["metabolites"] if x["compartment"] == "c")
    print(f"[B] {tag}: metabolites {len(m['metabolites'])} (cytosolic {ncyto}), reactions {len(m['reactions'])}, genes {len(m['genes'])}")
R = {r["id"]: r for r in ijo["reactions"]}
for rid in ("FRUpts2pp", "GLCptspp", "PGI", "PFK", "ATPM", "ATPS4rpp", "OPHHX", "PDX5POi", "OGMEACPD", "OPMEACPD"):
    r = R.get(rid)
    if r is None:
        print(f"[B] {rid}: NOT PRESENT in iJO1366")
        continue
    print(f"[B] {rid}: {r['name']} | {r['metabolites']} | bounds [{r['lower_bound']}, {r['upper_bound']}] | GPR {r['gene_reaction_rule']}")
# kernel vector claimed in Prop e14-nontrivial-certificate
v = {"FRUpts2pp": Fraction(-1), "GLCptspp": Fraction(1), "PGI": Fraction(1)}
net = {}
for rid, coef in v.items():
    for met, s in R[rid]["metabolites"].items():
        net[met] = net.get(met, Fraction(0)) + coef * Fraction(str(s))
print("[B] S v for (FRUpts2pp -1, GLCptspp +1, PGI +1), all compartments:",
      {k: str(x) for k, x in net.items() if x != 0})
print("[B]    restricted to cytosolic metabolites:",
      {k: str(x) for k, x in net.items() if x != 0 and k.endswith("_c")})
# b0887
hits = [(r["id"], r["name"], r["gene_reaction_rule"]) for r in ijo["reactions"] if "b0887" in r["gene_reaction_rule"]]
print("[B] reactions whose GPR contains b0887:", hits)
# biotin / quinone reactions
bio = [(r["id"], r["name"], r["gene_reaction_rule"]) for r in ijo["reactions"] if "biotin" in r["name"].lower()]
print("[B] biotin-named reactions:", bio)
# gene counts behind complex I and ATP synthase
import re
for rid in ("NADH16pp", "NADH17pp", "ATPS4rpp", "CYTBO3_4pp", "ATPS4rpp"):
    r = R.get(rid)
    if r:
        genes = sorted(set(re.findall(r"b\d{4}", r["gene_reaction_rule"])))
        print(f"[B] {rid}: GPR {r['gene_reaction_rule']} -> {len(genes)} distinct genes")
atp = [(r["id"], r["gene_reaction_rule"]) for r in ijo["reactions"] if r["name"].startswith("ATP synthase")]
print("[B] ATP synthase reactions:", atp)
print("[B] iML1515 ATPM bounds:", [(r["lower_bound"], r["upper_bound"]) for r in iml["reactions"] if r["id"] == "ATPM"])
print("[B] iML1515 anaerobic/quinone genes check - reactions for fabZ-family in iML1515:",
      [(r["id"], r["name"]) for r in iml["reactions"] if r["id"] in ("OGMEACPD", "OPMEACPD")])
