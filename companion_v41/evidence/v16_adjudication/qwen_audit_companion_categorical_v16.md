# Audit: `companion_categorical_v16.txt` — content and proofs

**Scope.** Full read of all 6,342 lines (~328 KB). Focus: mathematical correctness of statements and proofs, internal consistency, and claim-vs-evidence alignment. LaTeX mechanics ignored per instruction. Independent reproduction was done in pure Python (no deposited artifacts, model files, or scripts were available, so FBA/Keio/network-battery numbers were checked for *internal consistency*, not re-executed).

**Overall assessment.** The manuscript is unusually disciplined about proof status: conjectures are labeled, historical numerics are explicitly flagged as unverified, negative results (E16 non-transfer, weak direct Keio calibration) are reported, and solver artifacts are adjudicated. Several core results are **correct and cleanly proved** (the matched/reset holonomy dichotomy, the wall-defect identity, the three quantum contraction theorems, the adapter filtered-colimit theorem, the terminal-coalgebra theorem). However, the audit found **~17 concrete mathematical errors** (mostly localized and repairable) and **~10 structural gaps / overclaims**, the most important being (i) a never-constructed bridge between the two connection formalisms the framework runs in parallel, (ii) a composition/contraction layer whose proved theorem is about a synthetic tanh network rather than the seven declared domain bridges, and (iii) an unexplained `a·κ(a)=a³` leading term in Claim D that conflicts with the `a²` scaling used everywhere else.

Severity key: **ERROR** = statement/proof mathematically wrong as written; **GAP** = true-or-plausible conclusion not established by the given argument, or claim exceeds evidence; **MINOR** = wording/notation slip with no downstream effect; **OK** = verified correct.

---

## 1. Verified correct (independently reproduced)

These results were checked line-by-line and, where numerical, recomputed:

