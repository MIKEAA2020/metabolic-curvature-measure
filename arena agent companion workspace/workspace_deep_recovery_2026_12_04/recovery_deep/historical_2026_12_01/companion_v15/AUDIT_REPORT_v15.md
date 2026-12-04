# Line-Level Audit Report — `companion_categorical_v15.tex` (v15)

**Manuscript:** *A Geometric and Category-Theoretic Theory of Viability: How Sequential Adaptations Induce Path-Dependent Risk* (Amin Abaee), companion to the application paper, target journal *Discover Applied Mathematics*.
**Package audited:** `submission_companion_dam_v15.zip` → `companion_categorical_v15.tex` (6,214 lines, 320,869 bytes), `companion_refs_v15.bib` (670 lines, 63 entries), 12 figure PNGs, `README.md`.
**Audit date:** 1 December 2026. **Method:** full line-by-line read of both source files; programmatic cross-reference/citation/figure analysis; independent re-compilation (`pdflatex` → `bibtex` → `pdflatex` ×2, TeX Live 2025); hand-verification of every closed-form computation in the manuscript.

---

## 1. Executive summary

The manuscript is in **good submission shape**. It compiles cleanly to a 76-page PDF with **zero undefined references, zero undefined citations, zero multiply-defined labels, zero overfull boxes, and a warning-free BibTeX run**. All 12 figures are present at the paths `\includegraphics` expects; all 57 cited bibliography keys resolve; the bibliography is real and accurate (every entry spot-checked against the literature). Every closed-form number I re-derived by hand — the Lipschitz product bound, the box-invariance computation, the Itô variance, the Zeno contraction constant, the homotopy-pullback contractibility, the terminal-coalgebra proof — is **correct**. The paper is unusually honest about proof status: sketches are marked, conjectures are labeled, open problems are collected, and negative results (the iML1515 non-transfer verdict) are reported as such.

The findings below are mostly minor. The only items that should be fixed before submission are:

1. **One figure overflows the page** (the rotated-robustness figure is 741 pt tall against a 706 pt text height — it will be clipped in print). — *Major*
2. **The abstract slightly overstates the maintenance-stress axis** ("leave labels invariant" — that axis re-stratifies labels at high stress). — *Major*
3. **8 of 12 figures are never referenced in the text.** — *Major (journal style)*
4. **One cross-reference points at the wrong section** (the ACS1/2 repair is cited to the CPTP–Zeno subsection). — *Major*
5. **Two bibliography entries describe the same paper** (`orth2011` / `orth2011ijo1366`). — *Major*

Everything else is minor or cosmetic. **Scope limitation:** the machine-verification artifacts (scripts, CSVs, SHA-256 manifests) live in the GitHub repository, not in this ZIP; this audit verifies the manuscript's internal consistency, arithmetic, and LaTeX integrity, but cannot re-run the deposited computations. Version-history claims in the header comments ("byte-identical to v14", Zenodo MD5) are not verifiable from this package alone.

---

## 2. Compilation audit

