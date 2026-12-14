---
type: markdown
---

# Independent proof review: `companion_categorical_v52.txt`

**Scope.** This review covers the mathematics only. LaTeX, macros and typesetting are ignored, as requested. "astra audit of v51 companion.txt" was used only as context. Each of its claims was recomputed or re-derived independently (§3).

**Method.**
1. I mapped the whole file: 12,559 lines; 49 theorems, 93 propositions, 14 corollaries, 4 lemmas, 4 conjectures, 8 constructions, 27 definitions, 11 computational results and 125 remarks.
2. I checked every `\label`/`\ref` pair to find dangling dependencies.
3. I read and checked these sections line by line myself: wall/holonomy (l.795–1335), Fisher lift and kinetic realisation (l.2563–3101), Noether (l.3849–4004), composition and fixed points (l.4356–4445), the projected Zeno channel, the SO(3) and Brownian-area results, the RAF terminal coalgebra and coreflection (l.7695–7807 plus the appendix), the higher-optic theorems (l.8500–8730), the projected-dynamics bridge (l.9609–9667), the tangent/sequential-adjustment results (l.11751–11860), and the Keio E12/E15 arithmetic.
4. A second, chunked breadth pass covered all 27 chunks of the file (claim-by-claim referee notes are stored at `data/breadth_pass/review_*.md` in the workspace). **Every breadth-pass finding promoted into this report was re-checked by me.** Several breadth-pass alarms turned out to be false and were rejected; they are listed in §5.4 so the author does not chase them.
5. I ran numeric and symbolic scripts wherever a claim was computable (§6).

---

## 1. Executive summary: most serious problems, by severity

| # | Severity | Finding | Verdict |
|---|---|---|---|
| 1 | **Critical (scope/verifiability)** | The file is not self-contained. It contains 27 `\input{…}` directives whose content is absent. Among them are every section that carries the metabolic certificate chain (v33–v49) and every v50–v52 addition: `all_times_viability_bridge`, `fixed_normal_flatness_v51`, `conical_star_frame_v51`, `whitney_common_frame_v51`, `order_observable_geometry_v51`, `semantic_realization_v52`, `universal_semantic_identification_v52`, `audit_closure_v50`, `crossdomain_redflags_v52`, `pedagogical_guide_v52` and `raf_channel_bridge`. **45 labels are referenced but never defined**, e.g. `thm:selection-complete-v33`, `cor:global-selector-tracking-v49`, `rem:all-times-margin-status-v51`, `prop:polyhedral-sweeping`, `prop:moving-set-tracking`. The headline application claims in the Introduction (l.103–128) and Conclusion (l.12183–12191) rest entirely on this missing material: global order sign, K≥5 final-time tracking, and the all-times extension. | **Not checkable from the text** |
| 2 | **High** | **The all-times viability status cannot be verified and is stated inconsistently.** The Conclusion (l.12184) says "the v51 all-times extension, carried forward in v52, is now accompanied by an exact reference-biomass lower bound exceeding the required margin". It names no gain K and no proof. Future-directions item "Pathwise-viability integration" (l.12454–12469) still says pathwise viability "requires a separately justified trajectory bound" and is open. The Introduction mentions only the K≥5 final-time result. I independently confirmed the audit's counterexample: the endpoint value J(K)=j_K(1) is **not** an interior bound, since j₆(½)=0.205508 > j₆(1)=0.111662 and max_s j₆(s)=0.226454 at s≈0.653. Any proof that uses J(6) to bound interior error is therefore an **error**. | Not checkable (content absent). Internal inconsistency between Conclusion and Future directions. |
| 3 | **High/moderate** | **Common-frame status is inconsistent.** The Introduction (l.35–37) and Conjecture `conj:incidence-common-frame` (l.1128) still state that construction of the common frame is open. Yet the inputs `conical_star_frame_v51` and `whitney_common_frame_v51` are included, presumably with the radial-gauge construction. Separately, if v52 claims an ε² holonomy law for *all* small loops in a conical star from the radial-gauge bound ½Mrℓ, that is an overclaim. Here r is the distance to the **apex**, so the bound is only O(ε) for small loops away from the apex. My check: for a loop of radius 0.2 centred at (0.3,0.2), the bound is 0.292, the true d(H,I) is 0.0815, and M·Area is 0.104. | Not checkable (content absent). Conditional error if the quadratic law is stated without "r=O(ε)". |
| 4 | **Moderate** | **The ∞-categorical theorems are proof sketches presented as theorems.** This covers `thm:monoidal-homotopy-optics` (l.8626), `thm:higher-cartesian-coend-normal` (l.8715, composition part) and `thm:general-selected-higher-feedback` (l.8783). The dinaturality checks are correct at the level of representatives. However, the claim that the coherences hold for strings "because ⊗ and α are part of the monoidal ∞-category data" (l.8678–8692) is asserted, not constructed. No A∞/associative-algebra object in the quiver ∞-category is actually built. Yet the Introduction (l.183–185) says these are "proved". | **Significant gap.** Fix: give an explicit construction (e.g. as an algebra via a bar/Day-convolution model, or by rigidifying to a simplicial category as in the finite case `thm:finite-higher-feedback`), or cite a construction and downgrade to "proposition (proof sketch)". |
| 5 | **Moderate (empirical scope)** | **The Keio/medium battery (l.10129–11350) is model-relative and partly circular.** E12 correlates a knockout-FBA-derived score with a knockout-FBA-derived label. The only external test, E15, gives full-set AUC 0.713 and held-out MCC 0.085. The cross-rebuild sign flip (E16) is reversed by a single medium change. "Every level of every axis" (l.10680, l.10759) conflicts with the anaerobic and ATPM re-stratifications, which are classified *post hoc* as "regime switches". Labelling every perturbation that moves labels as a regime switch makes the invariance claim unfalsifiable. The Conclusion correctly calls these results "model-relative and descriptive". | Not checkable (archive-dependent). Wording gap. Arithmetic checked: correct, apart from one rounding (F₁ = 0.7765, reported as 0.777). |
| 6 | Moderate | **Several of the audit's substantive suggestions leave no trace in the main text:** the projection Π_{ker S}b, the explicit statement that response-graph curvature ≠ transport curvature, the jointly realizable vs independent-product quantifier, and the "relations vs transport" organisation. The Introduction (l.177–185) still describes identification with the application statistic merely as "open". These may live in the missing inputs. | Not checkable / unaddressed in visible text |
| 7 | Minor | A cluster of genuine but fixable minor gaps; details in §4. They include: the idempotent-projection argument (l.2210–2217) needs a connected neighbourhood; `thm:composition` mixes "cartesian monoidal" with "finite limits" and asserts strict associativity where only associativity up to residual isomorphism holds; `thm:explicit-feedback-zeno` uses a flow before establishing it on the domain D_P; `thm:matched-stratified-scaling` tacitly assumes the base point z lies on the wall. | Correct with minor gap |

