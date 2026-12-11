# v50 audit-integration report

## Scope and method

The v50 source and its supporting release artifacts were compared against
both v49 (the immediate predecessor) and v46 (the earlier audit baseline),
in addition to:

- the astra audit of v46;
- the completed v38 audit;
- the earlier v16/v21/v22 audit corpus and the repository's integrated
  reconciliation passes through pass 52;
- the work recorded in this session's v46 audit and v49 elevation.

The purpose is to incorporate every remaining valid point that can be
closed from the available mathematics and artifacts, while preserving
the stronger claims. Open semantic or empirical constructions are not
replaced by arbitrary stand-ins.

The v50 working tree has since received a focused repair pass: the
finite-depth tangent result is now stated as history-set equality, with
sign transfer conditional on a separate uniform tangent-readout bound;
the static balance polyhedron includes degradation and an explicit
admissible food-input set; the operational test requires an admissible
baseline input and kinetic realization, rather than inferring either
from static feasibility; and the ordinary code-length Bregman expression
is restricted to finite values. The checked-in PDFs predate these source
edits and have not been rebuilt in the current review environment; see
`ENVIRONMENT_V50.md` for the artifact/build distinction.

## Direct v46/v49/v50 content crosswalk

### Method and inventory

I compared each main TeX source together with every explicit `\input`,
checked the versioned bridge-file inventories, and reviewed the changed
source hunks and label-matched theorem-like blocks for substantive
replacement, not just line or heading counts. This is a semantic audit of
version-to-version changes; it is not a line-by-line re-verification of
all unchanged proofs.

| Main source | Physical lines | Explicit inputs | Combined labels | Distinct reference keys |
|---|---:|---:|---:|---:|
| v46 | 12,344 | 17 | 494 | 308 |
| v49 | 12,498 | 18 | 506 | 313 |
| v50 | 12,826 | 19 | 519 | 322 |

The structural-audit JSON reports 12,827 line records for v50 because its
parser splits on a literal newline and includes the terminal empty field; the table
uses physical source lines (`wc -l`).

All explicit inputs resolve. No label is lost in either transition; the
48 section/subsection/subsubsection heading instances are retained, with
one deliberate v50 rename from “Intervention-based autopoiesis closure
test” to “Intervention-based maintenance screen and causal contrast.”
The label-matched block review found no theorem, proposition, example, or
proof silently dropped: replacements were inspected for their changed
hypotheses and conclusions.

The included bridge-file crosswalk is also clean. From v46 to v49,
`exact_first_optima_bridge.tex` is the only changed shared bridge; v49
adds `global_selector_tracking_v49.tex`. V50 retains all v49 bridges and
adds `audit_closure_v50.tex`. From v49 to v50, the only other shared
source change is the supplement's accompanying-version line; its examples
and calculations are unchanged. Version-specific sources and PDFs remain
in their own folders, and the existing v46 build logs remain historical
records there. The v46 targeted manual proof audit and
historical reproduction notes remain available at
`companion_v46/MATHEMATICAL_PROOF_AUDIT.md` and
`companion_v46/REPRODUCE_V46.md` (with the v47/v48 notes nearby); they are
not silently promoted to a v50 proof audit or current build record. The
current reproduction commands are in `REPRODUCE_V50.md`.

### Semantic adjudication of the changes

