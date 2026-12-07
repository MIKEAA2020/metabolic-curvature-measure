# Mathematical proof audit — companion v46

**Date:** 2026-12-07
**Scope:** Targeted review of the v46 global selector certificate and representative load-bearing proof families in `companion_categorical_v46.tex` and its included bridges. This is not a line-by-line verification of every result in the manuscript, and it is not a proof-assistant formalization.

## Executive verdict

- **v46 global-sign certificate: PASS on replay.** The exact-rational verifier completed successfully for the stated iML1515 `zwf--gnd` case, intervention depth, and tolerances.
- **Representative analytic and finite-category proofs reviewed: no blocking algebraic or logical defect found** under their stated hypotheses. They remain conditional results; they do not prove the application-specific identifications that the manuscript itself leaves open.
- **Higher-categorical construction: expanded hand proof.** The general selected-feedback theorem's coherence argument has now been expanded with explicit multi-stage composites, descent through residual equivalences, block-cut identities, associativity and unit coherence. This remains a hand proof using standard $\infty$-categorical product/composition coherence, not a formalization.
- The manuscript's historical and model-specific numerical findings are not thereby independently validated as biological claims.

## Proof-status classification

| Status | What the audit supports | What it does not support |
|---|---|---|
| **Hand arguments, spot-checked** | The exact dual-gap and finite-complementarity arguments; the local connection/curvature calculations; the Bregman--Noether implication; representative Set-optic/RAF proofs; and the displayed Brownian/Zeno expansions are internally consistent under their stated assumptions. | A formal proof check of every theorem or every cited external result. |
| **Computational certificate, replayed** | The v46 exact-rational selector-sign result for the pinned case and declared tolerances (details below). | Independent implementation, empirical validity of the model, the wider first-stage tolerance, or trajectory tracking. |
| **Conditional theorem / transfer** | Banach fixed-point, local endpoint-sign, pathwise-margin, and optic-composition conclusions follow when their explicit completeness, contraction, regularity, margin, interface, and closure hypotheses hold. | That those hypotheses have been verified for the seven proposed semantic domains, archived biological data, or a physical controller. |
| **Open or not independently verified here** | The text itself leaves the \(10^{-5}\) first-stage class and application-specific global tracking unresolved; the seven semantic optics and a general stratified descent are not constructed. The expanded higher-feedback argument is not formalized and still uses standard higher-categorical coherence results. | This targeted audit does not settle the remaining unreviewed proofs or independently replay every other certificate. In particular, the separate tighter exact-first-stage-face bound and the local tracking transfer in `optimal_face_connection.tex` were not separately replayed. |

## 1. v46 global selector sign certificate

The claim in `global_selector_sign_bridge.tex` (`result:global-sign-v46`) is that, for the pinned iML1515 `zwf--gnd` case at \(\varepsilon=1/8\), all feasible pairs for each order \(\omega\in\{\mathrm F,\mathrm R\}\) satisfying \(\|x_\omega-a_\omega\|_1\le d_{1,\omega}^*+10^{-6}\) and \(\|y_\omega-x_\omega\|_1\le d_{2,\omega}^*(x_\omega)+10^{-5}\) obey

\[
\Delta_{\rm biomass}\le -\frac{4137073611}{10^{15}}=-0.000004137073611<0.
\]

I replayed `verify_near6b_face_sign_new_duals.py` using temporary copies of the tracked `selector_gap_work/` and `companion_v41/` inputs. The scripts hard-code `/home/user/selector_gap_work` and `/home/user/companion_v41`; temporary symlinks were used to satisfy those paths, so the tracked worktree outputs were not overwritten. The run exited successfully and reported:

- exact verification of the binary branch coverage: **11 splits, 13 leaves, 12 surviving boxes and one rational row-contradiction prune**;
- component verification for **seven forward** and **five reverse** surviving boxes;
- maximum forward contribution: \(34869424987367/40000000000000\);
- maximum negative reverse contribution: \(-435869880878893/500000000000000\);
- exact combined upper bound: \(-4137073611/10^{15}\), followed by `PASS` for the stated sign claim.

The verifier rechecks the exact first-stage primal–dual certificates through its nested replay and performs the branch and readout arithmetic with rational numbers and outward rounding. The floating-point LP multipliers are suggestions; the checked bound uses rational residual corrections. This is strong, executable certificate evidence, but **not** proof-assistant verification or a wholly independent reimplementation: the replay uses the released model parsers, certificates and prerequisite verification code. The conclusion remains limited to the declared model, pair, depth and tolerances; the wider \(10^{-5}\) first-stage class and global tracking are not proved.

