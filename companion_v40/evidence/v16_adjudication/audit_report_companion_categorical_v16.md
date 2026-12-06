# Mathematical Audit — `companion_categorical_v16.txt`

**Scope.** Full audit of the mathematical content and proofs of the manuscript (stratified
viability geometry, optic composition, quantum Zeno models, RAF colimits/coalgebras, and the
empirical verdict sections). Per instruction, LaTeX formatting is ignored; results are cited by
name/number with line references to the uploaded text. Where a claim is checkable from the text
alone, it was checked independently — including a from-scratch enumeration of the 11-reaction RAF
network and Monte-Carlo/analytic verification of the stochastic-calculus computations. Deposited
scripts/CSVs were **not** available, so reported numerical outputs could only be checked for
internal arithmetic consistency, not re-executed.

**Overall verdict.** The paper's status discipline is unusually good: most load-bearing claims are
hedged accurately, conjectures are labeled, and several historical computations are explicitly
downgraded. The core geometric analysis (the wall/holonomy cluster, the KKT transport law, the
quantum contraction theorems, the colimit and terminal-coalgebra results) is **correct and, where
checkable, independently verified**. However, the audit finds **one outright computational error
cluster** (the Itô/Lévy-area subleading term), **one central-definition gap** (the normalization
and type structure of the viability-weighted curvature κ and its link to the operational claims),
**several propositions that are vacuous or trivially definitional** yet presented as theorems, and
**a number of internal inconsistencies** between theorems, tables, and prose. Details below,
ranked by severity.

---

## Part I — Results verified as correct

These were checked by independent derivation and/or computation; no issues found.

### I.1 Wall and holonomy cluster (the paper's strongest results)

1. **Theorem "Matched transitions versus physical resets" (l. 662–703).** The gauge-transport
   identity was re-derived: with convention `U̇ = −A(γ̇)U` and `A₋ = g⁻¹A₀g + g⁻¹dg`, one indeed gets
   `U₋(q,p) = g(q)⁻¹ U₀(q,p) g(p)`, so the entry/exit composition `g(q) U₋ g(p)⁻¹ = U₀(q,p)` and the
   matched holonomy equals the smooth `A₀`-holonomy exactly. The reset case `H = g(q)g(p)⁻¹` and, for
   `g = exp(axK)`, `H = exp(a(x_q−x_p)K)` with an `O(ε)` leading term, are correct. The `I + O(ε²)`
   claim for uniformly scaled loops is correct because the first-order term is the integral of the
   *constant* form `A₀(z)` around a closed loop, which vanishes.

2. **Theorem "Small-loop scaling for matched stratified connections" (l. 704–749).** The key
   argument was verified: each arc between consecutive wall crossings begins and ends on the wall,
   so its net displacement is *tangential*; the constant-form contributions sum to
   `(Ã₊(z) − Ã₋(z)) · (tangential net displacement)`, and tangential matching kills this; the
   remainder is `O(ε²)` from bounded forms and total length `O(ε)`. The argument is correct and the
   observation that it works in the non-abelian case (no commutativity used at first order) is right.

3. **Theorem "Nonabelian second-order coefficient at a matched wall" (l. 750–800).** Verified:
   the two-lobe decomposition with the shared wall segment (wall transports are mutual inverses
   because they depend only on the tangential pullback, which matches), the local expansions
   `I − F±(z)Area(Σ±) + o(ε²)` (Stokes part + iterated-integral commutator), and the product
   (cross-terms `O(ε⁴)` since each area is `O(ε²)`). Minor rigor caveat: "extend its C¹ connection
   locally across the wall" is not always possible; one-sided Stokes on each lobe suffices and the
   result stands, but the phrasing overstates what is available under C¹ regularity.

4. **Proposition "Ordered second-order coefficient for nonabelian resets" (l. 801–839).** The
   expansion was recomputed term by term: `C₁ = N + Q + M − P` ✓;
   `C₂ = N₂ + Q₂ + M₂ + P² − P₂ + NQ + NM − NP + QM − QP − MP` ✓ exactly (using
   `g(p)⁻¹ = I − εP + ε²(P² − P₂) + o(ε²)` and the six ordered first-order cross-products). The
   caution "the order of each matrix product is essential" is correct.

5. **Proposition "Exact abelian wall-defect identity" (l. 840–868).** Independently verified with
   careful orientation bookkeeping: with the disk boundary traversing the minus arc `p→q` and the
   plus arc `q→p`, Stokes on the two subdisks gives
   `H = exp[−i(∫_{Σ₊}F₊ + ∫_{Σ₋}F₋ + ∫_p^q δ)]` with `δ = ι*(a₋ − a₊) − dα`. Two limit checks pass:
   matched data (`δ = 0`) reduce to the exact piecewise-curvature formula, and the pure-reset case
   (`F± = 0`, `a± = 0`) gives `H = e^{i(α(q)−α(p))}`, matching the direct product of transitions.

6. **Proposition "Fisher-minimal horizontal lift (KKT form)" (l. 1170–1201).** Correct: the
   Lagrange-multiplier computation gives the unique minimizer
   `v* = −G⁻¹J_pᵀ(J_pG⁻¹J_pᵀ)⁻¹J_θθ̇` (strict convexity + full row rank ⇒ unique KKT point), and the
   resulting horizontal distribution is a genuine smooth Ehresmann connection on each constant-rank
   stratum, with the standard curvature expression (the bracket is the vector-field bracket on the
   fiber; the citation to Kobayashi–Nomizu is appropriate).

### I.2 Quantum / Zeno cluster

7. **Theorem "Projected CPTP channel contraction" (l. 2323–2382).** Verified:
   `PΦ(PρP)P = (1−p)ρ + p(k/2ⁿ)(P/k)`; trace `(1−p) + pk/2ⁿ > 0` (even at `p = 1`); hence
   `Ψ(ρ) = μρ + (1−μ)P/k` with `μ = (1−p)/((1−p)+pk/2ⁿ) < 1`, exact trace-distance Lipschitz
   constant, unique fixed point `P/k`. The reported numerical values reproduce exactly:
   `μ(2,2,0.1) = 0.9474` ("0.947"), `μ(2,2,0.5) = 0.6667` ("0.667"), and the other three
   configurations match.

