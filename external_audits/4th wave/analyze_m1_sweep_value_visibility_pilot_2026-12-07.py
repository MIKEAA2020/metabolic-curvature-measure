#!/usr/bin/env python3
"""Recompute a thresholded, finite-grid flux/value kink-overlap pilot.

This is not an event-level fan census: each count is an interior sampled-node
label from archived trajectories, with finite-difference resolution and a
fixed absolute threshold. It does not estimate FVA-only events or prevalence
under random straight cuts.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent
DATA_DIR = ROOT / "download/m1_m3"
SUMMARY_PATH = DATA_DIR / "m1_summary.json"
E32_PATH = ROOT / "download/deepseek_bridge/e32_event_measure_stabilization.json"
OUT_PATH = OUT_DIR / "M1_SWEEP_VALUE_VISIBILITY_PILOT_2026-12-07.json"
THRESHOLD = 1e-6


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    files = sorted(DATA_DIR.glob("m1_*.npz"))
    if len(files) != 13:
        raise ValueError(f"Expected 13 deposited M1 sweep files, found {len(files)}")
    if not SUMMARY_PATH.is_file() or not E32_PATH.is_file():
        raise FileNotFoundError("Expected M1/E32 reference summaries are missing")

    rows: list[dict[str, object]] = []
    for path in files:
        data = np.load(path, allow_pickle=True)
        flux = np.asarray(data["V"], dtype=float)
        growth = np.asarray(data["growth"], dtype=float)
        time = np.asarray(data["t"], dtype=float)
        if len(time) < 3 or len(flux) != len(time) or len(growth) != len(time):
            raise ValueError(f"Malformed trajectory arrays in {path}")
        normalized_time = (time - time[0]) / (time[-1] - time[0])
        step = np.diff(normalized_time)
        if np.any(step <= 0):
            raise ValueError(f"Non-increasing trajectory time in {path}")

        left_flux_slope = (flux[1:-1] - flux[:-2]) / step[:-1, None]
        right_flux_slope = (flux[2:] - flux[1:-1]) / step[1:, None]
        flux_jump_mass = np.abs(right_flux_slope - left_flux_slope).sum(axis=1)
        left_growth_slope = (growth[1:-1] - growth[:-2]) / step[:-1]
        right_growth_slope = (growth[2:] - growth[1:-1]) / step[1:]
        growth_jump = np.abs(right_growth_slope - left_growth_slope)

        flux_event = flux_jump_mass > THRESHOLD
        growth_kink = growth_jump > THRESHOLD
        rows.append({
            "sweep": path.stem[3:],
            "source_file": str(path.relative_to(ROOT)),
            "n_samples": int(len(time)),
            "n_interior_sample_nodes": int(len(time) - 2),
            "threshold": THRESHOLD,
            "flux_slope_jump_sites": int(flux_event.sum()),
            "biomass_value_slope_jump_sites": int(growth_kink.sum()),
            "coincident_flux_and_value_sites": int((flux_event & growth_kink).sum()),
            "flux_only_vs_value_sites": int((flux_event & ~growth_kink).sum()),
            "value_only_vs_flux_sites": int((growth_kink & ~flux_event).sum()),
            "coincident_normalized_times": normalized_time[1:-1][
                flux_event & growth_kink].tolist(),
        })

    total_interior = sum(int(row["n_interior_sample_nodes"]) for row in rows)
    total_flux = sum(int(row["flux_slope_jump_sites"]) for row in rows)
    total_value = sum(int(row["biomass_value_slope_jump_sites"]) for row in rows)
    total_both = sum(int(row["coincident_flux_and_value_sites"]) for row in rows)
    total_flux_only = sum(int(row["flux_only_vs_value_sites"]) for row in rows)
    total_value_only = sum(int(row["value_only_vs_flux_sites"]) for row in rows)

    # Check that the exact flux/value site totals match the separate E32
    # reduction, which used the same slope-jump and cutoff definitions.
    e32 = json.loads(E32_PATH.read_text(encoding="utf-8"))
    e32_sweeps = e32["sources"]["B_m1_sweep_panels"]["sweeps"]
    for row in rows:
        reference = e32_sweeps[row["sweep"]]
        if int(reference["flux_events"]) != int(row["flux_slope_jump_sites"]):
            raise ValueError(f"E32 flux count mismatch for {row['sweep']}")
        if int(reference["growth_kinks"]) != int(row["biomass_value_slope_jump_sites"]):
            raise ValueError(f"E32 value count mismatch for {row['sweep']}")

    input_files = [*files, SUMMARY_PATH, E32_PATH]
    report = {
        "status": "completed_finite_grid_descriptive_pilot",
        "design": {
            "parameter_sweep_families": len(rows),
            "grid_resolution": "250 points for the three named wild-type environment sweeps; 121 points for the ten deposited knockdown sweeps",
            "flux_layer_definition": "At each interior sampled node, sum_r |right secant slope_r - left secant slope_r|; event label if this sum exceeds the absolute threshold.",
            "value_layer_definition": "At the same interior node, absolute difference of the right and left biomass-growth secant slopes; kink label if it exceeds the same absolute threshold.",
            "threshold": THRESHOLD,
            "denominator": "Interior sampled nodes across the 13 archived paths; not independent biological replicates or distinct certified polyhedral events.",
        },
        "aggregate": {
            "sweeps": len(rows),
            "sweeps_with_any_flux_slope_jump": sum(int(row["flux_slope_jump_sites"]) > 0 for row in rows),
            "sweeps_with_any_biomass_value_kink": sum(int(row["biomass_value_slope_jump_sites"]) > 0 for row in rows),
            "interior_sample_nodes": total_interior,
            "flux_slope_jump_sites": total_flux,
            "biomass_value_slope_jump_sites": total_value,
            "coincident_flux_and_value_sites": total_both,
            "flux_only_vs_value_sites": total_flux_only,
            "value_only_vs_flux_sites": total_value_only,
            "flux_sites_coincident_fraction": total_both / total_flux if total_flux else None,
            "flux_only_fraction": total_flux_only / total_flux if total_flux else None,
            "flux_site_fraction_of_all_interior_nodes": total_flux / total_interior,
        },
        "per_sweep": rows,
        "crosscheck": "Per-sweep flux and value counts reproduce the deposited E32 M1 summary at the same 1e-6 threshold.",
        "input_sha256": {
            str(path.relative_to(ROOT)): sha256(path) for path in input_files
        },
        "interpretation_limits": [
            "These are sampled finite-difference node labels; a single underlying event may create multiple adjacent stencil labels, and off-grid events are phase-dependent.",
            "Co-location means coincidence at the same sampled node only; it is not a proof of exact event alignment.",
            "The sweep panel is purposive and small (13 families), not a random sample of models, conditions, or genes.",
            "The 50 flux-only labels are not FVA-only events and do not establish a selector-only mechanism; they are only not accompanied by a biomass kink at the same grid node under this sampled output.",
            "No alternate-optimum ranges were computed, and these paths do not certify the full environmental or optimal-set fan.",
        ],
    }
    OUT_PATH.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n",
                        encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "aggregate": report["aggregate"],
        "output": str(OUT_PATH.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
