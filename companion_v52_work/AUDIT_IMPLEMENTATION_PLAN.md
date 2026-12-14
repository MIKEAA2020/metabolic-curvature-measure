# Consolidated audit implementation plan (v52)

## Scope and adjudication

This plan consolidates four review documents:

- `astra v52 proof review.txt`;
- `Opus_v52_proof_review.md`;
- the DeepSeek review in `v52 deepseek and opus audit.txt`;
- the Opus review in the same file.

The reviews agree on the strength of the local geometric core and on
the need to separate formal theorems, finite certificates, synthetic
realizations, and application inferences. They also contain a large
number of "not checkable" findings caused by reviewing only
`companion_categorical_v52.tex` without its 27 input files. Those are
review-package failures, not manuscript defects.

This plan does not change the manuscript. It defines the work needed
to make the next revision mathematically accurate and independently
reviewable.

## Adjudication of the reviews

### Accepted as correct and retained

The reviews independently support the following under their stated
hypotheses: the Fisher-minimal KKT lift; the small-loop endpoint
expansion; the endpoint/pathwise distinction; matched-wall clutching
and scaling; the multiwall Dyson estimate; the nonabelian wall
coefficient; the Hessian-metric Noether theorem; the Set coend normal
form; the finite RAF witness and union results; the RAF event-level
quantum interface; the normalized postselection estimate; the BA
posterior/history construction; the projected-Euler constants; and
the sequential-adjustment scaling. These should not be weakened or
rewritten as new results.

### Confirmed defects or proof gaps to repair

1. **Higher-categorical coherence.** The claims at
   `thm:monoidal-homotopy-optics`, `thm:higher-cartesian-coend-normal`
   (assembly), and `thm:general-selected-higher-feedback` assert
   coherences that are not constructed. Either supply an explicit
   model/rigidification, cite a construction, or downgrade them to
   proof sketches/conjectures and remove "proved" from the surrounding
   narrative.
2. **Feedback-Zeno convergence.** Add the uniform Euler estimate,
   positivity/closedness of the limiting density-matrix flow, and the
   fixed-time estimate yielding the claimed `O(tau)` fixed-point
   error. If these are not supplied, downgrade the theorem to a proof
   sketch.
3. **All-times status in the visible main text.** The main source
   must state the actual current result: sufficient `K >= 9` with the
   conservation-law projection and exact reference margin, the
   simpler `K >= 13` global-speed bound, and the separate final-time
   `K >= 5` theorem. It must not use the endpoint value `J(K)` as an
   interior bound, and it must not imply necessity or sharpness.
4. **Common-frame status in the visible main text.** Distinguish the
   proved restricted/local results (finite conical stars, controlled
   contractions, locally conical charts, gluing-cocycle criterion)
   from the still-open general incidence-coherent descent with
   `L^infinity` connection regularity and Stokes compatibility.
5. **Radial-gauge scope.** The bound `d_G(H,I) <= Mr ell/2` is
   quadratic only when the loop lies in a ball of radius
   `r = O(epsilon)` about the apex. Away from the apex it is `O(epsilon)`.
   State this explicitly wherever the conical-star estimate is used.
6. **Terminology and typing.**
   - Rename the Bregman--Hessian Noether result to a Hessian-metric
     Noether theorem; use "Hessian-dual velocity" for
     `nabla^2 phi(q) dot q`, not "dual coordinate".
   - State the constraint-manifold submersion and the horizontal
     space explicitly in the Fisher-minimal lift.
   - Distinguish general Ehresmann curvature, vector-bundle curvature
     after trivialization, and principal-connection curvature. Do not
     use `F = dA + A wedge A` without a principal/trivialized setting.
   - State the small-loop orientation and flow-composition convention.
   - State that the nonabelian wall coefficient transforms by
     conjugation under a frame change.
   - Clarify that the multiwall estimate's `dA` is the distributional
     exterior derivative and that its bound is not a full
     `F = dA + A wedge A` bound unless the nonlinear term is included.
7. **Local proof gaps.**
   - The idempotent-projection argument needs a connected
     neighbourhood.
   - `thm:composition` must use one category hypothesis consistently
     and distinguish strict coend associativity from associativity up
     to residual isomorphism on representatives.
   - `thm:explicit-feedback-zeno` must construct the flow on `D_P`
     before using it.
   - `thm:matched-stratified-scaling` must state that the base point
     lies on the wall and that wall-internal arcs use the common
     trace.
   - The filtered-colimit title must say "coherently
     adapter-presented diagrams"; the ``at scale'' titles and the
     tautological `prop:invlim` route must be narrowed.
8. **Empirical wording.**
   - E12 is model-relative and partly circular.
   - E15 is the only external Keio comparison and is weak; report
     the held-out MCC and specificity.
   - E16 is medium-dependent; do not claim invariance over ``every
     level of every axis'' when re-stratified cases are reclassified
     as regime switches.
   - Verify the F1 rounding, the six dropped `u` calls, and the
     11 E genes absent from the Table 6 strata against the archive.
   - Phosphate percentages must be described relative to the stated
     wild-type optimum and uptake convention.
   - If the archive cannot be checked, mark these claims
     not-checkable and remove strong wording rather than infer it.

### Context-missing findings that must not be treated as defects

The Opus/DeepSeek reviews correctly report that 27 inputs and 45
labels are absent from the single-file text they received. The
following are therefore not v52 defects:

- the v33--v52 metabolic certificate chain and K thresholds;
- the all-times bridge, fixed-normal flatness, conical-star and
  Whitney frame sections, order-observable geometry, semantic
  realization, pedagogical guide, and cross-domain red flags;