**What holds up well.** The local geometric core is careful and, as far as I could check, **correct**. Every one of the following I re-derived or recomputed:
- one-wall clutching
- matched vs reset holonomy
- matched small-loop scaling
- weak Stokes
- the Dyson-tail multiwall bound
- the nonabelian matched-wall coefficient and the explicit SO(3)-type construction (residual scales as h³)
- the ordered reset expansion
- the abelian wall-defect identity
- the Fisher-minimal lift and the constraint-tangent curvature (bracket 3/4 and 104/225 confirmed)
- the kinetic exchange realisation
- the small-loop endpoint theorem
- the Bregman–Hessian Noether results
- the projected-Zeno contraction
- the Brownian area variance
- the exact SO(3) commutator
- the terminal-coalgebra and coreflection RAF theorems
- the clipped-Euler bridge constants
- the exact tangent scaling of sequential L1 adjustments

The paper is also unusually explicit about conjecture status and conditionality.

---

## 2. Global consistency assessment

- **Stated scope vs what is proved.**
  - Within the visible text, hedging is mostly accurate. The conjectures (`conj:incidence-common-frame`, `conj:hott-composition`, `conj:alg-envelope`, l.11702 prospective comparison) are marked as conjectures.
  - Exceptions:
    - (a) Higher-optic results are called "proved" (l.183–185, l.12359–12374) but are sketches (Finding 4).
    - (b) Section titles "Operational closure at scale" (l.95) and "Filtered-colimit construction at scale" (l.7575) overstate. The colimit of a finite inclusion poset is just its top element, and the mathematical content is "a union of RAFs is a RAF" (`prop:invlim`, correct). The text itself concedes that "exhaustive enumeration does not establish scalability".
    - (c) `prop:invlim` (i) is tautological: V(R_i) ≤ V(R_∞) together with V(R_i) ≥ ε gives V(R_∞) ≥ ε. It is correct, but it should not be presented as a "route to viability".
    - (d) The Conclusion asserts application results that live only in absent inputs (Finding 1).
- **Cross-domain and categorical claims.** The seven-domain optic (`con:seven`, l.4237), `thm:composition` and `cor:unification` are explicitly conditional. They follow from the proved results only once typed bridges and selected realizations are *supplied*, and none is supplied for the semantic domains. The Banach fixed point in `cor:unification` is pure analogy unless a contraction on an identified state space is exhibited; the text says so (l.4419–4420). The exact comparison maps that *are* proved (RAF–quantum dephasing interface, canonical section action, BA–Fisher geometry) are each correct in their own category. They do not compose into a semantic loop, and the dependency-reconciliation remark (l.12227–12299) says so. **Verdict: the categorical unification is analogy plus conditional scaffolding, which is honestly labelled in the visible text.**
- **Endpoint vs pathwise.** In the visible core this is handled correctly:
  - `thm:smallloop` is endpoint-only.
  - `cor:multiwall-margin` has a separate pathwise bound, linear in ℓ.
  - `con:kinetic-fisher-loop-v24` has an explicit pathwise bound h ≥ 1/20 − Cℓ.

  The only inconsistency is the all-times claim in the Conclusion (Finding 2).

---

## 3. Verification of the v51 audit claims

None of the audit's four results can be compared with v52's own versions, because the relevant inputs are absent. Below I verify the audit's mathematics independently, so the author can check v52's versions against it.