| Result | Location | Verification |
|---|---|---|
| Matched vs. reset holonomy (`thm:stratified-holonomy`) | L662 | Gauge-covariance computation `U_-=g(q)⁻¹U₀g(p)` re-derived; matched product collapses to `U₀`; reset `H=g(q)g(p)⁻¹`, `exp(a(x_q−x_p)K)` ✓ |
| Matched small-loop `I+O(ε²)` (`thm:matched-stratified-scaling`) | L704 | Arc-wise constant-form + Lipschitz remainder argument valid; tangential matching + zero net normal displacement per arc ✓ |
| Nonabelian wall coefficient (`thm:nonabelian-wall-coefficient`) | L750 | Lobe decomposition, Stokes + second iterated integral = `F=dA+A∧A`, cross terms `O(ε⁴)` ✓ |
| Ordered reset 2nd-order coefficient (`prop:nonabelian-reset-second-order`) | L801 | All six ordered products and `g(p)⁻¹=I−εP+ε²(P²−P₂)` expansion reproduced exactly ✓ |
| Abelian wall-defect identity (`prop:abelian-wall-defect`) | L840 | Two-subdisk Stokes + transition phases re-derived; `δ=ι*(a₋−a₊)−dα` ✓ |
| First-order open-path limit (`prop:adjustment-tangent-commutator`) | L1071 | Local-uniform convergence + continuity argument valid ✓ |
| KKT Fisher-minimal lift formula (`prop:kkt`, eq. kkt) | L1170 | Weighted-pseudoinverse solution re-derived ✓ (but see §3.12 for the horizontal-space sentence) |
| Per-optic Lipschitz + product (`lem:lip-per-optic`, `thm:unconditional-banach`) | L2134, L2230 | `0.92⁶·1.15 = 0.6973082515456` reproduced to all digits; box-invariance `C=1.15·1.3=1.495≤1.5` ✓ |
| KM-averaged Lipschitz (`prop:treg-lip`) | L2189 | Nonexpansive Euclidean projection ⇒ `Lip≤ρ` ✓ |
| Projected depolarizing contraction (`thm:zeno-contraction`) | L2323 | `Ψ(ρ)=μρ+(1−μ)P/k`, `μ=(1−p)/((1−p)+pk/2ⁿ)`; μ-values (0.9474, 0.6667, 0.8235, …) reproduced ✓ |
| Feedback postselection (`thm:feedback-postselection`) | L2383 | `2L/q` bound, fixed-point stability `sup/(1−c)` re-derived ✓ |
| Explicit feedback Zeno model (`thm:explicit-feedback-zeno`) | L2466 | `Lip(σ)≤a`, `δ_τ=‖H‖²τ²`, `c_τ=1−λ(1−a)τ+O(τ²)`, Euler–Gronwall `O(1/N)`, stationary error `O(τ)` all re-derived ✓ — **the strongest proof in the paper** |
| Nonconstant feedback example (`rem:feedback-example`) | L2437 | `|m(ρ)−m(η)|≤½‖ρ−η‖₁` (traceless shift), `Lip(F)≤1−p+2pa<1` for `a<½` ✓ |
| Zeno survival + rank-one (`prop:zeno-survival`) | L3185 | `1−(ΔH)²τ²`, `‖(I−P)Hφ‖²` one-step loss, `(Pe^{-iHt/N}P)^N→e^{-iPHPt}P` ✓ |
| Holevo commuting reduction (`prop:holevo`) | L3219 | `χ=I(X;Y)` in common eigenbasis ✓ |
| Claim G single-interval (`prop:claimG`) | L3266 | `D_q=sin²τ`, `D_cl=(1−e^{-4τ})/2=2τ+O(τ²)`, repeated `D_N=(1−cos(2t/N)^N)/2` ✓ |
| Commutator signature (`lem:comm`) | L2731 | `√2·α₁α₂`, `√2π²=13.9577` ✓ (matrix-vs-group commutator wording, §4) |
| Itô **variance** computation (`lem:ito-expand`) | L2970 | `Var(G)=5/4·σ²a²` reproduced by 30,000-path MC (1.259); `Var(L)=1` ✓; `V_c=1/8π²`, `V_s=3/8π²`, cross-cov `σ²a²/4` all re-derived ✓ (but Gaussianity claim is wrong — §2.1) |
| `C_fat=√(5ν)/2` (`thm:levy-3half`) | L3054 | `√(5·0.002)/2=0.05`, `√0.5/2=0.35355` ✓ |
| Adapter filtered colimit (`thm:filtered-colimits-optic`(i),(ii)) | L3949 | `(colim M_i, lim C_i)` universality proof correct; (iii) obstruction honestly stated ✓ |
| Extended RAF enumeration (`prop:invlim-extended`) | L4142 | **Fully re-enumerated** all 2047 subsets: 16 RAFs, 21 Hasse covers, unique maximal = all 11 reactions, directedness ✓ — exact match |
| Terminal coalgebra (`thm:maxraf-terminal` + appendix) | L4274, L6272 | Monotone/deflationary, gfp = νD = R_max, posetal terminal coalgebra, HS-iteration identification all correct ✓ (two wording slips, §4) |
| Radial geometric-phase (`cor:kappa-geometric-phase`) | L3798 | `∮A=π(V(a)−V_max)/V_max`, flux `πa²/r_*²`, smooth extension of `A` across origin ✓ |
| Smooth-envelope (a)–(e1) (`thm:smooth-envelope`) | L3657 | Lipschitz sup, Danskin, Clarke = cl-conv active gradients, finite-max directional derivative ✓ (but (e2)/"closes conjecture" overclaims — §3.5) |
| Empirical battery internal consistency | §verdicts, §network-battery | Every Cohen κ, MCC, F1, confusion matrix, sensitivity/specificity, lift, Jaccard recomputed and matched (see §5) ✓ |

---

## 2. Concrete mathematical errors (ERROR)

### 2.1 `X₂` is **not Gaussian** — `lem:ito-expand` (L2970)
The lemma states `X₂ := ½∮(W₁dW₂−W₂dW₁)` is "a centered Gaussian with Var(X₂)=1/4." The variance is right, but the law is the **Lévy stochastic-area (hyperbolic-secant) distribution**, a Gaussian *variance-mixture*, not Gaussian. Conditional on `W₁`, `L=∫(2W₁−W₁(1))dW₂` has random conditional variance `∫(2W₁(t)−W₁(1))²dt`. Classical Lévy formula: `E[e^{iλL}]=sech(λ)`, excess kurtosis 2.
**Evidence:** 30,000-path MC gives kurtosis **5.02** (Gaussian = 3, sech-law = 5).
**Impact:** downstream uses only the variance, so `C_fat` and the 3/2 exponent survive; the lemma statement is nonetheless false.
**Fix:** replace "centered Gaussian" with "centered with variance 1/4 (Lévy-area law, non-Gaussian)."