- the exact reference-margin and projection certificates;
- the native-interface and global-stability verifiers.

The required remedy is a self-contained review bundle and explicit
cross-references in the visible main text, not re-proving these
results or deleting them.

### False alarms to reject

The following review alarms were checked by the reviewers themselves
and rejected: the `{r1,r2}` RAF example; the projected-bridge
cross-term constant; the `prop:sufficient` self-map complaint; the
phosphate baseline mismatch; the MOMA ordering contradiction; the
engine bracket mismatch; and the BA-prior sectional-curvature
wording. Do not alter correct manuscript content in response to
them.

## Implementation workstreams

### W1. Self-contained review bundle (priority 0)

Create a review bundle containing:

- the flattened v52 standalone TeX with every input inlined;
- the compiled PDF;
- all figures, bibliography, and supplementary files;
- a label/reference report with no dangling references;
- a claim-to-source map from each theorem/result to its input file
  and, where applicable, certificate;
- a manifest of the bundle.

The bundle must be regenerated by the v52 export script and checked
by the release verifier. It is the required input for any future
independent review.

Acceptance: a reviewer can compile one self-contained source and
resolve every reference without the repository's input tree.

### W2. Claim architecture and visible consistency (priority 0)

Add a short claim-layer table to the main text and guide:

| Layer | Content | Permitted inference |
|---|---|---|
| Native construction | LP selector, Fisher connection, RAF pruning, CPTP channel, BA update, optic | Theorem only in the native category |
| Comparison map | Declared map with exact or bounded intertwining | Transfer only along the proved comparison |
| Interpretation | Biological, metabolic, or semantic reading | Requires independent observation/identification |

Update the Introduction, Conclusion, and Future directions so that:

- final-time `K >= 5`, all-times `K >= 9`, and the simpler `K >= 13`
  bound are distinguished with their hypotheses;
- the restricted conical-star/local-conical frame results are cited
  as proved, while general incidence-coherent descent remains open;
- the conservation-law projection, response-versus-transport
  curvature distinction, and independent-product versus
  jointly-realizable quantifier are visible in the main text;
- no application claim uses a native theorem without a comparison
  map.

Acceptance: no visible statement contradicts the input theorems or
uses a threshold/status that differs from the cited bridge.

### W3. Proof repairs and status downgrades (priority 1)

Implement the repairs listed under "Confirmed defects or proof gaps"
that are local to the v52 source. For each item:

1. state the exact missing hypothesis or proof step;
2. either add the proof/hypothesis or downgrade the environment to a
   proposition/proof sketch/conjecture;
3. update all narrative references to the theorem's status;
4. add a regression check where the statement is machine-checkable.

For the higher-categorical results, prefer a strict/rigidified
construction or an explicit citation to an established
one. If that is not available, mark the coherence assembly as a
conjecture and keep only the representative-level algebra as a
proposition.

For the Zeno result, supply the three estimates (uniform Euler,
closedness/positivity, fixed-time error) or downgrade the convergence
rate claim.

Acceptance: every theorem/proof-sketch/conjecture label matches the
actual proof, and no later section cites a downgraded result as
proved.

### W4. Certificate and empirical-scope audit (priority 1)

For every computational claim, record:

- exact input hash;
- solver and library versions;
- rationalization convention and error bound;
- branch/leaf coverage certificate;
- independent checker;
- theorem hypotheses in machine-readable form;
- conclusion scope and failure behavior;
- whether the certificate proves existence, uniqueness, optimality,
  feasibility, or only a numerical observation.

For the Keio/medium battery, inspect the archive and either verify
the numbers and wording or mark them not-checkable. Do not infer the
missing 11 genes, the six `u` calls, or the phosphate normalization
from memory.

Acceptance: every empirical or finite-computation sentence has an
archive path or is explicitly marked not independently checked.

### W5. Verification harness (priority 1)

Add reproducible checks for the externally reviewed numerical claims:

- `j_K(s)` by quadrature, closed form, and ODE, including maxima and
  the stage envelopes;
- the fixed-normal flatness loop and the rotating-normal control;
- the radial-gauge norm bound and the loop-location dependence;
- endpoint separation `max_a m(a) = dist(0,D)` and the Hausdorff
  robustness bound;
- the semantic-cycle identities, perturbation bound, and native
  interface checks already present;
- label/reference consistency and synchronized exports.

Run these checks in the pinned `.venv` and record their outputs in the
v52 verification artifacts. The scripts must not require network
access after the environment is provisioned.

Acceptance: the checks run from a clean full checkout with the pinned
environment, and the manifest covers them.

### W6. Documentation and release status (priority 2)

Update the integration audit and claim ledger to distinguish:

- formal theorem;
- proof sketch;
- exact computation;
- numerical experiment;
- synthetic realization;
- conditional bridge;
- biological observation;
- biological mechanism (reserved for identified causal evidence).

Keep project-owner approval and biological validation explicitly
pending. Do not mark the decision record approved.

## Non-goals

- No claim of full native-domain equivalence.
- No biological identification or causal autopoiesis claim.
- No approval of the proposed decision record.
- No overwrite of v51.
- No unsupported numerical or empirical assertions.

## Definition of done

1. A flattened, self-contained review bundle builds and has no
   dangling references.
2. Every audit finding is classified as fixed, already addressed in
   an input, false alarm, or not-checkable with archive dependency.
3. The main text and all inputs agree on K values, common-frame
   status, theorem strength, and claim scope.
4. Proof-gap repairs are implemented or the claims are downgraded.
5. The v52 verifier, export sync, and new numerical checks pass in
   the pinned environment.
6. The v51 package remains unchanged and valid.
