# v51 integration and carry-forward audit

## Bottom line

The v51 working source carries forward the repairs documented in the v50
integration crosswalk. A direct source check confirms that the v51 abstract
is exactly the v50 abstract (249 prose words under the same release-count
rule) and retains the qualification that the maximal RAF fixed point may be
empty. The complete labeled model-relative knockout/restoration contrast is
also byte-identical to v50. All 19 TeX inputs used by the v50 main source are
present in the v51 manuscript folder and byte-identical to their v50 copies;
v51 adds the condition-dependent evidence section and the all-times
viability bridge.

One v51 identity omission was found and repaired during this audit: the
copied `companion_refs_v51.bib` still identified the v50 main source and
bibliography name in its comment header. Its header now consistently names
`companion_categorical_v51.tex` and `companion_refs_v51`.

This establishes source carry-forward for the repairs listed in
`V50_AUDIT_INTEGRATION_REPORT.md`; it is not a line-by-line re-proof of all
unchanged mathematics or a claim that unrelated working-tree artifacts
belong in the manuscript. The v51 package remains a working integration,
not a submission-ready release.

## Carry-forward checks

- **Abstract:** exact text comparison with the v50 abstract passes. The
  empty-set RAF qualification is present; the abstract has 249 words under
the v50 release checker's prose-token counting rule and remains below 250.
- **Model-relative causal repair:** the complete definition labeled
  `def:autopoiesis-causal-contrast` matches v50 byte-for-byte. It retains
  an admissible common input and baseline dynamic realization, explicit
  kinetic-term intervention, sham/knockout/continued-knockout/restoration
  arms, a directional target-specific readout, a terminal knockout deficit,
  and a restoration advantage over continued knockout. It supports only
  the declared model/protocol target-level claim, not biological
  autopoiesis.
- **Earlier v50 inputs:** all 19 explicit v50 bridge inputs were compared
  against the v51 copies and match byte-for-byte. This preserves the
  documented static-versus-kinetic, finite-depth, selector-quantifier,
  strict-threshold, and other v50 repairs without silently rewriting them.
  This source comparison is not a new proof audit.
- **v51 integration:** the v51 main source adds
  `condition_dependent_evidence_v51.tex` and
  `all_times_viability_bridge.tex`. The evidence is in the body and is not
  used to strengthen the abstract or causal claim. The supplement's
  accompanying-version line and the main source's checkpoint, availability
  note, exports, and bibliography identity use v51 identifiers.

## Evidence-table reconciliation

`reanalyze_precise_omics_v51.py --check` passes: the 1,380-row PRECISE CSV
and JSON replay byte-identically from the checked-in inputs. The release
checker now independently verifies that:

- all 13 target-linked PRECISE manuscript rows agree with the sidecar JSON
  and the corresponding CSV values, rounded as printed;
- the matched-set exclusion notes cover the glucose `cra` trace-element
  mismatch, the `nac` strain-background mismatch, and the single-control
  `crp` fructose case;
- the four cross-omics rows agree with the archived E27 summary for sample
  count, Pearson correlation, interval, and p-value; and
- the reported `cra` acetate/fructose growth metadata match the sidecar.

These remain descriptive summaries of derived/archive records, not raw-read
reprocessing, paired sample-level mediation, a general protein-response
claim, or intervention-specific causal evidence.

## Refreshed structural and release checks

The refreshed structural screen reports 12,841 source lines, 525 labels,
and 800 reference occurrences. It finds zero unresolved references,
wrong-type references, missing cited bibliography keys, or missing figure
paths. It retains 21 label/environment-type heuristic warnings, one
explicitly deferred proof, 201 orphan-label cleanup flags, and 16 uncited
bibliography entries. These diagnostics are not a proof audit.

The v51 standalone TeX and both text exports have been regenerated and
pass `sync_exports_v51.py --check`. The release checker validates the
carry-forward comparisons, evidence tables, v51 identities, export sync,
exact H certificate summary, synthetic-only C status, and the SHA-256
manifest.

## Still open

- No TeX engine is available in this environment. No clean v51 main,
  standalone, or supplement PDF has been built; the existing PDFs are
  prior-version artifacts and do not verify these sources.
- The genome-wide numerical selector-face screen is running to a separate
  output prefix so the historical full-screen files remain untouched.
  Its results are not yet complete or included in the frozen v51 manifest;
  absence of a probe witness will not be reported as a uniqueness proof.
- The 21 heuristic label/environment warnings and the deferred proof still
  require review; this source-level carry-forward audit does not settle
  them.

## Post-audit correction and additions (Astra v51 review)

The external Astra review identified an endpoint-to-interior error in
the first v51 all-times argument: the endpoint value `J(K)` had been
used as a within-stage bound, and the claimed `K >= 6` threshold was
withdrawn. The corrected bridge uses the global smoothstep speed bound
`E(t) <= 3D/(2K)` and proves all-times viability for `K >= 13` with the
certified reference margin `eta_ref > 0.43048181205`. A further exact
rational certificate for the conservation-law readout projection
`c_b = ||P_ker S e_bio|| <= 0.7051` sharpens the sufficient threshold
to `K >= 9`. A 400-cell interval-arithmetic certificate also bounds
the scalar envelope at `K = 9` by `0.5752849867537252`, giving the
sharper readout bound `0.4056334431600516 < eta_ref` without changing
the threshold. The v49 final-time `K >= 5` result is unaffected.

Three constructive additions were integrated:

- fixed-normal Fisher-minimal transport is flat, with a Bregman
  endpoint characterization (`fixed_normal_flatness_v51.tex`);
- a finite conical-star common-frame theorem with a curvature bound
  (`conical_star_frame_v51.tex`), extended to a local/global
  common-frame reduction for locally conical (Whitney/Thom--Mather)
  stratifications with the gluing cocycle isolated as the global
  obstruction (`whitney_common_frame_v51.tex`);
- a geometry of observable order effects, including the exact
  separating-hyperplane interpretation of the biomass certificate
  (`order_observable_geometry_v51.tex`).

The response document `ASTRA_V51_AUDIT_RESPONSE.md` records the
verification, scope, and remaining certification gaps, including the
optional interval certification of the sharper scalar envelope at
`K = 12`.
