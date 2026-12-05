# Audit — `companion_categorical_v31.tex`

**Target:** `arena agent companion workspace/v31_sweeping_wellposed_bridge/companion_categorical_v31.tex`
(11,768 lines; 147 pp. built; SHA-256 `350278e3…d6bfcf`).
**Also inspected:** `dynamical_tracking_bridge.tex`, `sweeping_wellposed_bridge.tex` (both `\input` into the
body), `companion_refs_v17.bib`, the `.aux`/`.log`/`.bbl`/`.toc`, `illustrative_supplement.pdf` (text
extracted), the `V30_`/`V31_` reports, the `build_v31_pass*.txt` logs, the committed `.json`/`.txt` result
files, and the `download/` evidence set.
**Status:** read-only audit. **Nothing in the manuscript tree was modified.** Line numbers are for the source
as committed at `b259af2`.

Reproduce the mechanical checks with `audit_tools/` (see `audit_tools/README.md`).

---

## 0. Summary

This document is much more careful than its own framing and much less finished than its build implies.
Three things are simultaneously true.

1. **The mathematics I could check is correct.** I independently re-derived the results that carry the most
   weight and are cheapest to falsify — the Fisher-minimal lift and both published small-loop coefficients,
   the exact Brownian variance decomposition and the chord-closure law, the closed-form `SO(3)` commutator,
   the Fisher–Rao boundary limit — and every one reproduces. The new §18 numbers match their committed JSON
   to the last digit, including a `6.864586349353274e-08` mass residual.
2. **The framing is roughly fifteen revisions behind the content.** The revision box on page 1 says
   "Version 22"; the availability statement says "v21"; the bibliography file is v17; the abstract asserts
   things that occur nowhere in 11,768 lines of body text; and the paper's central "hierarchy",
   "composition theorem" and "∞-categorical extension" are named more strongly than their content supports.
3. **The evidence chain is partly outside the submission.** The load-bearing numbers come from artifact
   trees that are not shipped next to the manuscript, and the Zenodo deposit cited as the archive contains
   v14 files, not the v26 package the header describes.

Severity: **S1** = must fix before any submission; **S2** = a referee will flag it; **S3** = polish.

A note on what follows: I withdrew two candidate S1 findings during this audit because they did not survive
verification — the appendix numbering is **correct** (the §20 `enumerate` closes at L. 11658, before
`\appendix` at 11661), and Introduction L. 298–301 refers to the *historical wall* examples, not to the
Fisher readout example. Neither is a defect. Everything below was re-checked after that.

---

## 1. What survives independent check

