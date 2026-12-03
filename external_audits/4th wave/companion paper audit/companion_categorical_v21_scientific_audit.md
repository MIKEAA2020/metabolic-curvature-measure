# Scientific audit of `companion_categorical_v21.txt`: line-level findings and independent proof audit

**Audited file.** `companion_categorical_v21.txt` as it stands on `main` at commit `cc5805f` (10,167 lines, MD5 `1489da1c29091cfe609e79e3bb2f0371`). The file is unchanged at the later commit `716c0dd` and byte-identical to the copy at `74dd496`, so every line number below is stable.

**Date.** 2026-12-03.

**Scope.** Scientific content only: mathematical statements and their proofs, internal consistency between sections, numerical claims, and gaps. LaTeX and typography are excluded, except where a formula is mathematically wrong as printed.

## 0. How the audit was done

1. **Full line-level read** of all 10,167 lines, in order, with an index of every statement environment (174 in total: 45 theorems, 85 propositions, 12 corollaries, 3 lemmas, 22 definitions, 4 constructions, 3 conjectures) and 132 proofs.
2. **Independent re-derivation** of each proved statement. Where a closed form exists it was recomputed by hand and by symbolic or numerical computation (SymPy, NumPy, Monte Carlo). Section 3 lists the verdict for every statement.
3. **Recomputation of the numbers** from data stated in the text (confusion matrices, counts, correlations, quotas, bounds). Section 4 lists reported against recomputed values. The scripts are `scripts/audit_companion_v21/audit_v21_check1.py` to `check6.py`.
4. **Checks against the deposited genome-scale models** `data/bigg_models/iJO1366.json` and `iML1515.json` for every model-level fact the text states that can be tested from the files (Section 5).
5. **Cross-reference sweep** of all 387 labels and 224 referenced keys (`audit_v21_xref.py`): no duplicate label, no undefined reference, and every "Theorem/Proposition/…" word in the text matches the environment it points to.
6. **Cross-check against the two external audits** uploaded in `external_audits/4th wave/companion paper audit/` (Section 7). Those audits saw only the first two thirds of the file.

**Three suspicions from my own first pass did not survive checking and are withdrawn.** (i) The constants in the clipped-Euler theorem (L7892–7950) are reproduced exactly by a sharper two-term estimate. (ii) The kernel vector of Proposition `e14-nontrivial-certificate` is in the kernel of the cytosolic stoichiometric block of the deposited iJO1366. (iii) The identifier at L9400 is `fabI`, not a biotin gene; no misnamed gene occurs there. They are recorded so that no one re-opens them.

## 1. Summary verdict

The mathematics is in good order. Of the 174 statements, 142 are proved results whose proof I checked and found correct as written; 101 of those I re-derived independently, by hand or by computation, with exact agreement. The other 32 are 26 definitions and constructions, 2 statements that carry historical numerical values, and 4 conjectures or results resting on a cited theorem. No theorem is false as stated. The negative results (optic colimit obstructions, contraction–conservation obstruction, RAF–quantum trade-off, Bregman baseline obstruction, feature ceiling) are correct and are the strongest part of the paper.

The problems are of three kinds:

- **Nine inconsistencies or gaps inside the text** (Section 2.1). None invalidates a proof, but four of them touch definitions or stated conclusions: the prototype's policy fiber is named as two different spaces in different places; the RAF closure formula is malformed as printed; an equality asserted in Definition 2.1 is declared unproven 2,500 lines later; and the count of corrupted solver calls in the Keio battery cannot be reconstructed from the rows the text lists.
- **Seven places where the text needs a number or an object it does not give** (Section 2.2), so a reader cannot check the claim.
- **One matter of interpretation** (Section 2.3): how much validation the Keio benchmark carries.

All numerical values that can be recomputed from the text reproduce, to rounding, with one exception (the inflation factors at L1796–1800, Section 2.2 item 1).

## 2. Findings

Each finding gives the location, the text, what is wrong, why it matters, and a concrete repair. Line numbers refer to the audited file.

### 2.1 Inconsistencies and gaps inside the text

#### A1. The prototype's policy fiber is two different spaces in different places

**Locations.**

- Definition `struct`, L207–226: "The Fisher–Rao metric on a policy fiber of dimension r admits an orthonormal frame bundle with structure group O(r) … For the framework's prototypes we use: G_C = SO(2) for the abelian n=3 prototype; G_C = SO(3) for the non-abelian n=4 prototype."
- Remark on the n=3 to n=4 transition, L246–263: "At n=3 the policy simplex is two-dimensional, the prototype's structure group is SO(2) … At n=4 the policy simplex is three-dimensional, the prototype's structure group is SO(3)."
- Definition `savgs`, L596–600: "policy fiber P = π^{-1}(θ), where P is the open simplex Δ^{m−1}_∘ (for m actions), the circle S¹ (abelian n=3 prototype), the rotation group SO(3) (non-abelian n=4 prototype), or another declared policy manifold."
- L972–973 (remark title): "Non-abelian extension to G_C = SO(3), the n=4 prototype's policy fiber".
- L4337: "At n=4 the policy fiber is SO(3) (Definition struct), with a three-dimensional non-abelian Lie algebra".
- L4393–4396: "policy fiber P = SO(3), a genuine three-dimensional rotational frame rather than a scalar heading".

**What is wrong.** The first two passages define a picture in which the fiber is the policy simplex (dimension 2 at n=3, dimension 3 at n=4) and SO(2) or SO(3) is the structure group of its orthonormal frame bundle. The last four passages call SO(3), and in one place S¹, the policy fiber itself, and L4337 cites Definition `struct` for a statement that says the opposite.

**Why it matters.** The two spaces are not interchangeable. The open simplex is contractible and simply connected; S¹ has fundamental group ℤ and SO(3) is homeomorphic to ℝP³, with fundamental group ℤ/2. On the simplex every loop is contractible, so a flat connection has trivial holonomy and any non-abelian holonomy must come from the curvature of a connection on the frame bundle, taking values in the structure group. On the group-manifold reading a loop can be non-contractible in the fiber. The Claim F computations (Lemma `comm`, Proposition `exact-so3-comm`, Proposition `so3-coordinate-realization`) compute commutators of elements of SO(3), which is the right thing to do for holonomy values in a structure group. The Claim F proposition nevertheless justifies the computation by calling SO(3) the fiber.

**Repair.** State the prototype's geometry once and use it everywhere. The reading that fits the computations is: the fiber at n=4 is the three-dimensional open simplex with its Fisher–Rao metric; its orthonormal frame bundle is modeled as the trivial bundle Δ³∘ × SO(3); SO(3) is the structure group; the connection used in the Claim F section is a model connection on that frame bundle, and the holonomy of Section "Empirical verdicts" is its holonomy in SO(3). Then replace "the policy fiber is SO(3)" at L4337 and L4393–4396, the title at L972–973, and the alternatives "the circle S¹ … the rotation group SO(3)" at L596–600 by that wording.

#### A2. The RAF food-closure recurrence is malformed as printed

**Location.** Definition `raf`, L433–437:

`S_{n+1} = S_n ∪ {react(r) ∪ prod(r) : r ∈ A, react(r) ⊆ S_n}`.

**What is wrong.** The set in braces has as elements the sets `react(r) ∪ prod(r)`. With F = {a} and the single reaction a → b it gives S₁ = {a, {a, b}}, so the molecule b is not in the closure. The intended recurrence adds the molecules:

`S_{n+1} = S_n ∪ ⋃ {react(r) ∪ prod(r) : r ∈ A, react(r) ⊆ S_n}`.

**Why it matters.** The verbal definition one sentence earlier ("the least set of molecules containing F and closed under the reactions of A") is correct and fixes the object, so this is a printing error in a formula rather than a conceptual one. Everything downstream is correct for the intended closure: my own enumeration (`audit_v21_check2.py`, part A) implements the union and reproduces the manuscript's counts (6 RAF sets and 7 covering relations for the 5-reaction network; 16 and 21 for the 11-reaction network), and the appendix proof of the maxRAF theorem goes through for the intended closure. But the RAF definition, the pruning operator, the terminal-coalgebra theorem and the enumeration all rest on this formula, and both external audits opened with it.

**Repair.** Replace the braces by a big union. This was missed in my first pass and is recorded here because it is real.

#### A3. An equality asserted in Definition 2.1 is declared unproven in a later remark

**Locations.** Definition `kappa-depth`, L203–206: "the equality D_V(a) = κ(a) = a² in the radial prototype is a model-specific relation, not an identity." Remark `kappa-family`, L2684–2698: "The radial calculation D_V(a)=a² does not by itself prove κ_op(a)=κ=a² or convert a factor of amplitude to loop area. Deriving such an identity requires an explicit connection, positive margin, loop normalization, and state map. Until that bridge is established, the historical aκ(a) in the numerical fatigue model is a stipulated operational term."

**What is wrong.** The definition asserts the equality (as a "model-specific relation"); the remark says that the same equality has not been derived.

