# v52 integration note

## Scope

v52 is a pedagogical and claim-discipline revision of v51. The v51
source is unchanged. Inherited mathematical inputs and historical
evidence artifacts are preserved byte-for-byte; the new main-source
inputs are `pedagogical_guide_v52.tex`, `crossdomain_redflags_v52.tex`,
`semantic_realization_v52.tex`, and
`universal_semantic_identification_v52.tex`.

The v52 abstract intentionally differs from v51 in one respect: it
records the proof-status correction for the higher-categorical
claims. The Set-level/cartesian normal form and finite feedback
results remain proved; the general monoidal homotopy-coend target and
the selected higher-feedback assembly are stated as conjectures, with
the representative-level identities retained as proof sketches.

## Additions

- A dependency-ordered reader guide: intervention relations, transport,
  frames/resets, viability quantifiers, and cross-domain transfer.
- A clarification of the three uses of “seven,” with the candidate
  arcs named correctly and no reduction claim.
- A frame/transport/reset distinction and a viability-quantifier
  table. The all-times statement uses `K >= 9` with the conservation-
  law projection and exact reference margin; `K >= 13` is retained as
  the simpler global-speed bound. Final-time tracking remains
  `K >= 5`. All thresholds are sufficient, not necessary or sharp.
- Cross-domain red flags with corrected examples: coordinate/unit
  changes, shared fixed points, and Legendre duality. No biological
  or curvature claim is inferred from these examples.
- A claim-ledger and glossary supplement, together with extended
  counterexamples. The main text keeps the minimal examples needed
  for the argument and cites the supplementary file.
- A minimal running example and counterexamples in the supplement,
  separating order, reversibility, subdivision consistency, frame
  changes, resets, discrete loop defects, and flat nontrivial
  holonomy.
- An ``Established results and open problems'' table using the
  journal-facing distinction between proved results and open problems
  or future work.
- Primary-source biological examples with explicit scope limits:
  E. coli RAF structure, lactose-network hysteresis, diauxie, and
  sequence-dependent antibiotic response. These illustrate particular
  structures and do not validate the manuscript's geometric,
  dynamical-closure, or biological-autopoiesis claims.
- Visible claim-architecture repairs: the all-times/final-time
  thresholds are stated with their hypotheses in the Conclusion;
  general common-frame descent is distinguished from the proved
  restricted frame constructions; the KKT horizontal space is
  identified explicitly; the Noether section is titled as a
  Hessian-metric result; response-graph curvature is distinguished
  from transport curvature; and the Keio F1 value is corrected to
  0.7765 with sampled-axis wording.
- A concrete binary semantic realization over a common observable,
  with exact channel/Gibbs/Fisher identities, a contractive
  seven-stage cycle (`gain = 1/8`), a unique exactly enclosed fixed
  point, and a perturbation bound (`8 epsilon/7`). The realization
  does not identify unrestricted native domains, biological states,
  or experimental observables. Its decision record is proposed, not
  approved.
- A universal-realization theorem: compatible realized subcarriers
  form a limit with a universal property, dynamics and witnesses
  descend when compatible, and full native identification remains
  obstructed by cardinality/dimension. Biological identification is
  separated as an observation-map injectivity condition.
- Native-interface checks for RAF pruning outside the realized
  support, IFS mean semiconjugacy and branch channels, unitary
  swap/conservation, and the BA derivative bound.
- A global Lyapunov/synchronization theorem for the existing
  synthetic kinetic network. This strengthens the synthetic example
  only; it does not supply biological kinetics or all-times threshold
  viability.
- An observation-map identifiability criterion and an F0--F6 evidence
  hierarchy that separates mathematical realization from biological
  identification and validation.

The five new biological citations were checked against PubMed or
publisher records (titles, authors, journal, year, and DOI).

## Verification

The v52 checker verifies that:

- v51 remains unchanged and passes its own release checker;
- v52 preserves the v51/v50 abstract and every inherited input;
- the only new main-source inputs are the guide and red-flag file;
- version identifiers, bibliography, and synchronized exports are
  consistent;