| Transition | Material change | Disposition |
|---|---|---|
| v46 to v49 | Tightened the hypotheses for cubic small-loop remainders, viability-depth attainment/normalization, finite-node smoothing, and smooth code-length margins; defined an extended residual for infinite algorithmic distances. | Justified mathematical repairs; no theorem or proof was removed. |
| v46 to v49 | Added the kinetic-realization bridge, nonvacuous omega-limit qualification, explicit finite tangent radius, and exact v49 final-time tracking bridge. | New or strengthened results with narrower stated hypotheses; the tracking bridge is retained in v50. |
| v46 to v49 | Replaced “everywhere”/“closes” and biological-degeneracy language in historical benchmark passages with sampled in-silico and solver-vertex qualifications; required a selected vertex for the reported statistic and introduced uncertainty-aware labels. | Intentional evidence-scope corrections, not lost results. Unverified biological or all-level claims should not be restored. |
| v49 to v50 | Expanded the static balance LP to include degradation and admissible food inputs, and tied necessity to matching the kinetic model's constraint sets. | Clarifies the static/kinetic distinction; it does not assert application-specific feasibility. |
| v49 to v50 | Recast the old knockout/restoration endpoint rule as a finite-horizon descriptive screen, replacing arbitrary “return at any time” with a predeclared terminal endpoint. Added a target-specific sham/knockout/continued-knockout/restoration contrast, terminal deficit, sustained terminal window, and matched constant-input controls. | Deliberate causal-identification repair. The old screen's threshold/survival outputs remain distinct; older broad “autopoiesis” interpretations are not restored. |
| v49 to v50 | Corrected strict-threshold boundary handling and replaced an invalid two-endpoint shortcut for multi-count label statistics with exact assignment bounds and a checked common-envelope condition. | Justified mathematical correction; historical aggregates without intervals remain explicitly un-adjudicated. |
| v49 to v50 | Added the edge-detection lemma and certificate-quantifier, numerical-realization, pipeline-independence, and finite-depth handoff distinctions. | Adds precision to existing exact claims; it does not broaden them to other models, solver runs, or biology. |

One abstract-level qualification was omitted during v50 compression:
v49 explicitly said the maximal RAF fixed-point result allows the empty
set. That qualification remained in the theorem but was absent from the
v50 abstract. It has now been restored in the abstract; the release
checker counts 249 prose words, still below the 250-word cap. The broader
sentence “We distinguish proved results from conditional constructions”
was also shortened, but its meaning remains explicit in the abstract's
conditional/open clauses and throughout the main text, so it was not
reinserted verbatim.

The previous scalar endpoint illustration was replaced by a stronger
model-level witness for the paired estimand, plus counterexamples for an
already-returned oscillator and a redundant-route null. The supplement's
complementary example—recovery after a target-survival endpoint failure—
remains present. These are examples of distinct claims, not biological
observations. No other substantive omission from v46 or v49 was identified
in the changed source or included bridge files.

## Astra v46 audit: disposition of all 20 points

| # | Finding | v50 status |
|---|---|---|
| 1 | `C^2` lifts versus cubic remainder | Closed in v49 by explicit `C^3` hypotheses and a third-order proof; retained in v50. |
| 2 | Inherited `O(a^{3/2})` estimate | Closed with the same regularity repair; no weakening of the claimed order. |
| 3 | Undefined `V_max` and zero-length normalization | Closed in v49 by attainment/boundedness and positive-length hypotheses. |
| 4 | RAF residual outside Bregman domain | Closed in v49 with the extended squared code-length metric on `[0,+infty]`; v50 also removes the remaining stale formula in the RAF inclusion construction. |
| 5 | Static flux LP versus nonlinear dynamics | v50 now states the static balance polyhedron explicitly, including $-Dx$ and an admissible food-input polyhedron that excludes prohibited direct replacements. Necessity is limited to declared flux/input constraints matching the dynamics; every baseline input must be admissible and a kinetic realization is separately required. |
| 6 | Vacuous `omega`-limit persistence | Closed in v49 by a nonvacuous precompactness statement. |
| 7 | Certificate objects unavailable from main source | Closed for reproducibility by the standalone source, exact verifiers, and hash manifest; v50 adds explicit quantifier conventions. |
| 8 | Exact rational versus archived floating-point optima | Closed by explicit rational-reconstruction scope in the v49 bridge and v50 realization definition. |
| 9 | Tangent theorem versus depth `0.125` | The handoff certificate proves set-valued history equality only. A finite-depth sign transfers only with a separate uniform tangent-readout sign bound over the relevant forward/reverse history sets. The pinned `zwf--gnd` depth is independently covered by the direct v48/v49 certificates; other archived trajectories are not retroactively certified. |
| 10 | Set-valued theorem versus selected numerical path | v50 separates exact selection, numerical realization, and robustness certificates. |
| 11 | Seed does not prove global uniqueness | v50 records the exact generic-weight theorem and an exact face/edge uniqueness criterion; sampled agreement remains realization evidence. |
| 12 | Ambiguous global quantifiers | v50 defines exact selector-class quantifiers and an outer-set convention and states the v46--v49 scopes. |
| 13 | Cross-engine agreement may share defects | v50 adds a pipeline-independence manifest and a stage-relative agreement theorem. |
| 14 | AUCs treated as biological validation | v49/v50 restrict the prose to sampled in-silico rankings; v50 defines controlled algorithmic interventions. |
| 15 | Finite nutrient sweeps overgeneralized | v49 restricts the claims to sampled levels; v50 preserves that scope. |
| 16 | Degeneracy treated as causal explanation | v50 defines a controlled selector intervention and leaves degeneracy as a testable candidate explanation. |
| 17 | Low-growth labels lack uncertainty policy | Closed with strict-rule boundary corrections, essential/nonessential/indeterminate adjudication, and exact interval propagation. Historical aggregates without intervals are explicitly marked un-adjudicated. |
| 18 | Missing LP attainment conditions | Closed in v49: nonempty polyhedra and attained L1 minima are explicit, with an explicit radius. |
| 19 | Imprecise finite-node smoothing | Closed in v49 with a fixed discrete convolution measure. |
| 20 | Compressed genericity proof | Closed in v50 by an edge-detection lemma for linear images of polyhedra, used in the selector theorem. |

