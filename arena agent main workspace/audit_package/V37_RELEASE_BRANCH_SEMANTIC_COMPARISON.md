# Working semantic comparison: active manuscript vs. v37 support bundle

**Status:** in progress; not a final release review. This note records the comparison made on 2026-12-07 and separates branch-specific evidence from active-branch reproductions.

## Branch and package boundary

The comparison target is exactly `origin/audit/v37-working-package-2026-12-02:audit_package/v37_release/`, at remote branch HEAD `5b115804cd394096e44a78d1c37053fd3e211399`. That path is a supporting audit/reproducibility bundle for the project's same two papers. It is not a third paper and is not a directory in the active branch. The active manuscript set remains the main and companion papers.

At the start of this comparison, the active committed manuscript at HEAD `4610ba48fe0bd27e1a118a5b853d53a3a93cbcb4` had SHA-256 `c81f4528e84058a1af51fa343af983633361fc05146578e3070f10eeae5b530d` (197,360 bytes). After the current-turn edits, the active worktree manuscript SHA-256 is `b9ac9eafbad3b8821dfa5c356795128e0acf900f3890832ad58d97e21fac7400` (uncommitted at this stage). The separate bundle's proof-audited manuscript TeX is SHA-256 `92cca910350c0de74225de676fdbe4d1d380bd74d269c674943d2b53cbcbae3f` (191,075 bytes), as recorded by its own proof audit. The sources are not byte-identical. Results from the support bundle are treated as comparison leads, not as validation of active-source claims; where a numerical result was carried into the active manuscript, an active-branch script was run against active-branch inputs and its output/hash is recorded separately.

## Semantic items now integrated on the active branch

### Eno operational threshold sensitivity

The active no-LP-rerun audit was refreshed after its source metadata edit. It reuses the stored 121-point trajectory and confirms the stored detector masks. At support threshold `1e-6`, 20 event centers account for 0.9344876536 of sampled D2 and total off-event D2 is 1.3363790501; at `1e-5`, there are still 20 centers but the labels are non-nested, the event-D2 share is 0.9999958631, and the large centers 102/103 enter while 111/112 leave. The manuscript now distinguishes the 19-stencil block (1.3363750222) from the full primary-label off-event total. This is operational threshold sensitivity, not threshold-invariant curvature or a biological event claim.

### M3D response aggregation

The active reconstruction reproduces the stored max-over-four response on all 433 matched genes exactly. On the same 424 positive-score genes, mean/median/RMS absolute-response alternatives yield Pearson `r=0.3549605/0.3624279/0.3754108`; signed terminal `t720` response yields `r=-0.2765642`. These are post hoc construction sensitivities, not independent-cohort validation or confirmatory endpoints. Operon-cluster intervals do not correct overlapping regulon/iModulon/pathway dependence. The active manuscript, crosswalk, and key-results checker now point to the active audit artifacts.

### PRECISE score-to-regulon join

An active-branch join now rebuilds the top-quartile TRN analysis from `download/deepseek_bridge/v7_P0_glucose_decline.csv`, `data/precise/data/TRN.csv`, and the archived summary used only as a comparison target. It finds 433 score rows, 424 positive scores, 110 top-quartile genes, 31 eligible regulons, and 11 BH `q<0.10`; the 12 stored top-regulon rows reproduce exactly in counts and summary statistics. This fills the active manuscript's prior source/output mapping gap, not the full number-to-artifact ledger. It does not account for overlapping regulon membership, gene dependence, flux burden, or causality.

A provenance nuance: the active P0 CSV SHA-256 is `751b497aeeaa4bb77031fe37bfb1823937c5a64961af8264ea0ffa20b4e5982e`, while the support bundle's copied locked score CSV is `8c9e49798d21439acd56917366030aab3fc407f13af49f20c4083f012a020f55`. All 433 gene IDs are shared; 416 stored floating-point `kappa_mu` values differ by less than `1e-10`, with maximum absolute difference `9.0822e-11`. The positive-score and top-quartile gene sets are identical, and the active join reproduces the stored result rows. The active audit explicitly hashes and uses the active CSV; it does not claim byte identity with the support bundle's locked copy.

### M3 pair-count adjudication

The active audit makes a denominator distinction explicit. The order-rule comparison of normalized single-knockout curvature contrast `P` and terminal-drift asymmetry `A` uses 66 eligible non-degenerate pairs (`rho=0.4416836`, `p=0.0002051823`); the sign result is 59/66 (`p=2.38349e-11`). The separate MOMA commutator-versus-material-flux-overlap comparison uses the full 160-row `m3_path.csv` table joined one-to-one to `m3_pairs.csv`. Every row joins and all 160 `J_dR` values are present, so the pinned source's `fillna(0)` changes no rows. `chi` versus `J_dR` gives `rho=0.0705295`, `p=0.3754856`; the corresponding absolute loop-asymmetry comparison gives the same statistic. In the post hoc three-test M3 construction-order family, the recalculated BH q values are 0.0003077734, 7.15048e-11, and 0.3754856. These are not preregistered and are not a paper-wide correction.

The active text now identifies `J_dR` as the material-flux-change Jaccard (`J_delta-v`), distinguishes it from active-support overlap (`J_support`), and separates the 160-pair comparison from the 66-pair order-rule subset. The adjudication reproduces existing exploratory results; it adds no new biological finding.

### Analysis-defined multiplicity summary