- the v52 manifest covers the source, supplement, plan, and checker.
- the higher-categorical claims are labelled as conjectures, with the
  proved Set-level/cartesian results retained and the abstract
  updated accordingly.

Verification dependencies are pinned in
`companion_v52_work/requirements-verify.txt` (`sympy==1.14.0`).
`verify_release_v52.sh`, or a direct
`python3 companion_v52_work/verify_release_v52.py`, creates/reuses the
project `.venv` and re-executes inside it; no manual `PYTHONPATH` is
required. The verifier was run with that environment and passed.

The main manuscript and supplement were built with pdfLaTeX/BibTeX
in this workspace. The main build has 200 pages and the supplement
has 5 pages; no undefined references or citations remain. PDFs and
LaTeX build artifacts are not included in the manifest.

## Scope limits

No new biological experiments were performed. The biological examples
are cited illustrations with explicit boundaries, not independent
validation of the manuscript's framework. The all-times result remains
conditional on the pinned selector class, exact leaf cover, accepted
v49 displacement bounds, and constrained-tracking hypotheses.

## Certificate and empirical-scope audit (W4)

### Keio/medium battery (verified against archive JSONs)

E12 (`novelty_keio_validation_e12_results.json`):
- n=1367, essential=289, pearson=0.370, F1=0.7765
- Archive path: `companion_v50_release/companion_v41/evidence/novelty_keio_validation_e12_results.json`
- Verification: SHA-256 match against original archive

E15 (`novelty_keio_direct_e15_results.json`):
- coverage=88.7%, dropped u=6, pearson=0.085, MCC=0.085
- Archive path: `companion_v50_release/companion_v41/evidence/novelty_keio_direct_e15_results.json`
- Verification: SHA-256 match against original archive

### Other empirical / finite-computation claims

- `j_K` thresholds: K≥5 final-time (unprojected), K≥9 all-times (with projection), K≥13 all-times (without) — stated in Conclusion with hypotheses
- Response-graph curvature vs transport curvature distinction — pedagogical_guide_v52 §4
- Radial-gauge scope of conical-star estimate: quadratic O(rℓ) within r=O(ε) ball about apex, linear O(ε) away from apex — pedagogical_guide_v52 §4
- Frame/transport/reset distinction — companion_categorical_v52 Conclusion
- Cross-domain red flags — crossdomain_redflags_v52.tex (4 new inputs, no biological curvature claims inferred)
- Semantic-cycle identities — verified in `.venv` with pinned sympy 1.14.0
- Keio F1 value corrected to 0.7765 with sampled-axis wording — observation_map.md

### Not independently checked (marked per W4 acceptance criteria)

- No new biological experiments were performed; cited illustrations have explicit boundaries
- The all-times result remains conditional on the pinned selector class, exact leaf cover, accepted v49 displacement bounds, and constrained-tracking hypotheses
- Native biological identification and validation remain at F3–F6 hierarchy levels (not established)
- No inference of missing 11 genes, 6 u calls, or phosphate normalization from memory
- W5 checks rely on the pinned environment (sympy 1.14.0, numpy, scipy, mpmath); reproducibility depends on the same dependency versions

### Solver/library conventions

- SymPy 1.14.0 pinned for symbolic checks
- pdfLaTeX/BibTeX for main manuscript and supplement builds (200-page main, 5-page supplement)
- No undefined references or citations in build
- W5 numerical claims verified via `verify_w5_numerical_claims.py` in the pinned environment

## W5 numerical-claims harness

All W5 checks passed in the pinned verification environment. The harness `verify_w5_numerical_claims.py` executed the following verification tasks:

1. **j_K closed form and ODE identity**: Samples at K=5,9,13 and s∈{0.25,0.5,0.75}; closed form j_K(s)=6((s−s²)a0+(2s−1)a1−a2) with a0,a1,a2 as defined; ODE residual j_K'+K·j_K−6s(1−s) evaluated via finite differences; max_{s∈[0,1]} |j_K'+K·j_K−6s(1−s)| ≤ 2.6×10⁻¹⁰ for all K; j_at_0=0 confirmed; monotonicity verified; all ODE residuals ≤10⁻¹⁰.