No valid astra finding was discarded merely because it required a
qualification. The qualifications are attached to the exact objects
that the mathematics or artifacts actually support.

## Completed v38 audit: disposition

- **F-01 release identity:** v50 aligns the main source, checkpoint,
  supplement title, bibliography header, and availability statement.
  The source and body-only text exports are synchronized; the checked-in
  PDFs are preserved artifacts and have not been rebuilt from the repaired
  sources.
- **F-02 abstract length:** after the intervention-scope clarification,
  the v50 abstract is 249 prose words by the same style of prose-token
  count used in this review, below the 250-word recorded cap. The
  principal mathematical and computational claims are retained.
- **F-03 `mathrsfs`:** the current source does not load it. An earlier
  TeX Live 2023 build record reports that the missing `rsfs10.tfm` did
  not block that earlier source snapshot. No TeX engine is available in
  the current review environment, so that record is not evidence that the
  repaired source has been rebuilt.
- **F-04 certificate reproduction:** this comparison pass reran both the
  v49 tracking verifier and the full v48 direct-LP verifier. The direct-LP
  replay needed a background process because it exceeded the first
  180-second wait; it completed all 16 leaves on the next wait. The exact
  direct-LP upper bound is
  `-358296402177/1000000000000000 < 0`; its temporary JSON was byte-identical
  to the saved summary (SHA-256
  `898fbb09737f6b3a754c856f072e20648dbbac51ec39bbb29d4607f87b75b793`).
  The tracking output also matched its saved summary. No direct-LP input or
  verifier code changed in this pass.
- **F-05 equilibrium terminology:** the v50 abstract says ``projected
  equilibria on upper constraint faces,'' matching the body.
