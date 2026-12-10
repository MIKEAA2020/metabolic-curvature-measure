# Independent completion review: `audit_report.md` / v38 companion

**Target repository:** `MIKEAA2020/metabolic-curvature-measure`  
**Target commit reviewed:** `ec870245a95abae4abcb245114663ce7eca42750` (`main`)  
**Target source:** `companion_v38/companion_categorical_v38.tex`  
**Purpose:** evaluate and complete the linked audit report by rechecking its principal claims, rerunning available structural/build/certificate checks, correcting scope and severity, and steelmanning the manuscript where warranted.  
**Boundary:** this is a focused independent verification, not a theorem-by-theorem referee report of all 158 pages or a re-execution of the historical biological pipelines.

## Executive verdict

The linked report is a useful, appropriately cautious audit. Its strongest findings—version identity drift and an abstract far over the recorded venue limit—are confirmed. Its account of the new global-selector certificate was also vindicated by an independent rerun: the exact rational verifier passes and returns the stated bound, while explicitly proving no global order sign.

Two items need revision before the report is treated as complete:

1. **F-04 is no longer an open reproduction gap.** In this review environment the supplied verifier ran successfully from the pinned `main` snapshot.
2. **F-03 is environment-specific, not a general clean-build blocker.** The unmodified source built successfully here under TeX Live 2025/dev, which has the cited `mathrsfs` font. The reported TeX Live 2023 failure may still be accurate for that environment.

The main submission blockers remain release identity and, if *Discover Applied Mathematics* is the target, abstract length. The report should also flag an unresolved v38 archival-deposit statement and the repository-date anomaly described below. No definite mathematical error was found in the checked new global certificate or the sampled lemmas, but this review does not establish correctness of the entire manuscript.

## Snapshot and chronology

GitHub `main` resolved to commit `ec870245a95abae4abcb245114663ce7eca42750`, matching the linked report page. The current session date supplied to this review is **2026-12-01**, while the repository reports the commit as **2026-12-06**, the report itself is dated **2026-12-06**, and the committed PDF metadata says it was created **2026-12-05**. Git timestamps can be set by a committer and are not independently authenticated chronology, but these dates are later than the session date. Record this as a provenance anomaly and reconcile it before representing this review or those artifacts as contemporaneous.

## Findings, rechecked and strengthened

### F-01 — Version identity drift: confirmed; fix recommendation narrowed

The source is named `companion_categorical_v38.tex`, but its boxed revision checkpoint says **Version 37** (source line 244); the published v38 PDF’s first page also says Version 37. The companion supplement source and PDF identify themselves as accompanying the **v37** manuscript. The main source uses `companion_refs_v37.bib`; that file’s opening comment says it is used via `companion_refs_v16`. The source also describes a v38 working checkpoint while stating that a final version-specific v38 archival deposit remains to be established. These are confirmed identity/provenance inconsistencies, not evidence by themselves of a mathematical defect.

**Correction to the linked report’s proposed fix:** the target filename already says `v38`; renaming `companion_categorical_v38.tex` is not indicated. Instead:

- change the boxed checkpoint and rebuild the PDF so the source and PDF identify the same release;
- either update the supplement’s version label or explicitly document that it is an unchanged v37 supplement intentionally paired with v38;
- correct the bibliography header comment to match the actual file/use (renaming the bibliography is optional, not necessary to fix the stale comment);
- update or clearly label the legacy change log. Add V33–V38 entries only where the changes can be traced; otherwise identify the old log as historical rather than fabricate a complete history;
- tag/archive the actual v38 source, PDF, supplement, figures, bibliography, and verification inputs, and update the data-availability statement with a version-specific immutable identifier and checksums.

### F-02 — Abstract length: confirmed; counting method and official rule made explicit

The audit’s **395-word** count is reproducible when the three inline math spans are excluded and prose words are counted with a stated tokenizer. Counting extracted PDF tokens while retaining math yields about 400; the exact count depends on how a system tokenizes mathematical expressions and hyphenated compounds. Neither convention is close to the limit.