**Why it matters.** Under Definition `kv` (L496–528) κ(θ, p) is a pointwise density: a supremum over unit-area bivectors of a ratio of a vertical derivative of a margin to the margin. D_V(a) is a loop average of the viability deficit. An equality "κ(a) = a²" would have to say at which point κ is evaluated and with which connection and margin. The only relation the manuscript actually proves for a radial model is the holonomy relation of Corollary `kappa-geometric-phase` (L5672–5732), |Hol(a)| = π·D_V(a) for the calibrated connection A = (V − V_max)/(2V_max) dϑ, and that connection is chosen to produce it. I verified D_V(a) = a² (L197–201) but found no derivation of κ(a) = a² anywhere in the file.

**Repair.** In Definition `kappa-depth` delete "κ(a) = a²" and keep the sentence that depth is not a curvature 2-form. State the radial relation that is proved, |Hol(a)| = π D_V(a) for the calibrated connection, in the remark instead.

#### A4. The count of corrupted solver calls cannot be reconstructed

**Locations.**

- L9326–9332: "exactly eight corrupted calls, every one a false-viability call of a trace-quota gene at a low-growth level: the fabZ ubiquinone-side-chain row at the iML1515 anaerobic endpoint, and at the Pi −0.1 levels (wild type ≈ 0.104) the plain bioC/fabZ/bioH rows and the canonical bioF/bioH rows."
- Proposition `keio-phosphate`, L8896–8903: "Three plain calls and one canonical call at the deepest level (Pi −0.1, wild type 0.104) are solver-tolerance artifacts of the biotin trace-quota family — bioC, bioF, bioH, and the fabZ side-chain arm".
- L9398–9401 (maintenance axis): "six corrupted calls, all trace-quota genes (the plain fabZ/bioH rows on iJO1366, the plain bioD/fabZ and the canonical bioF/fabI rows on iML1515)".

**What is wrong.** The rows listed at L9326–9332 give 1 + 3 + 2 = 6 calls if the five Pi −0.1 rows belong to one reconstruction, and 1 + 5 + 5 = 11 if both reconstructions carry them. Neither is eight. The phosphate proposition reports four calls at the same level. The text does not say which reconstruction each row belongs to.

A second point: `fabI` (enoyl-ACP reductase, the unsaturated-fatty-acid branch of fatty-acid synthesis) is listed among "trace-quota genes". The biotin genes and `fabZ` (ubiquinone side chain) are trace quotas because the biomass drain of biotin and of the quinone is of order 10⁻⁶ per unit growth; `fabI` acts on membrane lipid synthesis, and the reason its knockout is mis-called by the solver at a maintenance endpoint is not given.

**Why it matters.** The solver-integrity boundary (wild type ≈ 0.14, clean above ≈ 0.23) is the basis for excluding and correcting calls in the Keio battery. The eight calls are the evidence for it. A reader cannot check the arithmetic.

**Repair.** Add a table with one row per corrupted call: reconstruction, axis, level, gene, plain or canonical arm, solver optimum, independent-engine optimum. State whether the six maintenance-axis calls are among the eight or additional. For `fabI`, either give the reason it belongs to the trace-quota family or correct the identifier.

#### A5. The network battery's regressions are never explained

**Locations.** L8231–8233: "The designed progression then adds, at each step, one redundant isozyme pair with a stated proposed cascade-breaking role". Table `network-battery`, L8259–8279.

**What the table shows.** Reading the failure column step by step:

| Step | Added pair | Failure set before | Failure set after | What happened |
| --- | --- | --- | --- | --- |
| E → F | ALT3/4 ("ASP–PYR route") | G6P, PYR, AcCoA, ALA, ASP | FBP, PYR | ASP, G6P, AcCoA and ALA now pass; FBP fails although it passed before; PYR still fails although the added pair is named for it |
| F → G | ALT5/6 ("αKG route") | FBP, PYR | AcCoA | both pass |
| G → H | ASPAT3/4 ("ASP cascade") | AcCoA | ALA | AcCoA passes; ALA fails although it passed before |
| H → I | ALT7/8 ("ALA reversible") | ALA | FBP | ALA passes; FBP fails again |
| I → J | ALDO3/4 ("FBP reversible") | FBP | AcCoA | FBP passes; AcCoA fails again |
| J → K | ACS1/2 | AcCoA | none | passes |

The component count also jumps irregularly (29 → 31 → 42 → 44 → 46 → 50 → 52): adding ALT5/6 brings in eleven components and adding ALDO3/4 four, and the text does not say which.

**Why it matters.** The regressions are the most informative feature of the table: four of the six steps create a new endpoint failure (F, H, I and J), and step F does not repair the failure it is named for. The text promises a "stated proposed cascade-breaking role" for each step but states none, and no word in the section describes the regressions. The caption says each pair is "intended to address the named cascade"; the table contradicts this at step F, where the pair named for the ASP–PYR route leaves PYR failing, and leaves it unexplained at steps H, I and J.

**Repair.** For each step, state the intended mechanism and say explicitly whether the archived run showed the intended repair, an unintended regression, or both. If the mechanism of a regression is unknown, say so; an unexplained oscillation of the failure set between FBP and AcCoA is a result worth reporting, not a detail to pass over. List the components added at each step.

#### A6. The iron remark contradicts the phosphate proposition

**Locations.** Proposition `keio-phosphate`, L8877–8883: on iML1515 the phosphate levels {−0.25, −0.1} give growth (0.259, 0.104), the same values as on iJO1366. Remark `keio-iron-invariance`, L8996–8998: "because the two reconstructions share the iron quota constant, the axis collapses both media onto one identical linear dose response — even phosphate, whose unlimited uptake differs (0.948 against 0.793), does not do that — making iron the purest supply perturbation of the battery."

**What is wrong.** At the same absolute phosphate bounds the two reconstructions give the same optimum (0.259 and 0.104), so phosphate also gives one dose response common to both media at the limited levels. The unlimited uptakes differ for iron too, in absolute terms: 0.0158 on iJO1366 against 0.0132 on iML1515 (quota 0.01605 times the unlimited optima 0.982 and 0.822). The property the remark reserves for iron is shared by phosphate.

**Repair.** Either delete the contrast with phosphate or replace it by a property that does distinguish iron. One candidate is that iron is the only axis whose quota is bound identically on both models (0.0161 mmol/gDW), if that is the intended distinction; the text should say so explicitly.

#### A7. Claim E is tested with a criterion that differs from its definition

**Locations.** Definition `hierarchy`, L2665–2668: "(Total-variance discrimination) T = |H_corr − H_geo|/σ_total is small under the loop condition and large under the no-loop control, with T_control/T_loop ≥ 5." Table `n4`, L4541–4543: test column "T_loop<2, T_ctrl>1, T_noncomm>5 T_loop"; values "0.40, 11.47, 22.22"; ratios "29, 56"; verdict "satisfied".

**What is wrong.** The definition's Claim E has two conditions and no noncommuting sequence. The table tests three quantities, one of which (T_noncomm) is not part of the claim, and translates "large" into "greater than 1", which is weaker than the ratio condition that follows from it. The table's caption (L4521) does say that Claim E "also reports a noncommuting-sequence T-statistic", so the extra column is disclosed, but the definition and the test should describe the same claim.

**Repair.** Add the noncommuting condition to Claim E in the definition, or mark the third column of the table as a report outside the claim. Replace "T_ctrl > 1" by the ratio condition.

#### A8. The algorithmic rate–distortion definition is missing two hypotheses

**Location.** Definition `ard`, L476–494: "Fix a universal Turing machine U, a distortion measure d, and a distortion threshold D ≥ 0. … It is monotone non-increasing in D, bounded above by the Kolmogorov complexity K(x), and upper-semicomputable by dovetailing over all programs."

**What is wrong.** The bound dist_D(x) ≤ K(x) needs x itself to be an admissible reconstruction, that is d(x, x) ≤ D. This holds when d is a metric or pseudometric, but the text says only "a distortion measure". If no reconstruction is admissible the minimum is over the empty set and needs a convention. Upper semicomputability by dovetailing needs the test "d(x, x̂) ≤ D" to be decidable when a program halts with output x̂, which holds when d is computable and D is a computable real.

**Why it matters.** The later remark on the algorithmic bridge (L5650–5663) already says that identifying a limit with dist_D "requires a specified enumeration, effective approximation and parameter limits". The hypotheses belong in the definition, where the two properties are asserted.

**Repair.** Add to the definition: d(x, x) ≤ D (or define the minimum of an empty set as +∞), and d computable with D computable. State that both properties are conditional on them.

#### A9. The counterexample in the nested-channel theorem is ambiguous

**Location.** Theorem `nested-channel-state-optic`, L6893–6898: "let the two channels measure the standard basis of ℂ³ and reprepare labels according to q₀=(0,0,2) and q₁=(0,1,1). They are CPTP and idempotent. For the effect projecting onto {0}, the adapter product at n=2 is the identity effect, but the actual pullback is the projection onto {0,1}."