- **F-06 structural diagnostics:** the refreshed read-only audit covers
  12,827 main-source lines, 519 labels, and 795 references (including the
  parser's terminal empty line record). Missing
  references, wrong-type references, cited keys absent from the
  bibliography, missing figures, and theorem-like statements without
  proofs are zero. One terminal-coalgebra proof is explicitly deferred
  to the appendix. The 197 orphan labels and 16 uncited bibliography
  entries remain cleanup candidates, not automatic grounds for destructive
  pruning.
- **F-07 sampled checks:** the exact certificates are rerun, while the
  report continues to distinguish them from a full proof audit or
  biological validation.

## Older repository corpus and merit passes

The integrated pass-52 reconciliation remains accurate for the open
items it lists: domain-derived semantic interfaces, the actual WCIG
constraint/update, physical or biological identification, independent
prospective empirical validation, and selected application-specific
solver/active-set hypotheses. These are not false statements to delete;
they are unconstructed or unverified bridges and remain explicitly
open or conjectural. v50 does not manufacture those missing inputs.

The actionable mathematical and release issues in the older corpus
were already incorporated into later versions or are closed here:
fixed-generator versus Hessian Bregman symmetry, open-simplex
incompleteness, finite-node smoothing, LP attainment and tangent-error
bookkeeping, two-orientation curvature recovery, wall/reset versus
holonomy, static versus kinetic closure, and exact selector scope.

## New v50 mathematical and prose additions

1. **Edge-detection lemma.** A linear output nonconstant on a polytope
   face is nonconstant on an edge of that face; edge directions of a
   face are edge directions of the ambient polytope. The generic
   lexicographic selector proof now uses this explicit lemma.
2. **Certificate-scoped globality.** A global claim is tied to the
   exact model, protocol, reference, stage sets, tolerances, endpoint
   functional, and selector class. Outer-LP claims are distinguished
   from the class they contain.
3. **Exact selection versus realization.** Exact uniqueness criteria
   are separated from solver/version/parser/GPR/tolerance manifests.
4. **Finite-depth handoff.** The explicit v49 tangent radius becomes a
   checkable certificate for history-set equality at a requested finite
   depth. This is not a sign theorem: sign transfer requires a separate
   uniform tangent-readout bound over all relevant history pairs. The
   pinned `zwf--gnd` depth is independently covered by direct exact
   certificates; other archived trajectories are not silently promoted.
5. **Pipeline-independence manifest and agreement theorem.** Agreement
   is evidence only about stages actually varied; shared preprocessing
   cannot be independently validated by changing only the LP engine.
6. **Controlled selector intervention.** Changes in AUC, correlation,
   `kappa`, or gain/loss counts under a fixed model/medium/label
   pipeline are algorithmic effects, not biological causal effects.
7. **Low-growth boundary and propagation repair.** Strict essentiality
   $b<\tau a$ now gives $U_\Delta<0$ for certified essential and
   $L_\Delta\ge0$ for certified nonessential calls. The propagation
   theorem gives exact assignment bounds for any statistic and uses the
   two-endpoint shortcut only under a verified common-envelope
   monotonicity; $\kappa$ and
   enrichment require enumeration or certified discrete optimization.
8. **Static balance and kinetics.** The static flux-balance polyhedron
   is stated with reaction constraints, degradation $-Dx$, and an
   admissible food-input polyhedron that excludes prohibited direct
   replacements. The operational test restricts every food-input value,
   requires an admissible baseline input satisfying the dynamic
   realization conditions, and preserves the no-direct-replacement rule
   under intervention. Necessity applies only when the declared flux/input
   constraints match the dynamics; LP feasibility alone does not assert
   kinetic realization.
9. **Release and abstract repair.** Concise claim-preserving abstract,
   aligned v50 identities, structural audit, and a release manifest.
   The saved PDFs predate the current source repairs and require a fresh
   TeX rebuild before they can be treated as corresponding outputs.
10. **Intervention-test identifiability and rescue.** The first paired
    draft still had two root defects: its multivariate norm could register
    a downstream change without a target-specific maintenance effect, and
    its minimum-over-restoration-time condition could call an already
    returned state a rescue without asking what continued knockout would
    do. The revised source makes the estimand target-specific and
    directional on a predeclared, scaled readout; requires a positive
    terminal knockout deficit (not threshold depletion); and compares
    restoration with both the continuing sham and a continued-knockout
    counterfactual from the same post-knockout state. The finite-horizon
    screen now records one predeclared terminal reference distance and the
    pre-restoration distance instead of selecting any earlier tolerance
    hit; its capture proposition uses a fixed-time terminal capture set.
    A predeclared terminal window must remain close to sham, and restoration
    must outperform the continued-knockout arm by a positive margin. All arms share the same
    viable dynamically realized baseline, constant admissible food input,
    non-target laws and controls; the intervention terms, redundant routes,
    effect direction, readout, scales and margins are explicit. The
    threshold screen's survival and return flags remain separate outcomes.
    Scalar, already-returned-oscillator and redundant-route counterexamples
    demonstrate why these distinctions matter; the supplement preserves
    the complementary recovery-with-endpoint-failure example. These are
    model-level definitions and examples, not biological data or proof of
    autopoiesis. Existing H/I/J and network-battery outputs do not evaluate
    the repaired contrast. Numerical/measurement bounds and independent
    experimental validation would still be required for biological claims.

## Existing-data biological evidence (no new wet-lab work)

The v50 evidence inventory has now been followed by a reproducible
retrospective analysis of data already checked into the repository; see
`V50_EXISTING_OMICS_REANALYSIS.md` and
`companion_v50/biological_evidence_v50/`. This sidecar does not change the
v50 TeX source or its causal scope.

- A metadata-validated PRECISE analysis retains 15 within-study
  deletion/control contrasts (12 target genes; two or three samples per arm)
  and 1,380 module-by-contrast rows. It uses the existing 92-by-278 iModulon
  activity matrix, exact checks on strain/background and reported culture
  conditions, and descriptive standardized activity differences; no
  contrast-level p-values are computed. The full output includes every
  module. `delta-cra` shows a curated Cra-module shift on acetate and fructose;
  source growth metadata changes from 0.25 to 0.08 h$^{-1}$ on acetate and
  from 0.53 to 0.69 h$^{-1}$ on fructose. These condition-level metadata
  values are not replicate-level estimates or rescue measurements.
- Three plausible comparisons were excluded rather than forced into the
  matched set: `delta-cra`/glucose has different trace-element mixtures
  between the WT and deletion rows; the `delta-nac` comparisons cross
  MG1655 and BW25113 backgrounds; and `delta-crp`/fructose has only one WT
  sample.
- The analysis rechecks Pearson $r$ from the archived E27 per-gene CSV, not
  from raw spectra. On the same model-score gene subsets, the M3D and GSE64021
  transcript summaries give $r=+0.419$ ($n=365$) and $r=+0.237$ ($n=207$),
  while the Schmidt triplicate-proteome response gives $r=-0.083$ ($n=366$,
  95% bootstrap CI $[-0.188,+0.033]$). This maintains a clear transcript /
  protein boundary and does not support a positive protein-fold-change claim.
- The result is useful for a qualified biological interpretation as
  condition-dependent transcriptomic and knockout-phenotype context. It
  does not show the repaired paired maintenance/rescue estimand, a common-
  input trajectory, or organism-level autopoiesis. PRECISE iModulons are
  derived from the same compendium; the summaries are exploratory and
  descriptive. No new wet-lab experiment is required for this scoped
  contextual elevation, and none is proposed.

## Remaining genuine conjectures or external tasks

- Construct the actual WCIG constraint and update, and connect its
  state/backward maps to the selected information-geometric machinery.
- Construct the seven domain-derived semantic optic interfaces and a
  noncartesian feedback comparison; prove or refute the semantic
  fixed-point identification.
- Supply exact handoff data for historical tangent experiments other
  than the independently certified pinned pair, and prove a uniform
  tangent-readout sign bound if a finite-depth sign is sought; otherwise
  leave those experiments as numerical realizations.
- Verify genome-wide uniqueness/stability instance by instance if a
  universal selector-stability claim is desired.
- Continue with source-level reprocessing and independent review of the
  existing PRECISE / M3D / GSE64021 / Schmidt / Keio materials where their
  archived inputs and covariates permit; preserve the present limits on
  causal and organism-level autopoiesis claims rather than requiring new
  wet-lab work for the requested evidence elevation.
- Establish all-times viability for a global selector class if that
  stronger dynamical statement is desired; v49 proves final-time
  tracking only.
- Lift the maximal-RAF terminal coalgebra from the deflationary poset
  operator to a specified Set endofunctor, and integrate all-branch
  pathwise viability into the curvature statistic rather than treating
  endpoint loss as pathwise safety.

These are not reasons to weaken the exact local, global-selector,
final-time tracking, or optical results already proved.

## Recommended next steps

1. Keep the current v50 scope corrections; do not restore the former
   “everywhere,” biological-degeneracy, or endpoint-only causal wording.
2. On a TeX-equipped environment, rebuild the main, standalone, and
   supplement PDFs in the disposable directory described in
   `REPRODUCE_V50.md`; inspect warnings, references, citations, page counts,
   and source/PDF identity before replacing any preserved artifact. Then
   refresh the environment record and SHA-256 manifest.
3. Arrange a targeted independent mathematical review of the new paired
   contrast, its terminal-window inequalities, the static/kinetic
   necessity statement, and the strict-boundary label propagation. The
   witness script validates examples, not the general propositions.
4. Keep the historical v46 audit and reproduction notes as historical
   records. After the fresh build and review, create a version-specific
   archival deposit rather than modifying those prior records.
5. Treat the 197 orphan labels and 16 uncited bibliography entries as
   non-destructive cleanup candidates; map any references or external
   build dependencies before pruning.
6. For the requested no-new-wet-lab elevation, use the existing-data
   evidence ladder in `V50_EXISTING_OMICS_REANALYSIS.md`: report
   condition-matched transcriptomic responses and recorded growth
   phenotypes as descriptive, retain the quantitative-proteome null, and
   keep biological autopoiesis / restoration causality explicitly
   unestablished. Do not make additional experiments a prerequisite for
   this scoped interpretation.