### 3.1 Endpoint-vs-interior smoothstep error and the corrected K≥13 bound

j_K(s)=6∫₀ˢe^{−K(s−u)}u(1−u)du was computed by quadrature, in closed form, and by direct ODE integration of E′=−K E+6s(1−s). All three agree.

| K | j_K(½) | j_K(1)=J(K) | max_s j_K(s) (at s) | max / endpoint |
|---|---|---|---|---|
| 5 | 0.231581 | 0.146264 | 0.262749 (0.676) | 1.80 |
| 6 | **0.205508** | **0.111662** | 0.226454 (0.653) | 2.03 |
| 13 | 0.109984 | 0.030041 | 0.112676 (0.577) | 3.75 |

- **Audit claim (1a), J(K) is not an interior bound: correct.** The scalar tracker attains the convolution exactly, so the gap is real and not an artefact of a loose bound. This does not affect a purely final-time (K≥5) theorem.
- **Audit claim (1b), sup_t E(t) ≤ 3D/(2K): correct**, under these hypotheses:
  1. the tracking inequality d⁺E/dt ≤ −kE + ‖ṙ‖ holds globally, with no restart at stage ends, zero initial error and no disturbance;
  2. all stages have common duration T and displacement ≤ D, measured in the same norm as the margin;
  3. each stage has smoothstep speed 6s(1−s)·d/T ≤ 3D/(2T).

  Numerically, 1.5·3.533569/13 = **0.407720** < 0.41 < 0.43048. The real threshold for the 0.41 margin is K > 12.928, so **K=13 is the smallest integer gain** that works for both the 0.41 and 0.43048 margins under this crude bound.
- **Sharper envelope (my addition).** The exact stagewise envelope, with carry-over e^{−Ks}D·J(K)+D·j_K(s) and the infinite-chain fixed point, gives:
  - K=12: **0.42970** (< 0.43048 but > 0.41)
  - K=13: 0.39821
  - K=6: 0.80821

  So no scalar convolution argument rescues K=6 for all times. A K=12 claim would need the exact 0.43048 reference margin, with interval-certified maxima.
- The inputs D ≤ 3.533569 and the 0.43048 margin are certificate outputs I could not rerun.

### 3.2 Flatness for fixed constraint normals (Fisher/Hessian metric)

- **Proof: correct.** The steps check out:
  - Stationarity gives Gẏ = Aᵀλ, so η = ∇ψ(y) satisfies η̇ ∈ im Aᵀ.
  - Hence Zᵀ∇ψ(y) is invariant.
  - The Jacobian [A; ZᵀG] is nonsingular: for u = Zw, wᵀZᵀGZw = 0 forces u = 0.
  - The IFT gives a local endpoint map of (b(θ), invariants), so holonomy is trivial.
  - Global path-independence holds on any convex domain where the Bregman projection exists and is unique, i.e. ψ of Legendre type.
- **Numerics.** Entropy ψ, a fixed 2×3 matrix A, nonlinear b(θ), circular loop: |Δy| = 2.6·10⁻¹² and the invariant is conserved to 10⁻¹². For the rotating normal x−θ₁−θ₂y=0, |Δy| = 0.164.
- **Caveats.**
  - The result requires zero background velocity, which the audit states.
  - The audit's "direct obstruction to identifying the application paper's slope changes with transport curvature" is slightly overstated. The theorem shows that graph curvature and transport curvature differ *in general*. It does not show that the identification fails for the application's specific lift.

### 3.3 Radial-gauge frame on finite conical stars

- **|A(x)| ≤ M|x|/2: correct.** It requires ‖F‖ to be the bilinear operator norm sup_{|u|=|v|=1}‖F(u,v)‖. The inequality itself needs **no** compactness. Compactness and an Ad-invariant norm are needed only for the next step, where ∫‖A(γ̇)‖ bounds the bi-invariant distance d_G(H,I). For a general matrix group, use ‖H−I‖ ≤ e^{½Mrℓ}−1 instead.
- **Numerics.** For an su(2) radial-gauge field built from random smooth F, max ‖A(x)‖/(M|x|/2) = 0.884 ≤ 1. The holonomy bound ½Mrℓ held in all tests.
- **Gap / necessary caveat.** The bound is ε² only when r = O(ε), i.e. for loops near the apex. For small loops away from the apex it is O(ε) (see Finding 3). Further requirements:
  - each radial segment must lie in one convex sector containing the apex;
  - F must be C⁰ up to the closure;
  - apex coherence of frame labels must hold.

  The audit states all of these.

### 3.4 Endpoint-set separation geometry

- m(a) = min_{d∈D} aᵀd with D = conv Y_R − conv Y_F: correct, since a linear functional is minimised at extreme points.
- m(a) > 0 ⟺ every reverse endpoint exceeds every forward endpoint: correct.
- max_{‖a‖≤1} m(a) = dist(0,D), with value 0 when 0 ∈ D (take a=0): correct.
- Hausdorff robustness |Δm| ≤ ‖a‖_*(ρ_F+ρ_R): correct, since m(a) = −h_{Y_R}(−a) − h_{Y_F}(a) and support functions are ‖a‖_*-Lipschitz in Hausdorff distance.
- **Numerics.** In 5 random 3-D trials, a random search over a (20,000 directions) approached dist(0,D) from below: 0.378 vs 0.386, 0.105 vs 0.114, 0 vs 0, 0.295 vs 0.298, 1.305 vs 1.305.
- **Verdict: correct.**