`v37_multiplicity_audit.py` recomputes seven post-hoc BH families from p-value fields in active summaries, plus a two-test V7 family from rounded manuscript p-values (eight post-hoc families total). This includes the previously scoped three-test M3 family. It reports 33 CSV rows across 11 families: 8 recomputed post-hoc families and 3 PRECISE enrichment families carried forward as source-adjusted summaries. The M1 event family contains the 11 boundary-crossing iML1515 sweeps (iJO1366 is reported separately); all adjusted q-values are at most 0.0016745 and seven are at most `1e-4`. The active audit also reports M3 q-values `3.08e-4`, `7.15e-11`, and `0.3755`; M3D Pearson/partial/decile q-values `7.75e-17`, `2.68e-8`, and `1.31e-7`; and two-contrast CRP activation/repression q-values `0.00319` and `0.4322`. V7 q-values (`1.2e-7`, `9e-4`) are approximate because only rounded p-values were available; operon permutation results are upper bounds. The underlying tests were not rerun here; existing PRECISE families are only summarized, not expanded to every member-level p/q. These outcome-specific families are post hoc, are not pooled paper-wide, and do not address dependence among p-values or within the underlying observations. The individual p-value validity and formal FDR assumptions were not independently audited, and this remains a scoped summary rather than a full manuscript p-value ledger.

## Proof and content-preservation scope

The separate support bundle contains `V37_PROOF_COMPLETENESS_AUDIT.md`, `V37_CONTENT_PRESERVATION_AUDIT.md`, proof fragments, a PDF, and build logs. These materials are useful comparison aids, but their stated scope is their own TeX/PDF hashes, not the active working source. The proof audit records a 47-page PDF and TeX hash `92cca...`; those outputs do not validate the active source edited on this branch.

The support bundle's content-preservation note compares its manuscript to a `/tmp/main_v37.tex` snapshot (SHA-256 `4b88924ad7345a2524f086fe55c198cca3fc2cbe9262c51720dddd7dbcb6f9fd`). It reports that its own edit removed the artifact-map/reproducibility navigation labels while retaining the scientific sections and adding supplementary inventories S1--S3. This comparison is specific to that bundle's pruning history. The active branch still contains `sec:artifact-map` and `tab:artifact-map`; the separate note's removal claim must not be transferred to this manuscript.

A structural inventory at the start of this comparison found 15 theorem-like environments in both the active committed TeX and the release-bundle TeX; the active file had 71 labels versus 69 in the release file, with the two active-only labels being `sec:artifact-map` and `tab:artifact-map`. These counts do not establish proof completeness or correctness. The active source has proof and technical-proof appendices, but a theorem-by-theorem coverage matrix for the active snapshot and an independent mathematical review were not completed. Structural counts, proof headings, and the existence of a release-branch PDF are not an independent proof audit. No TeX engine is available in this active workspace, so no active-source PDF build or visual inspection was performed. The active crosswalk continues to label proof claims as not independently audited.

## Provenance, historical checks, and material not promoted

- The support bundle's `V37_REPRODUCIBILITY_FREEZE.md` explicitly calls its checksum set bounded; it does not freeze all mathematical certificate sources or every numerical manuscript input. It is branch-specific, not a freeze of the active tree.
- The support bundle's 372-row port inventory describes a historical v32 audit for the v22/v15 paper pair: 372 historical PASS records, six round-only checks, 41 filename-based candidate mappings needing manual verification, and 325 unmapped rows. No row is labeled a v37 PASS. This is triage evidence only, not a v37 run; the active branch has no complete 372-check port or run.
- The release number crosswalk and numeric line index remain useful navigation aids, but both declare incomplete claim-to-source routing, particularly for appendix proof-battery values and derived-data joins. They are not the active branch's complete numeric ledger.
- The separate flux/subsystem-matched annotation audit retains only 19 of 110 top-quartile genes, is post hoc, and reports no inferential test or interval. It is not promoted as an adjusted enrichment result. The separate GSE4706 handoff is a candidate retrospective/pre-outcome kit, not independent or prospective validation.
- The active manuscript still needs a retained M3D probe-to-locus mapping explanation for the 435-to-433 exclusions; the available audit evidence does not establish that the two unmatched IDs are biologically absent.

## Active files changed in this continuation

The pair-count, PRECISE score-join, Eno sensitivity, M3D aggregation, and multiplicity audit scripts/results were updated or refreshed, alongside the active manuscript, crosswalk, and selected checkers. The pair audit passed all nine internal checks; the Eno audit passed all nine internal checks; `verify_v37_structure.py` passed 32 assertions; `verify_v37_key_results.py` passed 19 scoped checks with zero failures; and the build-input verifier resolved eight local inputs. The multiplicity report records 33 rows across 11 families (8 recomputed post hoc; 3 source-adjusted PRECISE summaries) and explicitly states its dependence/precision limitations. `git diff --check` passed and the active-source changes were reviewed for path/hash/scope consistency; this was not a full claim-level scientific review. No active-source PDF build occurred. The broader audit/release gate remains open. This is an interim comparison log, not a final release declaration.

## Remaining feasible next steps

1. Review current `git status` and the complete patch for path, prose, hash, and scope consistency; rerun any artifact whose source changes during that review.
2. Continue the numeric claim ledger from high-risk result tables and inherited claims; prioritize exact source/field mapping for appendix computational checks and the 435-to-433 M3D mapping.
3. Retain branch-qualified scope for the release bundle's proof and content-preservation reports. A full independent proof audit, complete active-source content-preservation check, full frozen-source build, applicable v37 suite, complete claim-to-artifact ledger, and release gate remain open.