| Claim | Where | How checked | Result |
|---|---|---|---|
| `[H₁,H₂] = (3/4)∂_y` at `(x,y,θ₁,θ₂) = (1/3,1/3,1/3,0)` | `rem:fisher-invisible-curvature`, L. 2597 | `loop_check.py`: order-4 RK around lifted squares, a = 0.02 / 0.01 | 0.725 → 0.737 → 0.75 ✔ |
| `104/225` at `(1/4, 1/10)` | `ex:fisher-readout-v23`, L. 2743 | same | 0.4477 → 0.4547 → 0.4622 ✔ |
| bracket is purely vertical, `∂/∂x ≡ 0`, and reverses sign under loop reversal | L. 2746–2754 | same (`12`-loop vs `21`-loop) | ✔ |
| `Var G = 5/4`, `Var X₂ = 1/4`, `Cov(G,X₂) = 0`, `G_chord = G − ½W₂(1)`, `Var G_chord = 2`, `Cov(G_chord,X₂) = 0` | `lem:ito-expand` L. 5893; `prop:brownian-chord-closure` L. 5945 | `mc_check.py`, 2·10⁵ paths × 200 steps | 1.243 / 0.2483 / −0.0008 / 1.9904 / −0.0019 ✔ |
| `‖R₁R₂−R₂R₁‖_F = 4√2·√(t(1−t))`, `t = sin²(a/2)sin²(b/2)`; `√2|ab|` near 0; zeros at the stated angles | `prop:exact-so3-comm` L. 5558 | `so3_check.py`, 3000 random (a,b) | max dev. 6·10⁻¹⁶ ✔ |
| `√2π² = 13.9577…` | `fig:n4` caption L. 5660 | same | 13.957728 ✔ |
| Fisher–Rao boundary ratio → `8/3`; `|Dd_∂(F)| = (16/3)√y + O(y^{3/2})` | `ex:fisher-readout-v23` L. 2764 | direct evaluation, y = 10⁻²…10⁻⁸ | 2.6399 → 2.6667 ✔ |
| §18: `1.428…e-6` box, `6.864…e-08` mass, one `solved inaccurate`, biomasses `0.80216/0.80132/0.80002` and `0.87114/0.87010/0.87136`, toy `1.3606e-2 → 3.8523e-4` | `sweeping_wellposed_bridge.tex` | `metabolic_loop/*_results.json` | exact ✔ |
| K-thresholds `0.625`–`30.523`, `2224.82`, `1656.27`, convolution roots `2.673–2.862` | §17 | the two JSONs; recomputed `(M_f + M_r)/|Δ|` for all six rows | exact ✔ |
| E12 Keio headline `r = +0.370`, `ρ = +0.390`, partial `+0.364`, CI `[0.351,0.389]`, `AUC 0.9532`, `n=411/87`, confusion `(307,17,21,66)` | `prop:keio-e12` L. 9522 | `download/novelty_keio_validation_e12_results.json` | exact ✔ |
| E15 direct validation `r = +0.085 (p = 3.3e-3)`, `ρ = +0.228 (p = 9.6e-16)`, `AUC 0.713`, held-out `0.757`, `(58,265,3,36)`, `n=1206` | `prop:keio-e15` L. 9546 | `…/keio_pass4/novelty_keio_direct_e15_results.json` | exact, after noticing the CSV key order is `(tp,fp,tn,fn)` not `(tn,fp,fn,tp)` ✔ |
| `prop:raf-finite-witness`, `thm:maxraf-terminal` (i)–(v) with its appendix proof, `thm:raf-coreflection`, the 31→6→2048→16 enumeration counts | §2, §11, §10.3 | read closely | correct |
| `prop:fatigue-prefix-risk` (Cantelli + union bound), `prop:contraction-conservation-obstruction` | §5, §7 | read closely | correct |

Mechanically confirmed across the whole file: **0** missing `\ref`s, **0** missing citations, **0** missing
figure files, **0** duplicate labels, **0** wrong-type cross-references (this is worth saying: 438 labels and
245 `\ref`s, all consistent), and no `LaTeX Warning`, `Undefined`, or `Overfull` in the log beyond three
`Underfull \hbox`.

The paper's "honesty apparatus" — matched walls vs physical resets, the separation of `κ_V`, `κ_op(a)` and
`D_V`, and the insistence that reproducing code output is not validation — is genuinely good and is why the
mathematical core is defensible. Nearly every finding below is a case where that apparatus was not applied
to the paper's own framing.

---

## 2. Findings

### S1 — must fix before any submission

#### F-01. Five different versions in one file (S1)

| Artefact | Value |
|---|---|
| filename / intended version | **v31** |
| title block, L. 232 | `Preprint, December 2026` |
| revision box, L. 238 | `**Version 22** is a research revision…` |
| file header, L. 2 | `companion_categorical_v21.tex` |
| data availability, L. 11744 and L. 11750 | `the present **v21** revision`; `final archived **v21** package` |
| `\bibliography{…}`, L. 11766 | `companion_refs_v17` |
| supplement title page | `Accompanying the **v22** companion manuscript` |

The most prominent text on page 1 is wrong by nine versions. Pure text fix, but it is the first thing anyone
sees.

#### F-02. The Zenodo claim is false in a checkable way (S1)

Header L. 27–37: "version DOI `10.5281/zenodo.22940820`; the deposited file is the **v26 submission ZIP**,
MD5 `6fa2d8d0…afad63`, CC-BY 4.0, concept DOI `10.5281/zenodo.22940819` — byte-verified against the live
Zenodo record this round."

I fetched the record. The MD5 **is** `6fa2d8d08386daeef563328fdfafad63` — so the checksum claim is honest.
But the deposit is a **Dataset**, version **v1**, published **2026-09-24**, and its file list is
`companion_categorical_v14.tex`, `companion_refs_v14.bib`, and `claim_*_v16`/`v17` figures. It contains the
**v14** companion, not a v26 submission. Either the header misdescribes the archive or the record is
misdescribed by itself; in both cases the availability paragraph (L. 11740–11750) inherits the error, and
its careful hedge ("must not be presumed to contain the present v21 revision") buries the fact that what *is*
there is v14. The concept DOI is mentioned only in the header, never linked in the availability paragraph.