### 3.5 Audit issues still unaddressed in the *visible* v52 text

1. The Introduction has no explicit separation between the "final-time K≥5" and "all-times K≥13 (or other)" results, and no K is stated anywhere for the all-times claim.
2. Conjecture 1128 and Introduction l.35–37 still describe the common frame as entirely unconstructed. No restricted conical-star theorem is cited in the visible text.
3. There is no trace of the conservation-law refinement (Π_{ker S}b) or of interval-certified envelope maxima.
4. There is no explicit "graph curvature ≠ transport curvature" statement next to the application-paper scope paragraph (l.172–185).

---

## 4. Claim-by-claim review table

V = verified by me (derivation and/or computation). B = breadth pass, spot-checked. NC = not checkable from the text.

### 4.1 Preliminaries and wall theory (l.247–1335)

| Label (line) | Claim (brief) | Verdict | Note |
|---|---|---|---|
| def:optic (361), rem:optic-strict | Set coend optics; strict-feedback representatives | Correct with minor gap (B) | Strict-feedback composition is associative only up to residual isomorphism. The text later admits this (l.4399). |
| thm (429), cor (476) | Set coend optics as selected feedback maps | Correct (B/V) | The co-Yoneda normal form Map(M×C′,M′)×Map(C′,C) holds without closedness. |
| prop (530) | Finite witnesses for finite nonfood closure | Correct (B) | |
| prop (676) | Computable finite-dimensional curvature support | Correct (B) | |
| thm:2cat-gluing (812) | One-wall clutching; tangential matching invariant under sidewise gauge | Correct (V) | The normal-jump example is valid. |
| thm:stratified-holonomy (860) | Matched holonomy = smooth holonomy; reset gives H = g(q)g(p)⁻¹ | Correct (V) | Gauge identity U₋ = g(q)⁻¹U₀g(p) re-derived. |
| thm:matched-stratified-scaling (902) | Matched multi-crossing loops: H = I+O(ε²) | Correct with minor gap (V) | z must be on the wall, and arcs running inside the wall need the common trace. The proof's zero-net-tangential-displacement argument is valid. |
| prop:tangential-stokes-finite (954) | Weak Stokes; no interface term | Correct (V) | |
| thm:common-frame-multiwall (996) | ‖H−I‖ ≤ (M₁A_Σ + ½(M₀L)²e^{M₀Lε₀})ε² | Correct (V) | Dyson tail ≤ e^q−1−q ≤ q²e^q/2 checked. The cone-filling bound A_Σ ≤ RL/2 is fine. A filling that lies in a face still satisfies Stokes via the common trace (minor wording). |
| cor:multiwall-margin (1065) | Pathwise loss ≤ Mℓ+NV; endpoint loss ≤ K·C_act·C_A·ε²+NV | Correct (V) | Requires a comparison segment inside the region where ‖D_p h‖ ≤ K. |
| conj:incidence-common-frame (1128) | Descent to a common frame | Conjecture, correctly marked | Status conflicts with the v51 inputs (Finding 3). |
| thm:nonabelian-wall-coefficient (1150) | H = I − F₊A₊ − F₋A₋ + o(ε²) | Correct (V) | Lobe factorisation U₊W·W⁻¹U₋ and the Lévy-area sign checked. |
| con:matched-nonabelian-wall (1212) | H_h = I − 2h²((c₊+c₋)Z + 2[X,Y]) + O(h³) | Correct (V) | Ordered-product residuals 9.99e-3, 1.22e-3, 1.53e-4 for h = .1, .05, .025: cubic. |
| prop:nonabelian-reset-second-order (1233) | C₁, C₂ formulas | Correct (V) | Random-matrix residual/ε³ is constant (5.58, 5.60). The unmatched-cancellation example is valid. |
| prop:abelian-wall-defect (1295) | Exact curvature + defect formula | Correct (V) | Signs re-derived. |
| prop/thm 1529–1640 | Polygonal abelian transport; sequential-adjustment first-order limit; conditional adjustment–holonomy bridge; LP tangent maps | Correct / conditional (B) | The bridge theorem's neighbourhood uniformity is stated only "locally" (minor). |

### 4.2 LP, selection and metabolic-interface results (l.1640–2560)

