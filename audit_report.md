# Audit — `companion_categorical_v38.tex`

**Target:** [companion_v38/companion_categorical_v38.tex](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/companion_v38/companion_categorical_v38.tex)

**Audited artifacts:** the v38 TeX source (11,895 lines), all nine `\input` files, fourteen figures, `companion_refs_v37.bib`, the published `companion_categorical_v38.pdf` (158 pp.), and `illustrative_supplement.tex`/`.pdf`.

**Mode:** read-only. No manuscript or repository file was modified. Build checks were run on a temporary copy only.

**Date:** 2026-12-06.

---

## 1. Summary

v38 is materially improved over the earlier v31 checkpoint:

- All 90 `proposition` environments are immediately followed by proofs; the earlier data-summary "propositions" are now `computationalresult`s.
- The composition section is no longer titled "The Single Composition Theorem"; the "hierarchy" is now "Seven Model Checks".
- The HoTT section now cites `hottbook2013`, `lurie2009htt`, `riehlverity2022`, and `lurie2017ha`.
- The `c_1 = \pi` assertion is now explicitly "derived for this declared prototype" (`companion_categorical_v38.tex:5689`), and the half-turn wording distinguishes a vector half-turn from frame-orientation reversal (`:3725-3726`).
- The Zenodo description now correctly says the archived ZIP contains v14, not the present manuscript (`:30-35`, `:11869-11870`).
- The new v38 global-selector result is carefully scoped: it proves a positive upper bound and explicitly does not prove a global sign (`global_outer_certificate_bridge.tex:16-21`; `companion_categorical_v38.tex:11493`).

No definite mathematical contradiction was found in the sampled core arguments or in the new global-selector material. The remaining defects are release identity, abstract length, and build/reproducibility hygiene.

---

## 2. Findings

### S1 — must fix before treating v38 as submission-ready

#### F-01. The v38 artifact still identifies itself as v37 (and parts as v16/v32)

| Artifact | Value | Evidence |
|---|---|---|
| File name / header | v38 | `companion_categorical_v38.tex:2` |
| Revision checkpoint | **Version 37** | `companion_categorical_v38.tex:244` |
| Published v38 PDF, p. 1 | **Version 37** | extracted from `companion_categorical_v38.pdf` |
| Supplement source and PDF, p. 1 | **v37 companion manuscript** | `illustrative_supplement.tex:20`; extracted from `illustrative_supplement.pdf` |
| Bibliography file | `companion_refs_v37` | `companion_categorical_v38.tex:11893` |
| Bibliography header | v16, "used via companion_refs_v16" | `companion_refs_v37.bib:1-3` |
| Change log | stops at `V32` | `companion_categorical_v38.tex:3`; last entry `V15` at `:28` |
| Data availability | v38 | `companion_categorical_v38.tex:11870-11871` |

The most prominent box on page 1 of the published PDF says "Version 37". A reader cannot tell which artifact is the v38 revision, and the bibliography header is 22 versions stale. This is pure metadata drift, but it is the first thing a referee sees.

**Fix:** update the checkpoint, supplement title, bibliography header and file name, and add V33–V38 change-log entries.

#### F-02. The abstract is 395 words, while the retained change log records a 250-word venue cap

- Current abstract: `companion_categorical_v38.tex:198-233`.
- Measured length of the published abstract: **395 words**.
- The change log still states the abstract was "trimmed to the Discover Applied Mathematics cap (248 < 250 words)" at `companion_categorical_v38.tex:63-66`.

Either the target venue/cap changed and the log was not updated, or the current abstract violates the cap the document itself records. If Discover Applied Mathematics remains the target, this is a desk-rejection risk.

**Fix:** state the current venue and cap, then trim or update the log.

### S2 — will be flagged

#### F-03. An unused `mathrsfs` package is the only reason a clean build fails here

- `\usepackage{mathrsfs}` is loaded at `companion_categorical_v38.tex:111`.
- `\mathscr` is never used anywhere in the main source or its inputs (0 occurrences).
- In this TeX Live 2023 environment, the unmodified source aborts because `rsfs10.tfm` is absent:
  `! Font U/rsfs/m/n/10=rsfs10 at 10.0pt not loadable`.