#### F-03. Two new sections sit inside a list, between §16 and the Conclusion (S1)

`\input{dynamical_tracking_bridge}` (L. 11386) and `\input{sweeping_wellposed_bridge}` (L. 11388) appear
**before** `\section{Conclusion}` (L. 11390), yet the `.toc` and `.aux` number them **17** and **18**, i.e.
after §16 and before Conclusion. (The §20 `enumerate` is *not* left open — it closes at L. 11658 and
`\appendix` works correctly, numbering the terminal-coalgebra proof `A`; I checked.) That mismatch between
source order and number order is legal LaTeX and invisible in the PDF, but it means the two newest sections
were dropped into the file without touching anything else:

* §20's twelve open problems (L. 11499–11656) were all written pre-§17/§18 and never mention constrained
  tracking, moving polyhedra, Hoffman constants or sweeping processes — the paper's newest material generates
  no stated open problems.
* The Introduction's "Plan of the paper" (L. 392–424) and "Contributions" (L. 276–343) skip both sections
  entirely; neither new bib entry appears in the Introduction.
* `thm:projected-continuous-limit`-type material in §18 is therefore presented nowhere as a contribution,
  even though the abstract claims "we also derive the projected continuous-time limit of the clipped
  simulator".

**Fix:** move both `\input`s above the Conclusion, add them to the plan and contribution list, and give §17/18
at least one item each in §20.

#### F-04. The abstract asserts five things the body does not contain (S1)

Abstract, L. 205–230, versus the body:

* **"two finite RAF enumerations"** — there are **three** (§10.2 at `|M|=5` → 6 RAFs; §10.3 at `|M|=7` →
  6 RAFs / 7 covers; the `|M|=13` count at L. 7219 → 16 RAFs / 21 covers). The abstract's own count is wrong.
* **"a reachability–channel model"** and **"a residual-dependent coend optic with an effect-valued
  decoder"** — each string occurs in the entire manuscript **exactly once**: in the abstract. `grep` finds no
  `effect-valued` and no `reachability--channel` anywhere else in 11,768 lines. No body result answers to
  these names.
* **"three boundary-supported equilibria"** — the body (`rem:projected-certificates`, L. 9080) certifies "a
  locally exponentially stable projected equilibrium for **each network**" with active upper-face sizes
  10, 10, 28. Three is right, but the abstract's concrete count is never tied to the body's H/I/J structure,
  and the body never says "boundary-supported".
* **"sharpen every rank-level statistic"** — this is `prop:keio-e12`'s last clause and it is *true* for the
  glucose-only re-run (`AUC 0.9769` vs `0.9532` in the pinned JSON). But the abstract uses the **0.953**
  figure, which is the *in-model* E12 arm the paper spends §13.7 arguing is circular (its `κ_flux` imports
  the knockout outcome). An abstract cannot cite as validation the number the body calls circular and omit
  the number that survives.

The abstract also drops the document's best hedging: it never says the historical batteries were not rerun.

#### F-05. Three results carry the wrong environment, one of them dangerously (S1)

Eight `\label` prefixes disagree with their environment, but three are substantive rather than cosmetic:

| Line | Environment | Label | Consequence |
|---|---|---|---|
| 8062 | `remark` | `conj:functorial-realization` | a conjecture declared as a remark, against the paper's own status convention (L. 384–387) |
| 8111 | `conjecture` | `thm:hott-composition` | a conjecture whose label says **theorem**; it is cited in the Contributions (L. 337) as "Conjecture~\ref{thm:hott-composition}" — the prose is right, the key is not |
| 8707 | `proposition` | `cor:hott-fixedpoint` | a proposition with a corollary's label |

The `thm:hott-composition` case is the damaging one: anything that harvests labels (reference managers,
extraction scripts, later revisions) will record the paper's central ∞-categorical claim as a proved theorem.
The other five (`rem:` carrying `eq:`, `prop:`, `conj:`, `ex:`) are cosmetic but should be normalised in the
same pass.

#### F-06. Ten "Propositions" are data summaries with no proposition in them (S1)

`prop:keio-e12`, `-e15`, `-e16`, `-glucose-only`, `-o2-limited`, `-n-source`, `-phosphate`, `-iron`, `-atpm`,
plus `prop:claimF`, are `proposition` environments containing only reported numbers and **no proof**, e.g.
`prop:keio-e12` is literally "the CSV says `289/1367 = 21.1%`, `AUC 0.953`, confusion `(307,17,21,66)`".

