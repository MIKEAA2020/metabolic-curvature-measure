# v35: exact repairs and certified dynamical order transfer

## What is new

V34 proved feasibility using generic witnesses, but those witnesses intentionally erased the endpoint order difference. V35 constructs **24 rational, exactly feasible replacements** for the first- and joint-stage states on the twelve archived selected paths (two gene pairs × three depths × two orders). A separate exact verifier confirms the joint-stage replacements also satisfy both release sets, so each repaired release can be an identity. All five endpoints, including the initial rational reference, are within L1 distance 0.00005 of the corresponding stored binary64 endpoint; the largest exact distance is approximately 0.0000308966.

With the previously defined exact interpretation of the pinned model and intervention bounds, the verifier checks all 1,919 mass balances and all 2,719 relevant reaction bounds, using Python rational arithmetic and an AST-based gene-rule evaluator independent of the construction's DNF parser. Each repaired endpoint has biomass margin >0.36 over half the archived WT biomass; each changing-stage L2 displacement is <8. All six repaired forward-minus-reverse endpoint biomass differences are strictly negative. This is an exact feasibility and sign certificate for constructed nearby references, **not** proof that these references are sequential L1 optima.

## Certified endpoint sign transfer

For smoothstep interpolation over four equal stages, the last two repaired reference displacements are zero. For zero initial tracking error and disturbance, the prior contraction estimate gives the final tracking error `E4 ≤ J(K)(exp(-3K)d0 + exp(-2K)d1)`, with `J(K)=6∫₀¹exp(-K(1-s))s(1-s)ds`. At K=3, exact inequalities `exp(-3)<1/20` and `J(3)<5/18`, together with rational upper bounds on each L2 displacement, prove that the sum of forward/reverse errors is strictly smaller than each exact endpoint difference. The proof covers all K≥3 by monotonicity of the convolution kernel. At K≥34, the uniform speed bound (<12/T) and exact reference margin (>0.36) additionally prove positive biomass margin at every time. Existence and uniqueness follow from the earlier exact moving-polyhedron theorem.

| Pair | ε | Repaired difference (rounded) | Certified upper bound on combined K=3 endpoint errors (rounded upward) |
|---|---:|---:|---:|
| sdhD–nuoG | 1/8 | −0.010125515 | 0.007318583 |
| sdhD–nuoG | 1/16 | −0.005072912 | 0.003658763 |
| sdhD–nuoG | 1/32 | −0.002552950 | 0.001828829 |
| zwf–gnd | 1/8 | −0.001541967 | 0.000696449 |
| zwf–gnd | 1/16 | −0.000769086 | 0.000348231 |
| zwf–gnd | 1/32 | −0.000384520 | 0.000174119 |

Strict comparisons are performed on rational values; these rounded numbers are for reading only. `selected_repair/verified_selected_summary.json` records exact rational differences and bounds.

## Boundaries

- This does not certify L1 optimality, near-optimality, tie-invariant signs, or the exact feasibility of the original floating-point endpoints.
- It proves sign transfer for an ideal normal-cone controller tracking these **particular repaired paths**. It does not measure biological rates or establish biological causation.
- JSON coefficients and bounds are interpreted as exact decimal rationals, archived binary64 WT values as exact binary rationals, and intervention scaling as exact arithmetic. This can differ in the last bits from historical floating-point multiplication. No silent substitution of the repaired WT into the old intervention rule is made.
- Searches use floating-point LP within exact nullspaces; verification separately checks supplied rational witnesses without relying on solver status. These are computer-assisted finite checks, not external peer review.

## Reproduction, integration and checks

`python3 exact_reference/verify_wt_exact.py` and `python3 selected_repair/verify_selected_exact.py` rerun the exact verifiers. `selected_repair/search_repair.py` constructs candidate vectors; `repair_candidates.json` contains them, and the selected NPZ input SHA-256 is pinned in the verifier and summary. Main source integrates the result in the abstract, contribution and plan, the main body, conclusion and future work. Main PDF built with BibTeX and repeated pdflatex passes to 152 pages; the supplement built to 16 pages. The final log reported no undefined references/citations, duplicate labels or overfull boxes. A heuristic scan found 449 labels and 628 references, no missing refs, wrong ref types, missing figures/citations or detected theorem-like blocks without immediate proofs.

To maintain workspace headroom, older v32 local duplicates (the manuscript PDF, two figures, and a model JSON) were removed only after their GitHub checkpoint copies were freshly downloaded and SHA-256 matched. Exact paths, checksums and immutable restore URLs are recorded in `selected_repair/HEADROOM_V35_CLEANUP.json`. V33 and v34 PDFs and source checkpoints remain locally.
