"""Exact-rational verification for the direct endpoint LP relaxation.

For each of the 16 branch leaves, reconstructs every inequality/equality
coefficient from exact model data, interprets numerical LP multipliers as exact
binary rationals, clips inequality multipliers to the nonnegative half-line,
and applies a finite-variable-box residual correction. One multiplier vector
per order is reused across every leaf of that order; the secants and all box
residuals are rebuilt separately on each exact leaf. The first-stage tolerance
and its branch cover stay fixed at 1e-5; --joint-stage-tolerance changes only
the conditional endpoint-gap row, and --output selects the JSON summary path.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse, json, math, subprocess, sys
import numpy as np

WORK = Path(__file__).resolve().parent
OUT = WORK.parent / "companion_v41/global_selector_explore/adaptive_global_search"
P = OUT.parent
ROOT = P.parent
SCALE = 10**15
ZERO = F(0)
EPSILON = F(1, 8)
FIRST_STAGE_TOLERANCE = F(1, 100000)

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--joint-stage-tolerance", default="1/100000",
                    help="exact rational tolerance (default: 1/100000)")
parser.add_argument("--output", default="verified_direct_selector_lp.json",
                    help="JSON output path, relative to this script's directory")
args = parser.parse_args()
JOINT_STAGE_TOLERANCE = F(args.joint_stage_tolerance)
if JOINT_STAGE_TOLERANCE < 0:
    parser.error("joint-stage tolerance must be nonnegative")
OUTPUT_PATH = Path(args.output)
if not OUTPUT_PATH.is_absolute():
    OUTPUT_PATH = WORK / OUTPUT_PATH


def run(script):
    subprocess.run([sys.executable, str(script)], check=True, stdout=subprocess.DEVNULL)


def ceil_ticks(value):
    return -((-value.numerator * SCALE) // value.denominator)


def exact_float(value):
    assert math.isfinite(float(value))
    return F.from_float(float(value))


def nonnegative_multiplier(value):
    return max(ZERO, -exact_float(value))


run(P / "stoichiometric_propagation/verify_propagation_trace.py")
run(OUT / "verify_leaf_intervals.py")

model_path = ROOT / "optimality_certificates/verify_certificates.py"
source = model_path.read_text().split("\nstats=[];computed=")[0]
ns = {"__file__": str(model_path)}
exec(compile(source, "independent_rational_model", "exec"), ns)
(ids, mets, cols, reference, paths, duals, parse_dual, bounds, flux,
 check_flux, biomass_index) = [
    ns[k] for k in ("ids", "mets", "column", "x0", "paths", "duals",
                     "parse_dual", "bounds", "flux", "check", "bio")
]
R, M = len(ids), len(mets)
metabolite_index = {name: i for i, name in enumerate(mets)}

witness_rows = json.loads((WORK / "verified_first_stage_witnesses.json").read_text())
witness = {row["key"]: row for row in witness_rows}
competitor_records = json.loads((P / "rational_competitors.json").read_text())
competitor_records += json.loads((WORK / "round2_repaired_competitors.json").read_text())
competitor_records += json.loads((WORK / "round3_repaired_competitors.json").read_text())
leaves = json.loads((OUT / "leaf_exact_intervals.json").read_text())["leaves"]
joint_box = bounds(["b1852", "b2029"], EPSILON)

witness_data = {}
for rev, gene in enumerate(("b1852", "b2029")):
    key = f"b1852_b2029_eps0.125_rev{rev}"
    row = witness[key]
    x = flux(row["nonzero_fluxes"])
    first_box = bounds([gene], EPSILON)
    check_flux(x, first_box)
    distance = sum((abs(v - a) for v, a in zip(x, reference)), ZERO)
    assert distance == F(row["distance_exact"])
    h, slack = parse_dual(duals[key, 1])
    assert all(abs(v) <= 1 for v in h)
    q = [v + w for v, w in zip(h, slack)]
    lower = F(duals[key, 1]["dual_lower"])
    dual_value = sum((min(qj * lo, qj * hi) - hj * a
                      for qj, (lo, hi), hj, a
                      in zip(q, first_box, h, reference)), ZERO)
    assert lower <= dual_value <= distance
    witness_data[key] = {"distance": distance, "budget": distance + FIRST_STAGE_TOLERANCE}
    print("PASS exact first-stage witness", key, str(distance), flush=True)

ys_by_order = {}
for rev in (0, 1):
    key = f"b1852_b2029_eps0.125_rev{rev}"
    ys = [flux(paths[key, 2])]
    for row in competitor_records:
        if row.get("key") == key and row.get("status") == "OK":
            ys.append(flux(row["nonzero_fluxes"]))
    for y in ys:
        check_flux(y, joint_box)
    ys_by_order[rev] = ys
    print("PASS exact joint-feasible competitors", rev, "count", len(ys), flush=True)


def exact_upper(leaf, ys, raw_ineq, raw_eq):
    rev = leaf["order"]
    key = f"b1852_b2029_eps0.125_rev{rev}"
    xlo = [F(v, leaf["grid"]) for v in leaf["lower_ticks"]]
    xhi = [F(v, leaf["grid"]) for v in leaf["upper_ticks"]]
    assert len(xlo) == len(xhi) == R and all(l <= u for l, u in zip(xlo, xhi))
    n = len(ys)
    # Variable layout: x, t, z[n,R], s, y, v.
    ix, it, iz = 0, R, 2 * R
    is_ = iz + n * R
    iy, iv = is_ + 1, is_ + 1 + R
    nvar = iv + R
    assert len(raw_eq) == 2 * M
    lam = [nonnegative_multiplier(v) for v in raw_ineq]
    nu = [-exact_float(v) for v in raw_eq]

    caps = [[max(abs(xlo[j] - y[j]), abs(xhi[j] - y[j]))
             for j in range(R)] for y in ys]
    smax = min(sum(row, ZERO) for row in caps)
    vcap = [max(abs(joint_box[j][0] - xhi[j]),
                abs(joint_box[j][1] - xlo[j])) for j in range(R)]
    U = witness_data[key]["budget"]

    lower = [ZERO] * nvar
    upper = [ZERO] * nvar
    for j in range(R):
        lower[ix+j], upper[ix+j] = xlo[j], xhi[j]
        upper[it+j] = U
        lower[iy+j], upper[iy+j] = joint_box[j]
        upper[iv+j] = vcap[j]
    for k in range(n):
        for j in range(R):
            upper[iz+k*R+j] = caps[k][j]
    upper[is_] = smax

    residual = [ZERO] * nvar
    direction = 1 if rev == 0 else -1
    residual[iy + biomass_index] = F(direction)
    ticks = 0
    row_index = 0

    def use_row(entries, rhs):
        nonlocal row_index, ticks
        multiplier = lam[row_index]
        if multiplier:
            ticks += ceil_ticks(multiplier * rhs)
            for column, coefficient in entries:
                if coefficient:
                    residual[column] -= multiplier * coefficient
        row_index += 1

    # First-stage distance and objective budget.
    for j in range(R):
        use_row(((ix+j, F(1)), (it+j, F(-1))), reference[j])
        use_row(((ix+j, F(-1)), (it+j, F(-1))), -reference[j])
    use_row(tuple((it+j, F(1)) for j in range(R)), U)

    # Competitor secant/triangle constraints and s <= each competitor distance.
    for k, y in enumerate(ys):
        for j in range(R):
            width = xhi[j] - xlo[j]
            slope = ((abs(xhi[j] - y[j]) - abs(xlo[j] - y[j])) / width
                     if width else ZERO)
            intercept = abs(xlo[j] - y[j]) - slope * xlo[j]
            zj = iz + k * R + j
            use_row(((ix+j, -slope), (zj, F(1))), intercept)
            use_row(((it+j, F(-1)), (zj, F(1))), abs(reference[j] - y[j]))
        use_row(tuple([(is_, F(1))] +
                      [(iz+k*R+j, F(-1)) for j in range(R)]), ZERO)

    # Endpoint distance v >= |y-x| and its near-optimality budget.
    for j in range(R):
        use_row(((ix+j, F(-1)), (iy+j, F(1)), (iv+j, F(-1))), ZERO)
        use_row(((ix+j, F(1)), (iy+j, F(-1)), (iv+j, F(-1))), ZERO)
    use_row(tuple([(is_, F(-1))] + [(iv+j, F(1)) for j in range(R)]), JOINT_STAGE_TOLERANCE)
    assert row_index == len(lam), (row_index, len(lam))

    # Equality residuals for Sx=0 and Sy=0.
    for j, column in enumerate(cols):
        xterm = sum((nu[metabolite_index[name]] * coefficient
                     for name, coefficient in column), ZERO)
        yterm = sum((nu[M + metabolite_index[name]] * coefficient
                     for name, coefficient in column), ZERO)
        residual[ix+j] -= xterm
        residual[iy+j] -= yterm

    # Exact finite-box residual correction, upward rounded termwise.
    for j, coefficient in enumerate(residual):
        ticks += ceil_ticks(max(coefficient * lower[j], coefficient * upper[j]))
    return F(ticks, SCALE), smax, nvar, row_index


# Each order's single multiplier vector is checked on every exact branch leaf.
duals_by_order = {}
for rev, representative in ((0, 4), (1, 7)):
    data = np.load(WORK / f"direct_dual_{representative}.npz")
    duals_by_order[rev] = (data["inequality_marginals"], data["equality_marginals"])

results = []
for leaf in leaves:
    rev = leaf["order"]
    raw_ineq, raw_eq = duals_by_order[rev]
    upper, smax, nvar, nrows = exact_upper(leaf, ys_by_order[rev], raw_ineq, raw_eq)
    row = {
        "leaf": leaf["number"], "order": rev,
        "competitors": len(ys_by_order[rev]), "variables": nvar,
        "inequalities": nrows, "smax": str(smax),
        "certified_upper": str(upper), "upper_approx": float(upper),
        "multiplier_source_leaf": 4 if rev == 0 else 7,
    }
    results.append(row)
    print("leaf", leaf["number"], "order", rev,
          "exact direct upper", str(upper), "~", float(upper), flush=True)

order_upper = [
    max(F(row["certified_upper"]) for row in results if row["order"] == rev)
    for rev in (0, 1)
]
total = sum(order_upper, ZERO)
print("EXACT exhaustive direct-LP difference upper", str(total), "~", float(total))
print("Result:", "strictly negative" if total < 0 else "positive bound remains inconclusive")
summary = {
    "status": "exact rational exhaustive direct-endpoint LP certificate",
    "first_stage_tolerance": str(FIRST_STAGE_TOLERANCE),
    "joint_stage_tolerance": str(JOINT_STAGE_TOLERANCE),
    "epsilon": "1/8",
    "pair": ["b1852", "b2029"],
    "competitors_by_order": {str(k): len(v) for k, v in ys_by_order.items()},
    "leaves": results,
    "order_upper": [str(v) for v in order_upper],
    "difference_upper": str(total),
    "difference_upper_approx": float(total),
    "global_sign_proved": total < 0,
    "exact_method": "rational weak duality plus finite-box residual correction",
}
OUTPUT_PATH.write_text(json.dumps(summary, indent=2) + "\n")
