# v37 working revision — implementation and verification boundary

**Source:** `journal_manuscript_v37_audit_implemented.tex`  
**Base:** `journal_manuscript_v36_adjudicated.tex` (unchanged)  
**Generator:** `make_v37.py`  
**Build:** three-pass build used `v37_build_ragged/` as a microtype-expansion workaround; temporary build directories were removed after the final PDF, source, and pass records were archived in the v37 branch package.

## Implemented

- Preserved the earlier v37 mathematical restoration: empirical-selector regularity caveat, value–flux coupling theorem proof, and semiconvex-collapse proof; retained the general-dimensional Hessian and dual-face statements/proofs and the audited distinctions among 440 reactions, 1,760 reaction-by-event entries, and other near-colliding counts.
- Added three supplementary tables: all 13 M1 runs; the 435→433→424 panel flow with nine zero-score IDs; and a post-hoc multiple-testing summary.
- Clarified the GPR class counts as classes represented in the active panel and covered by the case analysis; defined b2097 as an *E. coli* locus identifier and “κV variation” as sample variance over T1–T8.
- Defined the two value/flux ratios separately by numerator, denominator, measure, path/cut, and normalization; distinguished value kinks, flux-map events, and path corners.
- Restored a bounded inventory of working v36 materials in Data Availability. The inspected GitHub snapshot is pinned to commit `c796b8907a00f36f4e951e5ce749a48ad583b92a`; the current v37 source/PDF are preserved as unpublished working files in the repository branch `audit/v37-working-package-2026-12-02`.
- Replaced the blanket nominal-p statement with explicitly declared, post-hoc BH families. No single paper-wide family was imposed because the tests concern different outcomes, units, and designs. Families include the 11 M1 sweep tests, all four M1 branch-degree cutoffs, three M1 reaction classes, three M3 order diagnostics, three M3D primary-response diagnostics, two matched-path partial associations, two CRP contrasts, and two operon score-gap permutations. Existing separate BH enrichment families (31 regulons, 31 operons, 18 iModulons) remain intact. Tests outside these named families remain nominal and exploratory; family definitions are not preregistered.
- The 11 M1 sweep-level MWU tests all remain below BH q=0.05 (maximum q=0.001675; seven q≤1e-4). Other adjusted values are reported in the manuscript’s Supplementary Table S3 and member-level `V37_MULTIPLICITY_AUDIT.csv`. Three small JSON inputs used for artifact-based calculations are retained under `multiplicity_inputs/`; hashes and provenance are recorded in `MULTIPLICITY_INPUTS_SHA256.txt` and `MULTIPLICITY_INPUTS_README.md`.
- Created `V37_NUMBER_CROSSWALK.csv` (34 claim-group rows, commit-pinned). It remains incomplete: appendix proof-battery values and some derived-data joins still need exact source mappings. That limitation remains explicit in the manuscript.

## Multiplicity caveats

- The M1 sweep, M1 cutoff, M1 class-share, M3 order, and M3D primary-response families were recomputed from the retained source JSONs.
- V7 P1/P2 and CRP activation/repression adjustments use rounded p-values printed in the manuscript because a retained test-level output was not identified; q values are therefore approximate. Within-operon permutation tests are reported only as `<2e-4`, so q is given only as an upper bound. The CSV marks these limits.
- This is not a global correction across every number or every exploratory test in the article; it is a declared set of analysis-specific FDR families. Unlisted exploratory p-values remain nominal rather than being presented as multiplicity-controlled discoveries.

## Checks run