### 2.2 The n=4 constant-curvature connection does not exist as stated (L2702–2730)
Claim: a connection on the trivial `SO(3)`-bundle with constant components `F_xy=c·l_z, F_yz=c·l_x, F_xz=c·l_y`, "recovering `R_z(πa²)` at c=1."
For a **constant** connection `F_ij=[A_i,A_j]`; identifying `so(3)≅(ℝ³,×)`, the pattern requires `a×b=ẑ, b×c=x̂, a×c=ŷ`. A short cross-product argument forces `b∥ŷ`, then `a₁=1/b₂` and `a₁=−b₂`, i.e. `−b₂²=1` — **impossible for c=+1** (rigorous no-go for constant connections; confirmed by direct matrix computation). The **cyclic** pattern `F_xy=c l_z, F_yz=c l_x, F_zx=c l_y` *is* realized by `A=√c(l_x dx+l_y dy+l_z dz)`; the stated (non-cyclic) pattern is realized only for **c<0** by `A=α(l_x dx−l_y dy+l_z dz)`, `c=−α²`.
**Impact:** the n=4 battery uses planted per-loop holonomies and commutator algebra, not this connection, so verdicts are unaffected — but the geometric prototype as written is unrealizable by any constant connection, and existence of a non-constant one is unverified.
**Fix:** write `F_zx=c·l_y` (cyclic) or take c<0, and exhibit `A` explicitly.

### 2.3 "Product-pool catalyst condition is strictly weaker" is false — `def:deflationary` (L4246)
The remark claims replacing the catalyst pool `cl_S(F)` by `F∪prod(S)` is strictly weaker, admitting the cycle `r₁:X→Y, r₂:Y→X`. But **if the reactant condition (all reactants in `cl_S(F)`) is kept**, every reaction of S is applicable in the closure iteration, so `prod(S)⊆cl_S(F)` and the two pools **coincide** — the RAF class is unchanged. The X↔Y example fails the *reactant* condition under *both* pools (X,Y are not food-reachable), so it does not witness strict weakness. Strict weakness holds only if the reactant condition is *also* relaxed to the product pool.
**Fix:** either weaken both conditions in the comparison, or delete the "strictly weaker" claim and the example.

