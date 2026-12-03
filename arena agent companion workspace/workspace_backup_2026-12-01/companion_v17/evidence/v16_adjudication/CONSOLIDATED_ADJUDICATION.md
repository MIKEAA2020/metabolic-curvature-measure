# Consolidated Adjudication of the 4th-Wave External Audits — Companion Paper (v15)

**Manuscript:** *A Geometric and Category-Theoretic Theory of Viability: How Sequential Adaptations Induce Path-Dependent Risk* (`companion_categorical_v15.tex`, 6,214 lines).
**Audits adjudicated:** (A) `33db286d-c93d-4e2f-a67c-12e795674eac.docx` — peer review, "Minor Revision" (received 17 Oct 2026, returned 24 Oct 2026); (B) `referee_report.docx` — referee report, "Major Revision"; (C) `neon audit of companion.txt` — LaTeX/terminology audit, uploaded empty at 18:32 UTC and updated with content (7,311 bytes) at 19:09 UTC on 1 Dec 2026 (see §2b).
**Method:** five dedicated passes — (1) inventory & read, (2) claim-by-claim verification against the manuscript, (3) steelmanning, (4) adjudication of conflicts, (5) strengthening/completion with independent checks. All object identifications below were verified against the compiled 76-page PDF (every numbered reference in both audits resolves to the intended theorem/proposition/definition, with one off-by-one noted).

---

## Pass 1 — Inventory

| File | Size | Content |
|---|---|---|
| `33db286d-…​.docx` (Audit A) | 31,297 B | Peer review: general assessment + 11 detailed corrections + "Minor Revision", no re-review needed |
| `referee_report.docx` (Audit B) | 12,747 B | Referee report: 6 numbered technical issues + "Major Revision" |
| `neon audit of companion.txt` (Audit C) | 7,311 B | LaTeX/terminology audit (uploaded empty 18:32 UTC, content added 19:09 UTC 1 Dec 2026) |

Both substantive audits cover the same manuscript. They disagree on the recommendation (Minor vs Major) and differ sharply in depth: Audit A is a high-level review whose 11 points map almost one-to-one onto the paper's own declared open problems; Audit B is a line-level technical review with specific counterexamples and equation-level corrections.

---

## Pass 2 — Verification ledger

Every claim in both audits was checked against the manuscript source and, where mathematical, re-derived or numerically tested.

### Audit B (referee report) — all six issues VERIFIED CORRECT

**B1. The boundary numerical example violates the theorem's own matching condition (O3).** ✅ *Confirmed.* Remark 3.8 (`rem:2cat-gluing-numeric`) uses $A_\pm = \frac{c_\pm}{2}(x\,dy - y\,dx)$ on the two half-planes with transition phase $\alpha(x) = a_1 x$. On the wall $y=0$ both connection pullbacks vanish tangentially, but $d\alpha = a_1\,dx \neq 0$, so the abelian matching condition $A_- - A_+ = d\alpha$ (O3, Definition `def:stcon`) fails. The numerical verification therefore does not instantiate the theorem's hypotheses. The referee's second observation is also correct: the proof of Theorem 3.6 claims the abelian reset variation "cancels identically" under matching, while the theorem statement retains an $O(\varepsilon)$ boundary term — two regimes are conflated. *Fix:* choose connections with matching tangential parts (e.g. a common tangential component on both strata) or restate the verification as a formula check outside O3.

**B2. The optic→contraction link has a genuine gap.** ✅ *Confirmed.* Theorem 7.5 bounds only the forward composite $f_7\circ\cdots\circ f_1$ (product $\le 0.697$). The realization (Definition 7.2) is $R(O)(x) = \mathrm{bwd}_1(\mathrm{Res}_O, \mathrm{fwd}_n\circ\cdots\circ\mathrm{fwd}_1(x))$, and **no Lipschitz bound on any backward map appears anywhere in the manuscript** (verified by search). The contraction conclusion for $R(O)$ requires $\mathrm{Lip}(\mathrm{bwd}_1)\cdot 0.697 < 1$, i.e. $\mathrm{Lip}(\mathrm{bwd}_1) < 1.435$ — never established. The referee is also right that Definitions 2.5 (coend residuals), Remark 2.6 (strict-feedback residuals), and Definition 7.2 (transported residual $\mathrm{Res}_O$) use three different residual treatments; the paper discloses the first gap (open problem) but not the realization gap. The tanh instantiation is honestly labeled "for the chosen seven-map instantiation," so the referee's demand for bridge-identification justification is a fair significance question, not an error charge.

**B3. Proposition 7.3 is false as stated — with a valid counterexample.** ✅ *Confirmed numerically.* For the doubling map $T(x)=2x$ on $\mathbb{R}$, identity projection, $\lambda=\tfrac12$: $T_{\mathrm{reg}}(x) = 2x$, so $\mathrm{Lip}(T_{\mathrm{reg}}) = 2$, but the stated bound gives $(1-\lambda)\rho+\lambda = 1.5$. The proof's error is dropping $\rho$ from $\|\Pi_{\mathcal K}(T(x))-\Pi_{\mathcal K}(T(y))\| \le \rho\|x-y\|$. The correct bound is $\mathrm{Lip}(T_{\mathrm{reg}}) \le \rho$ — which, as the referee notes, still yields contraction whenever $T$ itself contracts, so **Theorem 7.5's conclusion survives (indeed strengthens: no $\lambda$-dependence)**. The referee's second question is also well-founded: the paper calls the fixed point of $T$ the unification object (Theorem `thm:composition`, Remark `rem:optics-physical`) but proves the fixed point of $T_{\mathrm{reg}}$; these coincide only if $T(x^*)\in\mathcal K$ (or $\lambda=0$), never stated. *Fix:* correct the proposition to $\mathrm{Lip}(T_{\mathrm{reg}})\le\rho$ and restate the unification object as the fixed point of the regularized realization.