**What is wrong.** A tuple labelled q is normally read as a probability vector, and (0, 0, 2) is not one. The claimed effects follow only if q₀ and q₁ are read as deterministic relabeling maps on the label set {0, 1, 2}: q₀ sends 0 ↦ 0, 1 ↦ 0, 2 ↦ 2, and q₁ sends 0 ↦ 0, 1 ↦ 1, 2 ↦ 1. With that reading the two orders differ. The adapter product applies q₀* first and q₁* second: Π_0 becomes Π_{q₀⁻¹(0)} = Π_{0,1} and then Π_{q₁⁻¹({0,1})} = Π_{0,1,2}, which is the identity effect. The actual pullback goes through the composite channel x ↦ q₁(q₀(x)), which sends 0 and 1 to label 0 and 2 to label 1, so its pullback is Π_{(q₁∘q₀)⁻¹(0)} = Π_{0,1}. The counterexample is correct under this reading.

**Why it matters.** The theorem's criterion for when the state-carrying and effect pullbacks agree is correct (I re-derived it). The example that shows the criterion is needed is the only place where a reader can see the mechanism, and as printed it does not work.

**Repair.** Write "the relabeling maps q₀: 0 ↦ 0, 1 ↦ 0, 2 ↦ 2 and q₁: 0 ↦ 0, 1 ↦ 1, 2 ↦ 1".

### 2.2 Numbers and objects the text needs but does not give

1. **Inflation factors of a retracted diagnostic (L1796–1800).** "Divides the first uncensored machine value by the square of the first grid ε … for σ=0.003, 0.01 and 0.03, this inflates that quotient … by factors about 63.2, 63.2 and 11.8." The three factors cannot be derived from anything in the text. This is the only numerical statement I checked that I could not reproduce. Give the three uncensored values and the grid values they are compared with, or delete the numbers and keep the sentence that the diagnostic was wrong.

2. **Precision at K is not monotone and is not discussed (L8451–8452).** For the transitive Keio anchor, P@10 = 0.700, P@100 = 0.680, P@200 = 0.805. Converting to counts: ranks 1–10 hold 7 essential genes, ranks 11–100 hold 61 of 90, ranks 101–200 hold 93 of 100. The top hundred of the ranking is less pure than the second hundred: 32 of the 39 false positives in the top 200 lie in the top 100. With a held-out AUC of 0.953 this means a block of non-essential genes with very high curvature sits at the head of the ranking. Name those genes and say why they score high, or the reader will take the profile for an error.

3. **The free acetate-kinase cycle is not specified (L9203–9205).** "The plain baseline vertex itself sits on a free acetate-kinase cycle (at-optimum ACKr range ≈ 10³)". Neither the reactions that close the cycle nor the flux ranges of its members at the plain optimum are given. This is the stated reason the oxygen-limitation correlation rises from +0.603 to +0.945 under canonical selection, so it should be checkable: list the reactions of the cycle, the plain-optimum range of ACKr, and the value the canonical rule assigns it.

4. **The ATPM endpoints lie inside the false-viability band (L9000–9008, L9396–9398).** The maintenance axis ends at wild-type growth 0.099 (iJO1366) and 0.080 (iML1515), below the ≈ 0.14 boundary at which the solver accepts false-viability calls. The text discloses this and says the cross-arm scan was run there. It should then say how many of the 42 (iJO1366) and 43 (iML1515) endpoint gains were corrected calls. The groups named at L9030–9040 (the `atp` operon, 9 genes; `cyoA`–`cyoD`, 4; NDH-I, 13; `pgk` and `eno`, 2; `ackA`, 1; `lpd`, 1; `ompG` and `ompL`, 2) account for 32 genes, so ten or eleven gains are not named.

5. **"Degrades only gracefully" describes an improvement (L8684–8686).** "The association degrades only gracefully: transitive calibration r = +0.775 at −10 — above the unlimited-oxygen value +0.603". The correlation rises at the first limitation level. Say "does not degrade" or "first rises".

6. **Wrong reference in Future directions, item 9 (L10042–10043).** "The three-phase autopoiesis closure test (Definition `autopoiesis-phase3`)" points to the definition of the recovery-path space and the Phase III research target. The three-phase closure test is Definition `autopoiesis` (L2257). Since the same table caption (L8246) makes the same reference, check both.

7. **Attribution of the optic typing (L280–305).** The triples (R, f: M⊗R→M', g: C'→C⊗R) with the stated equivalence relation are a correct presentation of coend optics, and Theorem `optic-set-normal-form` built on it is correct. The typing differs from the common presentation and the text attributes it to Riley. I could not verify the attributed paper's own typing from the sources available to me. Check the attribution against the source.

### 2.3 Interpretation: what the Keio benchmark validates

The benchmark has two external anchors and they point in different directions.

- **Transitive anchor (E12).** The in-model essentiality labels (289 of 1,367 genes) are compared with a curvature computed at the canonical flux vertex. Under canonical selection the comparison is close to mechanical: a knockout of an essential gene zeroes every wild-type flux that depends on it, so the flux difference is large for exactly those genes. All statistics reproduce (MCC 0.7185 for the historical medium; 0.8817 for glucose-only), but the object validated is the canonical vertex selection, not the geometry.
- **Direct anchor (E15).** Against the Keio collection itself the association is weak: r = +0.085, held-out MCC 0.085, accuracy 0.26 against a majority baseline of 0.89. With the glucose-only floor, held-out MCC is 0.283 and accuracy 0.63, still below the majority baseline. The cross-rebuild arm (E16) gives r = −0.018.

The manuscript states most of this. Two things are not stated. First, the sensitivity of the main statistic to the vertex: the bracket for the maintenance axis on iML1515 runs from r = 0.475 to 0.943 depending on how ties are resolved. Second, the abstract-level weight: a reader should be told in one sentence that the agreement with experimental essentiality is weak and that the strong agreement is with model essentiality under the paper's own selection rule.

### 2.4 Minor notes

- **Operon sizes reflect the model, not the organism (L9032, L9037).** "Nine ATP-synthase genes of the atp operon" and "thirteen-gene NDH-I operon" match the GPRs of the deposited models: ATPS4rpp lists nine genes, NADH16pp and NADH17pp list thirteen. In E. coli K-12 the `nuo` operon has fourteen genes; `nuoD` is absent from the model's GPRs. The `atp` GPR includes `atpI`, which does not encode a synthase subunit. Say "the thirteen `nuo` genes represented in the model".
- **A hypothesis that is not needed (L3188–3245).** Theorem `zeno-contraction` assumes k ≥ 2. The contraction factor μ = (1−p)/((1−p) + p·k/2ⁿ) is below 1 for k = 1 as well.
- **The endpoint flag rule is not stated beside its table (L8210–8226).** Row g has knockout endpoint 0.37 and recovery 164.2 and is flagged "no"; row f has 0.00 and 443.8 and is flagged "yes". The rule that makes (0.37, 164.2) a failure, presumably that the endpoint must first drop below the viability threshold, should be printed with the table.
- **Label prefixes do not always match the environment type** (for example `thm:hott-composition` is a Conjecture and `cor:hott-fixedpoint` is a Proposition). Labels do not appear in print and every cross-reference resolves correctly, so this has no effect on the reader.
- **Historical values that cannot be reproduced from the text.** These are reported outputs of archived runs: the Claim F and Claim D values (L4348–4386, L4700–4710), the Phase III rerun counts (L7748–7789), the H/I/J interval data (L8022–8167), and the held-out AUCs of the Keio arms. Their internal arithmetic is consistent; the inputs are not in the file.
- **"Canonical curvature 164.975 / 253.551" (L9357)** is used without saying that it is the curvature at the canonical vertex for the three biotin knockouts on each model.

## 3. Independent proof audit of all 174 statements

Verdict codes:

- **V** — independently verified: re-derived by hand or by symbolic or numerical computation, or recomputed from data stated in the text, with exact agreement.
- **C** — checked line by line; the proof is correct as written (routine or standard steps).
- **D** — definition or construction; no proof; checked for consistency with later use.
- **H** — the logic is checked, but the statement carries historical numerical values that cannot be reproduced from the text.
- **O** — open or conditional: a conjecture, or a result resting on a cited external theorem that was not re-proved here.

A finding reference (A1, …) marks a statement concerned by Section 2.



**Result.** Of the 174 statements: 101 carry verdict V, 41 carry C, 26 are definitions or constructions (D), 2 carry historical numbers that cannot be reproduced from the text (H), and 4 are open or conditional (O). Every proved statement is mathematically correct as written. The two H statements and the four O statements are:

- Proposition `claimF` (L4348) and Proposition `titer` (L5337): archived-run outputs whose inputs are not in the file.
- Conjecture `alg-envelope` (L5471), Conjecture `hott-composition` (L7023), Conjecture `structural-causal-increment` (L9780): open by declaration.
- Theorem `global-feedback-cech-descent` (L7294): stated under hypotheses that reduce it to a cited theorem of enriched category theory; I did not re-prove that theorem.

