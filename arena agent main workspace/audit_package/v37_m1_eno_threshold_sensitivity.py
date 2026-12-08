#!/usr/bin/env python3
"""Recompute Eno M1 event labels at the stored support thresholds.

This audit reuses the deposited flux trajectory and saved bounds; it does
not rerun LPs. Event labels are rebuilt from the same material-support and
bound-set detector used by the active M1 generator, with a fixed 1e-7
binding tolerance.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from cobra.io import load_json_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
NPZ = ROOT / "download/m1_m3/m1_kd_eno.npz"
POINTS = ROOT / "download/m1_m3/m1_points_kd_eno.csv"
MODEL = ROOT / "data/bigg_models/iML1515.json"
SUMMARY = ROOT / "download/m1_m3/m1_summary.json"
GENERATOR = ROOT / "scripts/m1_active_set_curvature.py"
BINDING_TOL = 1e-7
THRESHOLDS = (1e-4, 1e-5, 1e-6, 1e-7, 1e-8)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    z = np.load(NPZ, allow_pickle=True)
    flux = z["V"]
    t = z["t"]
    base_lb = z["lb"]
    base_ub = z["ub"]
    reaction_ids = z["rxn_ids"].tolist()

    model = load_json_model(str(MODEL))
    eno_gene = next(gene for gene in model.genes if gene.name == "eno")
    eno_indices = np.asarray(
        [reaction_ids.index(reaction.id) for reaction in eno_gene.reactions],
        dtype=int)
    if len(eno_indices) != 1 or reaction_ids[eno_indices[0]] != "ENO":
        raise AssertionError(
            f"expected the single eno reaction ENO; got "
            f"{[reaction_ids[i] for i in eno_indices]}")

    lower = np.broadcast_to(base_lb, (len(t), len(base_lb))).copy()
    upper = np.broadcast_to(base_ub, (len(t), len(base_ub))).copy()
    lower[:, eno_indices] = t[:, None] * base_lb[eno_indices]
    upper[:, eno_indices] = t[:, None] * base_ub[eno_indices]

    valid = np.all(np.isfinite(flux), axis=1)
    second_difference = np.abs(
        flux[2:] - 2 * flux[1:-1] + flux[:-2]).sum(axis=1)
    valid_triplets = valid[:-2] & valid[1:-1] & valid[2:]
    second_difference = np.where(valid_triplets, second_difference, np.nan)
    d2_total = float(np.nansum(second_difference))

    event_sets: dict[float, set[int]] = {}
    threshold_rows = []
    for threshold in THRESHOLDS:
        support = np.abs(flux) >= threshold
        at_bound = ((np.abs(flux - lower) <= BINDING_TOL)
                    | (np.abs(flux - upper) <= BINDING_TOL))
        binding_support = support & at_bound
        support_events = ((support[:-2] != support[2:]).any(axis=1)
                          & valid_triplets)
        binding_events = ((binding_support[:-2] != binding_support[2:])
                          .any(axis=1) & valid_triplets)
        events = support_events | binding_events
        event_indices = set(np.flatnonzero(events).tolist())
        event_sets[threshold] = event_indices
        event_d2 = float(np.nansum(second_difference[events]))
        off_event_d2 = float(np.nansum(second_difference[~events]))
        large_off_event = np.flatnonzero(
            (~events) & (second_difference > 1e-3))
        threshold_rows.append({
            "material_threshold": threshold,
            "binding_tolerance": BINDING_TOL,
            "n_event_centers": int(events.sum()),
            "n_material_support_events": int(support_events.sum()),
            "n_binding_events": int(binding_events.sum()),
            "event_D2_fraction": event_d2 / d2_total,
            "off_event_D2_total": off_event_d2,
            "max_off_event_D2": float(np.nanmax(
                second_difference[~events])),
            "off_event_centers_D2_gt_1e-3": [
                int(index + 1) for index in large_off_event],
            "event_centers": [
                int(index + 1) for index in sorted(event_indices)],
        })

    primary_threshold = 1e-6
    robustness_threshold = 1e-5
    primary_events = event_sets[primary_threshold]
    robust_events = event_sets[robustness_threshold]
    changed_large_centers = []
    for index, value in enumerate(second_difference):
        if (np.isfinite(value) and value > 1e-3
                and ((index in primary_events) != (index in robust_events))):
            changed_large_centers.append({
                "center_row": int(index + 1),
                "t": float(t[index + 1]),
                "D2": float(value),
                "event_at_1e-6": index in primary_events,
                "event_at_1e-5": index in robust_events,
            })

    with POINTS.open(newline="", encoding="utf-8") as stream:
        point_rows = list(csv.DictReader(stream))
    csv_event_by_row = {
        index: int(float(row["event"]))
        for index, row in enumerate(point_rows)
    }
    csv_primary_labels_match = all(
        csv_event_by_row.get(index + 1, 0) == int(index in primary_events)
        for index in range(len(second_difference)))

    stored_masks_match = {
        "support_1e-6": bool(np.array_equal(np.abs(flux) >= 1e-6, z["S"])),
        "binding_1e-6": bool(np.array_equal(
            ((np.abs(flux) >= 1e-6)
             & (((np.abs(flux - lower) <= BINDING_TOL)
                | (np.abs(flux - upper) <= BINDING_TOL)))), z["B"])),
        "support_1e-5": bool(np.array_equal(np.abs(flux) >= 1e-5, z["S5"])),
        "binding_1e-5": bool(np.array_equal(
            ((np.abs(flux) >= 1e-5)
             & (((np.abs(flux - lower) <= BINDING_TOL)
                | (np.abs(flux - upper) <= BINDING_TOL)))), z["B5"])),
    }

    primary = next(row for row in threshold_rows
                   if row["material_threshold"] == primary_threshold)
    robustness = next(row for row in threshold_rows
                      if row["material_threshold"] == robustness_threshold)
    checks = {
        "121_finite_points": len(t) == 121 and bool(valid.all()),
        "2719_reactions": flux.shape[1] == 2719,
        "stored_detector_masks_match": all(stored_masks_match.values()),
        "stored_primary_event_labels_match_csv": csv_primary_labels_match,
        "primary_has_20_event_centers": primary["n_event_centers"] == 20,
        "robustness_has_20_event_centers": robustness["n_event_centers"] == 20,
        "two_large_centers_reclassified": [
            item["center_row"] for item in changed_large_centers
            if item["event_at_1e-5"]
        ] == [102, 103],
        "two_small_centers_leave_event_set": sorted(
            index + 1 for index in primary_events - robust_events) == [111, 112],
        "event_sets_non_nested": primary_events != robust_events,
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    report = {
        "title": "M1 Eno operational event-label threshold sensitivity",
        "reference_audit_artifact": (
            "origin/audit/v37-working-package-2026-12-02:"
            "audit_package/v37_release/V37_ENO_THRESHOLD_SENSITIVITY.json"),
        "purpose": "Recompute the stored Eno flux trajectory's event labels across support thresholds; no LPs rerun.",
        "n_grid_points": int(len(t)),
        "n_valid_points": int(valid.sum()),
        "n_reactions": int(flux.shape[1]),
        "D2_total": d2_total,
        "binding_tolerance": BINDING_TOL,
        "primary_threshold": primary_threshold,
        "robustness_threshold": robustness_threshold,
        "threshold_rows": threshold_rows,
        "event_centers_only_at_1e-6": sorted(
            index + 1 for index in primary_events - robust_events),
        "event_centers_only_at_1e-5": sorted(
            index + 1 for index in robust_events - primary_events),
        "large_D2_centers_reclassified": changed_large_centers,
        "stored_detector_masks_match": stored_masks_match,
        "checks": checks,
        "input_sha256": {
            "download/m1_m3/m1_kd_eno.npz": sha256(NPZ),
            "download/m1_m3/m1_points_kd_eno.csv": sha256(POINTS),
            "data/bigg_models/iML1515.json": sha256(MODEL),
            "scripts/m1_active_set_curvature.py": sha256(GENERATOR),
            "download/m1_m3/m1_summary.json": sha256(SUMMARY),
        },
        "analysis_script_sha256": sha256(Path(__file__).resolve()),
        "interpretation": (
            "At the primary 1e-6 support threshold, 20 event centers carry "
            "93.448765% of sampled D2; at the stored 1e-5 robustness "
            "threshold, the count is still 20 but the labels are non-nested "
            "and the share is 99.999586%. Centers 102 and 103 (D2 about "
            "0.089685 and 1.246690) enter the event set, while centers 111 "
            "and 112 leave it. The large primary-threshold off-event block "
            "is therefore threshold-sensitive and should not be interpreted "
            "as threshold-invariant curvature away from events or as a "
            "biological event claim.")
    }
    output = HERE / "V37_M1_ENO_THRESHOLD_SENSITIVITY.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
