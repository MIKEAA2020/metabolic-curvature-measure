# v37: a certified neighborhood of first-stage choices

## Advance

V36 established selection robustness only when the first-stage anchors were fixed. V37 gives an exact, nonzero neighborhood around **each** of those anchors. For each case, allow **any feasible first-stage point** within the stated L1 radius of its repaired anchor; it need not itself be an L1 minimizer. Then allow **any** joint-stage point within 10⁻⁵ of the exact joint-stage L1 optimum for that chosen anchor. All forward-minus-reverse final biomass differences remain strictly negative. Exact box containment makes subsequent exact L1 releases identities.

| Pair | ε | Certified first-anchor L1 radius, each order | Certified reference difference upper bound, rounded upward | Combined K=5 endpoint tracking-error upper bound, rounded upward |
|---|---:|---:|---:|---:|
| sdhD–nuoG | 1/8 | 0.008 | −0.0015642 | 0.0005334 |
| sdhD–nuoG | 1/16 | 0.004 | −0.0007893 | 0.0002679 |
| sdhD–nuoG | 1/32 | 0.0055 | −0.0003974 | 0.0001352 |
| zwf–gnd | 1/8 | 0.0012 | −0.0003013 | 0.0000717 |
| zwf–gnd | 1/16 | 0.0014 | −0.0001353 | 0.0000373 |
| zwf–gnd | 1/32 | 0.001 | −0.00008062 | 0.00001997 |

Thus radius **0.001** works uniformly, and the case-specific radii improve it where the certificates allow. The tolerance and radii are absolute model-flux L1 quantities. By L1 Lipschitz continuity and the previously certified first-stage gaps, every permitted first anchor is within 0.008006 of the first-stage optimum; this is an objective bound, not a claim that every optimizer lies in the ball.

## Dynamics and method

For four equal smoothstep stages, zero disturbance and zero initial error, the ideal constrained tracker retains the negative final sign for **K=kT≥5** for the whole stated anchor/joint-selection class. At **K≥95** it also retains positive biomass margin at all times. These are conservative sufficient conditions in a mathematical controller, not experimentally inferred kinetic parameters.

The new general lemma is direct: if `||a−a0||≤R`, a feasible competitor y0 has `U=||y0−a0||`, and y is δ-near-optimal for anchor a, then `||y−a0||≤U+δ+2R` and `||y−a||≤U+δ+R`. Apply the v36 exact dual certificates to the enlarged first sublevel; the dual upper bound increases by exactly `2ρR`. Rational arithmetic verifies all six strict comparisons, lower biomass margins, and the uniform tracking-error inequalities. No exact optimality of the repaired first anchors is assumed.

## Global first-stage exploration: unresolved, not hidden

The case-specific balls do **not** contain a proven complete first-stage optimal face. To explore that question, `sample_first_face.py` ran 16 random-objective first-stage face probes for each order of both pairs at ε=1/8, followed by joint-stage numerical biomass extrema: 64 samples total, with 10⁻⁸ joint objective allowance. Sampled forward/reverse biomass ranges did not overlap in these probes, but these are tolerance-based numerical samples, not a global result. The smaller companion sample explicitly recorded first-anchor L1 changes up to about 0.084 for sdhD–nuoG, larger than the current certified radii, illustrating why local robustness does not settle the full face.

`secant_global_bound.py` tested a rationally derived coordinate-secant outer-relaxation followed by a numerical LP. Its displayed approximate difference upper bounds were positive (for four tested pair/depth cases, roughly 0.192 to 19.79), so it **does not certify a global sign**. The LP outputs are not dual-certified; positive outer bounds also do not show that either sign is achievable. The primary bottleneck appears to be loose coordinatewise secants. Both exploratory scripts and results are retained rather than converted into claims.

## Reproduce and limitations

```
python3 global_selector_explore/verify_local_anchor_robustness.py
```

This invokes the v36 independent primal–dual verifier first, then checks the v37 strict inequalities with Python rational arithmetic. Full underlying inputs, compressed rational duals, repaired states and gene-rule verification are included. The checks apply to exact-decimal model coefficients and exact-binary WT controls with exact scaling; they do not certify the historic floating-point path, all first-stage selections, experimental biology or a physiological controller.

The main paper integrates the new lemma, certificate, table and tracking result into the abstract, contributions, plan, conclusion and open problems. Main and supplement built to 157 and 16 pages; final main log has no undefined references/citations, multiply-defined labels or overfull-box warnings. The heuristic source scan found 459 labels, 652 references, and no missing references, wrong reference types, missing bibliography entries/figures, or detected theorem-like blocks without immediate proof.

To maintain workspace headroom, the v34 PDF and 112 older duplicate data files were removed only after their immutable GitHub backups were freshly downloaded and SHA-256 matched; versioned sources and reports remain, and v35/v36 PDFs remain locally. Exact restore paths and hashes are recorded in `global_selector_explore/HEADROOM_V37_CLEANUP.json`.