| Line | Statement | Title | Verdict | Note |
| --- | --- | --- | --- | --- |
| 184 | Definition `def:kappa-depth` | Viability depth functional $D_V$; distinct from curvature | D | D_V(a)=a² recomputed; the asserted equality κ(a)=a² is not derived anywhere (A3) |
| 207 | Definition `def:struct` | Structure group: $O(r)$, $SO(r)$, or $CO(r)$ with Weyl scale | D | Frame bundle of an r-dimensional Fisher fiber with group O(r), SO(r) or CO(r); conflicts with the later "fiber = SO(3)" (A1) |
| 280 | Definition `def:optic` | Optic category | D | Mixed-variance coend presentation; internally consistent; attribution of the typing to be checked (Section 2.2, item 7) |
| 348 | Theorem `thm:optic-set-normal-form` | Set coend optics as selected feedback maps | V | Bijection with (u, v) re-derived; composition formula, adapter criterion and the C′ = ∅ caveat checked |
| 395 | Corollary `cor:feedback-coend-selection` | Selected strict-feedback translation | C | Selector formula, surjectivity at R = C′, non-uniqueness, non-existence for R = ∅ |
| 426 | Definition `def:raf` | Hordijk--Steel closure and RAF set | D | Verbal definition correct; displayed recurrence malformed as printed (A2) |
| 449 | Definition `def:cptp` | CPTP channel | D |  |
| 464 | Definition `def:bregman` | Bregman divergence | D |  |
| 476 | Definition `def:ard` | Algorithmic rate-distortion distance | D | Bound by K(x) and semicomputability need d(x, x) ≤ D and a computable d (A8) |
| 496 | Definition `def:kv` | Typed viability-weighted curvature $\kk$ | D |  |
| 530 | Proposition `prop:kappa-operator-norm` | Computable finite-dimensional curvature support | V | Operator-norm identity recomputed |
| 588 | Definition `def:savgs` | SAVGS | D | Fiber listed as simplex, S¹ or SO(3) (A1); the 2-categorical span component is never constructed (Section 6) |
| 641 | Definition `def:stcon` | Local matched wall data | D |  |
| 655 | Theorem `thm:2cat-gluing` | Local clutching with piecewise connections | V | Gauge law and g′ = h₊⁻¹ g h₋ re-derived |
| 703 | Theorem `thm:stratified-holonomy` | Matched transitions versus physical resets | V | Lobe argument and I + O(ε²) re-derived |
| 745 | Theorem `thm:matched-stratified-scaling` | Small-loop scaling for matched stratified connections | V | First-order cancellation checked |
| 791 | Theorem `thm:nonabelian-wall-coefficient` | Nonabelian second-order coefficient at a matched wall | V | Lobe product U₊ W_{p→q} W_{q→p} U₋ checked; o(ε²) under C¹ data |
| 842 | Proposition `prop:nonabelian-reset-second-order` | Ordered second-order coefficient for nonabelian resets | V | C₁ and C₂ re-derived; match |
| 904 | Proposition `prop:abelian-wall-defect` | Exact abelian wall-defect identity | V | Stokes bookkeeping checked |
| 1138 | Proposition `prop:polygon-area-error` | Exact polygonal abelian transport and discretization | V | 2√2 · abs(sin(Δθ/2)) recomputed |
| 1168 | Proposition `prop:adjustment-tangent-commutator` | A first-order limit for sequential adjustments | C |  |
| 1196 | Theorem `thm:lp-tangent-map` | Tangent maps for affine-parametric linear programs | V | Basis bookkeeping, closed eligibility regions and continuity checked |
| 1254 | Corollary `cor:lp-tangent-lipschitz` | An explicit Lipschitz bound for the LP tangent map | C |  |
| 1283 | Proposition `prop:adjustment-tangent-error` | A finite-scale error budget for the adjustment bridge | V | Telescoping estimate Λ(e_i + e_j) + 2e_ij re-derived |
| 1321 | Theorem `thm:uniform-lex-lp-selector` | One generic lexicographic selector for an LP family | V | Circuit argument and η₀ bound checked |
| 1374 | Corollary `cor:lex-selected-lp-tangent` | Selected LP tangent maps without primary uniqueness | V | Follows; the (t, t) example checked |
| 1412 | Theorem `thm:symmetric-adjustment-selection` | Equivariant selection of convex adjustment optima | C |  |
| 1463 | Corollary `cor:equivariant-minimum-norm-selection` | A unique equivariant selection of closed convex optima | C |  |
| 1492 | Proposition `prop:symmetry-order-mismatch` | Exchange symmetry constrains order mismatch | C |  |
| 1521 | Proposition `prop:lp-output-uniqueness` | A finite LP test for uniqueness of the declared output | C |  |
| 1544 | Proposition `prop:moma-reverse-column-flat` | A reverse-column flat direction for L1 adjustment | C |  |
| 1577 | Corollary `cor:l1moma-tangent` | Conditional bridge for sequential L1 adjustments | V | Follows from thm:lp-tangent-map under the stated LP hypotheses |
| 1607 | Proposition `prop:scalar-mismatch-limit` | What scalar scaling cannot identify | V | Sequences recomputed |
| 1631 | Proposition `prop:ordinary-equivariant-kink-obstruction` | A conditional symmetry obstruction for a flux kink | V | gJ = J checked |
| 1661 | Proposition `prop:smoothing-finite-nodes` | Gaussian smoothing and finite-node resolution | C |  |
| 1840 | Proposition `prop:kkt` | Fisher-minimal horizontal lift on the simplex | C |  |
| 1874 | Proposition `prop:constraint-tangent-curvature` | Constraint-tangent curvature and invisible margins | C |  |
| 1962 | Theorem `thm:smallloop` | Small-loop viability--holonomy | C |  |
| 2018 | Proposition `prop:horizontal-path-margin` | A separate finite-loop pathwise bound | C |  |
| 2045 | Proposition `prop:vulnerability` | Relative and absolute small-loop erosion | V | h₀ κ A bound recomputed |
| 2072 | Proposition `prop:two-orientation-kappa` | Two-orientation recovery of the curvature bound | C |  |
| 2123 | Proposition `prop:minimum-margin-endpoint` | Endpoint erosion of a finite minimum of margins | C |  |
| 2187 | Proposition `prop:sqrt` | Fisher square-root embedding | C |  |
| 2230 | Definition `def:closure-criteria` | Operational closure criteria | D |  |
| 2257 | Definition `def:autopoiesis` | Autopoiesis closure test --- dynamical closure with viability threshold | D | This is the three-phase closure test, mis-cited as def:autopoiesis-phase3 at L8246 and L10042–10043 |
| 2341 | Proposition `prop:closure-viability` | Endpoint recovery, viability and capture | V | x(T_K) = √2 and restored distance 0.2155 recomputed |
| 2396 | Definition `def:kappa-closure` | Closure-aware viability curvature | D |  |
| 2461 | Proposition `prop:noether` | Bregman--Hessian Noether correspondence; cf.\ the contact-geometric Noether program of thermody | V | d/dt g(q̇, ξ) = −ξ(U) + ½ (L_ξ g)(q̇, q̇) derived |
| 2508 | Corollary `cor:affine-bregman` | Affine Bregman and Hessian symmetries | V | Divergence decomposition and Hessian transformation recomputed |
| 2554 | Proposition `prop:noether-precondition` | Falsifiable precondition check | V | φ = q⁴ example checked |
| 2624 | Definition `def:hierarchy` | Falsification hierarchy | D | Claim E differs from the test applied in Table n4 (A7) |
| 2713 | Proposition `prop:fatigue-probability` | A distribution-free one-sided safety bound | V | Cantelli bound recomputed |
| 2733 | Proposition `prop:fatigue-prefix-risk` | Prefix-risk bounds without nonnegative increments | V | Martingale and optional-stopping steps checked |
| 2776 | Proposition `prop:fatigue-product` | Coupled cumulative and product thresholds | V | Bound on −log(1 − x) − x recomputed |
| 2824 | Construction `con:seven` | Proposed seven-domain optic interfaces | D | Seven interfaces named; carriers and residuals not constructed (Section 6) |
| 2942 | Theorem `thm:composition` | Composition as a typed endo-optic | C |  |
| 2998 | Corollary `cor:unification` | Fixed point of a selected realization | C |  |
| 3009 | Proposition `prop:sufficient` | Sufficient condition for fixed-point existence | C |  |
| 3078 | Definition `def:realization` | A selected strict-feedback realization | D |  |
| 3100 | Proposition `prop:treg-lip` | Lipschitz bound for the Krasnoselskii--Mann-averaged update | C |  |
| 3130 | Proposition `prop:projection-fixed-point-displacement` | Projection-induced fixed-point displacement | V | Bound and the iff condition checked |
| 3188 | Theorem `thm:zeno-contraction` | Projected CPTP channel contraction | V | Contraction factor recomputed; the hypothesis k ≥ 2 is not needed |
| 3247 | Proposition `prop:depolarizing-time-scaling` | Time scaling of the projected depolarizing model | V |  |
| 3282 | Theorem `thm:feedback-postselection` | Feedback-dependent postselection and Zeno-limit stability | V | Estimate re-derived |
| 3336 | Theorem `thm:explicit-feedback-zeno` | A contracting feedback target with a Zeno limit | V | Checked step by step |
| 3500 | Theorem `thm:projected-channel-ifs-bridge` | A typed measurement bridge from the projected channel | V | Representing function and intertwining re-derived |
| 3556 | Proposition `prop:quantum-measurement-descent` | When a quantum update descends through a readout | V | Hadamard counterexample checked |
| 3594 | Proposition `prop:quantum-ifs-branch-bridge` | Conditional multi-branch quantum--IFS bridge | C |  |
| 3626 | Theorem `thm:contraction-conservation-obstruction` | Contraction, symmetry, and conserved quantities | C |  |
| 3651 | Proposition `prop:projected-ifs-noether-obstruction` | The projected IFS is covariant but loses charges | V |  |
| 3685 | Proposition `prop:conserved-parameter-fixed-section` | A general conserved-parameter contraction principle | C |  |
| 3716 | Theorem `thm:quantum-charge-sector-repair` | A charge-preserving, sectorwise-contracting repair | V |  |
| 3829 | Theorem `thm:sector-ba-interface` | Block Blahut--Arimoto update and sector information | V | Both KL identities re-derived |
| 3899 | Proposition `prop:sector-ba-perturbation` | Distortion sensitivity and fixed-point limits | V | Sensitivity bound re-derived |
| 3941 | Proposition `prop:sector-ba-optic-link` | From measured conserved sectors to the update | C |  |
| 3983 | Theorem `thm:ba-posterior-history` | Posterior and history-aligned effect pullbacks for BA | C |  |
| 4037 | Proposition `prop:ba-fresh-source-epochs` | Fresh-source epochs are not a sequential channel orbit | C |  |
| 4097 | Theorem `thm:sector-ba-fisher-geometry` | Fisher geometry of fixed-sector BA priors | V | Radius, distance and curvature recomputed |
| 4132 | Proposition `prop:ba-fisher-path-optic` | Transport along a selected BA path | V |  |
| 4171 | Proposition `prop:ba-fisher-boundary-lift` | Boundary and horizontal-lift limitations | V |  |
| 4226 | Theorem `thm:projected-sector-compatibility-cost` | Sharp compatibility cost between the two quantum stages | V | Lower and upper bound re-derived |
| 4270 | Proposition `prop:selected-quantum-ba-subchain` | A composable selected forward subchain | C |  |
| 4348 | Proposition `prop:claimF` | Claim F verdict | H | Calls SO(3) the policy fiber (A1); the reported values are archived-run outputs |
| 4409 | Proposition `prop:so3-coordinate-realization` | An explicit nonabelian coordinate-plane realization | V | F_yz re-derived; the listed constant field fails the Bianchi identity for this connection off the plane y = 0, as the closing caveat implies |
| 4442 | Lemma `lem:comm` | Non-abelian commutator signature | V |  |
| 4487 | Proposition `prop:exact-so3-comm` | Exact orthogonal-axis rotation commutator | V | Closed form derived from the quaternion scalar part; numeric agreement 3 × 10⁻¹⁵ |
| 4646 | Proposition `prop:n4-correction-order` | Correction-order dependence of the synthetic E residual | V | y(c)/c → sin B cos A checked analytically and numerically |
| 4674 | Proposition `prop:euler-rotation` | What the historical $n=4$ Euler product computes | V |  |
| 4820 | Lemma `lem:ito-expand` | Exact Brownian expansion | V | Variances 5/4 and 1/4 derived; Monte Carlo 1.2555 and 0.2433 |
| 4850 | Theorem `thm:levy-3half` | Exact variance and crossover | V |  |
| 4872 | Proposition `prop:brownian-chord-closure` | Straight-chord closure changes the area law | V | Variance 2 derived; Monte Carlo 2.0078 |
| 4963 | Definition `def:lindbladian` | Dissipative Lindbladian and the two gap notions | D |  |
| 4984 | Proposition `prop:zeno-survival` | Quantum Zeno survival probability: rank-one case | V |  |
| 5019 | Proposition `prop:zeno-higher-rank-loss` | Leading repeated-projection loss at arbitrary rank | V |  |
| 5067 | Proposition `prop:holevo` | Holevo information as the ensemble bound | C |  |
| 5119 | Proposition `prop:claimG` | Single-interval Claim G comparison | V | Fitted exponents 1.9997 and 0.9695 reproduced |
| 5219 | Proposition `prop:qbound` | Analytic upper bound on the contraction rate | C |  |
| 5294 | Proposition `prop:base-control-contraction` | The historical base control is already contractive | V | Product 0.136233 recomputed |
| 5337 | Proposition `prop:titer` | Historical dimensional sweep outputs | H | 375 = 5·5·3·5 and 152 + 219 + 4 recomputed; the sweep outputs are archived-run values |
| 5436 | Definition `def:ard-surrogate` | Smooth finite-code rate-distortion surrogate | D |  |
| 5451 | Proposition `prop:ard-surrogate` | A positive smooth budget margin | C |  |
| 5471 | Conjecture `conj:alg-envelope` | Algorithmic upper-envelope bridge | O | Open; the Bregman margin gives κ = 0 at the baseline |
| 5482 | Definition `def:smooth-envelope` | Envelope over a compact parameter family | D |  |
| 5496 | Lemma `lem:uniform-lip` | Soft-minimum and uniform gradient bounds | V |  |
| 5524 | Theorem `thm:smooth-envelope` | Finite-code envelope and active gradients | C | Danskin formula and Clarke maximum rule under the stated hypotheses |
| 5569 | Proposition `prop:bregman-envelope-obstruction` | A baseline obstruction for the Bregman margin | V | κ = 0 at the baseline and the quartic loss coefficient re-derived |
| 5629 | Proposition `prop:effective-envelope` | Effective finite-family special case | V | Gap identifies the maximizer; supremum over an effectively compact set |
| 5672 | Corollary `cor:kappa-geometric-phase` | Geometric-phase computation for radially symmetric $V$; model-specific | V | ∮A = π (V(a) − V_max)/V_max recomputed |
| 5744 | Construction `con:invlim` | RAF inclusion diagram and proposed semantic lift | D | RAF enumeration reproduced: 6 RAFs and 7 covers (5 reactions); 16 and 21 (11 reactions) |
| 5793 | Proposition `prop:invlim` | Two conditional routes to viability at a union | C |  |
| 5879 | Theorem `thm:filtered-colimits-optic` | Colimits of coherently presented adapter diagrams | V | Universal property re-derived in normal form |
| 5930 | Proposition `prop:optic-no-general-coequalizer` | A residual-dependent pair without a coequalizer | V | Counting argument abs(Y)² + abs(Y) checked |
| 5965 | Proposition `prop:optic-no-filtered-colimit` | A filtered residual-dependent diagram without a colimit | V | Idempotent map and cocone count checked |
| 6009 | Corollary `cor:adapter-colimit-ccc` | Cartesian-closed generalization | C |  |
| 6030 | Theorem `thm:raf-powerset-adapter` | A nontrivial Set-adapter lift of RAF inclusions | C |  |
| 6115 | Construction `con:invlim-extended` | Extended catalytic reaction network ($/M/=13$, $/R/=11$) | D | Enumeration reproduced (16 RAFs, 21 covers) |
| 6146 | Proposition `prop:invlim-extended` | RAF inclusion enumeration at scale $/M/=13$ | V |  |
| 6221 | Definition `def:deflationary` | Catalytic support and the deflationary pruning operator | D |  |
| 6253 | Theorem `thm:maxraf-terminal` | maxRAF is the terminal coalgebra | V | Appendix proof, parts (i) to (v), checked for the intended closure (A2) |
| 6279 | Theorem `thm:raf-coreflection` | RAF pruning as a coreflection | V | D(U) = {r1, r2}, D²(U) = {r1} example checked |
| 6319 | Theorem `thm:raf-quantum-exact-interface` | Exact deterministic RAF--quantum interface | V | Gram condition inside D-fibers re-derived |
| 6378 | Theorem `thm:raf-quantum-basin-contraction` | Exact finite-time contraction on a pruning basin | V |  |
| 6433 | Theorem `thm:channel-dobrushin-interface` | Sharp contraction bound from the classical interface | C |  |
| 6492 | Corollary `cor:raf-trace-mixing-time` | Exact trace-distance mixing time for RAF basins | C |  |
| 6537 | Theorem `thm:raf-quantum-global-limit` | Global asymptotics of an exact RAF interface | C |  |
| 6585 | Theorem `thm:raf-contraction-fidelity-tradeoff` | Global contraction costs distinguishable RAF semantics | V | Bound ε ≥ (1 − q)(1 − 1/k) re-derived; sharpness checked |
| 6626 | Theorem `thm:raf-global-restart` | A global restart repair and its selected limit | V |  |
| 6736 | Theorem `thm:raf-classical-quantum-functor` | A classical--quantum functor and its coherent obstruction | V | Obstruction re-derived |
| 6785 | Proposition `prop:quantum-section-obstruction` | A quantitative section obstruction | V | Bessel bound re-derived; constant shown sharp |
| 6810 | Theorem `thm:raf-pruning-monoid-quantum` | An honest functor for one RAF pruning system | C |  |
| 6854 | Theorem `thm:nested-channel-state-optic` | State carrying, channel order, and conditional intertwining | V | Criterion re-derived; the counterexample needs q₀ and q₁ read as maps (A9) |
| 6938 | Theorem `thm:periodic-adapter` | A functorial periodic-system adapter | V |  |
| 7013 | Definition `def:hott-optic` | Diagonal higher-feedback data | D |  |
| 7023 | Conjecture `thm:hott-composition` | Coherent composition of strict-feedback data | O | Conjecture |
| 7044 | Theorem `thm:finite-higher-feedback` | A finite homotopy-coherent strict-feedback category | V |  |
| 7094 | Theorem `thm:finite-higher-feedback-comparison` | Selected higher feedback compares to ordinary coend optics | C |  |
| 7129 | Theorem `thm:higher-cartesian-coend-normal` | Homotopy coend normal form over a cartesian higher base | V | Co-Yoneda argument checked |
| 7177 | Corollary `cor:finite-feedback-higher-coend` | The finite comparison fails even for the homotopy coend | C |  |
| 7197 | Theorem `thm:general-selected-higher-feedback` | Selected higher feedback over a cartesian base | V |  |
| 7250 | Proposition `prop:higher-feedback-observational-quotient` | Observational comparison and its homotopy fibers | C |  |
| 7294 | Theorem `thm:global-feedback-cech-descent` | Global descent for the selected observational quotient | O | Rests on the cited enriched-category theorem; not re-proved here |
| 7400 | Theorem `thm:canonical-optic-section-action` | A canonical section realization of cartesian optics | V |  |
| 7437 | Proposition `prop:optic-section-homotopy-fixed` | From a section action to a fixed-point type | V |  |
| 7462 | Proposition `prop:seven-section-action` | The selected seven-map model inside the section action | V |  |
| 7521 | Theorem `thm:raf-quantum-optic-equivariant-deformation` | RAF--quantum optic action and equivariant deformation | V |  |
| 7567 | Corollary `cor:raf-quantum-fixed-topology` | RAF fixed states versus homotopy fixed points | V |  |
| 7619 | Proposition `cor:hott-fixedpoint` | A null-homotopic update has a contractible homotopy equalizer | V | Homotopy equalizer of id and a null-homotopic map is the path space |
| 7699 | Definition `def:autopoiesis-phase3` | Recovery-path space and Phase III research target | D | Recovery-path research target; not the three-phase closure test (Section 2.2, item 6) |
| 7724 | Theorem `thm:convex-recovery-paths` | Contractible controlled recovery paths in a convex model | V |  |
| 7791 | Proposition `prop:poincare-averaging` | Threshold occupation averaging with a tie condition | V | Tie counterexample checked |
| 7892 | Theorem `thm:projected-bridge` | Clipped Euler and penalized continuous dynamics | V | All three constants reproduced exactly |
| 7952 | Proposition `prop:projected-natural-residual` | Natural residual and conditional error bound | V | Contraction factor and counterexample checked |
| 8086 | Proposition `prop:hij-positivity` | Lower-face positivity and a sufficient Euler bound | V |  |
| 8288 | Proposition `prop:raf-zeno-bound` | No RAF-count-only lower bound for a channel gap | V |  |
| 8330 | Definition `def:persistent-homology-contractibility` | Finite-cloud homology screen | D |  |
| 8357 | Construction `con:iJO1366-external-essentiality` | Dependency-ratio comparison on the unmodified model | D |  |
| 8369 | Proposition `prop:iJO1366-external` | Reported dependency-ratio comparison with FBA essentiality | V | 0.835 / 0.206 = 4.05 recomputed; ratio and κ are archived-run values |
| 8434 | Proposition `prop:keio-e12` | Transitive Keio anchor (E12) | V | All statistics recomputed from (307, 17, 21, 66); the precision profile is not monotone (Section 2.2, item 2) |
| 8458 | Proposition `prop:keio-e15` | Direct primary-source validation (E15) | V | Recomputed from (58, 265, 3, 36) |
| 8485 | Proposition `prop:keio-e16` | Cross-rebuild stress test (E16) | V | p-values recomputed from r and n |
| 8528 | Proposition `prop:keio-glucose-only` | Medium-corrected glucose-only re-run | V | Recomputed from (318, 6, 10, 77) and from the floored and unfloored matrices |
| 8669 | Proposition `prop:keio-o2-limited` | Second perturbation probe: oxygen-limited medium | V | Reductions recomputed; wording at L8684–8686 (Section 2.2, item 5) |
| 8760 | Proposition `prop:keio-n-source` | Third perturbation axis: nitrogen source | V | κ for pure losses recomputed: 0.989, 0.969, 0.985, 0.967 |
| 8864 | Proposition `prop:keio-phosphate` | Fourth perturbation axis: phosphate limitation | V | Quota arithmetic recomputed; call count and dose-response statements (A4, A6) |
| 8932 | Proposition `prop:keio-iron` | Fifth perturbation axis: iron limitation | V | 0.623 / 0.311 / 0.156 / 0.062 recomputed from the quota; contrast with phosphate (A6) |
| 9011 | Proposition `prop:keio-atpm` | Sixth perturbation axis: non-medium maintenance stress | V | Reductions and κ for pure gains recomputed; the named gains cover 32 of 42 / 43 (A4) |
| 9261 | Proposition `prop:lex-generic` | Generic exact linear tie-break on a bounded face | V |  |
| 9447 | Proposition `prop:e14-structural` | What the historical structural comparison reports (E14) | V | 0.440 and 0.600 recomputed |
| 9518 | Proposition `prop:e14-deletion-identity` | Producer deletion makes the historical knockout score vanish | V |  |
| 9580 | Proposition `prop:e14-biomass-reconstruction` | A non-forced in-model knockout response | V | Counts (4, 6), (23, 17), 29/50 and 45/50 recomputed |
| 9628 | Proposition `prop:deletion-optimal-face` | The shared-optimizer dependence of deletion outcomes | V |  |
| 9720 | Proposition `prop:e14-nontrivial-certificate` | Nontrivial self-maintenance and an exact obstruction | V | Kernel vector checked against the deposited iJO1366 |
| 9761 | Proposition `prop:e14-feature-ceiling` | What the two recorded proxy features can encode | V | Ceiling 30, majority 29, agreement 45 recomputed |
| 9780 | Conjecture `conj:structural-causal-increment` | Prospective comparison of causal and structural information | O | Conjecture |