8. **Theorem "Feedback-dependent postselection and Zeno-limit stability" (l. 2383–2436).** Verified:
   the bound `‖Q(ρ)/trQ(ρ) − Q(σ)/trQ(σ)‖₁ ≤ (2L/q)‖ρ−σ‖₁` re-derives correctly (triangle split,
   `|a−b| ≤ ‖Q(ρ)−Q(σ)‖₁ ≤ L‖ρ−σ‖₁`, `a ≥ q`). The family-stability bound
   `d(ρ*_τ, ρ*_0) ≤ sup d(F_τ, F_0)/(1−c)` is the standard fixed-point perturbation estimate ✓.

9. **Remark "A nonconstant feedback example beyond depolarization" (l. 2437–2465).** Verified:
   `Φ_ρ` is CPTP for each fixed ρ; on `𝒟_P` the success probability is constant `s` and
   `F(ρ) = (1−p)ρ + pσ_ρ`; `|m(ρ)−m(η)| ≤ ½‖ρ−η‖₁` for `0 ≤ M ≤ I` ✓;
   `‖σ_ρ−σ_η‖₁ ≤ 2a‖ρ−η‖₁` ✓ (using `m ∈ [0,1]`, `‖σ₁−σ₀‖₁ ≤ 2`); hence `Lip(F) ≤ 1−p+2pa < 1`
   for `a < ½` ✓.

10. **Theorem "An explicit feedback predictor with a Zeno limit" (l. 2466–2561).** This is the most
    technically involved proof in the paper and it checks out step by step:
    `Lip(σ) ≤ a` (measurement contractivity + nonexpansive R + nonexpansive preparation);
    `Lip(B_τ) ≤ b_τ = a + (1−a)e^{−λτ}`; the operator bound `0 ≤ P − K_τ†K_τ ≤ ‖H‖²τ²P` (proved via
    `‖(I−P)e^{-iHτ}ψ‖ ≤ ‖H‖τ‖ψ‖` for `ψ ∈ ran P`, using `(I−P)ψ = 0`); postselection probability
    `≥ 1 − δ_τ`; trace-of-difference bound `≤ δ_τ‖r−s‖₁`; normalized-projection Lipschitz
    `(1+δ_τ)/(1−δ_τ)`; `c_τ = 1 − λ(1−a)τ + O(τ²) < 1` for small τ; the `O(τ²)`-consistent expansion
    `F_τ(ρ) = ρ + τV(ρ) + O(τ²)` with the stated generator; Euler-scheme convergence at `O(1/N)`;
    `Lip(φ_t) ≤ e^{−λ(1−a)t}`; stationary-state existence/uniqueness via the semigroup argument;
    and the `O(τ)` fixed-point error `d(ρ*_τ, ρ*) ≤ d(F_τ(ρ*), ρ*)/(1−c_τ)`. All correct. The scope
    caveats (mean-field feedback rule; not a claim about reading unknown systems) are honest.

11. **Proposition "Quantum Zeno survival probability: rank-one case" (l. 3185–3218).** Verified:
    `|⟨ψ|e^{−iHτ}|ψ⟩|² = 1 − (ΔH)²τ² + O(τ³)`; fixed-time expansion `1 − (t²/N)(ΔH)² + O(N⁻²)`;
    single-interval deficit `(ΔH)²τ² + O(τ³)` vs accumulated `t(ΔH)²τ + O(τ²)`; the Zeno limit
    `(Pe^{−iHt/N}P)^N → e^{−iPHPt}P`; and the higher-rank leakage coefficient `‖(I−P)Hφ‖²` (correct:
    `1 − ‖Pe^{−iHτ}φ‖² = τ²‖(I−P)Hφ‖² + O(τ³)`). The caveat that the gap notion is undefined for
    purely Hamiltonian spectra, with energy variance substituted, is properly handled.

12. **Proposition "Holevo information as the ensemble bound" (l. 3219–3247).** Statement correct
    (Holevo bound; commuting-case reduction to classical mutual information re-derived ✓).

13. **Proposition "Single-interval Claim G comparison" + repeated-measurement remark (l. 3266–3340).**
    Verified: qubit under `H = σ_x` gives post-measurement trace distance exactly `sin²τ = τ² +
    O(τ⁴)`; the rate-2 two-state Markov chain gives TV distance `(1−e^{−4τ})/2 = 2τ + O(τ²)`; and
    the repeated-measurement formula `D_N(t) = (1 − cos(2t/N)^N)/2` was re-derived from the
    population recursion `p_{k+1} = p_k cos²τ + (1−p_k) sin²τ` and confirmed by simulation
    (N = 10, 100, 1000 agree to 6 decimals; `D_N ≈ t²/N = tτ` ✓ linear in interval vs quadratic
    single-interval ✓). The honest disclaimers ("not a universal discriminator", split-map caveat,
    no anti-Zeno claim) are appropriate.

### I.3 RAF colimits, terminal coalgebra, and the extended-network enumeration

14. **Theorem "Filtered colimits of directed systems in Optic(Set); corrected scope" (l. 3949–4039).**
    Parts (i) and (ii) verified by independent checking of the cocone and universality arguments:
    for adapter diagrams the colimit is `(colim M_i, lim_{Iᵒᵖ} C_i)`; the backward legs `k_i` form a
    cone over the `Iᵒᵖ`-diagram exactly when the cocone condition holds, and the mediating adapter
    `(1, u, v)` is unique (colimit jointly epi / limit jointly mono). Part (iii) is an honest scope
    statement with a real obstruction (contravariant backward carriers; no declared backward
    structure in general diagrams). This is a well-executed, correctly scoped theorem.

15. **Theorem "maxRAF is the terminal coalgebra" + Appendix proof (l. 4274–4300, 6269–6342).**
    Verified in full: `D` monotone and deflationary; fixed points of `D` = RAFs (both directions);
    Knaster–Tarski greatest fixed point `= ⋂_n Dⁿ(U)`; the union of any family of RAFs is a RAF
    (closure monotone in the reaction set), so `D^m(U) = R_max`; the iteration stabilizes in ≤ |U|
    strict steps; the posetal coalgebra reading (post-fixed points, terminal = greatest post-fixed
    point = νD) is correct; complexity claim plausible. Caveat on (iv): the "step for step" identity
    with the *published* Hordijk–Steel algorithm holds for the parallel-removal-round version; the
    sequential published algorithm can differ in intermediate iterates (same limit) — worth a word.

