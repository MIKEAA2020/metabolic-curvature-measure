# v50 audit-integration report

## Scope and method

This release checks the v49 source against:

- the astra audit of v46;
- the completed v38 audit;
- the earlier v16/v21/v22 audit corpus and the repository's integrated
  reconciliation passes through pass 52;
- the work recorded in this session's v46 audit and v49 elevation.

The purpose is to incorporate every remaining valid point that can be
closed from the available mathematics and artifacts, while preserving
the stronger claims. Open semantic or empirical constructions are not
replaced by arbitrary stand-ins.

## Astra v46 audit: disposition of all 20 points

| # | Finding | v50 status |
|---|---|---|
| 1 | `C^2` lifts versus cubic remainder | Closed in v49 by explicit `C^3` hypotheses and a third-order proof; retained in v50. |
| 2 | Inherited `O(a^{3/2})` estimate | Closed with the same regularity repair; no weakening of the claimed order. |
| 3 | Undefined `V_max` and zero-length normalization | Closed in v49 by attainment/boundedness and positive-length hypotheses. |
| 4 | RAF residual outside Bregman domain | Closed in v49 with the extended squared code-length metric on `[0,+infty]`; v50 also removes the remaining stale formula in the RAF inclusion construction. |
| 5 | Static flux LP versus nonlinear dynamics | Closed in v49 by kinetic realization and a necessity/sufficiency proposition. |
| 6 | Vacuous `omega`-limit persistence | Closed in v49 by a nonvacuous precompactness statement. |
| 7 | Certificate objects unavailable from main source | Closed for reproducibility by the standalone source, exact verifiers, and hash manifest; v50 adds explicit quantifier conventions. |
| 8 | Exact rational versus archived floating-point optima | Closed by explicit rational-reconstruction scope in the v49 bridge and v50 realization definition. |
| 9 | Tangent theorem versus depth `0.125` | v50 adds a checkable handoff certificate. The pinned `zwf--gnd` depth is independently covered by the direct v48/v49 certificates; other archived trajectories are not retroactively certified. |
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
  The supplement and both main-source variants are rebuilt.
- **F-02 abstract length:** the v50 abstract is 239 prose words by the
  same style of prose-token count used in this review, below the
  250-word recorded cap. The principal mathematical and computational
  claims are retained.
- **F-03 `mathrsfs`:** the current source does not load it. The v50
  build succeeds under TeX Live 2023 even though `rsfs10.tfm` is absent
  in that installation.
- **F-04 certificate reproduction:** v49 completed a full exact
  direct-LP replay and preserved a byte-identical summary. v50 retains
  that evidence and the derived tracking certificate.
- **F-05 equilibrium terminology:** the v50 abstract says ``projected
  equilibria on upper constraint faces,'' matching the body.
- **F-06 structural diagnostics:** v50 adds a read-only structural
  audit. Missing references/citations, missing figures, wrong-type
  references, and theorem-like statements without proofs are zero.
  Orphan labels and uncited bibliography entries are retained as
  cleanup candidates rather than destructively pruned.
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
   checkable certificate at a requested finite depth. The pinned
   `zwf--gnd` depth is independently covered by direct exact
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
8. **Release and abstract repair.** Concise claim-preserving abstract,
   aligned v50 identities, rebuilt supplement and PDFs, structural
   audit, and a new release manifest.

## Remaining genuine conjectures or external tasks

- Construct the actual WCIG constraint and update, and connect its
  state/backward maps to the selected information-geometric machinery.
- Construct the seven domain-derived semantic optic interfaces and a
  noncartesian feedback comparison; prove or refute the semantic
  fixed-point identification.
- Supply exact handoff data for historical tangent experiments other
  than the independently certified pinned pair, or leave them as
  numerical realizations.
- Verify genome-wide uniqueness/stability instance by instance if a
  universal selector-stability claim is desired.
- Obtain independently validated interventions and a preregistered
  common-domain comparison for biological or causal claims.
- Establish all-times viability for a global selector class if that
  stronger dynamical statement is desired; v49 proves final-time
  tracking only.
- Lift the maximal-RAF terminal coalgebra from the deflationary poset
  operator to a specified Set endofunctor, and integrate all-branch
  pathwise viability into the curvature statistic rather than treating
  endpoint loss as pathwise safety.

These are not reasons to weaken the exact local, global-selector,
final-time tracking, or optical results already proved.
