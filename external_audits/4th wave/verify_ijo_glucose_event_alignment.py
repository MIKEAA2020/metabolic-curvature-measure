#!/usr/bin/env python3
"""Audit the deposited iJO1366 glucose support/event row alignment.

Checks that point-level support-event labels are the two stencil centers
bracketing each two-step support-mask change, not counts of distinct LP
basis/chamber events. No LP re-solves are performed.
"""
import csv
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "download" / "m1_m3"
OUT = Path(__file__).with_name("IJO1366_GLUCOSE_EVENT_ALIGNMENT_2026-12-07.json")


def main():
    z = np.load(DATA / "m1_ijo_glucose.npz", allow_pickle=True)
    V, S, B, S5, B5 = (z[k] for k in ("V", "S", "B", "S5", "B5"))
    with (DATA / "m1_points_ijo_glucose.csv").open(newline="") as fh:
        points = list(csv.DictReader(fh))
    summary = json.loads((DATA / "m1_summary.json").read_text())["sweeps"]["ijo_glucose"]

    n = len(points)
    assert V.shape[0] == S.shape[0] == B.shape[0] == S5.shape[0] == B5.shape[0] == n
    primary_support = np.abs(V) >= 1e-6
    robust_support = np.abs(V) >= 1e-5
    assert np.array_equal(primary_support, S)
    assert np.array_equal(robust_support, S5)

    ev_s = np.any(S[:-2] != S[2:], axis=1)
    ev_b = np.any(B[:-2] != B[2:], axis=1)
    ev = ev_s | ev_b
    ev_s5 = np.any(S5[:-2] != S5[2:], axis=1)
    ev_b5 = np.any(B5[:-2] != B5[2:], axis=1)
    ev5 = ev_s5 | ev_b5
    csv_event = np.array([int(float(r["event"])) for r in points], dtype=bool)
    csv_event_s = np.array([int(float(r["event_S"])) for r in points], dtype=bool)
    csv_event_b = np.array([int(float(r["event_B"])) for r in points], dtype=bool)
    assert not csv_event[0] and not csv_event[-1]
    assert np.array_equal(csv_event[1:-1], ev)
    assert np.array_equal(csv_event_s[1:-1], ev_s)
    assert np.array_equal(csv_event_b[1:-1], ev_b)

    d2 = np.abs(V[2:] - 2 * V[1:-1] + V[:-2]).sum(axis=1)
    csv_d2 = np.array([float(points[i]["D2"]) for i in range(1, n - 1)])
    d2_max_abs_error = float(np.max(np.abs(d2 - csv_d2)))
    d2_total = float(d2.sum())
    d2_event_mass = float(d2[ev].sum() / d2_total)

    def transitions(mask):
        idx = np.flatnonzero(np.any(mask[1:] != mask[:-1], axis=1)) + 1
        return [{
            "left_sample_index": int(k - 1),
            "right_sample_index": int(k),
            "stencil_center_indices": [int(k - 1), int(k)],
            "n_gained": int(np.count_nonzero((mask[k] != 0) & (mask[k - 1] == 0))),
            "n_lost": int(np.count_nonzero((mask[k - 1] != 0) & (mask[k] == 0))),
        } for k in idx]

    primary_changes = transitions(S)
    robust_changes = transitions(S5)
    primary_binding_changes = transitions(B)
    robust_binding_changes = transitions(B5)
    assert len(primary_changes) == 1 and primary_changes[0]["stencil_center_indices"] == [114, 115]
    assert len(robust_changes) == 3
    assert int(ev.sum()) == 2 and int(ev5.sum()) == 6
    # Check full masks, not only cardinalities: a same-size exchange of
    # bound reactions would still count as a binding-mask transition.
    assert not primary_binding_changes
    assert not robust_binding_changes
    assert int(B.sum(axis=1).min()) == int(B.sum(axis=1).max()) == 2
    assert int(B5.sum(axis=1).min()) == int(B5.sum(axis=1).max()) == 2
    assert int(summary["n_events"]) == int(ev.sum())
    assert int(summary["n_events_material"]) == 0
    assert abs(d2_total - float(summary["D2_total"])) < 1e-20
    assert abs(d2_event_mass - float(summary["D2_mass_on_events"])) < 1e-12

    out = {
        "status": "PASS iJO1366 glucose event/support row alignment",
        "n_samples": n,
        "primary_threshold": 1e-6,
        "primary_support_cardinality_range": [int(S.sum(axis=1).min()), int(S.sum(axis=1).max())],
        "primary_support_transitions": primary_changes,
        "primary_event_stencil_labels": np.flatnonzero(csv_event).tolist(),
        "primary_event_label_count": int(ev.sum()),
        "primary_binding_mask_transition_count": len(primary_binding_changes),
        "primary_binding_mask_cardinality_range": [int(B.sum(axis=1).min()), int(B.sum(axis=1).max())],
        "primary_stencils_meeting_1e-5_materiality_check": int(summary["n_events_material"]),
        "materiality_check_definition": (
            "M1 flags a support/bound event stencil as material only if a reaction changed in the two-step mask comparison "
            "has |flux| >= 1e-5 at any of the three samples in that centered stencil."
        ),
        "primary_total_unscaled_sampled_D2": d2_total,
        "primary_D2_mass_fraction_at_event_stencils": d2_event_mass,
        "event_stencil_D2_max_abs_alignment_error": d2_max_abs_error,
        "robust_threshold": 1e-5,
        "robust_support_transitions": robust_changes,
        "robust_binding_mask_transition_count": len(robust_binding_changes),
        "robust_binding_mask_cardinality_range": [int(B5.sum(axis=1).min()), int(B5.sum(axis=1).max())],
        "robust_event_stencil_label_count": int(ev5.sum()),
        "interpretation": (
            "At 1e-6, one thresholded nonzero-flux-support transition is encoded by two adjacent centered-stencil labels. "
            "These are not two independent environmental events, a certificate of a basis/chamber crossing, or path corners. "
            "The sampled input path is a straight glucose-bound sweep; the tiny second-difference signal remains numerical and threshold scoped."
        ),
        "limits": "Alignment verifies the deposited event labels against support masks and second differences only; it does not re-solve the LP or certify a unique chamber on the full parameter interval.",
    }
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))
    print(f"WROTE {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