16. **Proposition "Directed-system axioms and viability-preservation match at scale |M| = 13"
    (l. 4142–4174) — independently reproduced.** I enumerated all 2¹¹−1 = 2047 non-empty reaction
    subsets of the 11-reaction network of Construction "Extended catalytic reaction network"
    (l. 4094) under the paper's own closure rule (eq. hs-closure) and RAF definition (Def def:raf,
    "some catalyst in the closure"): **exactly 16 non-trivial RAFs, exactly 21 Hasse covering
    inclusions, a unique maximal RAF equal to the full set {r₁,…,r₁₁}, R_max = union of all 16
    enumerated RAFs, and the union of every pair of RAFs is again a RAF.** Every number in the
    proposition and figure caption reproduces exactly.

17. **Proposition "Poincaré/averaging content of the pathwise levels" (l. 4628–4660).** Correct
    (Cesàro average of a periodic integrand; phase-shift invariance).

18. **Corollary "Geometric-phase computation for radially symmetric V" (l. 3798–3859).** Verified:
    `Hol(γ_a) = π(V(a)−V_max)/V_max = −π·δV̄(a)/V_max` for the calibrated model connection; the
    quadratic case gives flux `πa²/r*²`; the disclaimer that this is a model computation, not an
    identity between `D_V` and κ, is exactly right. (But see M2 below — the operational sections do
    not respect this disclaimer's normalization care.)

### I.4 Contraction battery (analytic parts)

19. **Lemma "Per-optic analytic Lipschitz bounds" (l. 2134–2164).** Correct (Lipschitz chain rule;
    `Lip(tanh) = 1`; `0.60 + 0.32 = 0.92`).

20. **Product and box invariance (l. 2089–2133, Thm thm:unconditional-banach l. 2230–2273).**
    Arithmetic reproduced exactly: `0.92⁶ · 1.15 = 0.6973082515456`; `1.15(0.6·1.5+0.4) = 1.495 ≤
    1.5`; `B_min = 0.46/0.31 ≈ 1.484`; `0.6C + 0.4 ≤ C ⟺ C ≥ 1`. The KM-averaged bound
    `Lip(T_reg) ≤ Lip(T)` (Prop l. 2189–2218) is correct (triangle inequality + nonexpansive
    Euclidean projection; the "Moreau decomposition" citation is gratuitous but harmless). The
    bound's dimension-freeness claim is correct. (The *identification* of this T with the optic
    realization is a separate issue — see M4.)

21. **Proposition "Analytic upper bound on the contraction rate" (l. 3352–3390) and the
    empirical-fit caveat.** Correct, and the remark that fitted tail factors "are descriptive
    statistics, not independently certified Lipschitz constants" is exactly the right status.

22. **Proposition "A first-order limit for sequential adjustments" (l. 1071–1097).** Correct
    (rescaled-composition limit; standard).

### I.5 Miscellaneous verified items

23. **Lemma "Non-abelian commutator signature" (l. 2731–2748).** Correct: the `O(α³)` commutator
    expansion, `[l_i, l_j] = ε_ijk l_k`, Frobenius norm `√2 α₁α₂` (each so(3) basis matrix has
    norm √2), and `c_comm = √2π² = 13.96` (measured 13.33, rel. err. 4.50% ✓).

24. **Definition def:kappa-depth example.** `D_V(a) = a²` for `V = 1 − Σxᵢ²` on the circle of
    radius `a` ✓ (the formula is length-averaged, hence parametrization-invariant).

25. **Remark rem:n3-n4.** so(2) abelian ⇒ Claim F unobservable at n = 3; so(3) non-abelian with
    commutator norm `√2 α₁α₂` ✓; Chentsov-théorème scope disclaimer ✓.

26. **Square-root embedding (Prop l. 1318–1340) — the metric parts.** `ψ = 2√p` maps the simplex
    isometrically onto the radius-2 sphere (verified: `Σdψ² = Σdp²/p`), and
    `d_FR = 2 arccos(Σ√(p_a q_a))` ✓ standard. (The gauge/logit claims in the same proposition are
    problematic — see m8.)

27. **Empirical arithmetic that reproduces:** Claim F separation 14.29 orders ("fourteen") ✓;
    `μ_F = 0.3·0.09 + 0.05·0.3^{3/2} = 0.0352` ✓; `C_fat(ν=0.002) = 0.05` ✓;
    `C_fat(ν=0.1) = √0.5/2 = 0.3536` ✓; 289/1367 = 21.1% ✓; 1212/1367 = 88.7% ✓; 130/1206 = 10.8% ✓;
    286/1516 = 18.9% ✓; F₁ = 2PR/(P+R) = 0.8625 ≈ 0.863 ✓; κ elevation 0.835/0.206 = 4.05 ✓;
    NE expansion 45/18 = 2.50 ✓; E14 cross-tabulations internally consistent (0.440 = 22/50;
    0.600 = 30/50) ✓; anchor Table (tab:netA) internally consistent (2/5 verdicts; overshoot ratios
    8.5×, 167×, 1.9× ✓; component g correctly "no" because knockout-final 0.37 > threshold 0.1 —
    the two-sided test) ✓; E12/E15/glucose-only confusion matrices reproduce **all** reported
    sensitivity/specificity/precision/MCC values exactly (including E15's MCC = 0.085, which I
    initially miscomputed by hand and then confirmed by code) ✓; iron/phosphate/ATPM/O₂ reduction
    percentages consistent with baselines 0.982 (iJO1366) and 0.822 (iML1515) ✓; nitrogen losses
    12 + 29 = 41 ✓; pentagon/circle/ellipse areas ✓; `Π(1−F_k) ≤ e^{−ΣF_k}` makes Claim D's
    `< e⁻¹` implication model-internally valid ✓.

28. **Stochastic-calculus leading terms (Lemma lem:ito-expand, first and cross parts).** All
    re-derived and confirmed: `Var(∫W₁dW₂) = 1/2`; `Cov(∫W₁dW₂, W₁(1)W₂(1)) = 1/2`;
    `V_c = 1/(8π²)`, `V_s = 3/(8π²)` (quadrature: 0.012665 / 0.037995 ✓); cross-covariance
    `σ²a²/4`; total `Var(G) = (5/4)σ²a²` (simulation: 0.003349 vs analytic 0.003375 ✓); hence the
    leading correction `(√5/2)σa X` and, under the declared ansatz `σ² = νa`,
    `C_fat = √(5ν)/2` with exponent `3/2 = 1 + 1/2` ✓. The deterministic term `πa²` ✓.

---

## Part II — Errors (outright mistakes)

### E1. Itô expansion lemma: subleading Lévy-area term wrong by a factor 2; "Gaussian" claim false; spurious remainder — and four inconsistent constants downstream

