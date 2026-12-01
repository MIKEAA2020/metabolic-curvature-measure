#!/usr/bin/env python3
"""Rebuild P0 score and flux-only predictors from the public v7 engine.

This is a feature/provenance step only. It does not load GSE4706 expression
values or M3D response contrasts. Source repository commit is recorded in
INPUT_AUDIT.md. P0 anchors, 8x segment refinement, tie-break seed, and score
aggregation mirror scripts/v7_path_robustness.py.
"""
from __future__ import annotations
import json
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import cobra
from cobra.util.solver import linear_reaction_coefficients

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MODEL = HERE / "iJO1366.json"
ENGINE = HERE / "lp_engine.py"
SCORE = ROOT / "kappa_mu_locked_P0.csv"
OUT = ROOT / "model_features.csv"
AUDIT = ROOT / "model_feature_rebuild_audit.json"
sys.path.insert(0, str(HERE))
from lp_engine import LPEngine

# Lockstep with public scripts/v7_path_robustness.py.
SEED = 20240901
REFINE = 8
Q_GLC = [5.0, 4.2, 3.4, 2.7, 2.0, 1.5, 1.2, 1.0]
Q_O2 = [22.0, 18.5, 15.0, 12.0, 9.0, 7.0, 5.5, 5.0]

model = cobra.io.load_json_model(str(MODEL))
co = linear_reaction_coefficients(model)
c_bio = np.zeros(len(model.reactions))
for reaction, coefficient in co.items():
    c_bio[model.reactions.index(reaction)] = coefficient
bio_id = list(co.keys())[0].id
rng = np.random.default_rng(SEED)
weights = rng.uniform(0.5, 1.5, len(model.reactions))
engine = LPEngine(model, weights, c_bio)
bio_idx = engine.index[bio_id]
i_glc, i_o2 = engine.index["EX_glc__D_e"], engine.index["EX_o2_e"]

# Seven straight segments, eight subintervals per segment, including final endpoint.
trajectory = []
for k in range(7):
    for j in range(REFINE):
        f = j / REFINE
        trajectory.append((Q_GLC[k] + f * (Q_GLC[k + 1] - Q_GLC[k]),
                           Q_O2[k] + f * (Q_O2[k + 1] - Q_O2[k])))
trajectory.append((Q_GLC[-1], Q_O2[-1]))

flux_rows = []
for glc, oxygen in trajectory:
    lb, ub = engine.lb0.copy(), engine.ub0.copy()
    lb[i_glc] = -glc
    lb[i_o2] = -oxygen
    result = engine.solve_lex(lb, ub, bio_idx)
    if result is None:
        raise RuntimeError(f"P0 LP infeasible at {(glc, oxygen)}")
    flux_rows.append(result[0])
V = np.asarray(flux_rows)
dt = 1.0 / (len(V) - 1)
D2 = np.abs(V[2:] - 2.0 * V[1:-1] + V[:-2]) / dt
reaction_peak_curvature = D2.max(axis=0)
reaction_max_abs_flux = np.abs(V).max(axis=0)
reaction_path_TV = np.abs(np.diff(V, axis=0)).sum(axis=0)

# Authoritative Cobra GPR membership, same mapping strategy as public v7 script.
gene_to_reaction_idx: dict[str, list[int]] = {}
for reaction in model.reactions:
    ridx = engine.index[reaction.id]
    for gene in reaction.genes:
        gene_to_reaction_idx.setdefault(gene.id, []).append(ridx)

deposited = pd.read_csv(SCORE).set_index("gene")
rows = []
for gene in deposited.index.astype(str):
    ridx = gene_to_reaction_idx.get(gene, [])
    if ridx:
        recomputed_score = float(reaction_peak_curvature[ridx].max())
        max_flux = float(reaction_max_abs_flux[ridx].max())
        path_tv = float(reaction_path_TV[ridx].max())
        n_rxns = len(ridx)
    else:
        recomputed_score = max_flux = path_tv = 0.0
        n_rxns = 0
    rows.append({"gene": gene,
                 "kappa_mu_deposited": float(deposited.loc[gene, "kappa_mu"]),
                 "kappa_mu_recomputed": recomputed_score,
                 "max_associated_abs_flux_P0": max_flux,
                 "max_associated_flux_TV_P0": path_tv,
                 "n_associated_reactions": n_rxns})
features = pd.DataFrame(rows)
features.to_csv(OUT, index=False, float_format="%.17g")
absdiff = np.abs(features.kappa_mu_recomputed - features.kappa_mu_deposited)
nonzero = features.kappa_mu_deposited > 0
report = {
    "purpose": "model feature rebuild only; no expression outcomes loaded",
    "solver_engine_source": "public repository scripts/lp_engine.py",
    "public_repository_commit": "9085e1c57ce50915765e42c989642e3331471c5c",
    "model": "iJO1366.json",
    "seed": SEED,
    "trajectory_anchors_glucose": Q_GLC,
    "trajectory_anchors_oxygen": Q_O2,
    "refinement_per_segment": REFINE,
    "n_flux_samples": len(V),
    "dt": dt,
    "n_panel_genes": len(features),
    "n_nonzero_deposited_scores": int(nonzero.sum()),
    "max_abs_score_difference": float(absdiff.max()),
    "max_abs_score_difference_nonzero": float(absdiff[nonzero].max()) if nonzero.any() else None,
    "n_scores_within_1e-8": int((absdiff <= 1e-8).sum()),
    "n_scores_within_1e-7": int((absdiff <= 1e-7).sum()),
    "n_reaction_map_missing": int((features.n_associated_reactions == 0).sum()),
    "features_file": OUT.name,
}
AUDIT.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
