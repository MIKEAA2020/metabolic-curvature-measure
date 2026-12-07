# Mathematical proof audit — v46 source with selector certificates and higher-geometric extensions

**Date:** 2026-12-07
**Scope:** Targeted review of the v46–v48 global selector certificates, representative load-bearing proof families, the common-frame multiwall holonomy/margin argument, and the new general monoidal homotopy-coend optic construction in `companion_categorical_v46.tex` and its included bridges. This is not a line-by-line verification of every result in the manuscript, and it is not a proof-assistant formalization.

## Executive verdict

- **v46 global-sign certificate: PASS on replay.** The exact-rational verifier completed successfully for the stated iML1515 `zwf--gnd` case, intervention depth, and narrower tolerances.
- **v47 direct-endpoint certificate: PASS on exact-rational replay.** The former $10^{-5}$ first-stage gap is closed for the same pinned case, with both gaps at $10^{-5}$.
- **v48 joint-tolerance extension: PASS on exact-rational replay.** Keeping the first-stage gap at $10^{-5}$, the conditional joint-stage tolerance is widened to $10^{-2}$ and the sign remains strict.
- **Representative analytic and finite-category proofs reviewed: no blocking algebraic or logical defect found** under their stated hypotheses. They remain conditional results; they do not prove the application-specific identifications that the manuscript itself leaves open.
- **New common-frame multiwall result: hand-checked under its hypotheses.** The explicit holonomy constant follows from weak Stokes plus the ordered-integral remainder; the margin corollary is conditional on a smooth associated action and verified derivative/variation bounds. This does not establish incidence-coherent global descent.
- **General monoidal homotopy-coend optic category: hand-checked.** Composition descends through residual coends by naturality and inherits all coherences from the monoidal $\infty$-category. This constructs the optic target, not a noncartesian selected-feedback comparison or the seven semantic interfaces.
- **Higher-categorical construction: expanded hand proof.** The general selected-feedback theorem's coherence argument has now been expanded with explicit multi-stage composites, descent through residual equivalences, block-cut identities, associativity and unit coherence. This remains a hand proof using standard $\infty$-categorical product/composition coherence, not a formalization.
- The manuscript's historical and model-specific numerical findings are not thereby independently validated as biological claims.

## Proof-status classification

| Status | What the audit supports | What it does not support |
|---|---|---|
| **Hand arguments, spot-checked** | The exact dual-gap and finite-complementarity arguments; the local connection/curvature calculations; the new common-frame multiwall estimate and margin corollary under their explicit hypotheses; the general monoidal homotopy-coend optic construction; the Bregman--Noether implication; representative Set-optic/RAF proofs; and the displayed Brownian/Zeno expansions are internally consistent under their stated assumptions. | A formal proof check of every theorem or every cited external result. |
| **Computational certificate, replayed** | The v46 result and v47–v48 exact-rational direct-endpoint sign results for the pinned case and their declared tolerances (details below). | A proof-assistant formalization, a wholly independent reimplementation, empirical validity of the model, or global trajectory tracking. |
| **Conditional theorem / transfer** | Banach fixed-point, local endpoint-sign, pathwise-margin, and optic-composition conclusions follow when their explicit completeness, contraction, regularity, margin, interface, and closure hypotheses hold. | That those hypotheses have been verified for the seven proposed semantic domains, archived biological data, or a physical controller. |
| **Open or not independently verified here** | The v47–v48 selector-sign results are proved for the pinned case and stated tolerances; application-specific global tracking remains unresolved. The seven semantic optics and a general stratified descent are not constructed. The expanded higher-feedback argument is not formalized and still uses standard higher-categorical coherence results. | This targeted audit does not settle the remaining unreviewed proofs or independently replay every other certificate. In particular, the separate tighter exact-first-stage-face bound and the local tracking transfer in `optimal_face_connection.tex` were not separately replayed. |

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

The verifier rechecks the exact first-stage primal–dual certificates through its nested replay and performs the branch and readout arithmetic with rational numbers and outward rounding. The floating-point LP multipliers are suggestions; the checked bound uses rational residual corrections. This is strong, executable certificate evidence, but **not** proof-assistant verification or a wholly independent reimplementation: the replay uses the released model parsers, certificates and prerequisite verification code. The conclusion remains limited to the declared model, pair and depth; the wider $10^{-5}$ first-stage class is now proved by v47 below, while global tracking is not proved.

