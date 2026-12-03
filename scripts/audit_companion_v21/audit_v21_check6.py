#!/usr/bin/env python3
"""Spearman p-values of the three Keio arms (E12, E15, E16): reported against two approximations.

Usage: python -I audit_v21_check6.py
The text reports rho, n and p but not the ranking data, so the p-values are recomputed from
  (a) the normal approximation   z = rho * sqrt(n - 1),           two-sided normal tail;
  (b) the t approximation        t = rho * sqrt((n - 2) / (1 - rho^2)),  two-sided t tail with n - 2 df
      (the convention of scipy.stats.spearmanr).
mpmath is used for the tails because the E12 value is far below the double-precision range.
"""
import math

import mpmath as mp

mp.mp.dps = 60

ARMS = (
    ("E12  rho=+0.390, n=1,367", 0.390, 1367, "6.7e-51"),
    ("E15  rho=+0.228, n=1,206", 0.228, 1206, "9.6e-16"),
    ("E16  rho=-0.070, n=1,325", -0.070, 1325, "0.011"),
)


def t_tail(t, df):
    """P(T_df > t) through the regularized incomplete beta function."""
    x = df / (df + t * t)
    return mp.mpf("0.5") * mp.betainc(df / 2, mp.mpf("0.5"), 0, x, regularized=True)


def normal_tail(z):
    return mp.mpf("0.5") * mp.erfc(z / mp.sqrt(2))


for name, rho, n, reported in ARMS:
    rho = mp.mpf(rho)
    z = abs(rho) * math.sqrt(n - 1)
    p_normal = 2 * normal_tail(z)
    t = abs(rho) * math.sqrt((n - 2) / (1 - float(rho) ** 2))
    p_t = 2 * t_tail(t, n - 2)
    print(f"{name}: reported {reported}")
    print(f"    normal approximation: z = {float(z):.4f}, p = {mp.nstr(p_normal, 4)}")
    print(f"    t approximation:      t = {float(t):.4f}, df = {n - 2}, p = {mp.nstr(p_t, 4)}")

# Sensitivity of a two-sided t-tail p-value to the rounding of the reported coefficient.
# A coefficient printed to three decimals lies within 0.0005 of the computed one; the table
# shows by how much the p-value moves across that interval.
print()
print("Rounding sensitivity: p at coef - 0.0005, coef, coef + 0.0005 (t approximation, n - 2 df)")
for name, coef, n in (("E12 Pearson r = 0.370", 0.370, 1367), ("E12 Pearson r = 0.603", 0.603, 1367),
                      ("E15 Pearson r = 0.085", 0.085, 1206), ("E15 Pearson r = 0.230", 0.230, 1206),
                      ("E16 Pearson r = 0.376", 0.376, 1325),
                      ("E12 Spearman rho = 0.390", 0.390, 1367), ("E15 Spearman rho = 0.228", 0.228, 1206)):
    ps = []
    for d in (-0.0005, 0.0, 0.0005):
        c = coef + d
        t = abs(c) * math.sqrt((n - 2) / (1 - c * c))
        ps.append(float(2 * t_tail(t, n - 2)))
    t_mid = abs(coef) * math.sqrt((n - 2) / (1 - coef * coef))
    span = ps[2] / ps[0]
    print(f"    {name}: t^2 = {t_mid * t_mid:.0f}; p = {ps[0]:.3g}, {ps[1]:.3g}, {ps[2]:.3g}; "
          f"ratio high/low = {span:.2f}")
