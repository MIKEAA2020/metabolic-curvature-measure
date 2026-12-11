#!/usr/bin/env python3
"""Exact rational upper bound for the biomass readout on ker S.

For any rational vector x, ||b - S^T x||_2 is an upper bound on the
distance from b to the row space of S, hence on ||P_ker S b||_2.
We take a numerical least-squares x, rationalize it, and evaluate the
residual and its squared norm in exact rational arithmetic.
"""
import decimal
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
MODEL = REPO / "companion_v41" / "metabolic_loop" / "model_data" / "iML1515.json"
HJSON = HERE / "reference_biomass_exact_certificates_v51.json"
OUT = HERE / "reference_biomass_projection_bound.json"
DEN = 10**6

raw = MODEL.read_bytes()
m = json.loads(raw, parse_float=decimal.Decimal)
rx = m["reactions"]
ids = [r["id"] for r in rx]
mets = {r["id"]: i for i, r in enumerate(m["metabolites"])}
bio = ids.index("Ec_biomass_iML1515_core_75p37M")
rows, cols, vals, fvals = [], [], [], []
cmap = {}
for j, r in enumerate(rx):
    for met, coeff in r["metabolites"].items():
        i = mets[met]
        rows.append(i); cols.append(j)
        vals.append(F(coeff)); fvals.append(float(coeff))
        cmap[(i, j)] = F(coeff)
S = coo_matrix((fvals, (rows, cols)), shape=(len(mets), len(rx))).tocsr()
b = np.zeros(len(rx)); b[bio] = 1.0
sol = lsqr(S.T, b, atol=1e-14, btol=1e-14, iter_lim=10000)
x = sol[0]
xq = [F(int(round(float(v) * DEN)), DEN) for v in x]

residual = [F(0) for _ in range(len(rx))]
residual[bio] = F(1)
for i, xi in enumerate(xq):
    if not xi:
        continue
    start, end = S.indptr[i], S.indptr[i + 1]
    for k in range(start, end):
        j = S.indices[k]
        residual[j] -= cmap[(i, j)] * xi
norm2 = sum((r * r for r in residual), F(0))
threshold = F(7051, 10000) ** 2
assert norm2 < threshold, (float(norm2), float(threshold))

h = json.loads(HJSON.read_text())
eta = F(h["uniform_reference_margin_lower_exact"])
D = {0: F(3533569, 10**6), 1: F(3494346, 10**6)}
K = 9
checks = {}
for order in (0, 1):
    bound_sq = norm2 * (F(3) * D[order] / (2 * K)) ** 2
    checks[str(order)] = {
        "D": str(D[order]),
        "K": K,
        "readout_error_bound_squared_exact": str(bound_sq),
        "eta_squared_exact": str(eta * eta),
        "passes": bool(bound_sq < eta * eta),
    }
assert all(c["passes"] for c in checks.values())

out = {
    "status": "PASS exact rational readout-projection upper bound",
    "method": "rationalized least-squares x; exact residual b - S^T x; exact squared norm",
    "model_sha256": hashlib.sha256(raw).hexdigest(),
    "denominator": DEN,
    "residual_squared_norm_exact": str(norm2),
    "residual_norm_approx": float(norm2) ** 0.5,
    "upper_bound_used": "7051/10000",
    "upper_bound_squared": str(threshold),
    "eta_ref_exact": str(eta),
    "K": K,
    "order_checks": checks,
    "x_rational": [str(v) for v in xq],
}
OUT.write_text(json.dumps(out, indent=2) + "\n")
print("squared residual norm", norm2, "~ ", float(norm2))
print("c_b <= 0.7051; K=9 checks", checks)
print("wrote", OUT)