## 4. Numbers recomputed from data stated in the text

"Reported" is the value in the manuscript; "recomputed" is my value from the stated inputs. Differences are rounding. The p-values are the only entries whose difference exceeds the last printed digit; the paragraph after the table explains why.

| Quantity | Reported | Recomputed | Inputs |
| --- | --- | --- | --- |
| E12 sensitivity, specificity, precision, F₁, MCC | 0.759, 0.948, 0.795, 0.777, 0.719 | 0.7586, 0.9475, 0.7952, 0.7765, 0.7185 | (tn, fp, fn, tp) = (307, 17, 21, 66) |
| E12 glucose-only MCC | 0.882 | 0.8817 | (318, 6, 10, 77) |
| E15 MCC, balanced accuracy, accuracy | 0.085, 0.55, 0.26 | 0.0850, 0.5513, 0.2597 | (58, 265, 3, 36) |
| E15 glucose-only with floor: MCC, balanced accuracy, accuracy | 0.283, 0.73, 0.63 | 0.2828, 0.7265, 0.6326 | (196, 127, 6, 33) |
| E15 held-out balanced accuracy | 0.94 | 0.9395 | (98, 8, 2, 42) |
| p-value, E12, r = 0.370, n = 1,367 | 1.8 × 10⁻⁴⁵ | 1.31 × 10⁻⁴⁵ | t distribution, 1,365 df |
| p-value, E12, r = 0.603 | 2.2 × 10⁻¹³⁶ | 3.87 × 10⁻¹³⁶ | same |
| p-value, E15, r = 0.085, n = 1,206 | 3.3 × 10⁻³ | 3.08 × 10⁻³ | 1,204 df |
| p-value, E15, r = 0.230 | 6.7 × 10⁻¹⁶ | 5.98 × 10⁻¹⁶ | same |
| p-value, E16, r = −0.018, n = 1,325 | 0.52 | 0.521 | 1,323 df |
| p-value, E16, r = 0.376 | 9.6 × 10⁻⁴⁶ | 9.28 × 10⁻⁴⁶ | same |
| p-value, E12 Spearman ρ = 0.390, n = 1,367 | 6.7 × 10⁻⁵¹ | 6.87 × 10⁻⁵¹ | t approximation, 1,365 df (normal approximation: 4.2 × 10⁻⁴⁷) |
| p-value, E15 Spearman ρ = 0.228, n = 1,206 | 9.6 × 10⁻¹⁶ | 1.10 × 10⁻¹⁵ | same, 1,204 df (normal approximation: 2.5 × 10⁻¹⁵) |
| p-value, E16 Spearman ρ = −0.070, n = 1,325 | 0.011 | 0.0108 | same, 1,323 df |
| Test-set sizes, 70/30 split | 411 (87 essential); 362 (39 essential) | 410.1 and 86.7; 361.8 and 39 | 1,367 and 289; 1,206 and 130 |
| Base rates | 21.1 %, 18.9 %, 10.8 %, 88.7 % | 0.2114, 0.1887, 0.1078, 0.8866 | 289/1,367; 286/1,516; 130/1,206; 1,212/1,367 |
| Lift of P@200 and P@10 | 3.81, 3.31 | 3.81, 3.31 | 0.805 and 0.700 against 0.2114 |
| F₁ from precision 0.783 and recall 0.960 | 0.86 | 0.8625 | stated |
| Ratio of dependency ratio to κ | 4.05 | 4.053 | 0.835 / 0.206 |
| κ, iJO1366, glutamate and arginine losses | 0.989, 0.969 | 0.989, 0.969 | 5 and 14 label flips of 289 among 1,367 |
| κ, iML1515, glutamate and arginine losses | 0.985, 0.967 | 0.985, 0.967 | 7 and 15 flips of 286 among 1,516 |
| κ, ATPM mildest level (9 gains) | 0.981 on both | 0.980, 0.981 | pure gains |
| κ, ATPM endpoints (42 and 43 gains) | 0.912 | 0.913, 0.912 | pure gains |
| κ, iML1515 anaerobic (6 gains) | 0.986 | 0.987 | pure gains |
| Growth reduction, phosphate levels −0.5, −0.25, −0.1 | 47 %, 74 %, 89 % | 47.3 %, 73.6 %, 89.4 % | 0.518, 0.259, 0.104 against 0.982 |
| Growth reduction, iron levels | 37 %, 68 %, 84 % | 36.6 %, 68.3 %, 84.1 % | 0.623, 0.311, 0.156 |
| Growth reduction, ATPM levels | 29 % to 90 % | 29.3, 49.5, 69.7, 89.9 % | 0.695, 0.496, 0.298, 0.099 |
| Growth reduction, oxygen at −2.5 | 63 % | 62.6 % | 0.367 |
| Growth reduction, iron on iML1515 | 62 %, 81 % | 62.2 %, 81.0 % | 0.311, 0.156 against 0.822 |
| Iron-limited optima from the quota | 0.623, 0.311, 0.156, 0.062 | 0.623, 0.311, 0.156, 0.062 | bound / 0.01605 |
| Unlimited iron requirement | 0.0158 | 0.01577 | 0.01605 × 0.982 |
| Biotin drain at wild type 0.104, 0.14, 0.23 | 2 to 3 × 10⁻⁷; ≥ 4.6 × 10⁻⁷ | 2.08, 2.80, 4.60 × 10⁻⁷ | 2 × 10⁻⁶ × growth |
| Comparisons across seventeen levels | 24,282 | 24,282 | 1,367 × 10 + 1,516 × 7 |
| Iron cross-arm comparisons | 7,133 | 7,133 | 1,367 × 3 + 1,516 × 2 |
| Lost-label backgrounds | 41 | 41 | 5 + 14 + 7 + 15 |
| E15 matched genes | 1,212 | 1,212 | 41 + 89 + 896 + 180 + 6 |
| E14 agreement, ceiling | 0.44, 0.60 | 0.440, 0.600 | 22/50 and 30/50 |
| E14 feature ceiling, majority, agreement | 30, 29, 45 | 30, 29, 45 | 9 + 21; 6 + 23; 23 + 22 |
| Claim C constants | √2 π² = 13.96; 0.92⁶ × 1.15 < 0.698 | 13.958; 0.6973 | stated |
| Base-control contraction product | < 0.137 | 0.1362 | seven Lipschitz factors |
| Claim G fitted exponents | 1.9997, 0.9695 | 1.9997, 0.9695 | grid τ ≤ 0.1, 15 of 30 points |
| Brownian open-path variances | 5/4, 1/4; chord 2 | 1.2555, 0.2433; 2.0078 | Monte Carlo, 24,000 paths |
| Wall remarks | 0.277; 0.451; 9.35 × 10⁻⁴, 4.68 × 10⁻⁴ | 0.2774; 0.4506; 9.354 × 10⁻⁴, 4.677 × 10⁻⁴ | 2 sinh(0.08) √3; 2 √2 sin(0.16); 200-gon |
| RAF sets and covering relations, 5-reaction network | 6 and 7 | 6 and 7 | full enumeration of 31 subsets |
| RAF sets and covering relations, 11-reaction network | 16 and 21 | 16 and 21 | full enumeration of 2,047 subsets |
| Commutator norm of two orthogonal rotations | 4 √2 √(t(1 − t)), t = sin²(a₁/2) sin²(a₂/2) | agreement to 3 × 10⁻¹⁵ | 2,000 random angle pairs |