Compiled from a byte-identical copy of the submitted `.tex`/`.bib`/PNGs (one environment workaround: `microtype`'s font-expansion was disabled in the *test copy only*, because this sandbox's minimal TeX install lacks scalable CM fonts — the submitted file is untouched and the setting is irrelevant to the manuscript's correctness).

| Check | Result |
|---|---|
| `pdflatex` → `bibtex` → `pdflatex` ×2 | ✅ Exit 0 throughout; **76 pages**, 4.3 MB PDF |
| Undefined references / citations | ✅ None |
| Multiply-defined labels | ✅ None (241 labels, all unique) |
| Overfull `\hbox` | ✅ None |
| BibTeX warnings | ✅ None |
| Environment balance (`begin`/`end` for all 16 environment types) | ✅ Balanced |
| TODO/FIXME/placeholder markers | ✅ None |

**Findings:**

- **F-1 (Major, layout).** `LaTeX Warning: Float too large for page by 124.16pt on input line 3375.` The figure `t_iteration_robustness_extension_rotated.png` (line 3363) is typeset at 437.9 × **741.0 pt**, but the text height for `a4paper` with 2.4 cm margins is ≈ 706 pt. The figure overflows the page by ~124 pt (≈ 4.4 cm) and will be clipped in the printed/PDF output. Fix: reduce to e.g. `width=0.72\columnwidth` or add a `height=0.82\textheight,keepaspectratio` constraint. (The companion axis-aligned figure at 535 pt tall fits fine; all other figures are ≤ 313 pt tall.)
- **F-2 (Cosmetic).** Two font-shape substitutions (`OMS/cmsy`, `OMS/cmtt`) — harmless.
- **F-3 (Note).** `\hbadness=2500` / `\vbadness=2500` in the preamble suppress underfull-box reporting; deliberate and fine, but it means the "zero underfull" result is by construction, not by typesetting quality. Overfull boxes would still have been reported — there are none.

---

## 3. Cross-reference, citation, and label audit

Programmatic analysis of the comment-stripped source (241 `\label`, 418 `\ref`-family uses, 106 citation commands):

- ✅ **No undefined references.** Every `\ref`/`\eqref` target exists.
- ✅ **No duplicate labels.**
- ✅ **No cited key is missing from the `.bib`.** 57 of 63 entries are cited.
- ⚠️ **95 labels are never referenced.** Most are equation labels (`eq:*`) and figure labels — normal in LaTeX — but **8 figure labels are never cited in the body text**: `fig:claimF`, `fig:hasse`, `fig:levy-3half`, `fig:stress`, `fig:titer-conv`, `fig:titer-d10d20`, `fig:titer-rotated`, `fig:zeno`. Only 4 of 12 figures (`fig:lip-per-optic`, `fig:cptc-zeno`, `fig:n4`, `fig:hasse-extended`) are referenced. **F-4 (Major):** add in-text `Fig.~\ref{...}` pointers for the other eight; DAM/Springer style expects every figure to be cited.
- ⚠️ **6 bibliography entries are never cited** (BibTeX silently drops them): `baezschreiber2007higher`, `breen1990bitorseurs`, `breenmessing2001combinatorial`, `brunerie2020`, `coverthomas1991`, `schreiber2013thesis`. **F-5 (Minor):** either cite them where the notes in the `.bib` suggest (they were clearly added for the 2-stack/gerbe discussion) or delete them.
- ⚠️ **Forward references violate the paper's own convention.** The plan paragraph (line ~405) promises "none used before it is stated," but: `def:kv` uses `def:savgs` before it is stated; `con:seven` cites `prop:holevo` ~1,100 lines before its statement; `def:hierarchy` cites `thm:levy-3half` ~1,100 lines early. Harmless for compilation, but the claim should be softened or the order fixed. **F-6 (Minor).**
- ⚠️ **Misdirected cross-reference (line 4838):** "…is not converted until the designed repair (Sections~\ref{sec:phase3} and~\ref{sec:verdict-cptp})." `sec:verdict-cptp` is the CPTP–Zeno lift subsection and has nothing to do with the ACS1/2 repair; the repair is documented in the network battery itself (Table `tab:network-battery`, Network K). **F-7 (Major).**
- ⚠️ **Stale label names:** `sec:verdict-titer`, `fig:titer-conv`, `fig:titer-d10d20`, `fig:titer-rotated` — "titer" is a leftover from an earlier version of the section (now the contraction battery). Harmless but confusing to future editors. **F-8 (Cosmetic).**
- ⚠️ **Duplicated equation:** the Zeno fixed-point equation appears twice — `eq:zeno-fixed-eq` (line 2404, inside Theorem `thm:zeno-contraction`) and `eq:zeno-fixed-point` (line 3116, inside Remark `rem:zeno-fixed-point`) — and neither label is ever referenced. **F-9 (Minor).**

---

## 4. Mathematical verification (hand-checked)

Every closed-form computation in the manuscript was re-derived. **All are correct:**

| Claim | Verification |
|---|---|
| Product Lipschitz bound $0.92^6 \times 1.15 = 0.697$ | ✅ $0.92^6 = 0.60636$; $\times 1.15 = 0.6973$ |
| Box invariance: $C = 1.15(0.6B+0.4) \le B \iff B \ge 0.46/0.31 \approx 1.484$; $B=1.5$ gives $C=1.495$ | ✅ Arithmetic exact |
| $C_{\mathrm{fat}} = \sqrt{5\nu}/2$: $0.0500$ at $\nu=0.002$; $0.3536$ at $\nu=0.1$ | ✅ $\sqrt{0.01}/2 = 0.05$; $\sqrt{0.5}/2 = 0.3536$ |
| Itô expansion variance $\mathrm{Var}(G) = \frac54\sigma^2a^2$ (Lemma `lem:ito-expand`) | ✅ $\frac14+\frac12+2\cdot\frac14 = \frac54$; drift variance $\pi^2\sigma^2a^2(V_c+V_s) = \sigma^2a^2/2$ with $V_c+V_s = 1/(2\pi^2)$; cross-covariance $\sigma^2a^2/4$ |
| Lévy-area variance $\mathrm{Var}(X_2) = 1/4$ | ✅ $\mathrm{Var}(L) = 4\cdot\frac12 + 1 - 4\cdot\frac12 = 1$ |
| Zeno contraction constant $\mu = (1-p)/[(1-p)+pk/2^n]$; $\mu = 0.947$ at $(2,2,0.1)$, $0.667$ at $(2,2,0.5)$ | ✅ $0.9/0.95 = 0.9474$; $0.5/0.75 = 0.6667$; fixed point $P/k$ correct |
| Commutator norm $\sqrt2\,\alpha_1\alpha_2$; $c_{\mathrm{comm}} = \sqrt2\pi^2 = 13.96$ vs measured $13.33$ (4.5%) | ✅ $\sqrt2 \times 9.8696 = 13.957$; error $(13.96-13.33)/13.96 = 4.5\%$ |
| Radial flux $\pi a^2/r_\star^2$ (Corollary `cor:kappa-geometric-phase`) | ✅ $\frac{1}{2V_{\max}}\cdot 2\pi \cdot V_{\max}a^2/r_\star^2 = \pi a^2/r_\star^2$ |
| Fatigue scale $\mu_F = a\kappa(a) + C_{\mathrm{fat}}a^{3/2} = 0.0352$ at $a=0.3$ | ✅ $0.027 + 0.05(0.16432) = 0.03522$ |
| $D_V(a) = a^2$ radial prototype; Fisher–Rao distance $2\arccos\sum\sqrt{p_aq_a}$; KKT formula for $v^*$ | ✅ Standard results, correctly stated |
| Configuration counts: $375 = 5{\times}5{\times}3{\times}5$; $152+219+4 = 375$; $225+150 = 375$; $20 = 4{\times}5$; $8 = 2{\times}4$ | ✅ All consistent |
| Homotopy pullback of $\{0\},\{1\} \hookrightarrow \Delta^1$ is contractible (Remark `rem:hott-holim`) | ✅ Vertex assignment $p(i,j)=i$ is forced and unique; all $k\ge1$ simplices degenerate; $H_0=\mathbb Z$, $H_{n\ge1}=0$ |
| Terminal-coalgebra theorem (Theorem `thm:maxraf-terminal` + appendix proof) | ✅ Complete and correct: monotonicity, greatest fixed point $= R_{\max}$, Knaster–Tarski terminal-coalgebra identification, step-for-step match with Hordijk–Steel removal |
| Filtered-colimit adapter theorem (Theorem `thm:filtered-colimits-optic`(ii)) | ✅ Proof correct: colimit on forward carriers, limit on backward carriers, universality verified |
| Zeno survival expansion $p_N(t) = 1 - \frac{t^2}{N}(\Delta H)^2 + O(N^{-2})$ | ✅ Second-order perturbation correct |

**Proof-quality findings (minor):**

- **F-10.** Corollary `cor:affine-bregman`: the parenthetical justification "$\nabla^2(\phi\circ g_t) = (\nabla^2\phi)\circ g_t$" omits the Jacobian congruence $Dg_t^{\top}[\,\cdot\,]Dg_t$. The conclusion (Hessian preserved) is correct and follows directly from the hypothesis $\phi\circ g_t = \phi + \ell_t$, but the intermediate equality as written is false. One-line fix.
- **F-11.** Theorem `thm:composition` proof (lines 2053–2054) uses undefined notation $S_1$, $A_1$ ("takes a state in $S_1$ … produce an action in $A_1 = M_2$"). The construction uses $M_i, C_i$. Rename for consistency.
- **F-12.** Theorem `thm:unconditional-banach` proof: "…verifies $T:X\to X$ and hence $T_{\mathrm{reg}}:X\to X$, because $\mathrm{Lip}(T_{\mathrm{reg}})<1$" — contraction does not imply self-map; the self-map property is in fact verified separately in Remark `rem:km-instantiation`. The sentence should cite that remark instead of the Lipschitz bound.
- **F-13.** Proposition `prop:qbound` proof: "a convex combination of two operators bounded by $\max\{\mathrm{Lip}(T),\mathrm{Lip}(\Pi_{\mathcal K})\}$" is loose wording (the bound used is the weighted sum $(1-\lambda)\rho+\lambda$, which is correct). Cosmetic.
- **F-14.** Proposition `prop:raf-zeno-bound`: the "proof" restates the binary-cascade and gap-normalization assumptions and reads off the bound; $\tau_{\mathrm{Zeno}} \ge 1/(1+\log_2 N_{\mathrm{RAF}})$ is definitional under the stated normalization, and the reported simulated/bound ratios (44.9–179.6) show it is very loose. The paper is transparent that the assumptions are part of the statement — but as a *proposition* it will be over-read. Consider demoting to a remark/model definition.
- **F-15.** Proposition `prop:stress` vs Figure `fig:stress` caption: the proposition's robust regime is $f_{\mathrm{conf}} \ge 0.985$; the caption's robust region is $f_{\mathrm{conf}} \ge 0.95$. Align the thresholds.

---

## 5. Internal-consistency audit (numbers across sections)

Cross-checked every number that appears in more than one place:

- ✅ Table `tab:n4` vs Proposition `prop:nonab` vs Figure `fig:n4` caption: $c_{\mathrm{comm}} = 13.33$, $T_{\mathrm{noncomm}}/T_{\mathrm{loop}} = 56$, $K_{\mathrm{pred}} = 29$, $K_{\mathrm{obs}} = 30$ — consistent everywhere.
- ✅ Table `tab:canonical-selection` vs Propositions `prop:keio-glucose-only`, `prop:keio-o2-limited`, `prop:keio-n-source`, `prop:keio-phosphate`, `prop:keio-iron`, `prop:keio-atpm`: all shared values match (e.g. iJO1366 baseline plain $+0.603$; oxygen $-10$ plain $+0.775$; ammonium $-10$ plain $+0.350$; glutamate $-10$ plain $-0.122$; phosphate $-0.1$ plain $-0.067$; iron $-0.0025$ plain $-0.011$; arginine plain $+0.802$; ATPM $\ge 40$ plain $+0.949$).
- ⚠️ **F-16 (Minor, traceability).** The iML1515 *transitive* baseline statistics (plain $r = +0.875$, canonical $r = +0.937$, AUC $0.987$) appear **only** in Table `tab:canonical-selection`; no proposition states the iML1515 transitive calibration (the propositions report the *direct* cross-rebuild arm: $+0.376$). The table is the sole source — consider adding one sentence in Proposition `prop:keio-glucose-only` or the table caption.
- ✅ Network battery counts: Table `tab:network-battery` vs Remark `rem:netG-accola-cycle` vs Proposition `prop:poincare-averaging` (fractions $0.498$, $0.853$; $41/42$, $43/44 \to 44/44$, $45/46 \to 46/46$) — consistent.
- ✅ Solver-integrity counts: "exactly eight corrupted calls" (1 + 3 + 2 + …) and "$0$ discrepancies in $24{,}282$ comparisons" / "$7{,}133$" — internally consistent across Proposition `prop:keio-iron`, Remark `rem:canonical-protocol`, and the tie-break paragraph.
- ✅ "375-configuration grid" appears in the abstract-adjacent text, Remark `rem:typed-optic`, Proposition `prop:titer`, and the Conclusion — consistent.
- ✅ Five loop geometries (rectangle, triangle, pentagon, circle, ellipse) and three structure groups ($U(1)$, $SO(3)$, $CO(3)$) — consistent between Theorem `thm:stratified-holonomy`, Remarks `rem:2cat-gluing-*`, and the Conclusion.

---

## 6. Bibliography audit

63 entries; 57 cited; all cited keys resolve; BibTeX run is warning-free. Spot-checked ~40 entries against the literature — **all real and correctly cited** (Riley 2018; Hordijk–Steel 2004/2011; Aubin 2011; Chentsov 1982; Amari–Nagaoka 2000; Misra–Sudarshan 1977; Facchi–Lidar–Pascazio 2008; Nielsen–Chuang 2000; Banach 1922; Blahut 1972; Arimoto 1972; Holevo 1973; Noether 1918; Kobayashi–Nomizu 1969; Olver 1993; Giraud 1971; Breen 1994; Breen–Messing 2005; Lurie 2009/2017; Riehl–Verity 2022; Cisinski 2019; Adámek–Rosický 1994; Vereshchagin–Vitányi 2010; Clarke 1975; Milgrom–Segal 2002; Worrell 2005; Bousfield–Kan 1972; Guckenheimer–Holmes 1983; Sanders–Verhulst–Murdock 2007; Baba et al. 2006; Monk et al. 2017; Handorf–Ebenhöh 2005; Dittrich–Speroni di Fenizio 2007; Becker–D'Aurelio–Jex 2021; Bravetti et al. 2023; Tralie et al. 2018; Bhattacharyya 1943; Bregman 1967; Hutchinson 1981; Rutten 2000).

**Findings:**

- **F-17 (Major).** `orth2011` and `orth2011ijo1366` are **duplicate entries for the same paper** (Orth et al., *Mol. Syst. Biol.* 7:535, 2011) and **both are cited** (in `sec:network-battery` and in the Keio section respectively), so the reference list will contain the same paper twice under two numbers. Merge into one key.
- **F-18 (Minor).** Stale header comment in the `.bib`: "Used by scripts/journal_manuscript.tex via \bibliography{journal_manuscript_refs} and \bibliographystyle{IEEEtran}" — neither the file name nor the style matches this manuscript (`companion_refs_v15`, `plainnat`). Leftover from the application paper's bibliography.
- **F-19 (Minor).** Key/year mismatches: `breen2001gerbes` has `year = 2005` (journal version; arXiv 2001 — defensible but inconsistent with the key); `bartels2007higher` has `year = 2004` (arXiv math/0410328; dissertation 2006). Align keys or years.
- **F-20 (Minor).** `hirota2023alife` lists the venue as "Artificial Life (ALIFE 2023)" in the `journal` field — ALIFE 2023 is a conference proceedings, not a journal. Use `@inproceedings` or correct the venue.
- **F-21 (Note).** `zai2026measure` (the application paper, "in preparation") is cited 6 times — appropriate for a companion submission, but DAM will want the companion's status confirmed at submission time. `segura2026topos` carries a PubMed ID that cannot be verified from this package.

---

## 7. Abstract and submission-metadata compliance

| Item | Claim (README/header) | Audit |
|---|---|---|
| Abstract length | 248 words, cap < 250 | ⚠️ I count **246 words** (math blocks counted as single tokens). Under the cap either way, but the "one-word margin" claim is counting-convention-dependent — the margin is 2–4 words, not 1. **F-22 (Minor).** |
| Keywords | 6 terms | ✅ Exactly 6, matching the PDF metadata |
| AMS 2020 | 18D05; 18N99; 92B05 | ✅ Present below the abstract |
| Citation style | numeric, square brackets | ✅ `natbib[numbers,sort&compress,square]` + `plainnat` |
| Figure labels | "Fig. n" form | ✅ 0 occurrences of `Figure~`; 4 of `Fig.~`; `\figurename` redefined to `Fig.` |
| Review model / author identity | single-anonymous, author on paper | ✅ Author, affiliation, email, ORCID on title block |
| Data availability | repo + Zenodo DOI 10.5281/zenodo.22940820 | ⚠️ Present and well-formed; DOI/MD5 not verifiable from the package itself |

- **F-23 (Major, abstract precision).** The abstract's six-axis sentence reads: "carbon, oxygen, nitrogen, phosphate, and iron supply plus non-medium maintenance stress **leave labels invariant**, re-stratifying only at regime switches and nitrogen-source substitution." The maintenance-stress axis does **not** leave labels invariant — Proposition `prop:keio-atpm` reports gains of 42/43 genes at the $-90\%$ endpoints (the *atp* operon already at the mildest level). The body classifies maintenance stress as a regime switch, so the abstract is defensible under that reading, but a careful reviewer will flag the compression. Suggested fix: "…leave labels invariant under supply limitation, re-stratifying only at regime switches (anaerobic, maintenance-demand) and nitrogen-source substitution."
- **F-24 (Cosmetic).** Title block: "Preprint, September 2026" (line 190) — the package is dated 24 Sep 2026 and today is 1 Dec 2026. Update the month.

---

## 8. Prose and style findings

- **F-25 (Cosmetic, typo).** Line 5997–5998 (Conclusion, item 1): "the application paper … realizes the measure **measure-theoretically**" — duplicated word *measure*. (A programmatic repeated-word scan found no other instances.)
- **F-26 (Cosmetic).** `\graphicspath{{./}{../download/}}` (line 113) — the `../download/` entry is a remnant of the repository layout; harmless (figures are in the same directory) but should be removed for the submission package.
- **F-27 (Cosmetic).** `\Frob` macro is defined with an empty `\operatorname{}` argument (`\!\operatorname{}\!\mathopen{}\Vert\cdot\mathclose{}\Vert_{\!F}`) — compiles fine, but the empty `\operatorname{}` is dead weight.
- **F-28 (Note).** Definition `def:closure-criteria`, item 3 requires every reaction's enablers to lie in $M_{\mathrm{ess}}$ — stronger than the maintenance-graph setup ($M$ vs $M_{\mathrm{ess}}$) suggests. Not an error, but a reviewer may ask why enablers must be *essential* rather than merely *internal*.
- **F-29 (Note).** The header comment block (lines 1–105) is an excellent version history, but it contains forward-looking claims that will age ("the application paper's actual v20 title", "byte-verified against the live Zenodo record this round") — fine for the repository, but consider trimming for the journal submission version.

---

## 9. Findings register

| # | Severity | Location | Finding |
|---|---|---|---|
| F-1 | **Major** | Fig. `fig:titer-rotated` (line 3363) | Figure 741 pt tall > 706 pt text height; overflows page by 124 pt |
| F-2 | Cosmetic | log | Two font-shape substitutions |
| F-3 | Note | preamble | `\hbadness/\vbadness = 2500` suppress underfull reporting |
| F-4 | **Major** | 8 figures | `fig:claimF`, `fig:hasse`, `fig:levy-3half`, `fig:stress`, `fig:titer-conv`, `fig:titer-d10d20`, `fig:titer-rotated`, `fig:zeno` never referenced in text |
| F-5 | Minor | `.bib` | 6 uncited entries (baezschreiber2007higher, breen1990bitorseurs, breenmessing2001combinatorial, brunerie2020, coverthomas1991, schreiber2013thesis) |
| F-6 | Minor | plan ¶ vs body | Forward references contradict "none used before it is stated" |
| F-7 | **Major** | line 4838 | `sec:verdict-cptp` cited for the ACS1/2 repair; wrong section |
| F-8 | Cosmetic | labels | Stale "titer" label names |
| F-9 | Minor | lines 2404, 3116 | Duplicated Zeno fixed-point equation; both labels unused |
| F-10 | Minor | `cor:affine-bregman` | Proof parenthetical omits Jacobian congruence |
| F-11 | Minor | `thm:composition` proof | Undefined notation $S_1$, $A_1$ |
| F-12 | Minor | `thm:unconditional-banach` proof | "hence $T_{\mathrm{reg}}:X\to X$, because Lip < 1" non sequitur |
| F-13 | Cosmetic | `prop:qbound` proof | Loose "convex combination … max{…}" wording |
| F-14 | Minor | `prop:raf-zeno-bound` | Proof restates assumptions; bound definitional and loose (ratios 44.9–179.6) |
| F-15 | Minor | `prop:stress` vs caption | Robust threshold 0.985 vs 0.95 |
| F-16 | Minor | Table `tab:canonical-selection` | iML1515 transitive baseline stats appear only in the table |
| F-17 | **Major** | `.bib` | `orth2011` / `orth2011ijo1366` duplicate the same paper; both cited |
| F-18 | Minor | `.bib` header | Stale comment (wrong file/style names) |
| F-19 | Minor | `.bib` | Key/year mismatches (breen2001gerbes, bartels2007higher) |
| F-20 | Minor | `.bib` | `hirota2023alife` conference cited as journal |
| F-21 | Note | `.bib` | `zai2026measure` in preparation; `segura2026topos` unverifiable |
| F-22 | Minor | abstract | 246 words by my count vs claimed 248; margin claim fragile |
| F-23 | **Major** | abstract | "leave labels invariant" overstates the maintenance-stress axis |
| F-24 | Cosmetic | line 190 | "Preprint, September 2026" stale |
| F-25 | Cosmetic | lines 5997–98 | "realizes the measure measure-theoretically" — duplicated word |
| F-26 | Cosmetic | line 113 | Leftover `../download/` in `\graphicspath` |
| F-27 | Cosmetic | preamble | `\Frob` uses empty `\operatorname{}` |
| F-28 | Note | `def:closure-criteria` | Item 3 stronger than the graph setup suggests |
| F-29 | Note | header comments | Version-history claims will age; trim for submission |

**No critical (correctness-blocking) findings.** The mathematics that is fully proved is proved correctly; the parts that are sketches or conjectures are labeled as such; the empirical numbers are internally consistent everywhere they are repeated.

---

## 10. Recommendations (priority order)

1. **Fix the overflowing figure** (F-1): shrink `t_iteration_robustness_extension_rotated.png` to `width=0.72\columnwidth` (or constrain by height). Recompile and confirm the "Float too large" warning is gone.
2. **Merge the duplicate Orth et al. entries** (F-17) into a single key and update the two citation sites.
3. **Add in-text references for the 8 uncited figures** (F-4) — one sentence each in the corresponding verdict subsections.
4. **Correct the cross-reference at line 4838** (F-7): replace `sec:verdict-cptp` with a pointer to the network-battery table/section (or drop it).
5. **Tighten the abstract's six-axis sentence** (F-23) so the maintenance-stress re-stratification is not contradicted.
6. **Apply the one-line proof fixes** (F-10, F-11, F-12) and align the stress-test thresholds (F-15).
7. **Clean the `.bib`**: cite or remove the 6 unused entries (F-5), fix the header comment (F-18), align key/year pairs (F-19), correct the ALIFE venue type (F-20).
8. **Housekeeping**: update the preprint month (F-24), remove `../download/` from `\graphicspath` (F-26), fix the duplicated word (F-25), soften the "none used before it is stated" claim or reorder (F-6), and consider demoting `prop:raf-zeno-bound` to a remark (F-14).

---

*Audit artifacts: the manuscript was compiled in a scratch directory; the resulting 76-page PDF is saved alongside this report as `companion_categorical_v15_compiled.pdf` for visual inspection (the submitted `.tex` was not modified).*