**Tolerance wording clarified in this revision:** the computational-result paragraph now defines the order-specific first-stage optimum $d_{1,\omega}^*$ and conditional joint-stage optimum $d_{2,\omega}^*(x_\omega)$, then states the quantified inequalities explicitly. This makes the anchor dependence of the second-stage optimum unambiguous.

## 1b. v47 direct endpoint certificate

The new claim is `result:global-sign-v47` in `direct_endpoint_sign_v47.tex`: for the same pinned iML1515 `zwf--gnd` case at \(\varepsilon=1/8\), every exactly feasible first-stage choice within \(10^{-5}\) of its order-specific L1 optimum and every conditional joint-stage choice within \(10^{-5}\) of its anchor-dependent L1 optimum satisfy

\[
\Delta_{\rm biomass}\le-\frac{457787154037}{500000000000000}=-0.000915574308074<0.
\]

I ran `OPENBLAS_NUM_THREADS=1 python3 selector_gap_work/verify_direct_selector_lp.py`; it completed successfully. The replay checked the exact first-stage witness and dual lower bounds, all 34 forward and 30 reverse rational joint competitors, the root interval-propagation trace, the complete 16-leaf branch cover, and the leaf boxes. It then rebuilt the direct endpoint LP rows exactly and used one multiplier vector per order (proposed at forward leaf 4 and reverse leaf 7) across all leaves. The exact component maxima are \(43586928788797/50000000000000\) forward and \(-436327075042007/500000000000000\) for the reverse signed biomass, whose sum is the stated negative bound.

The substantive change is to keep the joint endpoint \(y\) as an LP variable rather than replacing its biomass by a fixed global range-dual readout. The LP bounds \(\|y-x\|_1\) by a common variable \(s+10^{-5}\), with \(s\) constrained below exact-feasible competitor distances using secant and triangle upper bounds. Every admissible selector embeds in this relaxation by taking \(s=d_2^*(x)\). The verifier treats solver multipliers only as exact binary-rational suggestions, clips inequality multipliers to nonnegative values, reconstructs all rational coefficients, and applies finite-box residual correction with upward rounding to \(10^{-15}\). Thus solver optimality is not assumed.

This is an exact executable certificate using the repository's model parser and prerequisite interval verifiers, not a proof-assistant formalization or a wholly independent reimplementation. The result remains limited to this model, pair, depth and tolerances; global trajectory tracking and biological validation remain unproved. No TeX engine was available, so the manuscript PDF was not rebuilt after adding the source section.

## 1c. v48 enlarged conditional joint-stage tolerance

The v48 claim is `result:global-joint-tolerance-v48` in `joint_tolerance_sign_v48.tex`. It holds the first-stage tolerance fixed at $10^{-5}$ and increases the conditional joint-stage tolerance to $10^{-2}$, a factor of 1,000 wider than v47. The exact global bound is

\[
\Delta_{\rm biomass}\le-\frac{358296402177}{10^{15}}=-0.000358296402177<0.
\]

I ran `OPENBLAS_NUM_THREADS=1 python3 selector_gap_work/verify_direct_selector_lp.py --joint-stage-tolerance 1/100 --output verified_direct_selector_lp_joint_1e-2.json`; the exact rational replay passed. It repeated the propagation and branch-cover checks, verified all 34 forward and 30 reverse joint competitors, and evaluated the saved order-specific dual suggestions against the enlarged joint-stage RHS on all 16 leaves. The certified forward component maximum is `872041425751853/1000000000000000`; the reverse signed maximum is `-87239972215403/100000000000000`; their sum is the bound above. The JSON summary is `selector_gap_work/verified_direct_selector_lp_joint_1e-2.json`.

This uses the v47 first-stage cover, so it proves no larger first-stage tolerance. It remains an executable static certificate, not a biological or tracking validation. The v48 manuscript PDF was not built because no TeX engine is available.