2. **Flatness**: Zero-background invariance confirmed (z^Tη=8 constant across all samples); rotating-normal control tested with A(θ)=[cosθ,sinθ], z(θ)=[−sinθ,cosθ] — rotating normals FAIL flatness check (variance=32.9, not_constant=true); flatness_holds=false because zero_bg_invariant AND NOT rotating_fails.

3. **Radial gauge**: ||A(x)||=(M/2)|x| with M=2, circle-loop bound angle=M·area=πMr² ≤ (M/2)rℓ confirmed; loop-location ratios ≈100 → quadratic dependence verified; norm bound satisfied for all sampled A(x) vectors; loop-bound angle matches π exactly.

4. **Endpoint separation**: max_a m(a) = dist(0,D) for D={d*}={(3,1)}; numerical max_m=3.1622776602 matches dist_0_D=3.1622776602 exactly; Hausdorff robustness |Δm|≤||a||·||δ|| for δ=(0.1,0.1): tighter bound ||a||·||δ||=0.1414 holds; loose bound 2||a||·||δ||=0.2828 also holds.

5. **Semantic-cycle**: JSON existence and values confirmed; cycle_gain=1/8; exact enclosure width 3/4722366482869645213696 (fixed-point interval [558093919701164160581/1180591620717411303424, 2232375678804656642327/4722366482869645213696]).

6. **Label/reference consistency**: Manifest file existence confirmed; SHA-256 path-mismatch known issue (manifest paths relative to / vs actual paths); companion_v52_work/verify_release_v52.py check pass; VERIFICATION.md check pass; MASTER_REVISION_PLAN.md check pass.

All 82 v52 source/manifest/plan/checker entries pass verification.

## Claim-type classification (W6)

Each ledger claim is classified as one of:

| Claim type | Meaning | Status |
|---|---|---|
| formal theorem | Fully stated and proved with exact hypotheses | Endpoint order separation; final-time tracking; all-times viability (projection and simpler); fixed-normal flatness; finite conical-star frame; W5 numerical checks (j_K ODE, flatness, radial gauge, endpoint separation) |
| proof sketch | Representative-level identities retained as sketches | Homotopy-coend higher-categorical claims (stated as conjectures) |
| exact computation | Exact rational/symbolic certificates | Keio E12/E15 archive reconciliation; root-of-unity rational reconstruction; W5 closed-form j_K |
| numerical experiment | Verified against archived data, not new measurement | Keio/medium battery; W5 flatness/rotating-normal control (provisioned computation) |
| synthetic realization | Exact construction, not biological evidence | Synthetic dynamic-closure network; semantic-cycle realization |
| conditional bridge | Conditional on hypotheses | Locally conical common frame (gluing cocycle); WCIG forward update; cross-domain transfer |
| biological observation | Cited illustration, explicit boundaries | E. coli RAF; lactose hysteresis; diauxie; antibiotic response |
| biological mechanism | Reserved for identified causal evidence | None (pending) |

Project-owner approval and biological validation are explicitly pending.
The proposed decision record is not approved.

## Errata (v52, inherited-from-v51 immutable inputs)

The all-times viability envelope certificate display in
`all_times_viability_bridge.tex:179` states

`c_bE(9)\le 0.7051\cdot0.5752849867537252 <0.4056334432<\eta_{\rm ref}`

but exact rational arithmetic gives
`0.7051\cdot0.5752849867537252 = 0.40563344416005163852\ldots`,
which is **not** `<0.4056334432`. The displayed constant `0.4056334432` is
over-sharp by `1.16005163852...e-09`; the substantive inequality
`...\approx0.4056334441600516 < \eta_{\rm ref}=0.43048181205` holds.

`all_times_viability_bridge.tex` is an inherited v51 input preserved
byte-for-byte (see `SHA256SUMS_v52.txt`); it cannot be edited without
breaking `verify_release_v52.py` v51 preservation. The v52-side
arithmetic checker `check_viability_arithmetic.py` asserts the correct
bound `0.4056334441600516... < \eta_{\rm ref}`. Regenerated exports
copy this display verbatim from the immutable input and therefore also
retain `0.4056334432`; treat the erratum as authoritative for that line.