| Label | Claim | Verdict | Note |
|---|---|---|---|
| cor 1698, prop 1727, lem 1765, thm 1785, cor 1837 | Lipschitz LP tangent bound; error budget; edge detection; generic lexicographic selector | Correct / conditional (B) | Depend on hypotheses about uniform active sets. |
| thm 1875, cor 1926, prop 1955 | Equivariant selection; exchange symmetry | Correct (B) | |
| prop 1984, 2007, cor 2040, prop 2070, 2094, 2124 | LP uniqueness test; reverse-column flat direction; L1 bridge; scaling non-identifiability; symmetry obstruction; Gaussian smoothing | Correct / conditional (B) | |
| Remark l.2209–2217 | "An injective idempotent is the identity; hence a nontrivial projection cannot be a local diffeomorphism on an invariant open neighbourhood" | **Correct with minor gap (V)** | Counterexample when the neighbourhood is disconnected: U = A⊔B, R maps A diffeomorphically onto B and is id on B. Fix: assume U connected. Then {R = id} is nonempty, open (local injectivity plus R∘R = R) and closed, so R = id. |
| Remark l.2229–2245 | MOMA counterfactual 5.27536 vs 0.38245 | NC; reading OK | "The latter" refers to depth 1, not to the smaller objective. Under that reading the numbers are consistent with "adding a bound raises the minimum". Suggest rewording. |
| prop:continuous-flux-path-v26 (2431), con (2470), prop:moving-bound-lag-v26 (2501) | Continuous positive interpolation; finite relaxation lags | Construction correct; numbers NC (B) | |

### 4.3 Fisher transport, readouts and kinetics (l.2563–3320)

| Label | Claim | Verdict | Note |
|---|---|---|---|
| prop:kkt (2579) | Fisher-minimal lift formula; Ehresmann connection | Correct (V) | |
| prop:background-relative-lift (2613) | Minimum-norm constrained lift; background change gives a projected difference | Correct (V) | |
| prop:constraint-tangent-curvature (2641) | J_y F = 0; margins depending only on c are blind | Correct (V) | Symbolically, J_y[H₁,H₂] ≡ 0. |
| rem:fisher-invisible-curvature (2671) | [H₁,H₂] = ¾∂_y at (⅓,⅓,⅓,0) | **Correct (V)** | Sympy gives (0,0,0,3/4). |
| prop:maintained-readout-v23 (2714) | Readout response = a·Df(F) + o(a) | Correct with minor gap | The reversed-loop statement needs the expansion to hold for the reversed family too. |
| prop:response-comparison-v23 (2751) | Defect ≤ 2δ_h + Lδ_T; approximate fixed point ≤ ε/(1−L_Φ) | Correct (V) | |
| prop:fisher-boundary-v23 (2798) | Relative boundary response formula and limits | Correct (V) | |
| con:fisher-readout-v23 (2830) | Bracket y(1−x−y)/(x(1−x)²); 104/225; limit 8/3; (16/3)√y | **Correct (V)** | |
| thm:kinetic-simplex-lift-v24 (2864) | Exchange network realises the lift exactly | Correct (V) | The identity Σ = v_i is re-derived. |
| con:kinetic-fisher-loop-v24 (2915) | Δh/h = 416/45·a; pathwise h ≥ 1/20 − Cℓ | Correct (V) | Exact fraction check. |
| prop:memoryless-selector-v24 (2968), prop:orientation-estimator-v24 (2995) | Memoryless selection gives no endpoint holonomy; orientation estimator | Correct (V) | |
| rem:pdi (3036) | Projected differential inclusion | Not a claim (B) | The argmin may be empty or multivalued; correctly hedged. |
| thm:smallloop (3060) | Endpoint ε²F₁₂ law plus margin accounting | Correct (V) | Endpoint only, as stated. |
| prop 3119, cor 3146, prop 3175, 3202, 3253 | Finite-loop pathwise bound; prospective certificate; erosion; two-orientation; min of margins | Correct (B) | Depend on Def. kv. |
| prop:sqrt (3317) | Fisher square-root embedding | Correct | Standard. |
| defs 3362–3561, prop 3466, 3745 | FBA/closure screen definitions; static necessity / kinetic sufficiency; capture | Correct but near-tautological (B) | Some undefined terms ("productive SCC"). |

### 4.4 Noether, model checks, composition and contraction (l.3849–5800)

| Label | Claim | Verdict | Note |
|---|---|---|---|
| prop:noether (3873) | Hessian isometry + invariant potential ⇒ conserved g(q̇,ξ) | Correct (V) | Standard Noether. |
| cor:affine-bregman (3920) | Equivalence of (i)–(iii) | Correct (V) | D_{φ∘g} − D_φ = D_ψ re-derived. |
| rem:nonlinear-hessian-symmetry (3948) | d/dt D = π√2/4 − 1 | **Correct (V)** | Numeric 0.1107207346 vs 0.1107207345. |
| prop:noether-precondition (3966) | Precondition checklist | Correct; minor | Completeness of ξ is in the proof, not in the statement. |
| prop 4126, 4146, 4189 | Distribution-free and prefix-risk bounds | Correct (B) | |
| con:seven (4237) | Seven-domain optic interfaces | **Proposal only** | No typed maps. Analogy, as labelled. |
| thm:composition (4356) | Typed endo-optic composite | Correct with minor gap (V) | The hypothesis says "cartesian monoidal" but the proof invokes "finite limits". Associativity holds strictly on coend classes, only up to residual isomorphism on representatives. |
| cor:unification (4412) | Banach fixed point of a selected realisation | Correct (trivial) | No semantic content. Correctly hedged. |
| prop:sufficient (4428) | Fixed points of T_reg | Correct (V) | T_reg maps X to X automatically by convexity. The breadth-pass complaint was wrong. |
| prop 4529, 4559 | Lipschitz bound; projection-induced displacement | Correct (B) | |
| thm:zeno-contraction (4617) | μ = (1−p)/((1−p)+pk/2ⁿ); unique fixed point P/k | Correct (V) | Affine map with constant denominator. |
| prop 4676, thm 4711, prop 4765 | Time scaling; feedback postselection and Zeno stability; normalisation | Correct (B) | |
| thm:explicit-feedback-zeno (4795) | Contracting feedback target; Zeno flow limit | Correct with minor gap (B, checked) | The flow is used before it is constructed on D_P. Fix: define it as the uniform limit of the iterates, or extend σ Lipschitz. |
| thm 4959, prop 5015, 5053 | Measurement bridge; descent through readout; multi-branch IFS | Correct / conditional (B) | |
| thm:contraction-conservation-obstruction (5085), prop 5110, 5144, thm 5175 | Contraction vs conserved quantities; charge-sector repair | Correct; minor (B) | Φ_t must be defined on the image of h. |
| thm 5288 – prop 5729 | BA sector updates; Fisher geometry of BA priors; compatibility cost | Correct (B; 5556 by V) | The sectional-curvature wording at 5576 is correct as written. |

