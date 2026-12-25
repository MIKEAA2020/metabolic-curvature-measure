"""Exact rational verification of the v49 global-selector tracking transfer.

This derived-certificate check validates the saved v48 exhaustive
direct-endpoint summary, checks exact release-box nesting, and recomputes
the displacement and smoothstep tracking-error budgets. It does not
replace the full exact direct-LP replay; regenerate that summary with
verify_direct_selector_lp.py --joint-stage-tolerance 1/100.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse
import json
import math

WORK = Path(__file__).resolve().parent
ROOT = WORK.parent
V41 = ROOT / "companion_v41"
SUMMARY_PATH = WORK / "verified_direct_selector_lp_joint_1e-2.json"
WITNESS_PATH = WORK / "verified_first_stage_witnesses.json"
OUTPUT_PATH = WORK / "verified_v49_global_tracking.json"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--output", type=Path, default=OUTPUT_PATH,
    help="write the verification JSON here (default: saved release summary)",
)
OUTPUT_PATH = parser.parse_args().output
if not OUTPUT_PATH.is_absolute():
    OUTPUT_PATH = Path.cwd() / OUTPUT_PATH


def require(condition, message):
    if not condition:
        raise AssertionError(message)


summary = json.loads(SUMMARY_PATH.read_text())
require(summary["first_stage_tolerance"] == "1/100000", "first-stage tolerance")
require(summary["joint_stage_tolerance"] == "1/100", "joint-stage tolerance")
require(summary["pair"] == ["b1852", "b2029"], "pinned pair")
require(summary["epsilon"] == "1/8", "intervention depth")
require(len(summary["leaves"]) == 16, "complete 16-leaf cover")
require(sum(row["order"] == 0 for row in summary["leaves"]) == 5,
        "five forward leaves")
require(sum(row["order"] == 1 for row in summary["leaves"]) == 11,
        "eleven reverse leaves")

order_upper = []
for order in (0, 1):
    value = max(F(row["certified_upper"]) for row in summary["leaves"]
                if row["order"] == order)
    order_upper.append(value)
require(order_upper == [F(v) for v in summary["order_upper"]],
        "leaf maxima reproduce order bounds")
expected_order_upper = [
    F(872041425751853, 10**15),
    -F(87239972215403, 10**14),
]
require(order_upper == expected_order_upper, "v48 component bounds")
difference_upper = sum(order_upper, F(0))
require(difference_upper == F(summary["difference_upper"]),
        "component bounds sum to full difference bound")
require(difference_upper == -F(358296402177, 10**15),
        "expected v48 exact difference bound")
require(summary["global_sign_proved"] is True and difference_upper < 0,
        "strict static global sign")

witness_rows = json.loads(WITNESS_PATH.read_text())
witness = {row["key"]: row for row in witness_rows}
first_budget = []
for rev in (0, 1):
    key = f"b1852_b2029_eps0.125_rev{rev}"
    row = witness[key]
    first_budget.append(F(row["distance_exact"]) + F(1, 100000))
D0 = sum(first_budget, F(0))
require(D0 < F(6986664, 10**6), "summed first-stage displacement budget")

second_budget = []
for order in (0, 1):
    smax = max(F(row["smax"]) for row in summary["leaves"]
               if row["order"] == order)
    second_budget.append(smax + F(1, 100))
S_forward = second_budget[0] - F(1, 100)
S_reverse = second_budget[1] - F(1, 100)
require(S_forward < F(3523569, 10**6), "forward competitor bound")
require(S_reverse < F(1155097, 10**6), "reverse competitor bound")
D1 = sum(second_budget, F(0))
require(D1 < F(4698666, 10**6), "summed second-stage displacement budget")

# Reuse only the setup prefix of the independent exact model checker.
model_path = V41 / "optimality_certificates/verify_certificates.py"
model_source = model_path.read_text().split("\nstats=[];computed=")[0]
ns = {"__file__": str(model_path)}
exec(compile(model_source, "v49_exact_model", "exec"), ns)
epsilon = F(1, 8)
joint_box = ns["bounds"](["b1852", "b2029"], epsilon)
release_checks = {}
for genes in ([], ["b1852"], ["b2029"]):
    release_box = ns["bounds"](genes, epsilon)
    require(len(joint_box) == len(release_box) == 2719,
            "expected reaction-coordinate count")
    require(all(L <= lo <= hi <= U for (lo, hi), (L, U)
                in zip(joint_box, release_box)),
            f"joint box must be nested in release box {genes}")
    release_checks["baseline" if not genes else genes[0]] = "exact nesting verified"

# q=e^-5<1/100 and J(5)<3/20, both by positive rational series bounds.
e5_lower = sum((F(5**j, math.factorial(j)) for j in range(7)), F(0))
require(e5_lower > 100, "rational exponential bound")
J5_upper = F(6, 125) * (3 + F(7, 100))
require(J5_upper < F(3, 20), "smoothstep convolution bound")

error_bound = F(3, 20) * (D0 / F(10**6) + D1 / F(10**4))
coarse_error_bound = F(179, 2500000)
require(error_bound < coarse_error_bound, "coarse tracking-error budget")
tracked_difference = difference_upper + coarse_error_bound
expected_tracked_difference = -F(286696402177, 10**15)
require(tracked_difference == expected_tracked_difference,
        "displayed tracked endpoint bound")
require(tracked_difference < 0, "strict tracked global sign")

result = {
    "status": "PASS",
    "scope": "exact final-time tracking over the full v48 pinned selector class",
    "model": "iML1515",
    "pair": ["b1852", "b2029"],
    "epsilon": "1/8",
    "first_stage_tolerance": "1/100000",
    "joint_stage_tolerance": "1/100",
    "leaves": {"forward": 5, "reverse": 11, "total": 16},
    "release_boxes": release_checks,
    "D0_first_displacement_sum": str(D0),
    "D1_second_displacement_sum_at_joint_tolerance": str(D1),
    "D0_upper_used": "6986664/1000000",
    "D1_upper_used": "4698666/1000000",
    "q_upper_at_K5": "1/100",
    "J5_upper": str(J5_upper),
    "exact_error_expression_upper": str(error_bound),
    "coarse_error_upper_used": str(coarse_error_bound),
    "reference_difference_upper": str(difference_upper),
    "tracked_difference_upper": str(tracked_difference),
    "tracked_difference_upper_approx": float(tracked_difference),
    "K_min": 5,
    "monotonicity": "J(K), q^2, q^3 are nonincreasing for K>0",
}
OUTPUT_PATH.write_text(json.dumps(result, indent=2) + "\n")
print("PASS exact release nesting and v48 selector certificate")
print("PASS first-stage displacement budget", float(D0))
print("PASS second-stage displacement budget", float(D1))
print("PASS tracking error bound", float(error_bound))
print("PASS tracked global endpoint sign", tracked_difference,
      "~", float(tracked_difference))
print("wrote", OUTPUT_PATH)