The official *Discover Applied Mathematics* submission guide requests an abstract of **less than 250 words**: [Springer Nature — Discover Applied Mathematics submission guidelines](https://link.springer.com/journal/44585/submission-guidelines). The manuscript’s own historical change log says it was trimmed to 248 words for that cap. If that remains the target journal, the present abstract is materially over limit and should be cut below 250 under the journal’s counting convention. If the target has changed, name the current venue and replace the stale change-log claim. This is a real submission-readiness issue, not merely a metadata concern.

### F-03 — `mathrsfs` build dependency: old failure is plausible, but not reproduced here

The source loads `mathrsfs`; no `\\mathscr` command occurs in the main source or its nine inputs. The linked report states that TeX Live 2023 lacked `rsfs10.tfm` and that deleting the unused package line from a temporary copy allowed a build. I cannot independently reproduce that older installation.

In this review environment, `kpsewhich` finds both `mathrsfs.sty` and `rsfs10.tfm`. The **unmodified** source built successfully with pdfTeX 1.40.26 / TeX Live 2025-dev using three `pdflatex` passes and BibTeX. The final pass had zero undefined references, zero undefined citations, zero multiply-defined-label warnings, three underfull boxes, zero overfull boxes, and eleven hyperref PDF-string warnings. The output had 158 pages. Its normalized extracted text is identical to the committed v38 PDF’s extracted text (573,831 normalized characters); the PDF bytes differ. At the reviewed commit, SHA-256 is `14ff33f07899ce35810bfbf6f238f24a730dde884e287d57b2660f2f2a190ef3` for the TeX source and `ab1b5093364be535bb9db2c7b72ec467937b4cd84ef1e957585bf10fe45a6afd` for the committed PDF.

Thus the prior failure is a valid environment-specific reproducibility warning if its logs are preserved, but not a source-wide build blocker. Either remove the unused package to reduce dependency surface or document/pin the TeX distribution and required packages. Fix the PDF-string warnings as a separate polish item.

### F-04 — Exact global-selector certificate: independently rerun and passed

The report’s earlier statement that the certificate could not be rerun because NumPy and pip were unavailable describes its original environment; it is not true of this review environment. From the checked-out target commit I ran:

```text
python global_selector_explore/verify_global_outer_bound.py
```

Environment: Python 3.13.18, NumPy 2.3.5. The verifier and its subordinate coordinate/competitor checks completed successfully in about 61 seconds. It reports 160 and 161 coordinate/order intervals (321 total), nine joint competitors per order, and these exact component bounds:

```text
c_F <= 438016292612009/500000000000000
-c_R <= -213930797324153/250000000000000
c_F - c_R <= 10154697963703/500000000000000
                         = 0.020309395927406 < 0.021
```

The verifier ends with `PASS < 0.021` and `Not a sign proof.` The result is scoped to the declared exact feasible first-stage near-optimal sublevels, `epsilon=1/8`, and `delta=1e-5`; the positive upper bound does **not** prove a uniform negative sign or a counterexample. This is a successful independent reproduction of the supplied certificate, not a proof of every other manuscript claim. For provenance, the verifier SHA-256 is `cc3b73b927f268e90fd50a433a45b86915312b6f7e5d5dde720b2866008d1c88`; the generated `verified_global_outer_bound.json` SHA-256 is `3eca207f1a16809e00403c17b004130ccb1255a620c27b7fa6b65c5ce5d7ca07`. The original report should replace F-04’s “could not be rerun” status with this result and preserve the environment, command, and output checksum.

### F-05 — “Boundary-supported equilibria”: minor terminology concern, partly steelmanned

The abstract uses “boundary-supported equilibria,” while the body calls them locally exponentially stable projected equilibria. The body also reports active upper-face sizes 10, 10, and 28 and explains the projected-boundary dynamics. Thus the underlying boundary interpretation is present; the phrase is not wholly unsupported. Still, it is not defined in the body and could mean something else to a reader. Prefer “projected equilibria on active upper-bound faces,” or define “boundary-supported” where first used.

### F-06 — Structural checks: primary counts confirmed; scanner limits should be disclosed

Rerunning `audit_review/structural_audit_v38.py` from `companion_v38/` reproduces the stored counts: 11,896 lines by the script’s `split()` convention (11,895 newline-terminated lines), 462 labels, 660 references, no missing references, no missing citations, and no missing figure files. It finds 185 unreferenced labels and 16 uncited bibliography entries. All nine direct input files are present; all 14 referenced graphics resolve. The clean final LaTeX pass also reports no unresolved or multiply-defined labels/citations.

The same structural script reports all 90 propositions with immediately following proof environments and one theorem (`thm:maxraf-terminal`) whose proof is explicitly deferred to the appendix. That is not a missing proof. Its “label/type mismatch” report is a regex-parser limitation: it treats unlabeled remarks as anomalies and mistakes the nested equation label `eq:halpha` inside a remark for the remark’s own label. Do not present that diagnostic as a real label defect without manual parsing. The 185 orphan labels and 16 uncited bibliography entries are cleanup candidates, not correctness failures; historical/archive entries may be intentionally retained. A parser-based audit is useful screening, not a substitute for TeX’s actual build or semantic review.

### F-07 — Selected mathematical spot checks: supported, with the same sampling limitation

The competitor–secant lemma’s relaxation direction is sound: for each admissible point, choosing the actual absolute deviations gives feasible auxiliary variables; convexity puts the absolute-value graph below its secant, and the triangle inequality supplies the second upper bound. The exact-rational verifier independently reconstructs and bounds the resulting LP residuals rather than treating floating-point solver multipliers as exact dual certificates. The original report’s arithmetic for the component subtraction is correct.

The report is right to distinguish the global upper bound from a sign theorem and to state that it did not rerun the historical Keio/FBA numerical batteries. This review did not inspect every proof in the 11,895-line source, validate the biological interpretation, or rerun those archived pipelines.

## Steelman of v38 and of the original audit

The strongest fair reading is that v38 is trying to separate proved mathematics, conditional constructions, and empirical or biological interpretations more honestly than earlier checkpoints. The new global result is explicitly bounded in scope, exposes its inputs/checker, and disclaims a sign conclusion; that careful statement survived the exact rerun. The report itself is also appropriately restrained about being a sampled audit rather than a full referee report. Its version and abstract findings are specific, actionable, and supported by direct source/PDF evidence.

Several points should therefore stay proportionate: the v37/v38 labels and stale bibliography comment are release-control defects, not mathematical counterexamples; the `mathrsfs` failure depends on the TeX installation; unused labels and bibliography entries are hygiene, not proof failures; and the abstract’s “boundary-supported” shorthand has a plausible body-level referent. The main mathematical strength is not negated by these metadata issues. Conversely, that steelman does not neutralize the abstract cap or the unresolved release identity/archive.

## Prioritized completion plan

1. **Release identity:** reconcile source checkpoint, PDF, supplement, bibliography comment, change log, and data-availability statement; produce a tagged, version-specific source/PDF package with checksums.
2. **Venue compliance:** confirm the intended journal. If *Discover Applied Mathematics*, rewrite the abstract to fewer than 250 words and verify the final PDF count.
3. **Reproducibility record:** retain the successful exact-certificate command/output and pinned Python/NumPy versions; include a clean build recipe and TeX/package versions. Preserve the original TeX Live 2023 failure log if it remains part of the claim.
4. **Terminology:** define or replace “boundary-supported equilibria.”
5. **Hygiene:** optionally remove unused `mathrsfs`, repair hyperref PDF-string warnings, and prune or document unused labels/references without changing mathematical content.
6. **Scope:** keep the report’s explicit limits. Do not market the targeted checks as a complete mathematical, empirical, or biological validation.

## Updated bottom line

The linked audit report’s two most consequential release findings—v37/v38 identity drift and an abstract far above the recorded venue limit—are confirmed. Its exact-certificate reproducibility gap is now closed for the checked commit, and the source/PDF text match was independently reproduced. The `mathrsfs` build failure is installation-specific and did not recur under TeX Live 2025-dev. The report should be revised accordingly, should correct its unnecessary suggestion to rename the already-v38 source file, and should add the v38 archival-deposit and chronology issues. Until release identity and venue length are fixed, v38 should not be described as submission-ready. No full mathematical referee report or biological validation is claimed.