**The p-values.** Seven of the nine differ from my value by more than the last printed digit; the largest ratios of reported to recomputed are 1.76 (2.2 × 10⁻¹³⁶ against 3.87 × 10⁻¹³⁶) and 1.37 (1.8 × 10⁻⁴⁵ against 1.31 × 10⁻⁴⁵). All seven lie inside the interval that the rounding of r or ρ to three decimals leaves open. A tail probability moves by about t²/(1 − r²) times the relative change in the coefficient, and t² is 217, 780, 9, 67, 218, 245 and 66 for these seven statistics, so across the rounding interval the p-value changes by between 11 % and 73 %. Recomputed at the two ends of the interval (coefficient ± 0.0005), the values are:

| Statistic | Reported | Interval from rounding the coefficient |
| --- | --- | --- |
| E12, r = 0.370 | 1.8 × 10⁻⁴⁵ | 1.0 × 10⁻⁴⁵ to 1.79 × 10⁻⁴⁵ |
| E12, r = 0.603 | 2.2 × 10⁻¹³⁶ | 2.1 × 10⁻¹³⁶ to 7.5 × 10⁻¹³⁶ |
| E15, r = 0.085 | 3.3 × 10⁻³ | 2.96 × 10⁻³ to 3.32 × 10⁻³ |
| E15, r = 0.230 | 6.7 × 10⁻¹⁶ | 5.2 × 10⁻¹⁶ to 7.1 × 10⁻¹⁶ |
| E16, r = 0.376 | 9.6 × 10⁻⁴⁶ | 7.1 × 10⁻⁴⁶ to 1.26 × 10⁻⁴⁵ |
| E12, ρ = 0.390 | 6.7 × 10⁻⁵¹ | 5.0 × 10⁻⁵¹ to 9.4 × 10⁻⁵¹ |
| E15, ρ = 0.228 | 9.6 × 10⁻¹⁶ | 9.5 × 10⁻¹⁶ to 1.27 × 10⁻¹⁵ |