- A temporary copy with only that line removed compiles (three passes, BibTeX) with **0 undefined references and 0 undefined citations**.

This is not a mathematical flaw, but it is a needless hard dependency that blocks a clean build. A submission package should either drop the unused package or pin/install `rsfs`.

#### F-04. The new exact certificate could not be independently rerun here

- The manuscript says the checker and certificate data are supplied: `global_outer_certificate_bridge.tex:24-31`.
- The verifier `global_selector_explore/verify_global_outer_bound.py:8` imports NumPy.
- This environment has no NumPy and no `pip`, so the 321-interval/9-competitor check was not rerun.

What was checked independently:

- The competitor–secant lemma is correct as stated (`global_outer_certificate_bridge.tex:5-13`).
- The component fractions subtract exactly to the displayed total:
  `438016292612009/500000000000000 - 213930797324153/250000000000000 = 10154697963703/500000000000000 ≈ 0.020309395927406 < 0.021`.
- The positive bound is correctly described as not proving a sign.

This is an evidence-reproducibility gap, not a found error. Release should rerun the verifier with pinned dependencies.

#### F-05. "Boundary-supported equilibria" is abstract-only terminology

- Abstract: "computer-assisted local stability certificates for three boundary-supported equilibria" (`companion_categorical_v38.tex:220-221`).
- Body: "a locally exponentially stable projected equilibrium for each network" (`:9159`).
- The exact term "boundary-supported" occurs nowhere else in the source or supplement.

The count (three) is consistent, but the abstract introduces a term the body never defines. Minor, but a referee may ask what "boundary-supported" adds.

### S3 — hygiene

#### F-06. Structural statistics

Mechanical scan of the main source and its inputs:

- 462 labels; 660 references; **0 missing references**.
- **0 missing citations**, **0 missing figure files**, **0 missing input files**.
- 185 labels are never referenced (39 `eq:`, 76 `rem:`, 30 `prop:`, 18 `sec:`, etc.).
- 16 bibliography entries are never cited.
- Dead macros: `\PP`, `\id` (defined, used nowhere else).
- Temporary build warnings: one underfull box at 3132–3138, a few more underfull boxes, and hyperref "Token not allowed in a PDF string" warnings. No undefined or multiply-defined labels.

None of these affects correctness; the orphan-label count is large enough to be worth one cleanup pass.

#### F-07. Spot checks that passed

- New global-selector lemma, secant bounds, and component arithmetic (above).
- Box-dual L1 lemma (`nearoptimal_selection_certificate.tex:4-16`): both inequalities follow from `h^T(v-a) ≤ ||v-a||_1`, `q^Tv = h^Tv` on `Sv=0`, and coordinatewise box bounds.
- Anchor-transfer lemma (`anchor_robustness_bridge.tex:4-13`): correct 1-Lipschitz and triangle-inequality argument.
- Tracking thresholds: `J(5) = 18/125 = 0.144 < 3/20`, `33/95 < 0.35`, `31.5/88 < 0.36` — all consistent with the stated margins.
- `prop:qbound` is now explicitly separated from the historical nearest-neighbour cloud runs (`companion_categorical_v38.tex:6353-6358`).

---

## 3. What this audit did not establish

- It is not a full 158-page mathematical referee report; it samples the core and the new v38 material.
- The exact-rational global certificate was not rerun (NumPy unavailable).
- The historical Keio/FBA pipelines and archived numerical batteries were not re-executed.
- The unmodified source does not build in this specific TeX installation because of `rsfs10`; a temp copy without the unused `mathrsfs` package does.

---

## 4. Bottom line

The v38 mathematics is presented more honestly than the v31 checkpoint, and the new global result is scoped correctly. The release blockers are not new theorems: they are the self-identification of the artifact (v37/v38/v16), the 395-word abstract against a recorded 250-word cap, and the unused `mathrsfs` dependency that breaks a clean build. Fix those three and rerun the exact certificate with pinned dependencies before calling v38 submission-ready.