### 4.5 Synthetic checks, envelopes, RAF and higher structure (l.5780–9580)

| Label | Claim | Verdict | Note |
|---|---|---|---|
| result:claimF (5807), tab:n4, rem:stress | Simulation verdicts | NC | Archived scripts and seeds. |
| prop:so3-coordinate-realization (5871) | F components; exact plane holonomies | Correct (V) | F_yz re-derived. "Coordinate plane" means x=0, y=0 or z=0. On translated xz- or yz-planes the pulled-back form mixes generators, so state this explicitly. |
| lem:comm (5904) | Commutator ≈ α₁α₂ε_ijk l_k | Correct (V) | |
| prop:exact-so3-comm (5949) | ‖[R₁,R₂]‖_F = 4√2·√(t(1−t)) | **Correct (V)** | Max error 7e-15 over 2000 random cases. |
| prop 6116, 6144 | Correction-order dependence; n=4 Euler product | Correct (B) | Derivative not displayed. |
| lem:ito-expand (6290), thm:levy-3half (6320) | Var G = 5/4, Var X₂ = ¼; Var H = 5νa³/4 + ν²a²/4; crossover a = ν/5 | **Correct (V)** | Stochastic-Fubini integrands re-derived. Monte Carlo Var H = 0.02164 vs theory 0.0225 (≈2 SE, discretisation). |
| prop:brownian-chord-closure (6342) | Chord closure changes the variance law | Correct (B) | |
| def 6433, prop 6454, 6489, 6537, 6589 | Lindbladian gaps; Zeno survival; repeated-projection loss; Holevo; Claim G | Correct (analytic parts, B); fits NC | |
| prop 6689, 6764, 6807 | Contraction-rate bound; base control; dimensional sweep | Arithmetic correct; invariance and fits NC (B) | |
| def 6906, prop 6921, lem 6967, thm 6995 | Smooth rate–distortion surrogate; soft-min bounds; finite-code envelope | Correct (B) | |
| conj:alg-envelope (6942) | Algorithmic envelope bridge | Conjecture, marked | Too vague to falsify ("non-vacuous" is undefined). |
| prop:bregman-envelope-obstruction (7040), prop 7100, cor 7143 | Obstructions; geometric phase | Correct; minor (B) | State D^V r(x₀)F ≠ 0 explicitly. |
| con:invlim (7215) | RAF union as filtered colimit | Correct but trivial | The colimit of a finite poset is its top element. The optic lift is not constructed (admitted). |
| prop:invlim (7266) | Union of RAFs is a RAF; two routes to V ≥ ε | Correct (V) | Route (i) is tautological. |
| thm:filtered-colimits-optic (7352), prop 7403, 7438, cor 7482, thm 7503 | Adapter-presented colimits; no coequalizer; no filtered colimit; CCC generalisation | Correct (B) | The CCC normal form is only sketched. |
| result 7619 | \|M\|=13 enumeration | NC | Script; independently reported 16 nodes / 21 covers for the 11-reaction network. |
| thm:maxraf-terminal (7743) + Appendix | ν D = R_max; terminal coalgebra; ≤\|U\| steps; polynomial | **Correct (V)** | The Tarski step is redundant: D is deflationary, so post-fixed points are fixed points. |
| thm:raf-coreflection (7769) | P is right adjoint to the inclusion; D need not be idempotent | **Correct (V)** | Counterexample checked: D(U) = {r₁,r₂}, D² = {r₁}. |
| Remark 7800 | {r₁,r₂} with food {a} is a RAF; neither singleton is | **Correct (V)** | The breadth-pass "ERROR" was wrong: both reactants are food, and each catalyst is produced by the other reaction. |
| thm 7809 – 8428 | RAF–quantum exact interface; basin contraction; Dobrushin; mixing time; restart repair; functor and obstructions | Correct (B) | Trace distance = ½‖·‖₁ is implicit. Scripts NC. |
| def:hott-optic (8509), conj:hott-composition (8519) | Higher feedback data; conjecture | Correctly marked | |
| thm:finite-higher-feedback (8541) | Simplicial category of residual groupoids | Correct (V) | Strict model plus homotopy-coherent nerve is legitimate. S₂ example valid. |
| thm:finite-higher-feedback-comparison (8591) | Functor to Set optics; π₀-surjective, not an equivalence | Correct (V) | |
| thm:monoidal-homotopy-optics (8626) | Optic ∞-category over any small monoidal ∞-category | **Significant gap (V)** | See Finding 4. |
| thm:higher-cartesian-coend-normal (8715) | Higher co-Yoneda normal form | Equivalence correct; assembly is a significant gap | |
| thm:general-selected-higher-feedback (8783), prop 8951, thm:global-feedback-cech-descent (8995) | Selected higher feedback; Čech quotient | Significant gap in coherence (B) | Algebra at representative level is fine. The descent assumes an algebra-map presentation. |
| thm 9104, prop 9141, 9166, thm 9225, cor 9271, prop 9323 | Section action; fixed-point type; seven-map model; RAF–quantum equivariant deformation; null-homotopic update | Correct / conditional (B) | The seven-adapter part is NC. |
| def 9407, thm:convex-recovery-paths (9435), prop 9504 | Recovery-path space contractible in convex model; averaging | Correct (B) | |