The Spearman p-values are reproduced only by the t approximation with n − 2 degrees of freedom, the convention of `scipy.stats.spearmanr`; the normal approximation gives 4.2 × 10⁻⁴⁷ instead of 6.9 × 10⁻⁵¹ for E12 and 2.5 × 10⁻¹⁵ instead of 1.1 × 10⁻¹⁵ for E15 (`audit_v21_check6.py`). Printing correlations to three decimals is not enough to let a reader check a p-value of order 10⁻⁵⁰; the manuscript should print r and ρ to five decimals where such p-values are quoted.

**Not reproducible from the text:** the inflation factors 63.2, 63.2 and 11.8 (L1796–1800); the Claim F and Claim D values; the Phase III rerun counts; the H, I and J interval data; the held-out AUCs; the number 0.0717 in the remark on the repeated-measurement law (L5158–5190).

## 5. Checks against the deposited models

The public BiGG site could not be reached during this audit (its TLS certificate had expired), so the checks use the model files deposited in the repository: `iJO1366.json` (MD5 `21e0425f105d7445cbffc520d7053bbe`) and `iML1515.json` (MD5 `ef369bd751291acc4c0651ee4c990e92`). They were read as data only.

| Statement in the text | Check | Result |
| --- | --- | --- |
| 989 remaining cytosolic metabolites after removing 50 (E14) | iJO1366 has 1,039 metabolites in the cytosol | 1,039 − 50 = 989: consistent |
| Gene counts 1,367 and 1,516 | genes in each model | 1,367 and 1,516: consistent with the text (iJO1366 also has 1,805 metabolites and 2,583 reactions; iML1515 has 1,919 and 2,719) |
| Kernel vector of Proposition `e14-nontrivial-certificate` | S·v for v = (−1 on FRUpts2pp, +1 on GLCptspp, +1 on PGI) | net {fru_p: +1, glc__D_p: −1} over all compartments and zero on every cytosolic row: consistent (FRUpts2pp is the f6p-forming PTS reaction) |
| b0887 is the ATPase of a cysteine/glutathione ABC exporter | reactions whose GPR contains b0887 | CYSabc2pp (L-cysteine export) and GTHRDabc2pp (glutathione export), both with b0886 and b0887: consistent |
| ATPM lower bounds 3.15 and 6.86 | bounds of ATPM | iJO1366 [3.15, 1000]; iML1515 [6.86, 1000]: consistent |
| OPHHX and PDX5POi are oxygen-consuming steps without an alternative | reaction stoichiometry | both present, both consume O2: consistent |
| OGMEACPD and OPMEACPD have no fabA alternative | GPR of both reactions | b0180 (`fabZ`) only: consistent |
| Thirteen NDH-I genes, nine ATP-synthase genes, four `cyo` genes | distinct genes in the GPRs | NADH16pp and NADH17pp: 13; ATPS4rpp: 9 (includes `atpI`); CYTBO3_4pp: 4: consistent with the model; see Section 2.4 on the organism |
| Biotin pathway genes used in the corrupted-call list | genes named `bio*` in iML1515 | bioA, bioB, bioC, bioD, bioF, bioH: the text's `bioC`, `bioD`, `bioF`, `bioH` are among them |