### 2.4 Logit coordinates are not stereographic projection — `prop:sqrt` (L1318)
"Logit coordinates are recovered as a stereographic projection" (repeated in the proof). Logit = `log(p_a/p_n)=2log(ψ_a/ψ_n)`; stereographic projection of the radius-2 sphere gives *rational* functions of `ψ`, not log-ratios. They are different charts. Also the parenthetical in `rem:n3-n4` (L257) "the full Fisher–Rao point stabilizer on the simplex is O(n−1)" describes the ambient *sphere*; the positive orthant (the simplex's image) has finite isometry group `S_n`.
**Fix:** delete the stereographic claim (or construct the actual map); correct the stabilizer sentence.

### 2.5 Cartan's formula misapplied to a metric — `prop:noether-precondition` (L1662)
The proof says compute `L_ξ(∇²φ)` "via Cartan's formula `L_ξT=[i_ξ,d]T`." Cartan's magic formula applies to **differential forms**; `∇²φ` is a symmetric (0,2)-tensor. The correct check is `(L_ξg)(X,Y)=ξ(g(X,Y))−g([ξ,X],Y)−g(X,[ξ,Y])`. The check is still mechanical, but the stated method is a type error. Also "failure of any condition refutes the theorem" should read "makes the theorem inapplicable" (hypothesis failure ≠ theorem refutation).

### 2.6 Chain-rule slip in `cor:affine-bregman` (L1649)
The parenthetical asserts `∇²(φ∘g_t)=(∇²φ)∘g_t` "since g_t has vanishing second derivative." For affine `g_t(x)=Ax+b`, the correct identity is `∇²(φ∘g_t)=Aᵀ(∇²φ∘g_t)A`. The **conclusion** (Hessian-metric preservation under `φ∘g_t=φ+ℓ_t`) is correct via `Aᵀ(∇²φ∘g_t)A=∇²(φ+ℓ_t)=∇²φ`, but the displayed intermediate equality holds only for translations.

### 2.7 Boundary/triple-intersection definitions are empty — `def:stcon` (L551)
`B_ij = S_i ∩ \bar S_j` and `T_ijk = S_i∩S_j∩S_k`. For **disjoint open strata** these are empty (i≠j). The intended objects are `\bar S_i ∩ \bar S_j` and `\bar S_i∩\bar S_j∩\bar S_k`. As written the matching condition (O3) and cocycle (O4) are vacuous.

### 2.8 Liouvillian gap sign inconsistency — `def:cptp` (L374) vs `def:lindbladian` (L3164)
`def:cptp`: `Δ = min_{λ≠0} Re(λ)`. For a dissipative generator (spectrum in `{Re≤0}`) this picks the *most negative* real part — wrong. `def:lindbladian` correctly defines `Δ = min_{Reλ<0}(−Reλ)`. The two definitions of the same quantity disagree; the first is wrong.

### 2.9 Single-component persistence ≠ containment in V — `prop:closure-viability`(ii) (L1458)
`V={x: x_j≥x_thresh for all m_j∈M_ess}`. The hypothesis assumes uniform persistence of **one** component `x_j`; the conclusion claims the ω-limit set ⊆ V. Persistence of `x_j` controls only the j-th coordinate; other essential components may crash. The proof repeats the gap ("every accumulation point lies in V"). Needs persistence of **all** essential components (and boundedness for ω-limit nonemptiness).

### 2.10 Triangle orientation and transition inversion — historical remarks (L986, L906)
Vertices `V₁=(0,ε), V₂=(ε,−ε), V₃=(−ε,−ε)` "traversed counterclockwise" with "signed area 2ε²": shoelace gives **−2ε² (clockwise)**. Also the displayed piecewise product uses `g(p₁)` at entry and `g(p₃)⁻¹` at exit — the **inverse** of the convention in `thm:stratified-holonomy` (entry `g(p)⁻¹`, exit `g(q)`). These are in remarks already flagged as unverified historical numerics, but the orientation/observable checks the paper calls for should catch exactly these.

### 2.11 Figure uses the *rejected* Lévy-area variance — fig. caption (L3125)
Caption: subleading term `(ν/2√12)·a`. The lemma explicitly rejects variance 1/12 in favor of 1/4, giving subleading std `σ²/4=νa/4`. `ν/(2√12)=0.01443` (uses 1/12) vs text `ν/4=0.025`. The figure retains the old, rejected constant.

### 2.12 Gradient formula off by `−1/τ` — `lem:uniform-lip` (L3619)
For `r=−τ log Z`, `∇r=−τ∇Z/Z=+2β·(weighted avg of ψψ'∇d)`. The displayed numerator carries `−2βψψ'/τ` (i.e. `∇Z/Z`, missing the outer `−τ`). The uniform bound still holds (the extra `1/τ_min` only enlarges it), so the lemma's conclusion is unaffected. The Kraft hypothesis is never used.

### 2.13 Appendix wording slips — `thm:maxraf-terminal` proof (L6272)
(iv) "deletes every reaction that is **neither** catalyzed … **nor** has all reactants" literally removes only reactions failing *both* conditions; the correct rule removes if *either* fails (the next sentence, "retained = S∩Φ(S)", is correct). (v) "queries the reactant closure of **F∪prod(S)**" contradicts the definition's `cl_S(F)` — and is precisely the product pool `def:deflationary` rejects. Complexity conclusion survives; the text is internally inconsistent.

### 2.14 93.4% accuracy misattributed to iJO1366 (L5166)
The manuscript credits iJO1366's authors with "93.4% accuracy on glucose minimal media." Orth et al. 2011, Table 3 gives **(168+1079)/1366 = 91.3%** on glucose (90.3% glycerol). The **93.4%** figure belongs to **iML1515** (Monk 2017); Bernstein 2023 recomputes iJO1366 ≈ 89.9%. Correct the attribution.

### 2.15 Phase-III reparameterization argument is invalid — `def:autopoiesis-phase3` (L4565)
Item (3) claims phase-shifted oscillations are homotopy-equivalent to phase-zero "via `γ↦γ∘ρ`, ρ an orientation-preserving homeomorphism of [0,1]." Such ρ **fixes endpoints** (ρ(0)=0, ρ(1)=1), but a genuine phase shift moves the endpoints of a fixed-window recovery path — so it is *not* a reparameterization of the same endpoint-fixed path. Also "any two recovery trajectories are homotopy-equivalent" gives **connectedness** of the groupoid, not **contractibility** (trivial automorphism groups are also needed; a limit cycle carries a circle of phase-shift automorphisms). The operational proxy (matching mean/max/min) is honestly labeled, but the mathematical motivation is flawed.

### 2.16 Betti numbers do not characterize contractibility — `def:persistent-homology-contractibility` (L5075)
"The trajectory is contractible **iff** Betti₀=1 ∧ Betti₁=0 ∧ Betti₂=0." Vanishing low Betti numbers is necessary but **not sufficient** for contractibility (e.g. S³, or homology spheres with trivial H₁). Fine as a heuristic on planar trajectories; the "iff" overclaims.

### 2.17 Conclusion misapplies the small-loop theorem to reset loops (L6125, item 2)
"The small-loop theorem accordingly bounds the margin cost of **such loops** [O(ε) reset loops] by κκ." `thm:smallloop` requires the loop "contained entirely in a single stratum" — it does **not** apply to wall-crossing reset loops, whose O(ε) holonomy is precisely what the matched theorems exclude. The conclusion conflates the two regimes the paper carefully separates.

---

## 3. Structural gaps and overclaims (GAP)

### 3.1 Two connection formalisms are never bridged (framework-wide)
The paper runs two parallel layers:
- **Principal `G_C`-layer**: `StCon(B)`, matrix-valued `A`, group-valued transitions, holonomy `H∈G_C` (§2cat-gluing, wall theorems).
- **Ehresmann/KKT-layer**: `prop:kkt` gives a *vector-valued* policy velocity `A_i∈ℝⁿ`, curvature `F_ij` a vertical *vector field*, holonomy = policy displacement `p_end−p₀` (`thm:smallloop`, `def:kv`).

`def:savgs` asserts the five components "compose into … one stratified `G_C`-reduced principal bundle," but **no reduction/association is constructed** relating the simplex-fiber Ehresmann connection to a principal `G_C`-connection. The square-root embedding does not supply one (the positive orthant is not `O(n)`-invariant). Consequently:
- `def:kv`'s claim "gauge invariance of κκ follows from `prop:sqrt` together with `prop:noether`" is **unsupported**: `prop:sqrt` is about round-metric `SO(n)` isometry, `prop:noether` about conserved momenta along Euler–Lagrange trajectories — neither addresses gauge transformations of a connection. Gauge covariance of `F` is standard (`F↦g⁻¹Fg`), but the sup/max construction and margin invariance needed for κ are never proved.
- The `[A_i,A_j]` in `prop:kkt` must be a **vector-field Lie bracket**, not a matrix commutator; the notation invites the principal-layer reading.

This is a coherence gap, not a false theorem — each layer is internally sound — but the "single assembled object" claim is not established.

### 3.2 The composition/contraction layer proves a theorem about a different system
- `con:seven` declares seven domain bridges (RAF, RPSI/CPTP, IFS, Noether, Blahut–Arimoto, WCIG, Fisher–Rao) with "compatibility `A_i=M_{i+1}` holds by construction," but the carriers `M_i,C_i` and the actual forward/backward maps are **never defined** for the real domains; the typing is asserted, not constructed.
- The explicit instantiation (§lipschitz) replaces all seven with six identical tanh-mixing maps and one linear expansion on `X=[−1.5,1.5]^d` — unrelated to RAF closure, CPTP channels, or BA updates. In particular `f₂` is declared a "CPTP predictive update" yet instantiated as `1.15·Id`, an **expansion**, contradicting CPTP trace-distance contractivity.
- The contraction battery iterates `T=f₇∘⋯∘f₁` — the **forward chain only**; the backward maps and residuals that define `R(O)` (`def:realization`) are absent. So the proved contraction is not of the optic realization.
- `prop:titer` concludes "the unification object exists by Banach," and §verdicts says the battery "closes the existence question of the unification object" — but `prop:sufficient` and `thm:unconditional-banach` themselves state that identifying `T_reg`'s fixed point with `R(O)`'s "requires a separate proof." The conclusion overclaims relative to the paper's own caveats.
- `prop:qbound` assumes each `f_i:X→X`, violated by `f₂=1.15·Id` (composite invariance is verified separately, so the conclusion survives, but the hypothesis is inconsistent with the instantiation).
- "Canonical" is inconsistent: §lipschitz's canonical instantiation has `f₂` expansive; the battery's canonical T is "all seven optics contractive" with the expansion as a *control*. "Determinant 1.15" should be scaling factor (`det=1.15^d`). "Bregman strengths"/"Bregman projection" (prop:titer) conflicts with the **Euclidean** projection whose 1-Lipschitz property the proof uses — if the code actually uses a Bregman projection, the bound is unjustified; clarify.

The honest core: *a synthetic seven-map network is a Banach contraction.* The advertised core — *the seven domain bridges compose to a contractive update* — is not proved. The paper acknowledges the functorial semantics are open (`conj:functorial-realization`, Open Problem 2), but the intro/conclusion rhetoric exceeds this.

### 3.3 Claim D's leading term `a·κ(a)=a³` is unexplained and conflicts with `a²` elsewhere
`rem:kappa-family` fixes `κ(a)=a²`. Claim D and the stress test use per-loop erosion `F_k=a_k·κ(a_k)+C_fat·a_k^{3/2}`, i.e. leading term **a³** (verified: `μ_F=0.3·0.09+0.05·0.3^{1.5}=0.0352`, `K_pred=29`). But Claim B/C holonomy is `πa²`, viability depth `D_V(a)=a²`, and `thm:smallloop` gives margin change `∝ε²·D_ph(F₁₂)` (area×curvature). No derivation yields an extra factor of `a`. If κ is fractional loss *per unit area* (`def:kv`), per-loop loss should be `κ·area∼a⁴`; if κ is already per-loop (`D_V`), multiplying by `a` again is wrong. Either way `a³` is unmotivated and inconsistent with the `a²` scaling used in Claims B/C. This is the most consequential empirical-side inconsistency.

### 3.4 `thm:smallloop` remainder and `prop:vulnerability`
- `Δ_other` "collects … environmental contributions" including `∫D_θh·θ̇dt`. For `h(θ,x)` with explicit θ-dependence and `O(ε)` policy motion, this cross-term is **O(ε²)** (via `∮θ^i dθ^j=±ε²`), the same order as the curvature term — not absorbable into `O(ε³)`. The sufficient condition using `|Δ_other|` is logically valid, but interpreting `ε²D_ph(F₁₂)` as *the* leading erosion requires `Δ_other=o(ε²)`, unestablished. The sign is hedged ("up to orientation convention") while the proof derives `−ε²F₁₂`.
- `prop:vulnerability`: "bounded above in magnitude by `ε²D_ph(F₁₂)`" — a signed quantity cannot bound an absolute value; the correct bound carries `[·]⁺` and a factor of `h_α` (κ is *fractional* per area, so `ε²κ` is dimensionless while margin change has units of h). "Lower bound 0 attained when κκ≡0 (flat connection)" falsely equates zero viability-weighted curvature with flatness — the paper's own `def:kappa-closure` lists cases with `F≠0` but κ=0. The first sentence ("endangered not by large changes but by non-commuting sequences") is a physical overclaim the small-loop proof does not support.

### 3.5 "Closes Conjecture alg-envelope" overclaims — `thm:smooth-envelope` (L3657)
The conjecture quantifies over **every** smooth surrogate (`κ^sur ≤ κ^alg + O(1)`). The theorem proves domination only for **active** surrogates and explicitly exhibits a counterexample for non-active ones (`E=max(0,g)`). Within a fixed compact box the conjecture holds trivially with `O(1)=L_K/V_max` (any bounded quantity does); in the expanding-family asymptotic regime it is not established. Also `κ^surrogate` is never defined, and `κ^alg` normalizes by `1/V_max` while `def:kv`'s ratio form uses `1/h_α` — the domination step ignores this mismatch. The honest content (active-surrogate domination, Clarke regularity) is correct; "closes" should be "partially resolves (active surrogates); general form false as stated."

### 3.6 HoTT section: asserted coherence vs declared-open; "verified" overclaims
- The paragraph after `def:hott-optic` asserts all optic axioms "hold up to coherent homotopy by the same argument as Riley 2.3," while `rem:proof-status-hott` says the construction is **not in the literature and is open**. Internal contradiction.
- "Symmetric monoidal under optic composition, tensor `O₂∘O₁`" conflates **composition** (a map on morphisms) with a **monoidal product** (a bifunctor on objects); homotopy-coherent Mac Lane governs `⊗`-associativity, not composition. Citation misapplied.
- "Prediction 2 is verified across 375 configurations": the grid verifies 1-categorical contraction of `T_reg`; it cannot verify agreement of a 1-categorical fixed point with an ∞-categorical homotopy fixed point under an inclusion. A Lipschitz bound is not a "tolerance" for fixed-point agreement. "Prediction 3 verified … homotopy-equivalent by the pathwise tube": a statistical proxy and a tube condition do not establish homotopy equivalence. Both "verified" claims exceed the evidence.
- The 2-optic `holim` example (L4732) is correct but **trivial** (path space in a contractible space is contractible — a theorem of sSet, independent of the optic conjectures); "failure would have falsified the conjectures" is wrong — it could never have failed. (Also `Δ¹` is not Kan; the path-space formula needs fibrant replacement, though the answer here is unchanged.)

### 3.7 AcCoA tube-in-kernel inconsistency — `rem:netG-accola-cycle` (L4823)
Asserts "the viability tube of radius ε around the recovery trajectory lies inside the closed viability kernel" for an oscillation that reaches **0 < x_thresh=0.1**. A trajectory dipping below threshold cannot have an ε-tube inside `{x≥0.1}`. The remark later walks this back (operational criterion does not convert AcCoA), but the tube-containment sentence is inconsistent with the definitions.

### 3.8 `prop:poincare-averaging` needs transversality (L4628)
Convergence of the trajectory to a periodic orbit does not imply convergence of the **indicator** occupation fraction unless the threshold level set `{x^lc_j=x_thresh}` has measure zero in a period (transversal crossing). The proof silently replaces the actual trajectory by the limit cycle ("for a τ_c-periodic input g"). Add the non-degeneracy hypothesis.

### 3.9 `prop:raf-zeno-bound` is a declared model equality, not a derived bound (L5015)
The proof sets `τ_Zeno=1/(1+d_R)` and `d_R=log₂N` **by assumption**; the "bound" is an equality unpacking the model. It cites `prop:zeno-survival` (closed Hamiltonian Zeno) for a *dissipative* gap — wrong reference. The empirical "verification" shows the bound loose by 45–180×. Honest about assumptions, but low mathematical content and inflated status.

### 3.10 Residual Noether overclaim contradicts the corrected remark (L1578 intro)
The section intro still says the Lagrangian `L=E[d]+λI` needs G-invariance of distortion and prior, "Bregman divergences … are affine-invariant … which supplies both." The corrected remark (L1683) explicitly states divergence invariance "is false in general under arbitrary affine transformations holding φ fixed." The intro is a leftover overclaim; also affine Bregman invariance does not supply *prior* invariance.

### 3.11 Optic definition / composition conflation
- `def:optic` (L290): the coend relation "[R,f,g]=[R',f',g'] whenever there exists h:R→R' …" is reflexive and transitive but **not symmetric**; the coend quotient is the equivalence relation *generated* by such slides. As written it is not an equivalence relation.
- `thm:composition`'s proof conflates the strict-feedback form with Riley's coend form ("the same holds for the coend classes … composite residual R⊗R'"). The strict-feedback backward map `g:R×C'→C` and the coend backward map `C'→C⊗R` are genuinely different structures; the translation is acknowledged open (Open Problem 9), but the proof treats them as interchangeable. The associativity/unitality conclusion is correct for the strict form (verified directly).

### 3.12 `prop:kkt` horizontal-space sentence (L1170)
"The horizontal subspace `H=ker(J_p)∩T_pΔ`" misidentifies the horizontal space: `ker(J_p)∩T_pΔ` is the *vertical* tangent to the constraint fiber (θ̇=0), not the horizontal lift `{(θ̇,v):J_p v+J_θθ̇=0, v Fisher-minimal}`. The formula and smoothness conclusion are correct; the intermediate description is wrong.

### 3.13 Phase-I definition drift and omitted control (acknowledged)
`def:autopoiesis-phase3` item (1) adds "below threshold **at T/2**," absent from `def:autopoiesis`. The network protocol (L4888) omits step (v) restoration-to-x* and realigns "by declaration," with overshoot rows (8.5×, 167×) showing what the omitted control would catch. Honestly disclosed, but the definition/protocol mismatch should be reconciled rather than declared away.

### 3.14 Keio "~18%" denominator (L5192)
"Published Keio fraction ~18%" is consistent with Orth 2011 Table 3's experimental-essential fraction **among the 1,366 modeled genes** (248/1366=18.2%), but is *not* the genome-wide Keio fraction (~303 essential candidates / ~4,390 targeted ≈ 7%, Baba 2006) nor E15's own matched base rate (10.8%). State the denominator and citation to avoid an apparent 2.5× discrepancy.

### 3.15 Statistical caveats (empirical arm)
- p-values treat genes as independent; operon/pathway correlation makes them anti-conservative (not addressed).
- The fixed-model threshold τ*=0.5 is tuned on the full evaluation set (acknowledged, `rem:ijo-threshold`); the transitive arm correlates two outputs of the *same* FBA knockout solves (acknowledged as internal cross-check). The external anchor is the direct Keio arm, whose weak calibration (AUC 0.71–0.76, MCC 0.085–0.28) is honestly reported.
- Non-monotone top-K precision in E12 (P@100=0.68 < P@200=0.805) is unusual for a good ranking; possible for a heavy-tailed statistic but worth a sanity check.

---

## 4. Minor wording/notation (MINOR)
- `def:kappa-depth`: γ_a "parametrized at unit speed" but `(a cos2πt, a sin2πt)` has speed 2πa (D_V is reparametrization-invariant, so harmless).
- `lem:comm` / `rem:n3-n4`: "group commutator" used for the matrix commutator `R₁R₂−R₂R₁`; leading terms agree with `R₁R₂R₁⁻¹R₂⁻¹−I`, but the terms differ.
- Claim B "reverses orientation" for `|H|>π`: an SO(2) rotation never reverses orientation (det=+1); the *principal-angle sign* flips.
- `def:struct`: `CO(r)=ℝ₊⋉SO(r)` — the action is trivial (S central, as the paper notes), so it is a direct product `×`.
- `rem:set-suffices`: "hom-functor Set(−,X) preserves filtered colimits" — the covariant `Set(X,−)` is meant; the contravariant one turns colimits into limits. Not used in the proof.
- `thm:levy-3half`: "for a<1 the non-analytic term a^{3/2} dominates the analytic one" — as pure powers a^{3/2}<a for a<1; dominance holds at the operating point only because `√(5ν)/2 ≫ ν/4`, and reverses as a→0. The "Lévy α-stable first-passage derivation" branding is decorative: the exponent comes from σ∼√a; the 1-D first-passage density quoted is not the planar hitting law.
- `rem:levy-numerical`: "sub-leading … contributes at order σa" should be σ²∼a; the "exact two-term fit c₂=0.0020" vs analytic 0.025 is an order of magnitude off ("order-of-magnitude consistent" is a stretch).

---

## 5. Empirical internal-consistency reproduction (all matched)

Recomputed from the reported confusion matrices / counts (no artifacts needed):

- **E12** (307,17,21,66): sens 0.759, spec 0.948, prec 0.795, F1 0.777, MCC 0.719 ✓; lifts 3.81/3.31 ✓.
- **E15** (58,265,3,36): sens 0.923, spec 0.180, prec 0.120, MCC 0.085 ✓; 130/1206=10.8% ✓.
- **Glucose-only** (318,6,10,77): sens 0.885, spec 0.981, MCC 0.882 ✓.
- **iJO1366-external**: P=0.783, R=0.960 ⇒ F1 0.863, and κ=0.835/MCC=0.841 fit a single confusion matrix with ~15% essential ✓; elevation 0.835/0.206=4.05 ✓.
- **Anaerobic** 286→292 (6 gains, 0 losses): Jaccard 0.979, κ 0.987 ✓.
- **Nitrogen** losses 5/7/14/15: κ = 0.989/0.985/0.969/0.967 ✓; "41 lost-label backgrounds" = 5+7+14+15 ✓; strata 180→175→166 ✓.
- **ATPM** atp gains 9: κ 0.981 both models ✓; endpoint 42/43 gains: κ 0.912 both ✓.
- **Dose-response reductions** (O₂, Pi, Fe, ATPM) all match reported optima to rounding ✓; iron `b=fe2/0.0161` ✓.
- **n=4** `c_comm=√2π²=13.96`, 4.5% error ✓; Claim E ratios 29/56 ✓; Claim F "14 orders" (0.1522/7.82e-16≈2e14) ✓.
- **μ_F=0.0352**, K_pred=29 ✓ (internally consistent — but see §3.3 on the a³ term).

The empirical battery is numerically self-consistent to a remarkable degree; the audit's empirical concerns are about *interpretation/status* (§3.3, §3.15) and the two literature figures (§2.14, §3.14), not arithmetic.

---

## 6. Prioritized recommendations

**Must fix (errors):**
1. §2.1 X₂ Gaussianity → Lévy-area law (variance-only downstream).
2. §2.2 n=4 connection: cyclic sign or c<0; exhibit A.
3. §2.3 product-pool "strictly weaker" claim + example.
4. §2.14 93.4% → iML1515; iJO1366 ≈ 91.3% (Orth Table 3).
5. §2.7 empty boundary/triple-intersection definitions (closures).
6. §2.8 gap-sign inconsistency; §2.9 persistence-of-all-components.
7. §2.4 logit/stereographic; §2.5 Cartan; §2.6 chain rule; §2.11 figure constant; §2.12 gradient factor; §2.13 appendix pool/logic; §2.10 triangle orientation.
8. §2.15 Phase-III reparameterization/contractibility; §2.16 Betti "iff"; §2.17 conclusion reset-loop claim.

**Should fix (gaps/overclaims):**
9. §3.1 construct (or explicitly scope down) the Ehresmann↔principal bridge; re-derive κ gauge invariance properly or mark conditional.
10. §3.2 reconcile composition semantics: either construct the domain typing or state plainly that the contraction theorem is for the synthetic instantiation; remove "unification object exists" overclaims; fix f₂/CPTP, canonical/determinant/Bregman-projection wording.
11. §3.3 derive or correct Claim D's leading term (a³ vs a²).
12. §3.4 Δ_other order, vulnerability bound dimensions, κ=0≠flat.
13. §3.5 "closes conjecture" → active-only; define κ^surrogate; fix normalization.
14. §3.6 HoTT "verified" → "illustrated"; remove coherence assertion outside conjecture; fix composition/tensor conflation.
15. §3.7–§3.13 remaining localized repairs.

**Optional:** §4 wording; §3.15 statistical caveats (gene correlation, denominator).

**Bottom line.** The geometric core (matched/reset dichotomy, wall identities, quantum contractions, adapter colimits, terminal coalgebra) is sound and several proofs are genuinely strong. The framework's *unification* rhetoric — one assembled bundle, seven domain bridges composing to a contractive update, κ gauge invariance, HoTT "verification" — repeatedly exceeds what is actually constructed or proved, and the empirical Claim-D scaling carries an unexplained exponent. Most errors are localized and repairable without disturbing the verified results; the structural gaps require either new construction or honest scope reduction (much of which the paper's own open-problem list already anticipates).