### 4.6 Operational benchmarks and certificate sections (l.9580–12181)

| Label | Claim | Verdict | Note |
|---|---|---|---|
| thm:projected-bridge (9609) | Existence/uniqueness; Euler error (4M²h + L²M²h²)(e^{(2L+1)t}−1)/(2L+1); penalty error | **Correct (V)** | Only one cross term survives, since x_h(t) ∈ C and so ⟨x_h−x, ν⟩ ≤ 0. The constants follow even with the stated 2M bound. The breadth-pass "gap" was wrong. The bound is quantitatively vacuous for large L·T, but is not used to claim convergence. |
| prop 9669 | Natural residual and error bound | Correct (B) | The counterexample f = −x³ is valid. |
| prop 9803 | Lower-face positivity / Euler bound | Correct; minor | State local Lipschitz continuity. |
| prop 10013, def 10055 | No RAF-count-only channel-gap bound; homology screen | Correct (B) | |
| Network battery tables (9884–10007) | Historical flags | NC | The flag definition is not given in the visible text (e.g. g recovers to 164.2 but is flagged "no"). |
| result:keio-e12 (10162) | Calibration of κ^flux vs in-silico essentiality | Arithmetic correct (V); NC pipeline; partly circular | F₁ = 132/170 = 0.7765 (reported 0.777). |
| result:keio-e15 (10186) | Direct Keio comparison | Arithmetic correct (V); NC; minor gap | 1212 − 1206 = 6 'u' calls dropped. The Table 6 strata (84 + 35 = 119) do not account for all 130 E genes; say where the other 11 go (presumably no PEC call). At its default threshold the held-out classifier predicts almost everything essential (specificity 0.180), so it is close to a null classifier. |
| result:keio-e16 (10217), rem:keio-medium, result 10260 | Cross-rebuild flip; medium correction | NC | "Zero label changes" after closing unlimited trehalose (−337 uptake) is surprising and worth an explicit diff in the deposit. |
| results 10401–10777, remarks | O₂, N, P, Fe, ATPM axes | NC; wording gap | See Finding 5. Phosphate reductions 47/74/89% are relative to the 0.982 wild-type optimum, and 0.948 is the phosphate *uptake*, so this is consistent. Clarify the wording. |
| prop 10460 | Certificate for a relative-growth label | Correct (B) | |
| prop 10950 | One-score logistic AUC is a ranking statistic | Correct | |
| prop 11052 | Generic exact linear tie-break unique on a bounded face | Correct | Almost-sure uniqueness. The "necessary" wording at l.11109 is an overclaim. |
| def 11292, prop 11317 | Tolerance-adjudicated labels; interval propagation | Correct (B) | |
| props 11369–11683 | E14 structural comparison; producer deletion; shared optimiser | Data audits stated as propositions; NC | |
| prop:tangent-sequential-v27 (11760) | Exact set-valued tangent scaling of sequential L1 adjustments | **Correct (V)** | The R_j = 2R_{j−1} + ‖w_j‖ bound, inactive-row slack and argmin-set equality all re-derived. |
| prop:projection-first-order-v27 (11851) | (ε,0) vs (ε,ε/2) | Correct (V) | Numerically reproduced. |
| prop:finite-tangent-lift-v28 (11933), prop 12036 | Lift when slacks allow; convex outer relaxation | Correct (B) | |
| All v33–v52 certificate results | Global sign, tolerance classes, K≥5 tracking, all-times | **NC — absent** | Finding 1. |

---

## 5. Detailed notes on selected items

### 5.1 Wall theory (l.795–1335)

The matched/reset dichotomy is proved correctly.

In `thm:matched-stratified-scaling`, the key step is: "every arc begins and ends on x_d = 0, so constant-coefficient integrals see only tangential displacement, whose sum is zero". It is valid because the tangential parts of Ã₊(z) and Ã₋(z) coincide after the frame change Ã₋ = gA₋g⁻¹ − dg·g⁻¹.

