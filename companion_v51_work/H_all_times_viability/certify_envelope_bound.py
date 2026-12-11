#!/usr/bin/env python3
"""Rigorous interval certification of the K=9 scalar tracking envelope.

Uses mpmath interval arithmetic for the closed-form smoothstep
convolution j_K(s), and a rigorous Lipschitz grid bound for its maximum
on [0,1]. The resulting all-times envelope is sharper than the global
speed bound 3D/(2K), while keeping the same K=9 threshold.
"""
import json
from pathlib import Path
import mpmath as mp

HERE = Path(__file__).resolve().parent
OUT = HERE / "reference_biomass_envelope_certificate.json"
K = 9
D0 = 3.492319       # upper bound for both orders
D1 = 3.533569       # includes delta_2 = 0.01
C_B = 0.7051        # exact rational upper bound, squared norm certified
ETA = 0.43048181205  # lower bound on exact reference margin
N = 400
H = 1.0 / N
LIP_J = 3.0         # |j_K'| <= 3, since j_K <= 3/(2K)

mp.iv.dps = 40
iv = mp.iv


def j_iv(s):
    """Interval enclosure of j_K(s) from its closed form."""
    s = iv.mpf(s)
    k = iv.mpf(K)
    e = iv.exp(-k * s)
    a0 = (1 - e) / k
    a1 = (1 - (1 + k * s) * e) / (k ** 2)
    a2 = (2 - (k ** 2 * s ** 2 + 2 * k * s + 2) * e) / (k ** 3)
    return 6 * ((s - s ** 2) * a0 + (2 * s - 1) * a1 - a2)


def upper(x):
    return float(x.b)


# Validate the closed form against the independent quadrature values.
check = j_iv(mp.mpf(1) / 2)
assert abs(float(check.mid) - 0.151211514089882) < 1e-9, check

grid = [j_iv(mp.mpf(i) / N) for i in range(N + 1)]
j_cell_upper = []
for i in range(N):
    j_cell_upper.append(max(upper(grid[i]), upper(grid[i + 1])) + LIP_J * H / 2)
j_max_bound = max(j_cell_upper)
e1_bound = D0 * j_max_bound

j_upper = upper(grid[-1])
e2_cells = []
for i in range(N):
    s_left = mp.mpf(i) / N
    e_left_upper = upper(iv.exp(-iv.mpf(K) * iv.mpf(s_left)))
    e2_cells.append(D0 * e_left_upper * j_upper + D1 * j_cell_upper[i])
e2_bound = max(e2_cells)
stage_bound = max(e1_bound, e2_bound)
readout_bound = C_B * stage_bound
assert readout_bound < ETA, (stage_bound, readout_bound, ETA)

out = {
    "status": "PASS interval-certified scalar envelope at K=9",
    "K": K,
    "grid_cells": N,
    "grid_spacing": H,
    "lipschitz_j": LIP_J,
    "d0_upper": D0,
    "d1_upper": D1,
    "c_b_upper": C_B,
    "j_max_upper": j_max_bound,
    "stage1_envelope_upper": e1_bound,
    "stage2_envelope_upper": e2_bound,
    "all_times_envelope_upper": stage_bound,
    "readout_envelope_upper": readout_bound,
    "reference_margin_lower": ETA,
    "passes": True,
    "notes": [
        "mpmath interval arithmetic evaluates the closed-form j_K.",
        "On each grid cell the nearest-gridpoint Lipschitz estimate adds L*h/2.",
        "Stage 2 uses exp(-K s) <= exp(-K s_left) on the cell.",
        "The release stages start from the stage-2 endpoint and decay.",
    ],
}
OUT.write_text(json.dumps(out, indent=2) + "\n")
print("j max upper", j_max_bound)
print("stage 1 upper", e1_bound)
print("stage 2 upper", e2_bound)
print("all-times envelope upper", stage_bound)
print("readout bound", readout_bound, "< eta", ETA)
print("wrote", OUT)