## 2. Other proof families reviewed

| Area | Result(s) checked | Audit assessment |
|---|---|---|
| Sequential L1 selection | `thm:selection-complete-v33`; `prop:tangent-sequential-v27`; `lem:dual-face-v43` | The finite-complementarity argument uses the stated closed-polyhedron and attained-LP hypotheses correctly. The dual-gap identity and coordinate bounds follow algebraically. The tangent-history proof's boundedness argument is valid for the finite number of stages; it does not certify the archived floating-point active sets. |
| Local geometry | `thm:2cat-gluing`; `thm:stratified-holonomy`; `thm:matched-stratified-scaling`; `prop:tangential-stokes-finite`; `thm:common-frame-multiwall`; `cor:multiwall-margin`; `conj:incidence-common-frame`; `thm:nonabelian-wall-coefficient`; `prop:kkt`; `prop:constraint-tangent-curvature`; `thm:smallloop` | The gauge-convention and order-of-transport calculations are internally consistent in the stated local settings. The KKT lift is the standard constrained Fisher-norm minimizer under full row rank. The original small-loop result remains an endpoint expansion on one smooth stratum, with a separate pathwise bound under added hypotheses. The new finite-cell proposition derives weak Stokes by cancellation of internal-face terms under tangential matching. The common-frame estimate then bounds the first Dyson term by Stokes and the ordered-integral remainder by submultiplicativity; its margin corollary follows from smooth group action, horizontal-derivative bounds, and auxiliary variation. Both new results are conditional on the explicitly stated common-frame and regularity hypotheses; they do not prove the incidence-coherent descent conjecture or a biological connection. |
| Bregman/Noether | `prop:noether`; `cor:affine-bregman` | The variational-symmetry hypotheses imply the stated momentum conservation. The affine Bregman/Hessian equivalence follows from the Bregman identity and vanishing Hessian on the convex domain. It does not identify an application dynamics. |
| Set optics and RAFs | `thm:optic-set-normal-form`; `thm:filtered-colimits-optic`; `thm:raf-powerset-adapter`; `thm:maxraf-terminal` | The normal-form reduction, adapter-diagram colimit factorization, RAF-union argument and finite deflationary fixed-point iteration are sound under the stated Set/finite-network assumptions. The paper appropriately excludes arbitrary residual-dependent diagrams from its colimit theorem. |
| Higher optics and feedback | `thm:monoidal-homotopy-optics`; `thm:higher-cartesian-coend-normal`; `thm:general-selected-higher-feedback`; `thm:global-feedback-cech-descent` | The new monoidal optic category is constructed by a full-residual homotopy coend; composition is natural in both residuals, and higher associativity follows from monoidal coherence. The selected-feedback comparison is proved only for cartesian bases. Neither result constructs the seven semantic interfaces; these are hand proofs, not formalized or independently reviewed. |
| Quantum/RAF interface | `thm:raf-quantum-exact-interface`; `thm:raf-quantum-basin-contraction`; `thm:channel-dobrushin-interface`; `thm:raf-quantum-global-limit` | The Gram-matrix channel form, deterministic-event pullback, basin reset and trace-distance coefficient arguments check out for an exact deterministic event interface. They are not claims about arbitrary CPTP models or the proposed semantic chain. |
| Stochastic/Zeno calculations | `lem:ito-expand`; `thm:levy-3half`; `prop:brownian-chord-closure`; `prop:zeno-higher-rank-loss` | The variance terms, crossover, chord correction and telescoping repeated-projection loss are consistent with the stated Itô/Stratonovich and fixed-total-time conventions. The noise ansatz and physical interpretation remain modeling assumptions. |

### 2b. Quantitative common-frame multiwall extension