The document's own convention (L. 383–387) is that theorem-level claims are labelled by proof status —
complete, reduced-to-cited-theory, sketch, or computationally verified. Empirical reporting belongs in a
table or a `remark`. As it stands, 90 of the 164 `theorem`/`proposition`/`corollary`/`lemma` environments are
unproved, and the numbered-Proposition machinery implies otherwise.

#### F-07. The supplement cited 18 times is a v22 document, without source (S1)

`illustrative_supplement.pdf` (the only supplement in the directory — no `.tex` is shipped) titles itself
"Accompanying the **v22** companion manuscript". Its structure matches the v22-era text (kink/wall transport,
seven maps, Zeno, RAF, the `T_iter` box `[−1.5,1.5]^d`, the product bound `0.92⁶·1.15 < 0.698`). The
manuscript cites it 18 times for material that post-dates v22, including `prop:seven-section-action`'s
anchoring (L. 8560), `rem:poincare-averaging`, `prop:ordinary-equivariant-kink-obstruction` (L. 11508), and
the fixed-feedback reselection counterexample (L. 11621). Some of those footholds are in the PDF; some are
not ("finite-envelope", "seven-map", "non-idempotent", "Phase III" are absent from the extracted text). With
no v31 source, a referee cannot determine which claims the supplement actually supports.

### S2 — a referee will flag these

#### F-08. `c₁ = π` is asserted as derived, but the "prototype connection" is never written down (S2)

L. 5623: "The value `c₁ = π` is derived (the **holonomy mean of the prototype connection**)". That phrase has
no antecedent. `rem:n3-n4` (L. 498) describes the structure groups but never supplies a connection, a
curvature normalisation, or a loop family; the only explicit prototype connection in the paper is
`A = (F/2)(x dy − y dx)T_z` inside the *historical-wall* remarks (L. 1304, L. 1395), which exist to be
reassessed. Meanwhile `def:hierarchy` (B) uses `H(a) = πa²` and a "unit-curvature prototype" as if both were
defined. "`c₁ = π`" is being reported as a theorem when it is a stipulation.

#### F-09. The structure-group story contradicts itself at `n = 3` and `n = 4` (S2)

* `rem:n3-n4` (L. 498–513): at `n = 3` the prototype is `SO(2)`, `so(2)` is one-dimensional, "the non-abelian
  signature (Claim F) is then unobservable". At `n = 4` the prototype is `SO(3)`. Consistent in itself.
* `def:struct` (L. 461) then says the Fisher–Rao frame bundle is `O(r)`, reducing to `SO(r)` only if oriented.
  A `SO(2)` structure group on a 2-dimensional fiber has a **trivial adjoint action**, so *every* `SO(2)`
  holonomy is central and the "abelian" verdict at `n = 3` is vacuous rather than informative: there is no
  non-commuting pair to fail to observe. The paper treats that vacuity as a *prediction*.
* `def:hierarchy` (B) is where this bites: "In the unit-curvature prototype the unwrapped rotation angle is
  `H(a) = πa²`; a first half-turn occurs at `a = 1`. A rotation through `π` sends a direction to its opposite,
  **but does not reverse frame orientation: every element of `SO(2)` has determinant `+1`.**" The final clause
  refutes the sentence it is defending — a rotation by `π` *is* the half-turn the item is about, and if it
  "does not reverse frame orientation" then "half-turn" is the wrong word. The item needs to distinguish
  *vector* half-turn from *frame* orientation reversal explicitly, or drop one of the two claims.

#### F-10. "The Seven-Claim Falsification Hierarchy" is neither ordered nor populated (S2)

`def:hierarchy` (L. 3660–3713) defines A–G and then states "These tests are **not proved logically
cumulative**" (L. 3714), which contradicts both the section title and the abstract's "falsifiable hierarchy".
§8 then executes only the E/F/G arms plus the `T`-contraction battery; **A, B, C, D appear only inside the
synthetic `tab:n4`**. A "hierarchy" that is not ordered, not cumulative, and not run for four of its seven
members is a taxonomy. Rename it, or run A–D.

#### F-11. "The Single Composition Theorem" restates associativity of optic composition (S2)

