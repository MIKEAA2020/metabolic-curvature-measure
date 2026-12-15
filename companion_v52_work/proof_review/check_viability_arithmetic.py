#!/usr/bin/env python3
"""Exact rational verification of the v51/v52 all-times viability arithmetic.

Every claim below appears verbatim in
companion_v52_work/manuscript/all_times_viability_bridge.tex (and the
claim ledger).  This script re-derives each inequality in exact
rational arithmetic (fractions.Fraction), independently of the
manuscript's long-integer displays.  It is a *corroboration* of the
formal Lean check in this directory, not a substitute for it.
"""
from fractions import Fraction as F

def dec(s: str) -> F:
    return F(s)

results = []
def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), "-", name)

# ---------------------------------------------------------------- constants
c_b      = dec("7051/10000")            # projection readout bound c_b <= 0.7051
D_F      = dec("3.533569")              # D_F < 3.533569  (= S_F + delta_2)
D_R      = dec("3.494346")              # D_R < 3.494346
S_F      = dec("3.523569")              # order-F outer budget
delta2   = dec("0.01")                  # delta_2 <= 1e-2
eta_ref  = F("0.43048181205")           # claimed lower bound on certified margin
eta_exact = F("17708600383495830746057819558710472835986257450996770959") / \
            F("41136698200622559371861636746838016000000000000000000000")
y_exact   = F("35747042544468823030619147272198942851986257450996770959") / \
            F("41136698200622559371861636746838016000000000000000000000")
x_bio     = F(21813099, 25000000)       # 0.87252396
cut       = F(877, 2000)                # 0.43850
arch_cut  = F(7899288647189331, 18014398509481984)  # archived half-WT cut

# ------------------------------------------------- K >= 9 (projection bound)
# c_b * 3 D_F / (2*9) = 7051/10000 * 3533569/6000000 = 24915195019/60000000000
lhs9 = c_b * 3 * D_F / (2 * 9)
check("K=9: 3*D_F/(2*9) = 3533569/6000000",
      3 * D_F / 18 == F(3533569, 6000000))
check("K=9: c_b*3*D_F/18 = 24915195019/60000000000 (manuscript display)",
      lhs9 == F(24915195019, 60000000000))
check("K=9: c_b*3*D_F/18 < 0.415254", lhs9 < dec("0.415254"))
check("K=9: 0.415254 < eta_ref=0.43048181205", dec("0.415254") < eta_ref)
check("K=9: strict chain < eta_ref", lhs9 < eta_ref)
# order R is smaller (D_R < D_F)
check("D_R < D_F (reverse order strictly smaller)", D_R < D_F)
check("K=9 order R: c_b*3*D_R/18 < eta_ref", c_b * 3 * D_R / 18 < eta_ref)

# ------------------------------------------------ K >= 13 (global speed bound)
lhs13 = 3 * D_F / (2 * 13)
check("K=13: 3*D_F/26 = 10600707/26000000 (manuscript display)",
      lhs13 == F(10600707, 26000000))
check("K=13: 3*D_F/26 < 0.40772", lhs13 < dec("0.40772"))
check("K=13: 0.40772 < 0.41", dec("0.40772") < dec("0.41"))
check("K=13: 3*D_F/26 < 0.41 (sufficient vs eta>=0.41)", lhs13 < dec("0.41"))

# --------------------------------------------------- displacement bound D_F
check("D_F bound: S_F + delta_2 = 3.533569", S_F + delta2 == D_F)

# -------------------------------------------------------- margin certificates
check("eta_ref fraction > 0.43048181205", eta_exact > eta_ref)
check("0.43048181205 > 0.41", eta_ref > dec("0.41"))
check("eta fraction = y fraction - 877/2000 (margin over conservative cut)",
      eta_exact == y_exact - cut)
check("y_bio fraction > 0.86898181205", y_exact > dec("0.86898181205"))
check("x_bio = 21813099/25000000 = 0.87252396", x_bio == dec("0.87252396"))
check("conservative cut 877/2000 = 0.43850", cut == dec("0.43850"))
check("877/2000 >= archived half-WT cut", cut >= arch_cut)
# The archived cut displays as "0.4384986067..." in the manuscript:
# first-ten-decimals truncation is correct iff it lies in
# [0.4384986067, 0.4384986068)  (proved in Viability.lean,
# `archived_cut_truncation`).
check("archived cut >= 0.4384986067 (display truncation lower)",
      arch_cut >= dec("0.4384986067"))
check("archived cut < 0.4384986068 (display truncation upper)",
      arch_cut < dec("0.4384986068"))

# ------------------------------------------------------- envelope certificate
E9 = F("0.5752849867537252")
# Finding #1 (independent proof review): the manuscript display
#   `0.7051 * 0.5752849867537252 < 0.4056334432`
# in all_times_viability_bridge.tex line 179 is FALSE.  Exact product
#   = 10140836104001290963 / 25000000000000000000
#   = 0.40563344416005163852...  > 0.4056334432
# (certificate JSON: readout_envelope_upper = 0.4056334441600516).
# The check below asserts the FINDING; expected outcome is PASS.
check("FINDING#1: NOT(c_b*E(9) < 0.4056334432) — manuscript display is false",
      not (c_b * E9 < dec("0.4056334432")))
# Corrected statements (all TRUE):
check("corrected: c_b*E(9) < 0.4056334441600517 (16-dp upper bound)",
      c_b * E9 < dec("0.4056334441600517"))
check("remark conclusion survives: c_b*E(9) < eta_ref",
      c_b * E9 < eta_ref)
check("0.4056334432 < eta_ref", dec("0.4056334432") < eta_ref)
check("global-speed 3*D_F/18 < 0.588929", 3 * D_F / 18 < dec("0.588929"))
check("E(9) < 3*D_F/18 (envelope sharper than global speed)", E9 < 3 * D_F / 18)

# ------------------------------------------- interior-vs-endpoint (K=6 revoked)
# j_K(s) = 6 * int_0^s e^{-K(s-u)} u(1-u) du
# closed form: j_K(s) = 6*[(-s^2+s)/K + 2s/K^2 - 1/K^2 - 2/K^3
#                          + e^{-K s} (1/K^2 + 2/K^3)]
import math
def j(K, s):
    return 6 * ((-s*s + s)/K + 2*s/K**2 - 1/K**2 - 2/K**3
                + math.exp(-K*s) * (1/K**2 + 2/K**3))
j6_half, j6_one = j(6, 0.5), j(6, 1.0)
print(f"      j_6(1/2) = {j6_half:.9f} (claim 0.205508), "
      f"j_6(1) = {j6_one:.9f} (claim 0.111662)")
check("j_6(1/2) > j_6(1) (interior > endpoint: K>=6 claim correctly withdrawn)",
      j6_half > j6_one)
# exact part of the difference: 1/12 + (2/9)(e^-3 - e^-6) > 0
check("symbolic difference j_6(1/2)-j_6(1) = 1/12 + (2/9)(e^-3 - e^-6) > 0",
      F(1, 12) + F(2, 9) * (math.exp(-3) - math.exp(-6)) > 0)

# ------------------------------------------------------------------ summary
bad = [n for n, ok in results if not ok]
print()
print(f"{len(results) - len(bad)}/{len(results)} checks passed.")
if bad:
    raise SystemExit("FAILED: " + "; ".join(bad))