## 6. Gaps the manuscript does not close

These are stated here so that the revision can decide for each whether to close it or to keep saying it is open.

1. **Semantic realization of the seven-domain composition.** Construction `seven` (L2824) names seven interfaces and Theorem `composition` (L2942) proves associativity of their composite once they are typed as optics. No carrier, residual or intertwiner is constructed for any of the seven domains, and the fixed-point result (Corollary `unification`, L2998) is proved for a selected realization on a subset of a Euclidean space. The manuscript says this. It remains the distance between the title and the content.
2. **Identification of the metabolic statistic with κ.** No theorem connects the flux-rerouting statistic of the application paper to the viability-weighted curvature. The one bridge stated for sequential adjustments, Corollary `l1moma-tangent` (L1577–1600), is conditional on explicitly verified LP hypotheses and says that they are not inferred from a solver's selected optimum or from a fitted slope. The manuscript says the identification is open in places; the abstract should say it.
3. **The algorithmic envelope.** Conjecture `alg-envelope` is open, and the one margin the text constructs from a rate–distortion surrogate has κ = 0 at its baseline (Proposition `bregman-envelope-obstruction`). There is at present no smooth margin of this type on which the curvature is nonzero where it is meant to protect.
4. **The span component of a SAVGS.** Definition `savgs` lists a 2-categorical span of stable regions as a component of the object. Only one-wall clutching is constructed (Theorem `2cat-gluing`). An object should not be defined through a component that is never built.
5. **Vertex and solver dependence of the benchmark.** The essentiality labels depend on the LP solver below wild-type growth ≈ 0.14, and the headline correlation depends on how ties at the optimum are resolved (bracket 0.475 to 0.943 on iML1515 at the maintenance endpoint). Both are disclosed in pieces; a single statement of the two dependences, with the bracket, belongs with the headline numbers.
6. **The corrupted-call record** (A4) and **the battery mechanisms** (A5).
7. **Abstract.** This file contains no abstract or title, so their alignment with the findings above cannot be checked from it.

## 7. Cross-check against the external audits on `main`

The folder `external_audits/4th wave/companion paper audit/` held two external audit files (three drafts) when this audit was made. Each saw roughly the first two thirds of the manuscript. Where their claims can be settled against the full text, this is my verdict. A third file in the folder, `glm v21 companion audit.txt` (commit `716c0dd`), is a saved copy of the summary of the present audit, not an independent audit.

| Claim in the external audits | Verdict |
| --- | --- |
| The food-closure recurrence adds sets as elements (two of the three) | Confirmed (A2). |
| The rate–distortion definition lacks a feasibility and an effectiveness hypothesis (two of the three) | Confirmed (A8). |
| The equality D_V(a) = κ(a) = a² is asserted early and not established (all three) | Confirmed as an internal inconsistency between Definition `kappa-depth` and Remark `kappa-family` (A3). |
| The Fisher–minimal lift depends on a chosen identification of the fibers (two) | Not confirmed as stated. The minimizer of the Fisher norm under the active constraint is determined by the constraint and the Fisher metric; the coordinate chart enters only the formula (L1840–1870). |
| A non-abelian structure group does not force noncommuting holonomy (two) | The manuscript says so itself in the text of Claim F (L2669–2673). |
| Contraction and conservation are mutually exclusive, which is a structural inconsistency of the paper (one) | Overstated. The manuscript proves the incompatibility as a theorem (L3626–3649), quantifies the loss of charge under the projected map (L3651–3683) and builds the sectorwise repair (L3716–3779). It is a result of the paper. |
| A tangentially matched wall is one smooth connection in two charts, hence a coordinate artifact (one) | Not accepted. The matching condition equates the tangential traces only; the normal components and the one-sided curvatures may differ (L655–742). |
| The maxRAF theorem is the Knaster–Tarski fixed point in a finite lattice (one) | Agreed on the mathematics. The theorem is stated for finite U and cites Hordijk–Steel; the contribution is the phrasing. |
| The result should not be extended to infinite networks (one) | The manuscript makes no such extension; the theorem begins "With U finite" (L6255). |
| Claim E's ratio is produced by comparing different observables at different noise scales (two) | Consistent with the manuscript's own disclosure (L4590–4644) and with A7. |
| The first-order correction coefficient (Proposition `n4-correction-order`) was not verified (one) | I verified it analytically and numerically (Table, Section 3). |
| "Empirical verdicts" are consistency checks on self-generated data (all three) | Agreed. All values I could recompute reproduce; what they test is the implementation. Rename the section and the "satisfied" column. |
| The Bregman margin has κ = 0 at the baseline, so the envelope construction gives no usable margin (two) | The manuscript proves this itself (L5569–5617) and keeps the conjecture open. It should stop listing the construction as a route to a margin (Section 6, item 3). |
| The flat-direction mechanism offered for the MOMA order mismatch is two to three orders of magnitude too small (one) | The numbers agree: width 3.17 × 10⁻⁵ against an archive discrepancy of 8.4 × 10⁻³ (L1695–1811). The manuscript says the width does not explain the discrepancy and should not offer the mechanism as its explanation. |
| The paper misdescribes the metabolic companion paper (one) | Not checked; it lies outside this file. |
| Symbols D, T, F and κ are overloaded (one) | Presentation; outside the requested scope. |

What the external audits could not see is the last third of the file: the higher-category section, the projected-dynamics bridge, the network battery, the six Keio arms, the canonical-vertex selection, the structural-closure instruments and the appendix proof. Findings A4, A5 and A6 and items 2 to 6 of Section 2.2 are there, and so are 35 of the 101 verified statements (46 statements in all).

## 8. Recommended order of work

1. **A1, A2, A3, A8** (definitions). Each is a local edit, and each removes a statement that a referee can quote against another statement in the same paper.
2. **A4** (table of corrupted calls) and **A5** (battery mechanisms). These are the two places where a benchmark claim rests on data the text does not show.
3. **A6, A7, A9** and Section 2.2 items 5 and 6. One-paragraph corrections.
4. **Section 2.2 items 1 to 4.** Either supply the numbers or delete the sentences.
5. **Section 6, items 1, 2 and 5.** One sentence each in the abstract and at the head of the benchmark section, saying what is not identified and what depends on the solver and on the vertex.
6. **Rename** the section "Empirical verdicts" and the "satisfied" column of its table, to say that they are checks of an implementation against constructed data.
7. **Section 2.4 and Section 4.** Model-derived operon sizes, the unneeded hypothesis, and the printing of r and ρ to five decimals wherever a p-value below 10⁻¹⁵ is quoted.

No change to any proof is required.

## 9. How to rerun the checks

All scripts are in `scripts/audit_companion_v21/` and read the manuscript and the models as data. Run them from the repository root with the isolated interpreter flag:

```
python -I scripts/audit_companion_v21/audit_v21_index.py companion_categorical_v21.txt > download/companion_categorical_v21_statement_index.tsv
python -I scripts/audit_companion_v21/audit_v21_xref.py companion_categorical_v21.txt
python -I scripts/audit_companion_v21/audit_v21_check1.py
python -I scripts/audit_companion_v21/audit_v21_check2.py
python -I scripts/audit_companion_v21/audit_v21_check3.py data/bigg_models/iJO1366.json data/bigg_models/iML1515.json
python -I scripts/audit_companion_v21/audit_v21_check4.py data/bigg_models/iJO1366.json data/bigg_models/iML1515.json
python -I scripts/audit_companion_v21/audit_v21_check5.py data/bigg_models/iML1515.json
python -I scripts/audit_companion_v21/audit_v21_check6.py
python -I scripts/audit_companion_v21/audit_v21_table.py download/companion_categorical_v21_statement_index.tsv verdict_table.md
```

`index` lists every statement environment with its line, type, label and title; the deposited copy of its output is `download/companion_categorical_v21_statement_index.tsv`. `xref` checks labels, references and environment names. `table` rebuilds the verdict table of Section 3 from the index and stops if any label lacks a verdict. `check1` verifies the bracket of the Fisher-invisible curvature remark symbolically. `check2` covers the RAF enumeration, the scalar constants, the commutator formula, the correction order, the Claim G exponents, the Brownian variances and the Bianchi identity. `check3` recomputes the benchmark statistics and inspects the models. `check4` and `check5` resolve gene identifiers and GPRs. `check6` recomputes the Spearman p-values and the rounding intervals of Section 4. `region_count` counts the verdict codes from a given line of the manuscript onwards (the figure of 35 verified statements in the last third). `mdcheck` verifies that the tables of this report are well-formed and that no placeholder is left.