`thm:composition` (L. 3980) proves that a seven-fold composite of optics is an optic — true, and it is
Riley's Proposition 2.3 iterated. The proof is four lines of associativity. It is nevertheless the paper's
headline ("**the single composition theorem**", Sec. 6 title, abstract, Contributions (v)), and it is credited
with "typing seven bridges" whose maps the paper spends its length saying are not constructed. The real
content is `cor:unification` (Banach) and `thm:zeno-contraction`; neither uses the seven-fold structure.
This is the largest gap between the abstract's rhetoric and the body's logic.

#### F-12. §12 invokes homotopy type theory without citing it (S2)

The section `$\infty$-Categorical Extension via Homotopy Type Theory` (L. 8081–8954, ~875 lines) contains
exactly **one** citation: `lurie2017ha`, for symmetric monoidal ∞-categories. The bibliography holds
`hottbook2013`, `lurie2009htt`, `cisinski2019`, `riehlverity2022`, `rutten2000`, `bartels2004higher`,
`milgromsegal2002`, `giraud1971cohomologie`, `bousfield1972`, `breen1994classification`, `breen2005gerbes` —
19 uncited entries, and they are overwhelmingly the theory references this section needs. `thm:finite-higher-
feedback` uses "the homotopy-coherent nerve of a simplicial category" with no reference. A section titled
"via Homotopy Type Theory" that never cites the HoTT book is a credibility problem that one line per
reference would fix.

#### F-13. The E12 statistic the abstract relies on is the one the body calls circular (S2)

`rem:operational-curvature` (L. 3456) states the principle: an "indicator-masked gene-knockout statistic that
imports the same essentiality label used as its outcome is circular for that prediction". L. 9506 then
introduces the *unmasked* `κ^flux_V` as the fix. But `κ^flux_V` still requires running the knockout and
differencing its flux solution against wild type, so the "predictor" of a knockout is computed from that
knockout's own LP solution. `rem:operational-curvature` is right that this is no longer *circular*; it is
still a **post-hoc residual descriptor**, and the paper never says so in those words while the abstract calls
the result "genome-scale validation". The unmasked/unmasked distinction is doing less work than the text
implies.

#### F-14. `prop:keio-e16`/E15's confusion matrix is transposed against its own source (S2)

`prop:keio-e15` reports `(58,265,3,36)` in the paper's `(tn, fp, fn, tp)` convention. The shipped JSON stores
`{"tp":36,"fp":265,"tn":58,"fn":3}`, i.e. `(tn,fp,fn,tp)` **as printed from the JSON's own keys**. The values
agree once the permutation is spotted, but the JSON's *storage* order and the paper's *display* order differ,
and no `rem` reconciles them — in a subsection (`rem:keio-record-reconciliation`) whose entire purpose is to
reconcile record-level joins. Any reader regenerating the table will think one number is wrong.

The same subsection reports `289/1367` essential throughout, while the shipped
`novelty_keio_validation_e12_results.json` has `n_essential = 289` and `essential_fraction = 0.21141`. ✔
consistent — worth noting explicitly *because* the neighbouring E15 numbers needed a permutation to match.

#### F-15. `thm:uniform-lex-lp-selector` is generic, the use is not (S2)