- Python byte-compilation passed for the generator, verifiers, and multiplicity script.
- `correct_v37_multiplicity.py` regenerated the 33-row `V37_MULTIPLICITY_AUDIT.csv`.
- `verify_v37_structure.py` passed all 16 structural/content assertions (71 unique labels, resolved internal references, paired environments, balanced braces).
- `verify_v37_build_inputs.py` passed: 8 local build inputs resolved and citation keys covered; hashes are in `V37_BUILD_INPUTS_SHA256.txt`.
- `verify_v37_targeted_claims.py` passed all 20 targeted assertions, including the M1 control summaries, E22→V6 panel join, V1/V6 ratios, named BH-family result, source-commit pin, and manuscript text checks. Full output is retained in `V37_TARGETED_AUDIT_LOG.txt`; this is explicitly not the requested 372-check v37 suite.
- `audit_v37_value_selected_biomass.py` independently re-solved stage 1 at all 57 V6 path points and compared stage 1/3 witnesses at all 18 vertices of the 16-triangle domain certificate. The selected biomass is lower by the `1e-9` band at each point/vertex; the residual varies by at most `2.73e-17` across domain vertices, supporting zero residual Hessian on that certified domain conditional on the numerical affine-map checks. Full output and input hashes are in `V37_VALUE_SELECTED_BIOMASS_AUDIT.txt`.
- The coupling statement was revised to include the residual term; the V6 Results/Methods now disclose that pointwise value preservation fails while derivative coupling remains supported on the audited domain. The correction is recorded in `implement_v37_value_residual_patch.py` and `V37_PASS_LOG.txt`.
- Three LaTeX passes succeeded using the temporary microtype-expansion workaround (`\microtypesetup{expansion=false}`). Final PDF: 46 pages; final pass has no warnings, errors, overfull boxes, or underfull boxes. Supplementary Table S3 was previously visually inspected and legible.
- Step 1B proof added: Hoffman’s bound yields Hausdorff continuity of fixed-matrix feasible fibers under continuous right-hand sides; induction covers exact optimal-face equalities and continuous piecewise-affine tolerance bands; uniqueness of the final exact optimizer gives selector continuity. The parameter-dependent-objective discontinuity example is now explicitly outside the proposition. Finite solver tolerances remain a separate numerical-equivalence caveat. A guarded patch script reproduces this manuscript edit from the pinned pre-Step-1B source.
- Current source passed `verify_v37_structure.py`, `verify_v37_build_inputs.py` (8 inputs resolved), `verify_v37_targeted_claims.py` (20/20; not the 372-check suite), and Python byte-compilation.
- Three LaTeX passes succeeded using the temporary microtype-expansion workaround. Current PDF: 47 pages, A4; final log has no LaTeX/package warnings, errors, overfull boxes, or underfull boxes.
- Step 1C strengthens the angle-defect result to the signed Cheeger–Müller–Schrader convergence theorem for uniformly fat secant approximations, with interior/boundary scope explicit; the unsupported 13-probe machine-verification statement was removed. The pinned patch reproduces the intermediate source byte-for-byte.
- Step 1D narrows raw strong-L1 reconstruction to the verified uniform right-triangle/facet assignment on compact interior sets, requires quadratic consistency for other periodic patterns, and corrects the localized TV bound to use assignment preimages. A pinned patch reproduces the intermediate source byte-for-byte.
- The KR conclusion is now local to compact interior supports, with the finite-net/mollification extension proof and no unstated boundary tightness. The discrete finite-difference identity specifies endpoint-complete events or ghost samples, resolved events, affine intervals, and nonoverlapping stencils.
- Latest build: three passes, 47 pages A4; no LaTeX/package warnings, errors, overfull boxes, or underfull boxes.
- Earlier Step G PDF/source hashes above were superseded by later BT6/value-proof edits and are not current.
- **Current reader-focused draft after the Eno, M3D response, dependence, flux/subsystem, PRECISE regulon-provenance, and article-cleanup updates:** source SHA-256 `b5099ba24cb4cb9109fd0ab7860ebbbd3e662e7679a39f2d78469cef1c8f7656`; PDF SHA-256 `1e1dca9fd8f28fad2334488813ce2dd8f148d53daa8bee1820427cc191b5e3c3`. The PDF is 46 pages; data statement cites a pinned public repository snapshot, not an archival DOI. Details are in `V37_LATEST_VALIDATION_LOG.txt`.
- The 66-pair concern was adjudicated from pinned raw M3 rows: 66 refers to the order-rule test; footprint-overlap/order uses 160 pairs and reproduces the reported rho/p. See `V37_66_PAIR_COUNT_ADJUDICATION.txt` and the added inputs in the multiplicity snapshot.
- The Eno detector sensitivity and M3D endpoint construction/alternatives are now locally rerun; see `V37_ENO_THRESHOLD_SENSITIVITY_RUN.txt` and `V37_M3D_RESPONSE_AGGREGATION_AUDIT.json`. Alternative-response results are exploratory and do not absorb regulon/pathway dependence.
- TRN/iModulon leave-one-group-out influence checks were added, with overlapping-membership connected-component diagnostics. They are not cluster-robust uncertainty estimates; the manuscript explicitly retains that limitation. See `V37_M3D_ANNOTATION_DEPENDENCE_AUDIT.json`.
- The 16-triangle witness and raw-BiGG/GLPK cross-backend checks were freshly rerun. Selected outputs agree within 1e-6, but stage-3 active-bound masks differ, so numerical solver/operational active-set equivalence is not established.
- The pinned-upstream patch chain, including the reader-focused manuscript cleanup and concise data/code statement, reproduces the current source byte-for-byte. Internal audit and release-gate details remain in working-package documentation, not the article. The source/PDF and current audit increment are synchronized to branch `audit/v37-working-package-2026-12-02`; no archival deposit is claimed. The 372 historical assertions have a first-pass port inventory but no v37 PASS statuses. Remaining work includes manual triage, the applicable v37 suite, overlap-aware dependence intervals, broader flux-coupling tests, the M3D probe-to-locus mapping/exclusion crosswalk, author review, and eventual archival deposit.

## Still open before release

1. Complete the manuscript-number-to-artifact crosswalk, including appendix proof-battery values and exact data joins.
2. Freeze/checksum one complete v37 source/input package; current path/commit pinning does not prove byte identity of every input.
3. Complete the 372-row port triage and run the applicable v37 checks on a complete frozen package. The first-pass inventory is `V37_372_CHECK_PORT_INVENTORY.csv`: six checks are V22/V15-round-specific, 41 are only candidate crosswalk matches, and 325 still have no candidate. No historical row is marked as a v37 PASS. The old script is hard-coded to v22/v15; its 372/372 report is retained for comparison, not presented as v37 validation.
4. The PRECISE score-to-TRN join/output has now been regenerated gene by gene and compared to the archived top-regulon results; see `V37_REGULON_SCORE_JOIN_INPUTS.md`. Still retain/verify the M3D probe-to-locus mapping if strengthening the 435-to-433 exclusion explanation, and finish the remaining exact claim-to-artifact joins.
5. Publish/archive the intended version-specific package and inspect the frozen-source build.

The manuscript, PDF, crosswalks, and multiplicity audit remain working materials, not a publication or tagged final release. A curated v37 working package has been pushed to branch `audit/v37-working-package-2026-12-02` in `audit_package/v37_release/`; it now includes the residual-audit code, output, and pinned source inputs. The branch is not a publication or tagged final release; the release gate remains open.