**Location:** Lemma lem:ito-expand (l. 2970–3053); Theorem thm:levy-3half (l. 3054–3091);
Remark rem:levy-numerical (l. 3092–3142); Fig. levy caption.

**Findings.**

(a) **Factor-of-2 error in the displayed expansion.** With `x = a cos 2πt + σW₁`,
`y = a sin 2πt + σW₂`, the expansion of `H = ½∫(x dy − y dx)` is *algebraically exact*:

```
H = πa² + G + (σ²/2)·L,   L := ∫₀¹(W₁dW₂ − W₂dW₁),
```

where `G` is the stated `O(σ)` Gaussian. The paper defines `X₂ := L/2` (Var 1/4 ✓) but then writes
the `O(σ²)` term as `(σ²/2)X₂ = (σ²/4)L` — half the true coefficient. The correct term is
`σ²X₂ = (σ²/2)L`, with standard deviation `σ²/2`, not `σ²/4`.

(b) **"X₂ … is a centered Gaussian" is false.** `L` lives in the second Wiener chaos and is not
Gaussian. Monte-Carlo (60,000 paths): `E[(L−μ)⁴]/Var(L)² ≈ 4.87 ≠ 3`. Only the mean (0) and
variance (1/4) claims hold. (The `O(σ)` term `G` *is* Gaussian — that part is correct.)