**Tolerance wording clarified in this revision:** the computational-result paragraph now defines the order-specific first-stage optimum $d_{1,\omega}^*$ and conditional joint-stage optimum $d_{2,\omega}^*(x_\omega)$, then states the quantified inequalities explicitly. This makes the anchor dependence of the second-stage optimum unambiguous.

## 2. Other proof families reviewed

| Area | Result(s) checked | Audit assessment |
|---|---|---|
| Sequential L1 selection | `thm:selection-complete-v33`; `prop:tangent-sequential-v27`; `lem:dual-face-v43` | The finite-complementarity argument uses the stated closed-polyhedron and attained-LP hypotheses correctly. The dual-gap identity and coordinate bounds follow algebraically. The tangent-history proof's boundedness argument is valid for the finite number of stages; it does not certify the archived floating-point active sets. |
| Local geometry | `thm:2cat-gluing`; `thm:stratified-holonomy`; `thm:matched-stratified-scaling`; `thm:nonabelian-wall-coefficient`; `prop:kkt`; `prop:constraint-tangent-curvature`; `thm:smallloop` | The gauge-convention and order-of-transport calculations are internally consistent in the stated local settings. The KKT lift is the standard constrained Fisher-norm minimizer under full row rank. The small-loop result is an endpoint expansion on one smooth stratum; the separate pathwise bound is correctly stated with additional hypotheses. No global stratified descent or biological connection follows. |
| Bregman/Noether | `prop:noether`; `cor:affine-bregman` | The variational-symmetry hypotheses imply the stated momentum conservation. The affine Bregman/Hessian equivalence follows from the Bregman identity and vanishing Hessian on the convex domain. It does not identify an application dynamics. |
| Set optics and RAFs | `thm:optic-set-normal-form`; `thm:filtered-colimits-optic`; `thm:raf-powerset-adapter`; `thm:maxraf-terminal` | The normal-form reduction, adapter-diagram colimit factorization, RAF-union argument and finite deflationary fixed-point iteration are sound under the stated Set/finite-network assumptions. The paper appropriately excludes arbitrary residual-dependent diagrams from its colimit theorem. |
| Quantum/RAF interface | `thm:raf-quantum-exact-interface`; `thm:raf-quantum-basin-contraction`; `thm:channel-dobrushin-interface`; `thm:raf-quantum-global-limit` | The Gram-matrix channel form, deterministic-event pullback, basin reset and trace-distance coefficient arguments check out for an exact deterministic event interface. They are not claims about arbitrary CPTP models or the proposed semantic chain. |
| Stochastic/Zeno calculations | `lem:ito-expand`; `thm:levy-3half`; `prop:brownian-chord-closure`; `prop:zeno-higher-rank-loss` | The variance terms, crossover, chord correction and telescoping repeated-projection loss are consistent with the stated Itô/Stratonovich and fixed-total-time conventions. The noise ansatz and physical interpretation remain modeling assumptions. |

## 3. Rigor and scope findings

1. **Higher-feedback coherence expanded in this revision.** The proof of `thm:general-selected-higher-feedback` now specifies the ordered $n$-stage forward and backward composites, the recursive selected residual, and transport under residual equivalences. It explains descent to homotopy-sum mapping spaces, gives the block-cut identity and the three-stage selector as a concrete associativity check, and explicitly forms the associated Segal space from the hom-quiver and its $n$-ary composition maps. The higher associativity and unit coherences are identified with the canonical product and composition coherences in $\mathcal C$. This closes the exposition gap identified in the earlier audit; the argument remains a hand proof, not a formalization. The fixed-object descent theorem (`thm:global-feedback-cech-descent`) is separate and relies on the standard realization result for associative algebras in quivers; its fixed-object and colimit-preservation hypotheses should remain prominent.
2. **Certificate reproducibility is path-sensitive.** `REPRODUCE_V46.md` accurately notes that the verifier expects absolute paths. A clean checkout at another location needs path edits or equivalent links before the documented commands run. No TeX engine was available in this environment, so the current edited source was not rebuilt; the older PDF is not evidence about those edits.
3. **Computational certification is not empirical validation.** The exact v46 sign proof certifies a static optimization statement for its pinned inputs. It does not establish physiological kinetics, an identified controller, or a global tracking result. The manuscript generally states this distinction correctly.

## Bottom line

I found no counterexample or blocking proof error in the v46 exact sign certificate or the representative analytic/Set-level proofs listed above. The v46 certificate passes an exact-rational replay. The expanded selected higher-feedback proof now makes its composition and coherence mechanism explicit at the level of a hand proof; it has not been machine-formalized. The principal remaining communication item is to state the objective-gap inequalities explicitly. A full certification would require line-by-line checking of the remaining theorem proofs and separate provenance audits for computational claims.