Two small implicit assumptions should be stated:
1. z lies on the wall, so that both one-sided constants are defined.
2. Arcs lying inside the wall use the common trace.

`thm:common-frame-multiwall` is a clean Dyson-series estimate. Its constant is frame-dependent, as the following remark admits. This is exactly what the audit's radial-gauge construction is meant to repair, by replacing dA with F.

### 5.2 Fisher/kinetic spine

All the explicit numbers were reproduced exactly: 3/4, 104/225, 416/45, 8/3 and 16y(3−4y)/9.

The kinetic theorem's identity Σ_{j≠i}[(Mp_i+v_i)p_j − (Mp_j+v_j)p_i] = v_i uses Σp = 1 and Σv = 0, and is correct. Its realisation is engineered: the rates depend on the control velocity. The text says so.

### 5.3 Higher categories (Finding 4)

At representative level, the proofs show:
- composition is dinatural in each residual variable;
- the associator gives a comparison between parenthesisations.

An ∞-category needs more: a coherent system of higher homotopies for all n-fold composites, compatible with the coend identifications. "Because ⊗ and α are part of the monoidal ∞-category data" does not construct them.

The finite case, `thm:finite-higher-feedback`, avoids the problem by working in a strict simplicial category. The general theorem should do the same (rigidification), use a recognised construction of optics as an enriched ∞-category, or be downgraded.

### 5.4 Breadth-pass alarms rejected after re-checking

These are recorded so the author does not chase them:
- **Remark 7800 "RAF error".** False. {r₁,r₂} is a RAF.
- **Projected-bridge "constant 8M²h".** False. Only one cross term is nonzero.
- **prop:sufficient "missing self-map check".** False. Convexity gives it.
- **Phosphate "baseline mismatch".** Resolved by reading 0.948 as an uptake.
- **MOMA ordering "contradiction".** False. "The latter" refers to depth 1.
- **Engine bracket [+0.475,+0.943] vs +0.944.** Not a contradiction. The bracket is a two-stage spread, while +0.944 is the reading under a different (third-stage) rule.
- **BA-prior sectional-curvature wording.** Correct as written.

---

## 6. Computations actually run

All scripts are in the Cell workspace (`checks/`).

1. **`checks/audit_numerics.py`**
   - j_K(s) by quadrature, closed form and ODE, for K = 5, 6, 13, with max_s j_K.
   - The 3D/(2K) bound and integer thresholds.
   - Exact stage and infinite-chain envelopes for K = 5…13.
   - Fixed-normal flatness ODE holonomy (fixed A vs rotating normal).
   - Radial-gauge su(2) bound ratio and holonomy vs ½Mrℓ for three loops.
   - Endpoint-separation dist(0,D) vs max_a m(a) in 5 random trials.
2. **`checks/core_checks.py`**
   - Sympy bracket [H₁,H₂] for the Fisher constrained lift (3/4; J_y·F ≡ 0).
   - Ordered-product check of `con:matched-nonabelian-wall` (cubic residual).
   - Random-matrix check of the reset coefficients C₁, C₂.
3. **`checks/more_checks.py`**
   - Exact SO(3) commutator formula (2000 cases).
   - Monte Carlo of the Brownian open-path area, mean and variance (4000 paths × 2000 steps).
   - E12/E15 confusion-matrix statistics and lifts, plus phosphate percentages.
   - Exact fractions 104/225 and 416/45.
   - Numeric derivative for `rem:nonlinear-hessian-symmetry`.
   - Euclidean projection order example.
4. **Structural scans.** `\input` inventory, label/ref cross-check (45 dangling refs), duplicate labels (none), claim-environment inventory.
5. **Hand derivations** (no code): gauge transport identity, Lévy-area sign, Stokes split for the abelian wall defect, kinetic exchange identity, Fisher boundary derivative, stochastic-Fubini integrands, Euler/penalty Grönwall constants, tangent-history argmin equality, RAF coalgebra and coreflection, co-Yoneda normal forms, Zeno μ.
6. **Breadth-pass referee notes** for all 27 chunks are in `data/breadth_pass/` (driver: `checks/chunk_review.py`). Only findings re-verified above are asserted in this report.

## 7. What could not be reviewed

- **All content of the 27 `\input` files.** They are not in the supplied text. This includes the v33–v52 metabolic certificate chain, the all-times viability bridge, fixed-normal flatness, the conical-star and Whitney common-frame sections, order-observable geometry, semantic realisation and identification, the pedagogical guide, the cross-domain red flags, the RAF channel bridge, and the condition-dependent evidence. To complete the review, supply these `.tex` files or a flattened manuscript.
- **Everything resting on external artefacts.** This covers rational certificate checkers, archived CSVs, simulation seeds, solver runs (iJO1366/iML1515, Keio matching), interval-arithmetic certificates, and the `illustrative_supplement.pdf`. These were taken as stated and marked NC.
- **Definition `def:kv` details** used by several §3 propositions were read only through the breadth pass. Long empirical remarks in l.10260–11350 were reviewed at the level of arithmetic and logical scope only.
