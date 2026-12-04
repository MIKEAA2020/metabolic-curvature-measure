# v23 — constructive joint-audit integration

## Purpose and status

This is a new manuscript version built from the restored v22, not a replacement for v21 or v22. It uses the earlier v21 audits and the v22 Hy4, Hydrogen, GPT, second GPT, DeepSeek and DeepSeek bird's-eye inputs together. It preserves the broad theory and adds specific bridges instead of implementing an obstruction-only rewrite. This is a **substantive integration checkpoint**, not a claim that every theorem, audit section, historical dataset or supplement has been independently re-proved.

## What was built

1. **Typed transport spine.** The Introduction and new subsection `sec:maintained-transport-bridge` connect selected transport, a declared readout and margins without identifying policy, RAF, optic and quantum objects. Existing exact dephased classical–quantum and optic-section comparisons are explicitly linked.
2. **Maintained transport and signed response.** `prop:maintained-readout-v23` proves restriction of a connection to an embedded submanifold under tangency and submersion, curvature tangency, and a readout response from a declared loop expansion. It distinguishes the model's signed response from uncontrolled experimental nuisance.
3. **Quantified comparison and fixed-point transfer.** `prop:response-comparison-v23` gives `2δ_h+Lδ_T` for endpoint response error and an `o(area)` criterion for transferring an infinitesimal coefficient. Exact semiconjugacy transfers fixed points; an approximate defect and contraction yield the ε/(1−L) estimate. These are specific conditional bridges, not merely diagrams.
4. **Constructive Fisher-boundary theorem.** `prop:fisher-boundary-v23` derives the Fisher distance, unique-face response formula, conditional asymptotics, orientation dependence, and one-sided derivative at ties. It preserves arbitrary margin choices while supplying the geometry-selected option suggested by DeepSeek.
5. **Nonzero readout in the manuscript's actual Fisher lift.** `ex:fisher-readout-v23` computes a nonzero transverse policy-coordinate response (104/225) while the active-constraint margin is blind, and proves the relative boundary response tends to 8/3 along a selected path. This is an explicit mathematical realization, not a claim of metabolic validation.
6. **Real corrections without deleting results.** Corrected the full nonabelian matched-wall curvature term and retained its correct leading coefficient; reconciled switching-boundary wording; completed the state-channel counterexample's map D and identified its q tuples as deterministic maps; explicitly incorporated the proposed boundary span in SAVGS data.
7. **RAF enhancement.** Retained 16 RAFs/21 covers and added the separately checked stronger catalytic-startup result and seeded-startup contrast, distinguishing structural closure from dynamical maintenance.

## Evidence and verification

- `check_v23_bridges.py` symbolically verifies the selected Fisher bracket and 104/225 coefficient, numerically integrates four closed horizontal loops and observes convergence to that coefficient while preserving the active constraint, and checks sharpness of the response-error bound. Results: `check_v23_bridges_output.txt`. The first trial used an unnecessarily tight finite-step threshold; the corrected finer-loop check passes.
- `deepseek_fisher_boundary_check.py` derives the Fisher-minimal bracket and the 8/3 limit symbolically; saved output is alongside it.
- `hy4_dedicated_check.py` independently checks the wall formula and channel example exactly; saved output is alongside it.
- `hydrogen_raf_startup_adjudication.py` checks all 2047 nonempty subsets in the stated 11-reaction model; saved output is alongside it. This is exhaustive for that finite encoded model, not a general biological theorem.
- Three `pdflatex` passes completed. The final pass reports no undefined references/citations, multiply defined labels, or overfull-box warnings. Independent source scan: 403 unique labels, no duplicates, no missing standard references. The PDF is 133 pages. A clean typesetting result is not proof verification.
- Preserved v21 and v22 hashes were rechecked against the historical originals. The unchanged supplement is provided for continuity; it has not been comprehensively re-audited in this pass.

## Proposals not misrepresented as results

There is no claimed universal biological realization map, automatically defined viability kernel, universal 1/p divergence, empirical identification from orientation reversal without odd-nuisance controls, or unqualified nonabelian wall/reset theorem. Strictly convex selectors and controlled, blocked biological validation are promising next experiments but were not silently substituted for archived results. The second GPT master theorem is implemented as smaller proven modules, not as an unproved all-domain assertion. The bird's-eye paper-shortening and deletion recommendations were not adopted.

## Remaining work

The 97-section Hydrogen crosswalk deliberately leaves many claims not independently certified; higher descent/homotopy assumptions and the whole supplement need proportionate follow-up. Biological realization and validation remain open. The remote can receive further audits, so a later joint pass may refine this version. Source and PDF are `companion_categorical_v23.tex` and `companion_categorical_v23.pdf`; the separate unchanged illustrative supplement is also included.
