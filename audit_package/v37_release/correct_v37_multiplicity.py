#!/usr/bin/env python3
"""Recreate defined post-hoc BH families used in v37 text.

Inputs are narrow, commit-pinned snapshots in multiplicity_inputs/.
Output: V37_MULTIPLICITY_AUDIT.csv
"""
from __future__ import annotations
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COMMIT = "c796b8907a00f36f4e951e5ce749a48ad583b92a"

def load(p):
    return json.loads((ROOT / p).read_text())

def bh(values):
    """BH adjusted p-values, returned in original order."""
    n = len(values)
    order = sorted(range(n), key=lambda i: values[i])
    out = [0.0] * n
    running = 1.0
    for rank0 in range(n - 1, -1, -1):
        i = order[rank0]
        running = min(running, values[i] * n / (rank0 + 1))
        out[i] = min(1.0, running)
    return out

rows = []
def family(name, tests, source, precision="full artifact values", commit=COMMIT):
    ps = [float(x[1]) for x in tests]
    qs = bh(ps)
    for (test, p, field), q in zip(tests, qs):
        rows.append({"family": name, "n_tests": len(tests), "test": test,
                     "raw_p": f"{p:.12g}", "BH_q": f"{q:.12g}",
                     "source": source, "source_field": field,
                     "precision_note": precision, "repo_commit": commit})

m1 = load("multiplicity_inputs/m1_m3/m1_summary.json")["sweeps"]
m1_names = [k for k in m1 if k not in {"ijo_glucose", "kd_aceA"}]
family("M1 event-vs-nonevent MWU: 11 boundary-crossing sweeps",
       [(k, m1[k]["MWU_p"], f"sweeps.{k}.MWU_p") for k in m1_names],
       "download/m1_m3/m1_summary.json")

v17 = load("multiplicity_inputs/v17_insight_substantiation.json")
wall = v17["IV_wall_coordinates"]
threshold_tests = [("d*=6", wall["sensitivity"][0]["perm_p"], "IV_wall_coordinates.sensitivity[0].perm_p"),
                   ("d*=9 (primary threshold)", wall["permutation_p"], "IV_wall_coordinates.permutation_p"),
                   ("d*=10", wall["sensitivity"][1]["perm_p"], "IV_wall_coordinates.sensitivity[1].perm_p"),
                   ("d*=16 (tight threshold)", wall["sensitivity"][2]["perm_p"], "IV_wall_coordinates.sensitivity[2].perm_p")]
family("M1 branch-adjacency permutation: all four tested degree thresholds",
       threshold_tests, "download/v17_insight_substantiation.json")

class_stats = v17["V_drift_free_interior"]["class_stats"]
family("M1 curvature mass by reaction class: exchange/transport/internal",
       [(x["class"], x["perm_p"], f"V_drift_free_interior.class_stats[{i}].perm_p")
        for i, x in enumerate(class_stats)],
       "download/v17_insight_substantiation.json")

order = v17["II_construction_order"]
family("M3 construction-order diagnostics: three reported tests",
       [("curvature contrast vs terminal drift", order["order_rule"]["spearman_P_vs_A_p"], "II_construction_order.order_rule.spearman_P_vs_A_p"),
        ("sign concordance", order["order_rule"]["binomial_p"], "II_construction_order.order_rule.binomial_p"),
        ("footprint overlap vs order asymmetry", order["spearman_chi_vs_JdR_p"], "II_construction_order.spearman_chi_vs_JdR_p")],
       "download/v17_insight_substantiation.json")

v5 = load("multiplicity_inputs/deepseek_bridge/v5_e24_recalibration.json")
mu = v5["arms"]["kappa_mu max (4x)"]["nonzero"]["pearson_p"]
partial = v5["arms"]["confound_control"]["partial_p"]
decile = v5["arms"]["deciles"]["mannwhitney_p_one_sided"]
family("M3D primary-response diagnostics: Pearson, baseline-adjusted partial, top-vs-bottom decile",
       [("Pearson primary", mu, "arms.kappa_mu max (4x).nonzero.pearson_p"),
        ("partial Pearson given reference level", partial, "arms.confound_control.partial_p"),
        ("top-vs-bottom decile MWU (one-sided)", decile, "arms.deciles.mannwhitney_p_one_sided")],
       "download/deepseek_bridge/v5_e24_recalibration.json")

# These reported path-comparison p-values are rounded in manuscript prose;
# do not imply more precision than those printed values support.
family("V7 matched-path association: P1 and P2 partial-correlation tests",
       [("P1 oxygen response", 6e-8, "journal_manuscript_v37_audit_implemented.tex: reported p"),
        ("P2 acetate response", 9e-4, "journal_manuscript_v37_audit_implemented.tex: reported p")],
       "manuscript-reported values; underlying test-level p source not retained",
       precision="rounded manuscript values; q approximate", commit="local v37 working source")

# The CRP comparison p-values are also rounded in manuscript prose.
family("CRP activation/repression score contrasts",
       [("activation vs rest", 0.0016, "journal_manuscript_v37_audit_implemented.tex: reported p"),
        ("repression vs rest", 0.43, "journal_manuscript_v37_audit_implemented.tex: reported p")],
       "manuscript-reported values; underlying test-level p source not retained",
       precision="rounded manuscript values; q approximate", commit="local v37 working source")

# These are lower-resolution permutation outputs, reported only as bounds.
for test in ["within-operon gap", "disjoint-reaction within-operon gap"]:
    rows.append({"family": "Operon clustering: two permutation contrasts",
                 "n_tests": 2, "test": test, "raw_p": "<2e-4", "BH_q": "<2e-4",
                 "source": "download/v17_insight_substantiation.json",
                 "source_field": "I_menu_order.operon.permutation_p_gap_smaller / gpr_control.disjoint_pairs_perm_p",
                 "precision_note": "permutation Monte Carlo floor; bound only",
                 "repo_commit": COMMIT})

# Existing nested BH families are recorded, not flattened into the above ones.
for family_name, n, outcome in [("PRECISE regulons (existing BH family)", 31, "11 q<0.10"),
                                ("PRECISE operons (existing BH family)", 31, "7 q<0.10"),
                                ("PRECISE iModulons (existing BH family)", 18, "source BH family")]:
    rows.append({"family": family_name, "n_tests": n, "test": outcome,
                 "raw_p": "see artifact", "BH_q": "already adjusted in source",
                 "source": "download/v17_insight_substantiation.json",
                 "source_field": "I_menu_order.regulon/operon/imodulon",
                 "precision_note": "existing separate enrichment family; not pooled paper-wide",
                 "repo_commit": COMMIT})

out = ROOT / "V37_MULTIPLICITY_AUDIT.csv"
with out.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print(f"Wrote {out} ({len(rows)} rows)")
for name in dict.fromkeys(r["family"] for r in rows):
    fam = [r for r in rows if r["family"] == name and r["raw_p"] not in {"see artifact", "<2e-4"}]
    if fam:
        print(name, "n=", fam[0]["n_tests"], "q range=", min(float(r["BH_q"]) for r in fam), max(float(r["BH_q"]) for r in fam))