**B4. Quantum statements need correction.** ✅ *Confirmed on both parts.* (a) Equation (35) (`eq:zeno-fixed-eq`, $\rho^* = P\Phi(P\rho^*P)P$) is unnormalized: for $\rho$ supported on $\mathrm{ran}\,P$, $\mathrm{tr}(P\Phi(P\rho P)P) = (1-p) + pk/2^n < 1$ whenever $k<2^n$ and $p>0$ (verified: 0.75, 0.75, 0.95 for the paper's own configurations), so the equation has **no density-matrix solution**; the "(equivalently $\rho^*=\Psi(\rho^*)$)" is false as an equation on states. The normalized form (45) in Remark `rem:zeno-fixed-point` is the correct one, and the referee is right that the normalized contraction result is valid. (b) Proposition 8.10's prose claims the survival deficit is "quadratic in the inter-measurement interval $\tau$," but $1-p_N(t) = t^2\tau(\Delta H)^2$ is **linear in $\tau$ at fixed total time**; quadratic holds only at fixed $N$ (the simulation protocol, $N=30$). The referee's correction stands; Claim G's empirical result is salvageable by stating the fixed-$N$ protocol explicitly.

**B5. Viability-bound normalization and scope.** ✅ *Confirmed.* "Vulnerability" is never defined as a formal object (Proposition 3.17), and its proof writes $\varepsilon^2 D_p h_\alpha(F_{12}) \le \varepsilon^2\kappa$, dropping the factor $h_\alpha$ (since $\kappa \ge [-D_F h_\alpha]^+/h_\alpha$ implies $[-D_F h_\alpha]^+ \le \kappa h_\alpha$). Theorem 3.16 is single-stratum endpoint-only, yet Conclusion item 2 claims the small-loop theorem bounds the cost of *wall-crossing* loops — an extension that is not proved. The referee's "supply a wall-crossing extension or restrict the conclusion" is exactly right.

**B6. Phase III diagnostics ≠ mathematical contractibility.** ✅ *Confirmed.* Matching summary statistics (mean/max/min within 30%) of two perturbed trajectories does not imply homotopy equivalence of their recovery-path spaces; vanishing Betti numbers $\mathrm{Betti}_0=1, \mathrm{Betti}_1=\mathrm{Betti}_2=0$ with a 10%-of-diameter persistence threshold does not certify contractibility (higher homotopy is unconstrained; the sampled image is not the path space). The paper's own caveats (Remarks 12.4, 12.6) do not propagate to the criterion as stated in Definition 12.5(3) and Section 13.3. The referee's demand to restrict the claims is fair. (Numbering note: the "Remark 12.9" cited is actually Remark 12.8 in the compiled PDF — off by one, object unambiguous.)

### Audit A (peer review) — mostly restatements of the paper's own open problems; two points already answered in the text

| # | Audit A point | Verdict |
|---|---|---|
| A1 | Bridge strict-feedback ↔ coend optics | Paper already records this as an open problem ("nothing below depends on it"). Valid agenda item, not a revision blocker. |
| A2 | Complete the ∞-categorical proofs | Paper marks them as proof sketches (Remark 12.4). Demanding full proofs is disproportionate given the explicit status marking. |
| A3 | Second-order $O(\varepsilon^2)$ boundary expansion | Paper's Open Problem 1. Same as A1. |
| A4 | Sharpen the 0.697 bound | Paper's Open Problem 5; the bound is sufficient and the paper says so. Valid suggestion, not a blocker. |
| A5 | Ratio-form vs raw-derivative curvature | Paper's Open Problem 6. Same as A1. |
| A6 | Terminal coalgebra → general set functors | Paper explicitly scopes to the posetal case (Remark `rem:maxraf-community`). Valid extension, not a correction. |
| A7 | Align restoration control (step v) with benchmarks | **Already disclosed in the paper** (Test protocol, lines 4766–4772): "the definition is thereby aligned with the protocol by declaration: the verdicts below certify the weakened, implemented criterion," with overshoot rows quantified. Audit A missed this disclosure. (Steelman: "by declaration" is weak — see Pass 3.) |
| A8 | Full colimits for non-trivial residuals | Paper's Open Problem 3, with the obstruction explained. Same as A1. |
| A9 | Pathwise Nagumo conditions in core bounds | **Already scoped in the paper**: Remark `rem:smallloop-scope` states Theorem 3.16 "does not bound the pathwise viability margin" and adds the tube condition separately. Audit A missed this. |
| A10 | Independent (non-author-designed) benchmarks | Paper's Open Problem 8. Valid agenda item. |
| A11 | "Please verify all the reference list" | Vague — and the actual defect (duplicate `orth2011`/`orth2011ijo1366` entries for the same paper, both cited) was **not found by Audit A**; it was found by the independent audit (see Pass 5). Directionally right, substantively empty. |

### Audit C (neon) — LaTeX/terminology audit: all verifiable claims CONFIRMED

**C1. LaTeX hygiene pass.** ✅ *Confirmed exactly.* 241 labels, 0 duplicates, 0 undefined `\ref`/`\eqref` targets, 0 TODO/FIXME/TBD/XXX markers, `\bibliography{companion_refs_v15}` — all match the independent audit's programmatic results precisely. ("179 structural elements" vs the independent count of 184 — counting-method dependent, immaterial.)

**C2. "Machine-verified" terminology risk.** ✅ *Confirmed, and the strongest venue-specific point in any of the three audits.* The phrase occurs 7 times (header L100; body L328, L387, L401, L903, L952, L6001 — the audit's "header L16" is a minor line imprecision). In a HoTT/2-category/terminal-coalgebra paper, "machine-verified" is standard shorthand for *formally verified in a proof assistant* (Lean/Coq/Agda); the manuscript's referent is floating-point Python/LP scripts. Neither Audit A nor Audit B noticed this. The recommended global replacement ("computationally/numerically verified") is correct and cheap.

**C3. 16 theorem-like environments without immediate proof blocks.** ✅ *Confirmed exactly* (programmatic recount: 16 theorem/proposition/lemma/corollary environments lacking an immediate `\begin{proof}`, excluding definitions/constructions/conjectures which take none by convention). The 10 empirical benchmarks (L4787–L5539) and 6 mathematical statements (L4135, L1713, L2061, L2079, L2520, L4003) match line-for-line. The dedicated-`Benchmark`-environment recommendation is reasonable genre hygiene. Two completions: (i) the forward pointer the audit suggests adding after L4135 **already exists** (L4160: "The proof is deferred to Appendix…") — the audit hedged with "if not already present," so no error; (ii) several benchmark propositions *do* carry "Direct computation (deposited artifacts)" proof blocks, so the issue is environment naming, not missing proofs.

**C4. HoTT proof sketches (L4300–L4375).** ✅ *Locations confirmed* (Theorem `thm:hott-composition` with `[Proof sketch]` at L4321; Corollary `cor:hott-fixedpoint` at L4363). Downgrading to `Conjecture` is a defensible conservative option; the paper already marks the sketches (Remark 12.4), so this is a judgment call, not an error.

**C5. Cross-paper synchronization.** ✅ *Substantiated where checkable.* "parameter-free" occurs **0 times** in the companion (confirmed) and **3 times** in `journal_manuscript_v22.pdf` (confirmed from the repo) — the companion indeed avoids the phrase flagged on the main manuscript. The "buffering" text at L6013–6015 is confirmed verbatim ("cells keep rerouting capacity ready at the transcript level while buffering its translation"), and the interpretive caution is fair: $r=-0.083$ (a null) does not by itself prove a buffering mechanism. The version-pointer-drift claim (v22 source referencing `companion_categorical_v14.tex`) is **unverifiable from the public repo** — the v22 `.tex`/`.txt` source is not deposited (PDF only), and the PDF contains no filename pointer.

---

## Pass 3 — Steelman of each audit

**Steelman of Audit A.** Its enduring value is agenda confirmation: an outside reader independently identified the same load-bearing gaps the author declared (optics representation bridge, ∞-proofs, $O(\varepsilon^2)$ expansion, bound sharpening, ratio-form bridge, set-functor extension, full colimits, independent benchmarks). That convergence is evidence the open-problems section is well-chosen. Its A7 point has a steelman version stronger than the paper's defense: "alignment by declaration" means Definition 3.21 promises a restoration control the benchmarks do not implement, and the overshoot rows (recovery to $443.8$ against a $2.65$ baseline) show the omitted control would catch real phenomena — a stricter reading would weaken the definition to match the protocol rather than declaring alignment. Its A9 point similarly steelmans: the tube condition lives in remarks, not in the curvature bound itself, so $\kappa$ remains blind to pathwise violations. And its "verify the reference list" instinct was correct — there *is* a real defect there. But none of this rescues its recommendation: a manuscript containing a false proposition (B3), a theorem-hypothesis violation (B1), and a normalization error (B4) cannot be a "minor revision" by any standard usage, and Audit A found none of these.

**Steelman of Audit B.** It is precise (every numbered reference resolves to the intended object), constructive (the B3 counterexample is checkable in one line; the corrected bound is supplied), and fair (it explicitly notes the contraction conclusion survives B3 and the normalized result survives B4). Its B2 and B6 points identify genuine overclaim gaps rather than mere omissions. Its one overreach is rhetorical: "repeat the scaling tests" (B1) is stronger than needed — the holonomy-formula verification remains meaningful as a formula check; what must change is the example's compliance with O3 (or the claim that the verification covers the theorem). Its B4b point needs the fixed-$N$ nuance (the simulation does give quadratic scaling), but the proposition's prose is wrong as written, so the correction stands.

**Steelman of Audit C.** Its "machine-verified" point is the single most venue-specific insight across all three audits: in HoTT/category-theory, the phrase is a term of art meaning proof-assistant verification, and a pure-math referee will read it that way regardless of the paper's internal definitions. Its environment count is exactly right (16, line-accurate), and its hygiene pass matches the independent audit's programmatic results to the digit — evidence of a careful read. Its scope is honestly LaTeX/terminology rather than mathematical correctness, which is why its overall positive tone ("exceptionally clean") does not conflict with Audit B's Major Revision: hygiene and correctness are different axes, and the manuscript is genuinely strong on the first and flawed on the second.

---

## Pass 4 — Adjudication of opposing points

| Conflict | Verdict | Reasoning |
|---|---|---|
| **Recommendation: Minor (A) vs Major (B)** | **B wins decisively.** | B's findings include a false stated proposition, a hypothesis violation in a verification, and a normalization error in a displayed equation. These require correction and re-verification — the definition of major revision. A's "minor, no re-review" is unsupportable once B's verified findings are on the table. |
| **Restoration control (A7)** | **Paper wins on disclosure; A wins a weakened point.** | The paper discloses the gap explicitly and quantifies it. But "alignment by declaration" leaves Definition 3.21 stronger than the implemented test; the honest fix is to weaken the definition's step (v) to match, or implement the control. |
| **Pathwise viability (A9)** | **Paper wins.** | The endpoint/pathwise scope distinction is stated in the theorem's own remark; A9 asks for what the paper already does. The residual steelman (tube not integrated into $\kappa$) is a research direction, not a defect. |
| **Open problems as revision conditions (A1–A6, A8, A10)** | **Paper wins on scope.** | A theory paper may declare open problems; demanding their solution as a revision condition conflates the research agenda with correctness. A's points are valid future work, correctly placed in the paper's Section 15. |
| **Reference list (A11)** | **Neither audit; independent audit wins.** | The real defect (duplicate Orth et al. entries) was found by neither external audit. A's vague "verify" gets no credit for an unlocated error. |
| **Claim G scaling (B4b)** | **B wins on the text; paper keeps the result.** | Proposition 8.10's prose is wrong (linear at fixed $t$). The fixed-$N$ simulation protocol does yield quadratic scaling, so the empirical verdict stands once the protocol is stated explicitly. |
| **"Repeat the scaling tests" (B1)** | **B wins on substance, overreaches on remedy.** | The example must satisfy O3 for the verification to cover the theorem; but the formula check itself is valid and need not be discarded — fix the example, keep the machinery. |
| **Remark numbering (B6: "12.9")** | **Trivial.** | Actual number is 12.8; object unambiguous. No consequence. |
| **C vs A** | **Complementary, no conflict.** | C found real issues A missed (terminology, genre); A's agenda items stand. Neither contradicts the other. |
| **C vs B** | **Complementary, no conflict.** | B found mathematical errors; C found terminology/genre issues. Both true simultaneously. C's positive hygiene verdict is compatible with B's Major Revision (different axes). |
| **C vs independent audit** | **Mutually confirming on hygiene; each adds what the other lacks.** | C's hygiene numbers match the independent audit exactly. C missed the layout/citation findings (figure overflow, 8 uncited figures, duplicate Orth entries, abstract overstatement, misdirected cross-ref); the independent audit missed C's terminology/genre dimension. Combined coverage is strictly stronger than either alone. |
| **C's "machine-verified" header line (L16)** | **Trivial imprecision.** | Actual header occurrence is L100; body count (6) is correct. No consequence. |
| **C's version-drift claim** | **Unverifiable.** | The v22 source is not in the public repo (PDF only); the PDF contains no filename pointer. Plausible given the documented v14→v15 transition, but not checkable. |

**Net adjudication:** Audit B is the substantively correct review on mathematical correctness. Audit C is the correct review on terminology and genre, and the only audit to catch the "machine-verified" risk. Audit A is a competent agenda-confirmation but missed every actual error, misread two points the paper already handles, and reached an unsupportable recommendation. The three audits are complementary in coverage; only the A-vs-B recommendation conflict required adjudication, and B wins it.

---

## Pass 5 — Strengthening and completion

### What Audits A and B missed (found by the independent line-level audit; Audit C's terminology/genre dimension is additional to both)

1. **Figure overflow (layout defect):** `t_iteration_robustness_extension_rotated.png` is typeset at 741 pt tall against a 706 pt text height — clipped by ~4.4 cm in print. Neither audit mentions figure readability despite Audit A claiming to assess it.
2. **8 of 12 figures never referenced in the text** (`fig:claimF`, `fig:hasse`, `fig:levy-3half`, `fig:stress`, `fig:titer-conv`, `fig:titer-d10d20`, `fig:titer-rotated`, `fig:zeno`).
3. **Duplicate bibliography entries** `orth2011` / `orth2011ijo1366` (same paper, both cited) — the defect Audit A's "verify the reference list" failed to locate.
4. **Abstract overstatement:** the six-axis sentence claims maintenance stress "leaves labels invariant," but Proposition `prop:keio-atpm` reports 42/43-gene gains at high stress. Neither audit checked abstract–body consistency.
5. **Misdirected cross-reference** (line 4838): the ACS1/2 repair is cited to `sec:verdict-cptp` (the CPTP–Zeno subsection).
6. **Minor items:** duplicated word "measure measure-theoretically" (line 5997); stale "Preprint, September 2026"; leftover `../download/` in `\graphicspath`; 6 uncited bib entries; duplicated Zeno fixed-point equations; stress-test threshold mismatch (0.985 vs caption 0.95); iML1515 transitive baseline numbers appearing only in Table `tab:canonical-selection`; proof gap in Corollary `cor:affine-bregman` (missing Jacobian congruence); undefined $S_1/A_1$ notation in Theorem `thm:composition`'s proof; forward references contradicting the paper's "none used before it is stated" claim.

### Corrections and completions to Audit B

- **B3 completion:** the corrected bound $\mathrm{Lip}(T_{\mathrm{reg}}) \le \rho$ makes Theorem 7.5's conclusion *independent of $\lambda$* and strictly stronger than claimed — the fix is a one-line change with no downstream damage. The paper should also restate the unification object as the fixed point of $T_{\mathrm{reg}}$ (or add the hypothesis $T(x^*)\in\mathcal K$).
- **B1 completion:** the O3 violation can be repaired without re-running the numerics' machinery: choose $A_\pm$ with a common tangential component on the wall (e.g. add the same $x\,dy$ term to both strata) so that $A_- - A_+ = d\alpha$ holds with $\alpha(x)=a_1x$; the existing verification code then tests the theorem as stated.
- **B4 completion:** replace Equation (35) with the normalized form everywhere (delete the unnormalized display or mark it as the pre-normalization map); relabel Claim G as fixed-$N$ quadratic scaling.
- **B2 completion:** the missing backward-map bound can be supplied for the chosen instantiation by bounding the decoder maps explicitly (they are part of the tanh instantiation), or by proving the realization reduces to the forward composite for the declared instantiation. Either closes the gap; the referee's demand is satisfiable without new theory.
- **B6 completion:** relabel the operational Phase III test as a *heuristic proxy* for contractibility (the paper's own Remark 12.6 language) and restrict Definition 12.5(3) to the mathematical criterion; the persistent-homology test should be described as a necessary-condition screen, not a contractibility certificate.

### What neither audit did (and the independent audit did)

- **Compilation check:** clean 76-page build; zero undefined refs/cites; zero overfull boxes; BibTeX warning-free.
- **Arithmetic verification:** every closed-form number re-derived and correct (0.697 bound, box invariance, Itô variance 5/4, Lévy-area variance 1/4, $\mu$ values, $c_{\mathrm{comm}} = 13.96$, $\mu_F = 0.0352$, configuration counts $375 = 152+219+4$, etc.).
- **Bibliography verification:** ~40 entries spot-checked against the literature — real and accurate, modulo the duplication and minor key/year mismatches.

---

## Consolidated recommendation

**Major revision** (Audit B's recommendation is upheld; Audit A's is not). The required corrections, in priority order:

1. **Correct Proposition 7.3** to $\mathrm{Lip}(T_{\mathrm{reg}}) \le \rho$ and restate the unification object as the fixed point of the regularized realization (B3). *One-line fix, no downstream damage.*
2. **Repair the O3 violation** in Remark 3.8's example (B1) — adjust the connections to satisfy matching, or downgrade the verification claim.
3. **Normalize Equation (35)** consistently with (45) (B4a); **relabel Claim G** as fixed-$N$ scaling (B4b).
4. **Close the realization gap** (B2): bound the backward maps for the instantiation, or prove the reduction to the forward composite.
5. **Define "vulnerability" and restore the $h_\alpha$ factor** (B5). For Conclusion item 2, in elevation-principle order: **attempt the wall-crossing margin bound** (prove it from Theorem 3.6 + the small-loop technique); if out of reach, **demote the wall-crossing sentence to a conjecture**; restrict only as a last resort.
6. **Demote the operational Phase III test to a heuristic proxy** (B6) — justified because the implication (statistics ⇒ contractibility) is false in principle, not merely unproved; keep Definition 12.5(3) as the mathematical criterion and state any bridge as a conjecture.
7. **Apply the independent audit's fixes:** shrink the overflowing figure, cite the 8 unreferenced figures, merge the duplicate Orth entries, correct the abstract's maintenance-stress sentence, fix the misdirected cross-reference, and the minor housekeeping list.
8. **Apply Audit C's fixes:** globally replace "machine-verified" with "computationally/numerically verified" (7 occurrences, including the header comment); move the 10 empirical benchmark blocks into a dedicated `Benchmark` environment; add short proof blocks for the 5 unproved mathematical statements (L1713, L2061, L2079, L2520, L4003) — note that supplying one for L1713 (`cor:affine-bregman`) simultaneously repairs the independent audit's F-10 proof gap; consider downgrading the two HoTT sketch environments to `Conjecture`; soften the "buffering" sentence (L6013–6015) to match the main manuscript's revised reading.
9. **Complete Section 15 with Audit A's missing items** (Pass 7a): add (i) the strict-feedback/coend translation (repairing the inaccurate pointer at L592), (ii) the set-functor terminal-coalgebra extension, (iii) pathwise-viability integration into $\kappa$. The remaining agenda items ($O(\varepsilon^2)$ expansion, bound sharpening, ratio-form bridge, full colimits, independent benchmarks, ∞-optic construction) are already in Section 15 — correctly scoped as future work.
10. **Implement the restoration control (step v) in the benchmark protocol and re-run** (reframed R1, Pass 7b) — elevate the protocol to meet Definition 3.21 rather than weakening the definition; demote step (v) only if implementation proves out of reach. Acknowledge in the text that after B3's correction the KM-averaging's role is empirical robustness, not analytic necessity (R2).

**Audit C** (neon) was uploaded empty and updated with content during this adjudication; its verified findings are incorporated above. Its version-pointer-drift claim remains unverifiable from the public repo and should be checked against the author's local v22 source.

---

## Pass 6 — Remaining points worth incorporating (as-is or after modification)

Five points survive adjudication in modified form. None changes the Major-Revision verdict; all are cheap to implement.

**R1. Modified A7 — weaken Definition 3.21 instead of "alignment by declaration."** The paper discloses that step (v) (restoration control) is not implemented, but leaves the *definition* promising it. The honest, cheap fix is to move the disclosure *into* the definition: mark step (v) as an optional control and state in Definition 3.21 itself that the recorded verdicts certify steps (i)–(iv). This converts Audit A's (already-answered) complaint into a structural improvement.

**R2. Consequence of B3's fix — the KM-averaging becomes analytically redundant.** With the corrected bound $\mathrm{Lip}(T_{\mathrm{reg}}) \le \rho = 0.697$, the un-averaged map $T$ already contracts, so the Krasnoselskii–Mann averaging is *not* load-bearing for the analytic contraction — its role is empirical robustness across the 375-configuration grid. Neither audit noted this. The paper's narrative (abstract, Conclusion item 3, Remark `rem:qbound-tightness`) should acknowledge it: the averaging is a robustness device, not a contraction necessity. This also simplifies the story: Theorem 7.5's conclusion holds for $T$ directly.

**R3. B1 propagates to all five piecewise-holonomy verifications — not just Remark 3.8.** Verified: the $SO(3)$ (L1036), $CO(3)$ (L1085), triangular (L1137), and pentagon/circle/ellipse remarks all reuse $A_\pm = \frac{F}{2}(x\,dy - y\,dx)$ with $\alpha(x) = a_1 x$, so all five share the O3 violation. The Conclusion's "machine-verified across five loop geometries and three structure groups" claim is therefore affected in full, not in part. The repair (common tangential component on both strata) must be applied to all five remarks' setups, or the verification claim must be downgraded to a formula check outside O3.

**R4. B2 implies an abstract qualifier is missing.** The theorem title carries "for the chosen seven-map instantiation" (L2295), but the abstract (L218) claims "a Banach contraction of the Krasnoselskii–Mann-averaged update" without the qualifier, and Conclusion item 3 is similarly unqualified. Add "for the chosen instantiation" to both, so the abstract does not overstate what the tanh instantiation establishes about the seven domain bridges.

**R5. C2's replacement scope includes the README.** The `.tex` has 7 occurrences of "machine-verified"; the README has 0 of that exact phrase but 2 of "machine-verification(s)" (L43, L53). Apply the same replacement there for consistency (submission metadata is read by the same referees).

**Points considered and correctly left out:** the "179 vs 184 structural elements" count difference is counting-method noise; Audit C's version-drift claim is unverifiable and should be checked locally; Audit A's "no re-review needed" is superseded by the Major-Revision verdict (re-review *is* required).

---

## Pass 8 — Root-cause analysis: why each bug exists, and the profound resolution

Pursuing "why" past the symptom for every major finding, the errors cluster into **three meta root causes**. The individual fixes in the recommendation list treat symptoms; the resolutions below treat causes.

### Meta root cause I — Version accretion without an integration pass

The manuscript evolved through ~15 versions (documented in its own header comments), each adding material — new axes, new verifications, new sections — without a final pass checking (a) every theorem's hypotheses against its verifications, (b) every narrative claim against the theorem inventory, (c) every cross-reference against its target, (d) the abstract against the body. Most findings are instances:

| Finding | Symptom | Why (root cause) | Profound resolution |
|---|---|---|---|
| B1 (O3 violation) | Verification example doesn't satisfy the theorem's hypotheses | The verification was built bottom-up from "what is computable in closed form" (constant curvature + nonconstant phase), not top-down from the theorem's requirements. The two desiderata are jointly incompatible with O3. | **Develop both regimes explicitly.** The paper conflates *gauge transitions* (O3 matching, gluing theorem) with *physical resets* (discontinuous jumps). Define the reset regime as a separate, explicitly-hypothesized case with its own holonomy formula, and state which regime each verification tests. Alternatively, construct a genuinely O3-satisfying two-curvature example (e.g. $A_- = A_+ + d\alpha + \beta$ with $\beta = y f(x)\,dy$ vanishing on the wall but $d\beta \neq 0$ off it). Either makes the verification verify the theorem. |
| B3 (Prop 7.3 false) | Wrong Lipschitz bound for $T_{\mathrm{reg}}$ | The KM-averaging was imported from fixed-point theory (where it serves *nonexpansive* maps) and retrofitted into the analytic theorem by analogy, without checking whether it was needed or correctly bounded. Two contraction narratives (product bound + averaging) were never reconciled. | **Restructure around the single clean fact** $\mathrm{Lip}(T) \le 0.697 < 1$ (Banach directly). Delete Proposition 7.3 as stated; relegate KM-averaging to the empirical robustness study where it belongs. This eliminates the false proposition rather than patching its bound — and (per R2) makes the theorem stronger. |
| B4a (Eq. 35) | Unnormalized fixed-point equation | Two parallel formalisms (unnormalized physics form vs normalized math form) were never reconciled; "(equivalently)" was asserted without checking equivalence on the state space. | **Pick one formalism** — the normalized $\Psi$, which the contraction theorem actually proves — and derive everything from it. Subordinate or delete the unnormalized form. |
| Abstract drift (F-23) | Maintenance-stress sentence contradicts the body | The abstract was trimmed to 248 words in v13, before the sixth (ATPM) axis was added in v15; the sentence was extended but its predicate ("leave labels invariant") was not revised. | Rewrite the sentence to the body's actual claim. (Sync failure, not a math failure — but it is the abstract, the most-read text in the paper.) |
| Figure overflow, uncited figures, bib duplication, misdirected cross-ref (F-1, F-4, F-7, F-17) | Layout/citation defects | Material added across versions without a final layout/citation pass; the `.bib` assembled by merging the application paper's entries without deduplication (confirmed by its stale header comment). | **One integration round** (see below) with a submission checklist: zero compile warnings, every figure cited and fitting, deduplicated bibliography. |

**The integration round (the meta-fix):** a single v16 pass performing the four checks — hypotheses-vs-verifications, narrative-vs-inventory, cross-references-vs-targets, abstract-vs-body. Every Meta-cause-I finding is caught by one of these four checks. This is the highest-leverage single action: it prevents the entire class, not just the instances.

### Meta root cause II — The two-tier structure (semantic vs analytic) left implicit

The paper's "seven bridges" exist at two levels — semantic descriptions (Construction `con:seven`: RAF, RPSI, IFS, …) and analytic instantiations (tanh maps) — and the map between them is asserted, never constructed. This generates B2 (realization gap), the tanh-identification objection, and the KM-averaging confusion (Meta-cause I's B3 is a special case).

**Profound resolution: make the two tiers explicit.** Tier 1 (semantic optics) and Tier 2 (analytic model), connected by a declared *instantiation map* stating what is preserved (typing, composition, fixed-point question) and what is not (the specific dynamics). Instantiate the backward maps explicitly (e.g. decoders in the same tanh form with declared parameters), bound them, and state the realization theorem with the full product bound $\mathrm{Lip}(R(O)) \le \prod_i \mathrm{Lip}(f_i)\cdot\prod_i\mathrm{Lip}(b_i)$. This dissolves B2's "identification requires justification" objection: the identification becomes a declared modeling choice with stated scope, not an implicit theorem. It also subsumes R4 (the abstract qualifier becomes the tier declaration, stated once, centrally).

### Meta root cause III — Operationalizations chosen for convenience over fidelity

Three findings share this cause: the test/proxy was built for computability, then the language of the target property migrated onto it.

| Finding | Symptom | Why | Profound resolution |
|---|---|---|---|
| B6 (Phase III) | Statistics ≠ contractibility | The proxy (matching summary statistics) was chosen for convenience; "contractible" migrated onto it because the paper wants the HoTT machinery to *do work* in the benchmarks. | **Compute the actual homotopy type of the recovery-path space.** The trajectories are finite time series; the path space $\mathcal{R}_j$ (Definition 12.5) can be built as an explicit simplicial set — exactly as Remark `rem:hott-holim` does for the 2-optic case — and its homotopy type computed. The persistent-homology test is a step toward this but computes homology of the *image*, not the *path space*; the root fix is to compute the right space. This converts the paper's most-criticized section into its strongest: the HoTT machinery becomes genuinely operative rather than decorative. |
| B5 (vulnerability) | Undefined quantity, dropped normalization | "Vulnerability" is the motivating prose concept, never formalized; Proposition 3.17 reached for it informally. | **Define vulnerability formally** (e.g. $V(\gamma) := \sup_\alpha [-\Delta h_\alpha]^+/h_\alpha$ over the loop) and prove $V \le \kappa\cdot\mathrm{area} + \text{remainder}$ with correct normalization. Turns the central motivating concept into a theorem. |
| A7 (restoration control) | Definition promises what the protocol doesn't implement | The control was defined for rigor, then dropped for convenience in the benchmarks; "alignment by declaration" papered over the gap. | **Implement step (v) and re-run** (Pass 7b). The overshoot rows prove the control catches real phenomena — implementing it strengthens the paper's central test. This is the elevation-principle fix. |

### Revised priority list (profound resolutions first)

*Revision notes (double-check): the restoration-control implementation (A7) was in the root-cause table but missing from this list — restored as item 5. B4's self-reference scoping and Claim G relabeling are now explicit in item 7; C5's buffering sentence is in item 8; the abstract ATPM sync is named in item 10. The integration round is reframed from a standalone #1 to the governing discipline (see below) — a process item should not head a list ordered by substantive resolutions.*

1. **Two-regime development for transitions** (B1, deep form): gauge vs reset, each with hypotheses and formula; re-verify all five loop geometries under the correct regime. *Correctness — the deepest fix.*
2. **Two-tier presentation + instantiated backward maps** (B2, deep form): explicit instantiation map; full product bound for $R(O)$. *Completeness — dissolves the identification objection.*
3. **Path-space homotopy computation** (B6, deep form): build $\mathcal{R}_j$ as a simplicial set and compute its homotopy type for the benchmark trajectories — makes the HoTT machinery operative. *Highest scientific payoff.*
4. **Formal vulnerability + wall-crossing margin bound** (B5, deep form): define $V(\gamma)$; prove $V \le \kappa\cdot\mathrm{area} + \text{remainder}$ for both regimes (the wall-crossing case follows from Theorem 3.6's $O(\varepsilon)$ boundary term + Taylor — the pieces exist). *Central concept formalized; tractable.*
5. **Restoration-control implementation** (A7, reframed R1): implement step (v) in the benchmark protocol and re-run — elevate the protocol to meet Definition 3.21. *Central test strengthened; the overshoot rows prove the control catches real phenomena.*
6. **Single contraction narrative** (B3, deep form): $\mathrm{Lip}(T) \le 0.697$ directly; KM-averaging relegated to empirical robustness. *Eliminates the false proposition; strengthens the theorem.*
7. **Single Zeno formalism + Claim G relabel + self-reference scoping** (B4, deep form): normalized $\Psi$ throughout (fixes the solution-less Eq. 35); relabel Claim G as fixed-$N$ quadratic scaling; scope the self-reference claim to the depolarizing instantiation. *Fixes a false equation and two overstatements.*
8. **Terminology + Conventions declaration + buffering sentence** (C2, C3, C5): global "machine-verified" replacement (tex + README); a "Conventions" paragraph declaring the computational-proof standard (the declaration is the substantive fix — it converts a referee liability into a transparency asset; the `Benchmark` rename is cosmetic); soften the "buffering" sentence to match the main manuscript's revised reading.
9. **Section 15 completion** (Pass 7a): add the three missing open problems (optics translation, set-functor extension, pathwise integration into $\kappa$).
10. **Hygiene + abstract sync** (independent audit): figure overflow, 8 uncited figures, bib deduplication, misdirected cross-ref, abstract ATPM sentence, duplicated word, stale date.

**Governing discipline — the integration round (Meta-cause I), reframed:** not a standalone first item but the method applied *as each fix lands* (fixing B1 triggers the narrative-vs-inventory check on the Conclusion's "five geometries" claim; the two-tier presentation triggers the abstract-vs-body check on the contraction sentence), plus one full pass at the end as final verification. Its four checks — hypotheses-vs-verifications, narrative-vs-inventory, cross-references-vs-targets, abstract-vs-body — are what prevent the fixes themselves from accreting new inconsistencies. (Steelman for keeping it first: it is the only item that catches *unknown* issues. The reframe preserves that value — the checks run throughout — without letting a process item outrank the substantive resolutions it serves.)

---

## Pass 7 — Audit A's demands vs Section 15, and the elevation principle

**Governing principle (author's directive):** prioritize rigorously elevating the mathematics — closing gaps to meet or exceed claims, generality, and ambitions — over regressing. Plausible claims whose proofs are out of reach may be demoted to conjectures. Claims should be softened only when false beyond repair.

### 7a. Which of Audit A's demands are actually in Section 15?

Section 15 lists 8 open problems. Cross-checked against Audit A's 11 points:

| Audit A point | In Section 15? | Status |
|---|---|---|
| A1 strict-feedback ↔ coend translation | **NO** — cited at L592 as "recorded as an open problem (Section~\ref{sec:future})" but no Section 15 item covers it (OP2 is the distinct endofunctor-semantics problem) | **Add to Section 15** (the pointer is currently inaccurate) |
| A2 complete ∞-proofs | Partially — OP4 covers the ∞-optic *construction*; the proof-sketch status of Theorem 12.2/Corollary 12.3 is marked in Remark 12.4 | Covered; C4's Conjecture downgrade is the proportionate remedy (see 7b) |
| A3 $O(\varepsilon^2)$ expansion | Yes — OP1 | Covered |
| A4 sharpen 0.697 bound | Yes — OP5 | Covered |
| A5 ratio-form bridge | Yes — OP6 | Covered |
| A6 set-functor terminal coalgebra | **NO** — Remark `rem:maxraf-community` notes the posetal scoping but no Section 15 item lists the set-functor extension | **Add to Section 15** |
| A7 restoration control | N/A (definition/protocol alignment, not an open problem) | See R1 reframed in 7b |
| A8 full colimits | Yes — OP3 | Covered |
| A9 pathwise integration into $\kappa$ | **NO** — the tube condition lives in remarks; no Section 15 item lists integrating pathwise viability into the curvature bound | **Add to Section 15** |
| A10 independent benchmarks | Yes — OP8 | Covered |
| A11 reference list | N/A (hygiene; defect found by independent audit) | Covered by recommendation item 7 |

**Action:** add three items to Section 15 — (i) the strict-feedback/coend translation, (ii) the set-functor terminal-coalgebra extension, (iii) pathwise-viability integration into $\kappa$. This also repairs the inaccurate pointer at L592. Audit A's demands are thereby incorporated *as future work*, which is their correct venue — not left out.

### 7b. Recommendations reframed under the elevation principle

- **R1 reframed (was: weaken Definition 3.21).** Under the elevation principle, weakening the definition is the *last* resort. The preferred fix is to **implement the restoration control (step v) in the benchmark protocol and re-run** — the overshoot rows (recovery to $443.8$ vs baseline $2.65$) show the control catches real phenomena, so implementing it strengthens the paper's central test. Only if implementation proves out of reach should step (v) be demoted (marked optional/conjectural in the definition). The current "alignment by declaration" is the worst of both worlds: it keeps the strong definition while certifying the weak test.
- **Item 5 reframed (wall-crossing).** Preferred order: (1) **prove the wall-crossing margin bound** (the piecewise-holonomy formula plus the small-loop technique plausibly extends — this is a concrete theorem to attempt); (2) if out of reach, **demote the Conclusion's wall-crossing sentence to a conjecture**; (3) only as a last resort, restrict the conclusion. "Restrict" alone is the softening the principle deprioritizes.
- **Item 6 reframed (Phase III).** The operational claim ("statistic similarity certifies contractibility") is **false beyond repair** — no proof can make summary statistics imply homotopy equivalence — so demotion *is* justified here: relabel the operational test as a heuristic proxy (the paper's own Remark 12.6 language), keep Definition 12.5(3) as the mathematical criterion, and state the bridge (test ⇒ contractibility under additional hypotheses) as a conjecture if desired. Softening is correct *because* the claim is unprovable in principle, not merely unproved.
- **Item 8's HoTT downgrade (C4) is endorsed by the principle:** the ∞-categorical composition and univalence fixed-point statements are plausible but their proofs are out of reach (no explicit ∞-optic composition exists in the literature) — demotion to `Conjecture` is exactly the prescribed move.
- **R4 stands as scope precision, not softening:** the general claim (contraction for the bridges as such) is out of reach; the theorem proves the scoped claim. Adding "for the chosen instantiation" to the abstract states the proved scope — the same demotion logic as C4, applied to one sentence.
- **R2 stands:** after B3's correction the theorem is *stronger*; acknowledging the averaging's empirical (not analytic) role is accuracy, not retreat.
- **Items 1–4 stand unchanged:** each closes a gap by elevating the mathematics (correcting a false statement to a stronger true one, repairing an example to satisfy hypotheses, normalizing an equation, bounding the missing maps).

*Verification artifacts: the manuscript was re-compiled from the submitted sources (76 pages); the Proposition 7.3 counterexample, the Eq. (35) trace computation, the O3 pullback check, and the Zeno scaling algebra were all re-derived numerically/symbolically for this adjudication. The independent line-level audit (`AUDIT_REPORT_v15.md`) and the compiled PDF accompany this report.*