(c) **The `O(σ³)` remainder is spurious.** The integrands are affine in σ, so the expansion
terminates: `H = πa² + G + (σ²/2)L` is an identity, with no higher-order remainder. (Consequence:
the mean of `H` is *exactly* `πa²`, strengthening Claim C's "mean πa² + O(σ³)".)

(d) **Four mutually inconsistent subleading constants.** The true subleading standard deviation is
`σ²/2 = νa/2` (coefficient 0.05 at ν = 0.1; simulation confirms: at a = 1.0, std(δH) = 0.361 vs
leading 0.3536 and subleading 0.05 — the RSS prediction √(0.3536² + 0.05²) = 0.357 matches; the
paper's σ²/4 = 0.025 does not). Yet:
- Theorem thm:levy-3half states "standard deviation σ²/4 ∼ νa/4" — wrong by 2× (consequence of (a));
- Remark rem:levy-numerical repeats "σ²/4 = νa/4 (coefficient ν/4 = 0.025 at ν = 0.1)" — wrong by 2×;
- The figure caption gives "sub-leading analytic Lévy-area term (ν/2√12)a ≈ 0.144νa" — a *third*
  value, which corresponds to the Brownian-bridge variance 1/12 that the proof's own parenthetical
  explicitly disclaims ("the value 1/12 is the Brownian-bridge time-integral variance, not the
  free-Brownian-motion Lévy-area variance");
- The fitted constants (additive `c₂ = 0.0081`; "exact two-term fit … c₂ = 0.0020") are then
  compared against the wrong analytic scale.

**Impact.** The *headline* result — exponent 3/2 and `C_fat = √(5ν)/2` — is unaffected (it comes
from the `O(σ)` term, which is verified correct). But the paper's discussion of why the fitted
exponent is 1.479 < 1.5 ("the sub-leading analytic term … drags the single-exponent fit downward")
is quantified with a wrong constant, and the "sign and order of magnitude are consistent with the
corrected normalization" claim rests on an inconsistent comparison.

**Fix.** Replace the displayed term with `σ²X₂` (or `(σ²/2)L`); strike "Gaussian" (say "centered,
variance 1/4, in the second Wiener chaos"); delete the `O(σ³)`; correct the theorem/remark/caption
to `σ²/2 = νa/2` and recompute the two-term-fit comparison; align the figure caption.

**Related minor point (same subsection).** The perturbed path `γ̃ = γ_a + σW` is *not closed*
(`W(1) ≠ 0` a.s.), so `H` is a line integral over an open path, not a holonomy in the gauge sense
(no gauge invariance). The deterministic part is unaffected; the word "holonomy" should be qualified
("sector-area observable of the open perturbed path") or the model closed explicitly. Also, the
paragraph connecting the 1/2-stable first-passage density exponent 3/2 to the amplitude exponent
3/2 ("under Brownian self-similarity t ∼ a² the density exponent 3/2 maps to the amplitude
exponent 3/2") is rhetorical, not derivational: the exponent comes entirely from the declared
ansatz `σ² = νa` via `σa ∼ a^{3/2}`. The ansatz itself ("fluctuations accumulate along the loop
perimeter") is a modeling choice and should be labeled as such wherever the exponent is advertised
as "derived".

### E2. Corollary "Affine Bregman invariance": the written justification violates the chain rule

**Location:** l. 1649–1661.

The corollary claims `∇²(φ∘g_t) = (∇²φ)∘g_t = ∇²φ` for an affine flow. The chain rule gives
`∇²(φ∘g_t) = Dg_tᵀ (∇²φ∘g_t) Dg_t`, with the Jacobian sandwiched — the stated equality holds only
for translations, not general affine maps. **The conclusion is nevertheless true**: differentiating
`φ∘g_t = φ + ℓ_t` twice in x gives `Dg_tᵀ(∇²φ∘g_t)Dg_t = ∇²φ + ∇²ℓ_t = ∇²φ` (ℓ affine), which is
exactly the isometry condition `g_t* g_φ = g_φ`, hence `L_ξ g_φ = 0`. The final clause ("the Bregman
divergence D_φ is invariant in the paired primal-dual sense required by Proposition prop:noether")
is not established by any argument given and needs a precise statement (primal-dual invariance of
`D_φ` under `g_t` fails in general; what holds is the metric isometry + the Noether momentum).
**Fix:** replace the justification with the pullback computation; state the divergence claim
precisely or drop it.

### E3. Theorem "Smooth-envelope": the header claim "closes Conjecture conj:alg-envelope" contradicts the theorem's own item (e2) and Remark rem:envelope-distD

**Location:** Thm thm:smooth-envelope (l. 3657–3760, header "closes Conjecture");
Conjecture conj:alg-envelope (l. ~3595); Remark rem:envelope-distD (l. 3761–3797).

The conjecture demands an envelope curvature dominating **every** smooth finite-code surrogate
(`κ^surrogate ≤ κ^alg + O(1)`), built **from distD**, in the asymptotic regime of expanding code
families. The theorem delivers: domination only over **active/maximizer** surrogates, with an
explicit and correct counterexample showing domination fails for non-active ones
(`E = max(0, x)`, `g(x) = x` at `x = −1`: `E′ = 0 < g′ = 1`); the construction is built from the
smooth surrogate family over a *fixed finite* code set on a compact parameter box, not from distD,
and says nothing about the expanding-family asymptotics. Remark rem:envelope-distD then asserts
"the curvature of **every** smooth surrogate is dominated by the envelope curvature" — flatly
contradicting (e2). The `+O(1)` slack in the conjecture is never quantified, so it cannot rescue
universal domination either. **Fix:** retitle the theorem "restricted (active-surrogate) domination"
or restate the conjecture in the one-sided form the proof actually supports; delete or correct the
"every surrogate" sentence in rem:envelope-distD; drop "closes Conjecture" from the header (the
conjecture's distD-provenance and asymptotic clauses remain open — indeed Open Problem 6 in
Section "future directions" concedes the ratio-form bridge is open, which is in tension with
"closes").

### E4. HoTT section: two "verified" predictions verify nothing

**Location:** Remark rem:hott-falsifiable and the "Predictions 2 and 3 are verified" items
(l. ~4687–4731); Remark rem:hott-holim (l. 4732–4792).

(a) **Prediction 2** claims the 1-categorical Banach fixed point "matches the ∞-categorical
homotopy-fixed-point T* under the inclusion Optic(𝒞) ↪ Optic(𝒞_∞)", and reports this verified
"numerically across the 375-configuration robustness grid" by the analytic Lipschitz bound
`∏Lip(f_i) < 0.698 < 1`. The bound verifies *contraction of the realized endomap on the box X*;
nothing in that computation involves ∞-categorical homotopy fixed points, the inclusion of optic
categories, or any comparison between two fixed-point objects. This is a category error in the
"verification" claim; it should be downgraded to "the 1-categorical hypothesis of the conjecture is
exercised numerically; the matching claim is untested".

(b) **Prediction 1** is "verified" by a 2-optic example whose composite residual is the homotopy
pullback of two points {0}, {1} into Δ¹ — i.e., the path space `P_{0→1}(Δ¹)`. The example is
computed correctly (the k-simplex enumeration and contractibility conclusion are right — I checked
the order-preserving-map argument: the constraints force `p(i,j) = i` uniquely in each dimension,
so the simplicial set is Δ⁰-like and contractible). But it is **vacuous as verification**: Δ¹ is
contractible, so *any* such homotopy pullback is contractible regardless of optics; the residuals
are `Δ⁰` (degenerate), and nothing about the seven-fold composite `T`, its associators, or a general
presentable `𝒞_∞` is exercised. "Failure of contractibility on this concrete example would have
falsified Conjecture…" is misleading — the example was constructed so it cannot fail.

(c) Conjecture cor:hott-fixedpoint posits a metric `d` on the mapping space `Map(X, S)` without
defining it, and mixes a 1-categorical contraction hypothesis with an ∞-categorical contractibility
conclusion. The authors' own status remark concedes all three points (heuristic, cited-not-constructed,
model-dependent) — good — but the "verified" labels above contradict that candor.

### E5. Proposition "RAF closure gives a Zeno-schedule lower bound" is vacuous

**Location:** l. 5015–5054.

The "bound" `τ_Zeno ≥ 1/(1 + log₂ N_RAF)` is a restatement of two *declared* normalizations:
`d_R := log₂ N_RAF` (binary-cascade model) and `τ_Zeno := 1/(1 + d_R)` (per-step gap normalization).
Proof steps (i)–(iv) are the assumptions verbatim; the proof itself concedes "the model assumptions …
are part of the statement, not consequences of the closure definition". No CPTP/Lindblad/Zeno
mathematics is used: the cited Proposition prop:zeno-survival does not establish a "dissipative gap"
for arbitrary catalyst-mapped channels (it is about rank-one survival under repeated projective
measurement), and the binary-cascade doubling model has no connection to RAF theory (RAF growth is
not generically doubling — the paper's own enumerated networks grow sub-doubling). The advertised
"direction-of-effect prediction unavailable without the composition machinery" is just the
monotonicity of `N ↦ 1/(1+log₂N)`, and the "verification" (simulated rates exceed the bound by
44.9–179.6×) confirms a definitional inequality. **Recommendation:** delete, or reclassify as a
modeling stipulation with no evidential weight.

### E6. Proposition "Vulnerability bound" is not a well-formed statement

**Location:** l. 1275–1297.

"Vulnerability" is never defined; the asserted bound mixes units — the endpoint margin change from
Theorem thm:smallloop is `ε² D_p h_α(F₁₂)` (absolute), while κ of Definition def:kv is *fractional*
(it carries the `1/h_α` factor), so the step "`ε² D_p h_α(F₁₂) ≤ ε²κ` per unit loop area" silently
drops `h_α` (the correct absolute bound is `ε² h_α κ`, or the relative bound `ε²κ`). The "lower
bound 0, attained when κ ≡ 0" holds only within the holonomy-only model — for a flat connection the
`Δ_α^other` channel (energy/integrity/repair/environment) can still erode the margin, so flatness
does not imply zero vulnerability even model-internally. The "proof" is a heuristic integration of
Theorem thm:smallloop with the positive-part observation. **Recommendation:** restate as a precise
inequality (relative margin erosion ≤ ε²·κ·area, with explicit remainder), or downgrade to an
interpretive remark. As written it is rhetoric in a proof environment.

### E7. Definition def:kv — the central object has a type gap that is never closed

**Location:** l. 420–473 (and echoed in Thm thm:smallloop l. 1222–1274, Prop prop:vulnerability,
Theorem thm:smooth-envelope (e2), Open Problem 6).

Three distinct problems:

(a) **`D_{F(u,v)} h_α` is not defined.** `F(u,v)` is a curvature 2-form evaluated on a base
bivector — a Lie-algebra-valued matrix (an element of `𝔤` acting on the policy fiber via some
representation). `h_α` is a scalar function on state space; `Dh` is a covector. The "contraction of
the curvature 2-form with survival covectors" requires a declared anchor map `𝔤 → Vect(state space)`
(or a representation on the fiber plus a lift of `h_α`'s differential), and no such map is given
anywhere. In the radial prototype the identification is made by fiat (and the paper honestly says
"D_V(a) = κ(a) = a² … is a model-specific relation, not an identity" — but then the operational
sections use it as if it were the definition).

(b) **`‖u ∧ v‖_{g_F}` with `u, v ∈ T_θB`.** The Fisher metric `g_F` lives on policy fibers; using
it to normalize base bivectors presupposes a metric on the control base `B`, which the SAVGS
definition (Def def:savgs: "a continuous control base manifold B ⊂ ℝ^d") never provides. (A Euclidean
metric on `B ⊂ ℝ^d` would repair this, but must be declared.)

(c) **Sign/type slip in Theorem thm:smallloop.** The statement says
`p_end − p_0 = ε²F₁₂(θ₀,p₀) + O(ε³)`; the proof derives `−ε²F₁₂ + O(ε³)` and waves it off ("the sign
convention … is absorbed into F₁₂"). More substantively, `F₁₂` acting as a fiber displacement is only
type-correct for linear fibers with a declared representation; for the simplex or SO(3) prototype
fibers the action of `F₁₂` on `p` is never specified (for S¹/O(2) it should read `ε²F₁₂·(ℓ p₀)` with
ℓ the generator). The same gloss appears in `D_p h_α(F₁₂)`.

**Impact.** κ is the object the entire falsification hierarchy and the application paper's metric
are supposed to instantiate; as defined it is not a well-typed scalar. **Fix:** declare the anchor/
representation, declare the base metric, fix the sign convention in one place, and rewrite
`p_end − p_0` via the holonomy action on the fiber.

---

## Part III — Overclaims relative to proof status

### O1. Theorem "2-categorical gluing theorem" (l. 599–661)

The proof *is* the citation: "by 2-descent in the 2-stack … Giraud axioms … extended to stratified
spaces", with the authors' own Remark (l. 647) conceding the axioms are "cited, not re-proved" and
the stratified extension "verified here at the level of construction". For a codimension-1
stratification with two open half-space pieces, standard Čech descent for principal bundles with
connection applies and the statement is fine (the glued object is essentially the given data; the
real content is the stack property, which holds for the open-cover site). For *general* stratified
bases (singular strata, triple junctions), the cited machinery does not directly apply and nothing
fills the gap. Two further issues: (i) Definition def:stcon defines `T_ijk = S_i ∩ S_j ∩ S_k`, which
is **empty** for a partition into pairwise-disjoint strata — the cocycle condition should live on
triple wall junctions `B_ij ∩ B_jk ∩ B_ik` (codimension-2 strata); (ii) the "unique up to
2-isomorphism" uniqueness is descent-theoretic uniqueness, which the proof assumes rather than
establishes in the stratified setting. **Recommendation:** restrict the theorem to codimension-1
stratifications (where it is standard and provable from the cited descent), or downgrade to
conjecture/proof-sketch status like the HoTT section. Note the Introduction's "complete proofs for
the gluing formula" is defensible only if "gluing formula" means Theorem thm:stratified-holonomy
(which is complete ✓) and not this theorem.

### O2. The optic↔realization identification gap in the "unification object" narrative

**Location:** Construction con:seven (l. 1837), Thm thm:composition (l. 1942), Def def:realization
(l. 2165), Cor cor:unification (l. 1997), Thm thm:unconditional-banach (l. 2230), Introduction and
Conclusion ("their composed update is a Banach contraction with a unique operational fixed point").

The contraction theorem is proved for the **pure forward composition** `T = f₇∘⋯∘f₁` of seven
instantiated tanh-maps (product of forward Lipschitz constants), with KM-averaging. But
Definition def:realization defines `R(O)(x) = bwd₁(Res_O, fwd_n∘⋯∘fwd₁(x))` — which includes a
backward map — and the instantiation section **never defines** `bwd_i` or `Res_i` as maps on `X`.
The theorem itself concedes: "Identification with the fixed point of an optic realization requires a
separate proof that the two maps agree and that their fixed points coincide." The proof of
Thm thm:composition further contradicts the definition by describing "the backward component … runs
the bwd_i in reverse order" (vs the definition's single `bwd₁`), and the definition's formula
omits the residual arguments of each `fwd_i` and the identification of `S` with both forward and
backward carriers. Consequently: the "unification object" `x*` of Cor cor:unification is the fixed
point of an abstract seven-map instantiation, **not** of the typed seven-optic system of
Construction con:seven; the categorical seven and the analytic seven are parallel naming schemes
connected by interpretation, not by proof. The paper is individually honest about this in several
places (theorem statement; Remark rem:two-contractions; Remark rem:typed-optic; Open Problem 2), but
the Introduction, the contribution list, and Conclusion item 3 still advertise the contraction as
settling the composition theorem's fixed point. Relatedly, Definition def:optic (Riley coend form)
and the strict-feedback form used everywhere are **different categories** (in Set, `g: C′→C×R` vs
`g: R×C′→C` are not interchangeable for general R); the paper concedes the translation is open
(Open Problem 9) while asserting "nothing below depends on it" — true for the theorems as stated
in strict form, but it makes Definition def:optic and the Riley citations decorative rather than
load-bearing. **Recommendation:** align claim language with the conceded gap (the contraction is a
theorem about a declared instantiation/model, not about the optic composite), or supply the
intertwiner.

### O3. Proposition "Closure test as a finite-time viability probe", item (ii)

**Location:** l. 1458–1507. Uniform persistence is defined only for the knocked-out coordinate
(`liminf x_j(t) > x_thresh`), but the conclusion "its ω-limit set is contained in V" requires *all*
`M_ess` components to stay above threshold in the limit. As stated the implication has a gap unless
"uniformly persistent" is meant for every component (which is the usual meaning in chemical network
theory — then the parenthetical definition should say so). Items (i) and (iii) are correct but
near-tautological (the proof says so: "the definition of passing step (iii) … restated in the
vocabulary of viability theory") — fine as a vocabulary-bridging remark, weak as a proposition.

### O4. Proposition "Falsifiable precondition check": "failure of any condition refutes the theorem at that point"

**Location:** l. 1662–1682. Logically incorrect: the conditions of Proposition prop:noether are
*sufficient*; their failure means the proposition does not apply, not that it is refuted. (A
falsifiable *precondition check* is fine as methodology; the word "refutes" should go.) Also,
"Cartan's formula L_ξT = [i_ξ, d]T" applies to differential forms; for the (0,2)-tensor `g_φ` one
should use the coordinate Lie-derivative expression (minor).

### O5. Phase III closure test: the "univalence-corrected" branding is operationally empty

**Location:** Def def:autopoiesis-phase3 (l. 4565–4605); Remark rem:phase3-operational (l.
4606–4627); Remark rem:poincare-averaging.

Item (III)'s second clause ("by the univalence axiom the contractible ∞-groupoid is canonically
identified with a single term T_j* ∈ 𝒰") adds no testable content — any contractible ∞-groupoid is
equivalent to the unit type, as the paper's own heuristic remark says. The operationalization is a
statistical similarity check (two extra perturbed trajectories; mean/max/min within relative
tolerance τ = 0.30), which tests neither contractibility, nor homotopy equivalence through
recoveries, nor univalence. The paper partially concedes this ("approximates … in the sense that it
accepts phase-shifted … and rejects non-homotopy-equivalent ones"), and the classical content
(Poincaré/averaging, Prop l. 4628) is genuinely correct. But the definition's higher-categorical
vocabulary should be read as motivation, not as the criterion; the criterion is the occupation-
fraction test. Similarly, the persistent-homology test (Def l. 5075) is a declared heuristic
(Betti counts with a 10%-persistence threshold); the five-case "classification accuracy"
(Prop l. 5090) is a sanity check on canonical examples, not evidence of general validity. These are
acceptable as *operational instruments* if labeled as such throughout.

---

## Part IV — Internal inconsistencies (text vs text, table vs prose)

### C1. Network battery: AcCoA "persists through G–J" contradicts the table rows for H and I

**Location:** prose l. ~4960 ("the ACS1/2 route repairs the AcCoA failure that persists through the
G–J segment … not converted until the designed repair"); Remark rem:netG-accola-cycle (l. 4823);
Table tab:network-battery.

The table lists H = 43/44 with the *only* Phase-I failure "ALA (lc, conv.)" and I = 45/46 with the
only failure "FBP (lc, conv.)". If AcCoA fails at H and I (as "persists through the G–J segment"
and "not converted until Network K" require), those rows must read 42/44 (failures AcCoA + ALA) and
44/46 (failures AcCoA + FBP), with Phase III 43/44 and 45/46. Either the table or the prose is
wrong. Additionally, AcCoA's failure mode is labeled "lc" at G but "res." at J, and the deposited
pathwise record is said to exist only "at Network J, the only one on deposit" — which sits oddly
with a failure persisting across four networks. Finally, the caption "Each designed step adds one
redundant isozyme pair" does not match the component counts (D→E +12, F→G +11, I→J +4, others +2),
so either the caption or the construction descriptions under-specify the steps.

### C2. Nitrogen axis: stratum counts vs loss counts

**Location:** Prop prop:keio-n-source (l. ~5423): "the iJO1366 medium-mismatch stratum moves
180→175→166, exactly the loss counts". Glutamate costs 5 labels on iJO1366 (180−5 = 175 ✓), but
arginine costs **14** on iJO1366 while the stratum moves 175→166 = **−9**. "Exactly the loss counts"
is false at the second step (or the arginine loss count restricted to the stratum is 9, in which
case the sentence should say so).

### C3. Claim C calibration: "within 5%" vs 5.2%; table error column vs same row

**Location:** Remark rem:fatigue-convention and the calibration-status paragraph (l. ~2800):
"recovers it within 5% (0.0526 against 0.0500)" — that is 5.2%. Table tab:n4's Claim-C row states
"Error ≤ 4.5%" while the same row reports c₂ = 0.0526 against 0.0500 (5.2% > 4.5%). Trivial, but
both statements are inaccurate as written.

### C4. The κ normalization chain: Claims A–D vs the geometric theorems

**Location:** Def def:hierarchy (l. 1710–1766); Cor cor:kappa-geometric-phase (l. 3798);
Thm thm:smallloop (l. 1222); Remark rem:kappa-family (l. 1767); stress-test proof (l. ~2907).

The geometric results give: calibrated model connection ⇒ `|Hol| = πa²/r*²` (corollary);
Theorem thm:smallloop ⇒ margin change `= ε²·D_p h(F₁₂) + …` = **area × curvature-contraction**.
The operational claims then use, without a stated dictionary:
- Claim A: margin erosion ≈ κ(a) with regression slope 1 (suggests erosion ~ a² when κ(a) = a²);
- Claims B/C: holonomy `H(a) = πa²`, `c₁ ~ π` (the corollary's normalization);
- Claim D: per-loop fractional erosion `F_k = a_k κ(a_k) + C_fat a_k^{3/2}` = `a³ + 0.05 a^{3/2}`
  at κ(a) = a² (i.e., erosion = **amplitude** × κ, not area × κ).

Under the theorem's own scaling, a loop of amplitude a with per-unit-area fractional curvature κ(a)
erodes by ≈ `πa²·κ(a) = πa⁴`, not `a³` (the two coincide only accidentally near the operating point
a = 0.3: πa⁴ = 0.0254 vs a³ = 0.027; at a = 0.6 they differ by ~2×). Remark rem:kappa-family
acknowledges that three objects share the κ symbol and calls them "one object at different
resolutions", but no resolution map is supplied, and the corollary's own disclaimer (item (iii):
"not an identity between D_V and κ") is not respected by the operational uses. Either supply the
normalization dictionary (which κ, with which connection calibration, enters each claim, and how
`a·κ(a)` is derived from `ε²D_ph(F₁₂)`), or re-derive the operational laws from the theorems. As it
stands, Claim D's deterministic term is posited, not derived. (The `C_fat a^{3/2}` term *is*
derived — from the Lévy model under the declared ansatz — see E1 for its constant issues.)

### C5. The small Hordijk–Steel network is not specified

**Location:** Construction con:invlim (l. 3860–3900) and Fig. hasse caption. The 7-molecule,
5-reaction network's reactions are never listed, so "6 non-trivial RAFs, 7 covering inclusions,
R_max = {r₁,…,r₅}" cannot be checked from the document (unlike the extended network, which
reproduces exactly — see I.16). For auditability, the reaction list should be included.

### C6. "Unit speed" phrasing

**Location:** Def def:kappa-depth (l. 200): the circular loop `γ_a(t) = (a cos 2πt, a sin 2πt, …)`
has speed `2πa ≠ 1`. Harmless (the second form of the definition is length-parametrized and gives
`D_V(a) = a²` ✓), but the "parametrized at unit speed" clause contradicts the example.

---

## Part V — Minor / hygiene notes

1. **Symbol overload:** κ is used for the viability-weighted curvature, Cohen's κ (κ = 0.835,
   κ = 1.000), the flux statistic κ^flux, and the prototype law κ(a). Distinct glyphs recommended.
2. **Claim D "conservative sufficient safety condition":** `Σ(a_kκ + C_fat a_k^{3/2}) < 1` ignoring
   the noise η_k is *optimistic*, not conservative, for the stochastic system (the failure condition
   includes η_k). Either condition η_k ≡ 0 or relabel.
3. **Prop prop:treg-lip proof:** the projection nonexpansiveness is a standard fact; the "Moreau
   decomposition" citation is inapt (Moreau is about the projection/gradient split, not needed here).
4. **Theorem thm:maxraf-terminal (iv):** "step for step, the Hordijk–Steel iterative-removal
   algorithm" — true for the parallel-round variant; the published sequential algorithm can differ
   in intermediate iterates (same fixed point). Worth one clarifying sentence.
5. **Definition def:stcon, 1-/2-morphisms:** fine, but the coherence condition "η commutes with
   g_ij on T_ijk in the sense of strict 2-functorial equality" should be spelled out (it is the
   standard gauge-natural transformation condition).
6. **Prop prop:keio-e12 "published Keio fraction ~18%":** the in-silico 21.1% vs experimental ~18%
   gap is reported honestly ✓.
7. **E15/E16 negative verdicts reported as such** (non-transfer across rebuilds, sign flip; then
   the medium correction reversing it) — good scientific practice; the medium-construction remark
   (rem:keio-medium) correctly explains why labels are scale-invariant while rank statistics are not.
8. **The solver-tolerance analysis** (biotin/quinone trace quotas vs the 10⁻⁷ primal feasibility
   tolerance; one-directional false-viability failures; 0.14/0.23 boundaries; 8 corrupted calls
   re-adjudicated; 7,133-comparison cross-arm scans) is careful and internally consistent. The
   deterministic tie-break (third lexicographic stage with fixed-seed weights) is a sound
   well-posedness device.
9. **Open-problem section is accurate:** the twelve listed open problems correctly correspond to
   the gaps identified above (endofunctor semantics, optic-level colimits, ∞-optic composition,
   strict-feedback/coend translation, ratio-form bridge, Zeno-predictor intertwiner, pathwise
   integration into κ). This is a strength: the paper knows where its bodies are buried.

---

## Part VI — Summary table

| # | Item (location) | Severity | Status |
|---|---|---|---|
| E1 | Itô lemma subleading term: factor-2 error, false Gaussianity, spurious O(σ³), 4 inconsistent constants (l. 2970–3142) | **Major** (but headline C_fat, exponent 3/2 unaffected) | Error; fix constants |
| E2 | Affine-Bregman corollary: chain-rule violation in justification; conclusion salvageable (l. 1649) | Major (proof) | Fix proof |
| E3 | Smooth-envelope "closes Conjecture" contradicts own (e2) + rem:envelope-distD (l. 3657, 3761) | **Major** (claim) | Restate/downgrade |
| E4 | HoTT "verified" predictions 1–2 verify nothing (l. 4687–4792) | **Major** (claim) | Downgrade to illustration |
| E5 | Zeno-schedule bound proposition is definitional/vacuous (l. 5015) | **Major** (content) | Delete or reclassify |
| E6 | Vulnerability bound not well-formed; unit mixing (l. 1275) | **Major** (content) | Restate or downgrade |
| E7 | Def κ: type gap (anchor map, base metric, fiber action), sign slip (l. 420, 1222) | **Major** (foundations) | Declare structures |
| O1 | 2-categorical gluing: descent cited not proved for stratified spaces; T_ijk empty as defined (l. 551–661) | Moderate | Restrict or downgrade |
| O2 | Optic↔realization identification gap; unification object not the optic fixed point (l. 1942–2273) | Moderate (partly self-conceded) | Align claim language |
| O3 | Closure-probe (ii): persistence of j alone ≠ ω-limit ⊆ V (l. 1458) | Moderate | Fix hypothesis |
| O4 | "Failure refutes the theorem" for sufficient conditions (l. 1662) | Minor (logic) | Reword |
| O5 | Phase III "univalence" branding operationally empty (l. 4565–4627) | Moderate (framing) | Label as heuristic |
| C1 | Battery table vs prose: AcCoA persistence at H, I; component increments (l. 4823, 4960, table) | Moderate | Reconcile |
| C2 | Nitrogen strata 175→166 vs loss 14 (l. ~5423) | Minor | Fix sentence |
| C3 | "Within 5%" = 5.2%; table "≤4.5%" vs 5.2% (l. ~2800) | Minor | Fix numbers |
| C4 | κ normalization chain: Claims A/B/C/D vs theorems; no dictionary (l. 1710, 3798, 1222) | **Major** (consistency) | Supply dictionary or re-derive |
| C5 | Small HS network unspecified ⇒ not reproducible from text (l. 3860) | Minor (auditability) | List reactions |
| C6 | "Unit speed" vs speed 2πa example (l. 200) | Trivial | Reword |

**Verified-correct highlights** (independent checks): the entire wall/holonomy cluster (5 results,
including term-by-term recomputation of the non-abelian reset expansion and an independent
orientation-bookkeeping proof of the abelian wall-defect identity); the KKT/Fisher-minimal lift;
the quantum contraction cluster (5 results, including the technically dense explicit-feedback Zeno
theorem, checked step by step); the colimit theorem (i)/(ii); the terminal-coalgebra theorem and its
appendix proof; the **exact reproduction** of the extended-network RAF enumeration (16 RAFs, 21
covering inclusions, unique maximal RAF, union closure); the leading stochastic-calculus constants
(`Var(G) = (5/4)σ²a²`, `V_c = 1/(8π²)`, `V_s = 3/(8π²)`, cross-covariance `σ²a²/4`, `Var(L) = 1`);
`C_fat = √(5ν)/2` and exponent 3/2 under the declared ansatz; the Lipschitz product
`0.92⁶·1.15 = 0.6973082515456` and box invariance; all reported confusion-matrix statistics
(E12/E15/glucose-only, including MCC 0.085 for E15); and the extensive empirical arithmetic
(percentages, ratios, counts) checked throughout Sections 8 and 13.

**Bottom line.** The geometric core is sound and, unusually, the paper mostly knows what it has
proved. The fixes that matter most, in order: (1) correct the Itô subleading constants (E1);
(2) supply the κ type-structure and normalization dictionary linking the theorems to Claims A–D
(E7, C4); (3) downgrade the three "theorem-laden" items that are actually stipulations or vacuous
(E3, E5, E6) and the two "verifications" that verify nothing (E4); (4) reconcile the battery table
with its prose (C1). With those changes the manuscript's claim structure would match its proof
structure.