The added `prop:tangential-stokes-finite` proves weak Stokes for finite regular cell decompositions in a supplied common frame by cancellation of internal-face terms; it does not construct that frame from incidence data. The added `thm:common-frame-multiwall` is a quantitative conditional extension, not a proof of stratified descent. In its chosen common frame, weak Stokes bounds the first ordered-integral term by `M_1 A_Σ ε²`; the tail from order two is bounded by `e^q-1-q ≤ q²e^q/2` with `q ≤ M_0 L ε`. The constants in the displayed estimate follow directly. `cor:multiwall-margin` then uses local Lipschitz continuity of the associated action, integrates the horizontal and auxiliary derivative bounds along the lift, and uses gauge invariance to eliminate interface jumps. These arguments are hand-checked and not formalized or independently reviewed. The hypotheses `dA ∈ L∞` and weak Stokes are essential; a singular lower-stratum term can invalidate the quadratic holonomy estimate. `conj:incidence-common-frame` records the unresolved construction of those hypotheses from general coherent stratified data.

### 2c. General monoidal homotopy-coend optics

The new `thm:monoidal-homotopy-optics` defines mapping spaces by a homotopy coend over the full small monoidal $\infty$-category, not merely its maximal subgroupoid. For composable representatives $(R,f,g)$ and $(S,f',g')$, the stated forward composite has type $M\otimes(R\otimes S)\to M''$ after inserting $\alpha^{-1}$, and the backward composite has type $C''\to C\otimes(R\otimes S)$. I checked the coend dinaturality explicitly: an arrow $h:R\to R'$ identifies the pair at $R$ with forward map $f\circ(\mathrm{id}_M\otimes h)$ and backward map $g$ with the pair at $R'$ having forward map $f$ and backward map $(\mathrm{id}_C\otimes h)\circ g$; after composition these are identified by $h\otimes\mathrm{id}_S$. The corresponding second-input relation uses $\mathrm{id}_R\otimes k$ for $k:S\to S'$. Naturality of the associator supplies the required compatibility. Products with fixed spaces preserve colimits in spaces, so the two input coends combine into a coend over $(R,S)$. The right-unitor representative has the stated identity types; composing with it reduces to the original optic via the left/right unitors and their triangle coherence. The higher associativity and unit coherences are inherited from the full monoidal $\infty$-coherence data. I found no type or composition defect under the hypotheses. The vector-space example in the manuscript is a genuine noncartesian monoidal instance; it illustrates that the optic target exists without supplying the cartesian residual-selection normal form. No preservation of colimits by $\otimes$ in the base category is used. This is a targeted hand check, not a formalization or independent review, and it does not prove the semantic feedback comparison.

## 3. Rigor and scope findings

1. **Higher-feedback coherence expanded in this revision.** The proof of `thm:general-selected-higher-feedback` now specifies the ordered $n$-stage forward and backward composites, the recursive selected residual, and transport under residual equivalences. It explains descent to homotopy-sum mapping spaces, gives the block-cut identity and the three-stage selector as a concrete associativity check, and explicitly forms the associated Segal space from the hom-quiver and its $n$-ary composition maps. The higher associativity and unit coherences are identified with the canonical product and composition coherences in $\mathcal C$. This closes the exposition gap identified in the earlier audit; the argument remains a hand proof, not a formalization. The fixed-object descent theorem (`thm:global-feedback-cech-descent`) is separate and relies on the standard realization result for associative algebras in quivers; its fixed-object and colimit-preservation hypotheses should remain prominent.
2. **Certificate reproducibility is path-sensitive.** `REPRODUCE_V46.md` accurately notes that the verifier expects absolute paths. A clean checkout at another location needs path edits or equivalent links before the documented commands run. No TeX engine was available in this environment, so the current edited source was not rebuilt; the older PDF is not evidence about those edits.
3. **Computational certification is not empirical validation.** The exact v46–v48 sign proofs certify static optimization statements for their pinned inputs. They do not establish physiological kinetics, an identified controller, or a global tracking result. The manuscript generally states this distinction correctly.

## Bottom line

The v46–v48 exact selector-sign certificates pass their stated rational replays, including the $10^{-2}$ conditional joint-stage gap with the first-stage tolerance fixed at $10^{-5}$ for the pinned case. The representative analytic/Set-level arguments remain spot-checked, not fully audited. The general monoidal homotopy-coend optic construction and expanded selected higher-feedback proof are hand arguments and have not been machine-formalized. Global tracking, biological validity, the remaining unreviewed theorem proofs and separate provenance audits remain outside this targeted certificate review.