`thm:uniform-lex-lp-selector` (L. 1701) is a generic-`θ` result: uniqueness holds "outside a finite union of
proper hyperplanes", and `η₀` is "not claimed to be known numerically for any deposited model". `prop:lex-
generic` (L. 10405) then uses it to justify the *actual* deterministic tie-break applied to iJO1366. The
theorem's exceptional set is unknown for that model, so the actual tie-break is not certified by it — the
paper says so inside the theorem and forgets it two thousand lines later. Same pattern in `prop:tangent-
sequential-v27` (L. 11046) → `rem:tangent-model-v27` (L. 11147): a scaling theorem, then a
tolerance-classified numeric chain, with the link asserted rather than traced.

#### F-16. The archived `T_iter` bound does not apply to the archived runs (S2)

`prop:qbound` (L. 6292) bounds the contraction of the Krasnoselskii–Mann-averaged composite by a product of
`Lip(f_i)` over a compact convex set `X` mapped into itself. §8.6 then notes (L. 6287) that "the historical
point-cloud runs instead use different forward maps and update each finite cloud by nearest neighbours in
the current cloud, **not projection onto the fixed convex set `K`**". A nearest-neighbour cloud map is not
Lipschitz, so the bound does not cover the runs whose numbers appear in the same subsection. The text admits
this in passing but the thesis ("conditional contraction, with certified bounds") still reads as if the two
were the same object.

### S3 — polish and hygiene

#### F-17. 188 orphan labels (S3)

43 % of all labels are never `\ref`'d: 40 `eq:`, 19 `sec:`, 2 `fig:`, 2 `tab:`, and 125 environments. The
consequential ones:

* `prop:raf-finite-witness` — a fully proved proposition, never cited.
* `rem:n3-n4` — the paper's explanation of the `n = 3 → n = 4` transition, never cited (and it is the only
  place the `SO(2)`/`SO(3)` story is told).
* `rem:regime-delineation`, `rem:gluing-proof-status` — the two remarks that delimit the paper's central
  wall theorems.
* `def:lindbladian`, `def:persistent-homology-contractibility`, `def:smooth-envelope`, `def:kappa-closure`,
  `def:deflationary` — definitions introduced and then never used by name.

#### F-18. Dead macros and a formatting wart (S3)

`\kmu`, `\SAVGS`, `\RAF`, `\sgn` are declared and effectively unused (`\kmu` occurs once, in its own
definition); `\normF` is never used at all. `\Frob` appears once (L. 5526) and expands to `‖·‖_F` with a
stray empty operator between the two delimiters — a rendering wart, not an error.

#### F-19. Evidence paths that do not exist as shipped (S3)

L. 9097 and L. 9115 point the reader to `evidence/v16_adjudication/` for the interval certificates. There is
no `evidence/` directory beside the manuscript; the certificates live in other pass directories
(`workspace_backup_2026-12-01/companion_v17/evidence/`, `merit_pass*/evidence/`). The §17/§18 artifacts, by
contrast, **are** shipped and present (`metabolic_loop/tracking_dynamics_check.py`,
`endpoint_convolution_check.py`, `sweep_catching_up.py`, `sweep_toy_convergence.py`), which is why §18 was
fully checkable and §13's certificates were not.

#### F-20. Small prose defects (S3)

* L. 11662–11664: `\section{Proof of the Terminal-Coalgebra Theorem}` immediately followed by
  `\begin{proof}[Proof of Theorem~\ref{thm:maxraf-terminal}]` — a proof named after its own section.
* `prop:claimF` (L. 5416) reports `7.82e-16` as an "agreement residual" and `1.8015` as a "mean" of what the
  surrounding sentence calls the same observable, then spends a paragraph explaining they are different. That
  is a caption problem, not a math problem.
* `rem:keio-medium`, `rem:keio-transform-dictionary`, `rem:keio-record-reconciliation` (L. 9590–9712) are
  three consecutive remarks about one 1,367-gene table; merged, they would read better and cost nothing.
* `rem:2cat-gluing-co3` (L. 1326) resolves a sign discrepancy (`Λ(−b₁ε)` vs `Λ(+b₁ε)`) by appeal to "the
  source's stated counterclockwise traversal" — but the manuscript never fixes an orientation convention
  globally. This matters because `ex:fisher-readout-v23`'s `Δh` flips sign with orientation (verified
  numerically), and a one-sided viability bound needs the convention stated.

---

## 3. Internal inconsistencies, indexed

| # | Statement A | Statement B | Verdict |
|---|---|---|---|
| 1 | L. 238 "Version 22" | filename v31; L. 11744 "v21 revision" | three versions in one file |
| 2 | L. 27–37 "v26 submission ZIP" | Zenodo record holds v14 files | false as stated |
| 3 | Abstract "two finite RAF enumerations" | body has three (§10.2, §10.3, L. 7219) | wrong count |
| 4 | Abstract "effect-valued decoder", "reachability–channel model" | one occurrence each, both in the abstract | unbacked abstract claim |
| 5 | Sec. 5 title "Falsification **Hierarchy**"; abstract "hierarchy" | L. 3714 "not proved logically cumulative" | misnamed |
| 6 | `def:hierarchy`(B) "first half-turn at a = 1" | same item: a `π` rotation "does not reverse frame orientation" | self-contradiction |
| 7 | `rem:n3-n4`: `SO(2)` at n=3 with one abelian generator | `def:hierarchy`(B)/`prop:claimF` treat the abelian case as an informative prediction | vacuous, not predictive |
| 8 | L. 5623 "`c₁ = π` is derived (the holonomy mean of the prototype connection)" | no prototype connection is ever written down | stipulation presented as derivation |
| 9 | `prop:claimF` "0.1522 … 1.8015" | `prop:nonab` (a remark) "13.33"; `lem:comm` proves only the angle commutator | three observables, one vocabulary |
| 10 | abstract "three boundary-supported equilibria" | body says "for each network", active faces 10/10/28 | term never used in body |
| 11 | `prop:keio-e12` "held-out 70/30" | `tab:n4` note: "fit and scored on the same 20 points, not a held-out evaluation" | different claims, same term |
| 12 | `prop:keio-e12` "AUC 0.953" | `prop:keio-glucose-only` strengthens it to 0.9769; abstract cites the weaker one | abstract cites the arm the body calls circular |
| 13 | `prop:keio-e15` "(58,265,3,36)" as `(tn,fp,fn,tp)` | JSON stores `{"tp":36,…,"tn":58}` | transposed vs. source |
| 14 | `prop:qbound` (Lipschitz product bound) | §8.6: archived runs are nearest-neighbour clouds, "not projection" | bound does not apply to archived runs |
| 15 | `thm:uniform-lex-lp-selector` (generic θ, η₀ unknown) | `prop:lex-generic` applies it to the pinned iJO1366 tie-break | uncertified use |
| 16 | `thm:levy-3half`: total variance `(5ν/4)a³ + (ν²/4)a²` | `rem:fatigue-convention`: fatigue term is `C_fat a^{3/2}` alone | convention mismatch, flagged only in a remark |
| 17 | `\bibliography{companion_refs_v17}` | document is v31; 14 revisions of references carried unreviewed | provenance gap |
| 18 | `\texttt{evidence/v16\_adjudication/}` (L. 9097, 9115) | directory absent beside the manuscript | broken pointer |

---

## 4. What I did **not** check

- I did **not** referee §12 against the literature. `thm:finite-higher-feedback`,
  `thm:higher-cartesian-coend-normal`, `thm:global-feedback-cech-descent`, `thm:canonical-optic-section-
  action` read plausibly, but they invoke nerve/coend/descent theory without references (F-12) and need a
  specialist reader.
- I did **not** re-run the Keio/Baba pipelines end to end. I checked the *pinned JSONs* that are shipped, not
  the cobrapy builds that produced them.
- I did **not** verify the historical wall / Claim B–G numbers against original sources; those artifacts are
  not in this directory. I could only check internal consistency plus the closed forms the paper states —
  and those closed forms (`SO(3)` commutator, Brownian variances, `8/3` limit, `104/225`, `3/4`) are all
  correct.
- I did **not** reproduce `prop:lp-tangent-map` or `thm:uniform-lex-lp-selector` numerically; the proofs
  look right, but their application to pinned iJO1366 data is unverified (F-15).
- I inspected source, log, `.aux`, `.toc`, `.bbl` and extracted supplement text — not the 147 rendered pages
  or the 14 figures.

---

## 5. Suggested order of repair

1. **F-01, F-02, F-03, F-05** — version strings, the Zenodo description, moving §17/§18 above the Conclusion
   and into the plan/contributions/open problems, and the three label prefixes. Half a day, all mechanical,
   and it removes every defect a referee sees in the first five minutes.
2. **F-04, F-10, F-11** — reconcile the abstract with the body; rename or populate the "hierarchy"; stop
   calling `thm:composition` the single composition theorem. This is where the intellectual exposure is and
   it is reducible purely by softening claims that are already hedged elsewhere in the document.
3. **F-08, F-09, F-20** — derive `c₁ = π` for a stated connection or demote it to a stipulation; fix the
   half-turn item; state one orientation convention and use it everywhere.
4. **F-07** — rebuild the supplement from a v31 source and ship the `.tex`.
5. **F-06, F-14, F-19** — move `prop:keio-*` into a results table with a provenance column; fix the
   confusion-matrix key order; point `evidence/` references at directories that exist.
6. **F-12** — add the HoTT/∞-category references. One line each, disproportionate credibility gain.
7. **F-13, F-15, F-16, F-17, F-18** — the softer scope corrections, the dead macros, and the orphan labels.

Nothing on this list requires new mathematics. What I could check is sound; the problem is that the abstract,
the version strings, the appendix ordering and the evidence pointers have drifted roughly fifteen revisions
behind the content they describe.
