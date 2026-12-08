#!/usr/bin/env python3
"""Adjudicate the 66-vs-160 denominator distinction in M3 pair analyses.

Rebuilds the order-rule subset and the full-table footprint-overlap tests
from the deposited path/pair tables using the pinned V17 calculation.
This resolves a denominator ambiguity; it does not add a new finding.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd
from scipy.stats import binomtest, spearmanr

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
ROOT = WORK.parent
PATH_TABLE = ROOT / "download/m1_m3/m3_path.csv"
PAIR_TABLE = ROOT / "download/m1_m3/m3_pairs.csv"
REFERENCE = ROOT / "download/v17_insight_substantiation.json"
SOURCE = ROOT / "scripts/v17_insight_substantiation.py"
OUTPUT = HERE / "V37_PAIR_COUNT_ADJUDICATION.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def relative(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def main() -> None:
    path_rows = pd.read_csv(PATH_TABLE)
    pair_rows = pd.read_csv(PAIR_TABLE)
    required_path = {
        "g1", "g2", "chi", "h_loop_ifirst", "h_loop_jfirst",
        "h_loop_asym", "kappa_i", "kappa_j",
    }
    required_pairs = {"g1", "g2", "J_dR"}
    if not required_path.issubset(path_rows.columns):
        raise ValueError(f"path table missing fields: {required_path-set(path_rows.columns)}")
    if not required_pairs.issubset(pair_rows.columns):
        raise ValueError(f"pair table missing fields: {required_pairs-set(pair_rows.columns)}")
    if path_rows.duplicated(["g1", "g2"]).any():
        raise ValueError("duplicate (g1,g2) keys in path table")
    if pair_rows.duplicated(["g1", "g2"]).any():
        raise ValueError("duplicate (g1,g2) keys in pair table")

    joined = path_rows.merge(
        pair_rows[["g1", "g2", "J_dR"]], on=["g1", "g2"],
        how="left", validate="one_to_one", indicator=True)
    if not joined["_merge"].eq("both").all():
        raise AssertionError("path rows did not all join to a pair row")
    missing_j = int(joined["J_dR"].isna().sum())

    # Match the V17 order-rule subset and normalized statistics exactly.
    subset = joined.loc[
        (joined["kappa_i"] + joined["kappa_j"]) > 0].copy()
    subset["P"] = (subset["kappa_i"] - subset["kappa_j"]) / (
        subset["kappa_i"] + subset["kappa_j"])
    subset["A"] = (subset["h_loop_ifirst"] - subset["h_loop_jfirst"]) / (
        subset["h_loop_ifirst"] + subset["h_loop_jfirst"] + 1e-12)
    eligible = subset.loc[
        (subset["h_loop_ifirst"] + subset["h_loop_jfirst"]) > 1e-6]
    order_rho, order_p = spearmanr(eligible["P"], eligible["A"])
    same_sign = int((eligible["P"].map(lambda value: 1 if value > 0 else -1 if value < 0 else 0)
                     == eligible["A"].map(lambda value: 1 if value > 0 else -1 if value < 0 else 0)).sum())
    order_binomial_p = float(binomtest(
        same_sign, len(eligible), 0.5, alternative="two-sided").pvalue)

    chi_rho, chi_p = spearmanr(
        joined["chi"], joined["J_dR"].fillna(0), nan_policy="omit")
    hasym_rho, hasym_p = spearmanr(
        joined["h_loop_asym"].abs(), joined["J_dR"].fillna(0),
        nan_policy="omit")

    reference = json.loads(REFERENCE.read_text(encoding="utf-8"))[
        "II_construction_order"]

    # Reproduce the declared three-test, post-hoc M3 construction-order family.
    family_raw_p = [float(order_p), order_binomial_p, float(chi_p)]
    family_order = sorted(range(len(family_raw_p)),
                          key=family_raw_p.__getitem__)
    family_sorted_q = [
        min(1.0, family_raw_p[index] * len(family_raw_p) / (rank + 1))
        for rank, index in enumerate(family_order)
    ]
    for position in range(len(family_sorted_q) - 2, -1, -1):
        family_sorted_q[position] = min(
            family_sorted_q[position], family_sorted_q[position + 1])
    family_q = [0.0] * len(family_raw_p)
    for index, q_value in zip(family_order, family_sorted_q):
        family_q[index] = q_value

    checks = {
        "all_path_rows_joined": len(joined) == len(path_rows),
        "jdr_has_no_missing_values": missing_j == 0,
        "order_rule_subset_count_matches": len(eligible) == reference[
            "order_rule"]["n_pairs_analyzed"] == 66,
        "order_rule_spearman_matches": abs(
            float(order_rho) - reference["order_rule"]["spearman_P_vs_A_rho"]
        ) < 1e-12 and abs(
            float(order_p) - reference["order_rule"]["spearman_P_vs_A_p"]
        ) < 1e-12,
        "overlap_test_full_pair_count_matches": len(joined) == reference[
            "n_pairs"] == 160,
        "overlap_spearman_matches": abs(
            float(chi_rho) - reference["spearman_chi_vs_JdR_rho"]
        ) < 1e-12 and abs(
            float(chi_p) - reference["spearman_chi_vs_JdR_p"]
        ) < 1e-12,
        "absolute_holonomy_test_matches_chi_test": abs(
            float(hasym_rho) - float(chi_rho)) < 1e-12 and abs(
            float(hasym_p) - float(chi_p)) < 1e-12,
        "sign_test_matches": same_sign == reference["order_rule"][
            "same_sign_count"] and abs(order_binomial_p - reference[
                "order_rule"]["binomial_p"]) < 1e-12,
        "posthoc_three_test_BH_family_matches": (
            abs(family_q[0] - 3.077734e-4) < 1e-10
            and abs(family_q[1] - 7.15048e-11) < 1e-14
            and abs(family_q[2] - 0.375485591715) < 1e-12),
    }
    if not all(checks.values()):
        raise AssertionError({
            "checks": checks,
            "n_path": len(path_rows), "n_pair_table": len(pair_rows),
            "n_joined": len(joined), "n_order_subset": len(eligible),
            "missing_jdr": missing_j,
        })

    report = {
        "title": "M3 pair-count denominator adjudication",
        "purpose": (
            "Separate the 66-pair order-rule Spearman/sign analysis from the "
            "full 160-pair footprint-overlap versus order-asymmetry test."),
        "source_analysis": relative(SOURCE),
        "analysis_script_sha256": sha256(Path(__file__).resolve()),
        "input_sha256": {
            relative(path): sha256(path)
            for path in (PATH_TABLE, PAIR_TABLE, REFERENCE, SOURCE)
        },
        "pair_join": {
            "path_rows": int(len(path_rows)),
            "pair_table_rows": int(len(pair_rows)),
            "joined_rows": int(len(joined)),
            "missing_J_dR": missing_j,
            "join": "one-to-one on (g1,g2); all path rows matched",
        },
        "order_rule_subset": {
            "n_pairs": int(len(eligible)),
            "spearman_P_vs_A_rho": float(order_rho),
            "spearman_P_vs_A_p": float(order_p),
            "spearman_P_vs_A_BH_q_three_test_family": family_q[0],
            "same_sign_count": same_sign,
            "two_sided_binomial_p": order_binomial_p,
            "sign_concordance_BH_q_three_test_family": family_q[1],
        },
        "full_pair_overlap_tests": {
            "n_pairs": int(len(joined)),
            "J_dR_zero_filled_in_pinned_source": True,
            "zero_fill_changes_no_rows": missing_j == 0,
            "chi_vs_J_dR_spearman_rho": float(chi_rho),
            "chi_vs_J_dR_spearman_p": float(chi_p),
            "chi_vs_J_dR_BH_q_three_test_family": family_q[2],
            "abs_h_loop_asym_vs_J_dR_spearman_rho": float(hasym_rho),
            "abs_h_loop_asym_vs_J_dR_spearman_p": float(hasym_p),
        },
        "posthoc_multiplicity_family": {
            "name": "M3 construction-order diagnostics",
            "n_tests": 3,
            "members": [
                "66-pair Spearman P vs A",
                "66-pair two-sided sign-concordance binomial test",
                "160-pair chi vs J_dR Spearman test",
            ],
            "BH_q_values_in_member_order": family_q,
            "preregistered": False,
        },
        "reference_comparison": {
            "reference": relative(REFERENCE),
            "matches": checks,
        },
        "checks": checks,
        "interpretation": (
            "The 66-pair count belongs to the order-rule P-versus-A analysis. "
            "The footprint-overlap tests use all 160 joined path-pair rows; "
            "J_dR is complete, so the pinned script's zero-fill has no effect. "
            "This resolves the denominator ambiguity and reproduces existing "
            "exploratory statistics; it adds no new inferential result."),
    }
    OUTPUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
