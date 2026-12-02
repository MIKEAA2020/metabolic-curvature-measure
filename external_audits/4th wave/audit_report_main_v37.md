# Audit Report — `main v37.txt` (mathematical content and proofs)

**Scope.** LaTeX/formatting ignored per instruction. Multi-pass audit: (1) full read of all 3,199 lines; (2) independent numerical verification (exact rational arithmetic + floating point, ~15 scripts in workspace); (3) line-by-line proof tracing of every proposition/theorem in the measure-theory core and the appendix bridge; (4) statistics re-derivation (~60 checks); (5) internal-consistency pass (counts, BH families, cross-references).

**Verdict in one line.** The mathematical core is essentially error-free under independent verification; three minor issues found (D1–D3 below), none affecting any headline conclusion. The paper's scoping caveats are honest and, in several places, unusually rigorous about what is *not* claimed.

---

## 1. Verified correct — core measure-theory framework (§`sec:measure`)

| Item | Location | Verification |
|---|---|---|
| `def:mu` atom structure `A_F = [∇f]_F ⊗ n_F·|F|` | ~L124 | Consistent throughout; scalar case symmetric (`a n nᵀ`); `rem:conventions` mass conventions (entrywise 1-norm) applied consistently in all later numerics |
| Rank-one jump `K₊−K₋ = a nᵀ` for continuous CPA | ~L236 | Classical fact, correctly applied; path-slope jump `a_r(nᵀτ)` follows |
| `prop:pathdecomp` symmetric split | ~L218 | Identity `K₊τ₊−K₋τ₋ = ½(K₊−K₋)(τ₊+τ₋) + ½(K₊+K₋)(τ₊−τ₋)` verified by expansion; pure-crossing/pure-corner special cases correct; attribution-convention caveat honest |
| Off-grid second-difference weights `αJ` / `(1−α)J` | ~L285 | Re-derived: kink at relative position α within `[t_j,t_{j+1}]` ⇒ `D_j/h = αJ`, within `[t_{j-1},t_j]` ⇒ `(1−α)J`, sum `= |J|`; on-grid kink ⇒ exactly one stencil `= J`. Correct |
| `prop:twolayer(i)` | ~L370 | Convex density `(∂ₙf) n⊗n ⪰ 0` ✓; tube masses `O(ε)` (codim-2 face) and `O(ε^{p−1})` (vertex) re-derived ✓ |
| `prop:twolayer(ii)` / `prop:maatom` | ~L376, ~L558 | Atom `= ½|det(j₁,j₂)| = |conv{nᵢ}| = ½|j₁||j₂|sin∠` verified algebraically; product overestimates by `2/sin∠ ≥ 2`, equality iff orthogonal ✓; simplex-fan `|det J|/p!` verified numerically to 4.0e-16 (p=2), 8.3e-17 (p=3) over 300 random fans; det = shoelace fan area to 1.8e-15; min ratio 2.0000 ✓. Canonical fan atom 0.5 ✓. (Their median 3.296 vs my 2.307 under uniform-angle sampling = different angle distributions, **not** a defect) |
| `prop:dualface` | ~L390 | Reflection-area identity `L^p(−A) = L^p(A)` ✓; affine dual-gradient map structure plausible. Full LP certificate not re-derived (implementation-deposited) |
| `prop:lexpwa` | ~L435 | Induction + multiparametric-LP chamber theorem ✓; genericity `wᵀd≠0` ⇒ uniqueness ✓; gluing condition ✓. **Honest withdrawal** of the previous coordinate-pinning proof stated explicitly; probabilistic-genericity caveat (random seeds not certified outside audited domain) is correct |
| Boundary-matching counterexample | ~L469 | Re-derived: `x*(θ)=0` for θ≤0, `1` for θ>0 — uniqueness + finite piecewise affinity do **not** imply continuity ✓ |
| Three-chamber worked example | ~L605 | All three chamber formulas, continuity, slope jumps, atomic masses (`−δ_c`; `δ_c−δ_{c+d}`; `−δ_{c+d}`), `D²Φ = (b−a)δ_c − bδ_{c+d}`, and both coupling-identity arithmetic checks verified by hand-recomputation ✓ |
| Degenerate `a=b` case | ~L672 | `Φ(θ) = a·min(θ,c+d)` ✓ (kink only at `c+d`); wall objective-invisible (`a(−1)+a(+1)=0`) ✓; tie-break claims ✓ (v₁-preferring keeps kink at θ=c; v₂-preferring moves flux kink to θ=d, second wall unchanged at c+d); v₂ carries 2× ambient mass of v₁ ✓ |
| `thm:coupling` | ~L498 | Linearity of distributional differentiation ✓; `|ΔΦ′| ≤ ‖c‖_∞‖Δv′‖₁` (Hölder) ✓; visibility criterion correctly stated as algebraic-only, no overclaim about event classification ✓ |
| `prop:semiconvex` | ~L533 | "CPA semiconvex iff convex" **correct**: a negative crease density cannot be canceled by any `C|x|²` term (singular vs absolutely continuous measures are mutually singular). Eigenvalues `{0,√2}` (diagonal crease of max) and `{−1,0}` (cap crease) re-derived ✓; OR-breaks/AND-retains concavity ✓; λh_max=0.500 ↔ h_max=1/(2λ) internally consistent |
| `prop:alex` | ~L342 | Dual infimum over θ-independent feasible set ⇒ concave/CPA/continuous ✓; tie-break invariance of value layer ✓; single-gene/exchange/AND-only retain concavity ✓ |
| `prop:dichotomy` | ~L2450 | `O(ε^p)` (C²) vs `O(ε^{p−1})` (CPA) ✓; honest Θ(ε)-only-with-creases caveat ✓ |

## 2. Verified correct — appendix bridge (`thm:Bprime`, `prop:seclaw`, TV counterexample)

| Item | Verification |
|---|---|
| `Bprime(i)` atoms/support; no lower-strata atoms | Proof traced: codim-stratum tube mass `O(ε^{p−1}) → 0` ✓ |
| `Bprime(ii)` weak convergence | Interpolation bound `½h²|u|_{C²}` re-derived via barycentric argument (barycenter identity kills linear terms) ✓. **One expository gap** (see D3): the KR flat-norm extension uses a Lipschitz ε-net while the established convergence covers only `C_c^∞` tests — fixable in one line, result correct. Citing (iii)'s mass bound in (ii) is **not circular** (independent interpolation estimate) |
| `Bprime(iii)` TV bounds | Uniform bound `‖μ_h‖_TV ≤ C|u|_{C²}|Ω|` re-derived (gradient bound `Ch|u|_{C²}` via `Σ∇λ_i=0`, `Σ(z_i−x)∇λ_iᵀ=I`; jump `≤2Ch|u|`; facet area `≤Ch^{p−1}`; count `≤C|Ω|h^{−p}`) ✓; liminf via entrywise lower semicontinuity ✓; one-signed 1D telescoping `‖μ_h‖_TV = u′_h(b)−u′_h(a) → u′(b)−u′(a)` ✓ (numerically: 1.91622 → 1.91828 at n=1000) |
| TV counterexample exact ratios | **Confirmed to 6 decimals by independent facet enumeration**: u=xy discrete TV = 5.750000 = (3−1/8)·2 and 5.968750 = (3−1/64)·2; q2 = 12.750000 = (1.4−1/8)·10 and 13.843750 = (1.4−1/64)·10. Paper's n=128 values 2.9922 / 1.3922 ✓. Per-cell atoms `A_diag = bh²·11ᵀ`, `A_vert = (a−b)h²·eₓ⊗eₓ`, `A_horiz = (c−b)h²·e_y⊗e_y`, sum `= h²H` **exactly** — re-derived by direct facet-jump computation (anti-diagonal split) and confirmed in exact rational arithmetic for 4 quadratics × 4 cells (`audit_v37_mesh2.py`). Entrywise per-cell TV `|a−b|+|c−b|+4|b|` vs target `|a|+|c|+2|b|` ✓ |
| `Bprime(iv)` L¹ reconstruction | Proof traced and correct: quadratic exactness (linearity + affine-killing + homogeneity ⇒ `S_C(q)=|C|D²q`), third-order remainder `Ch^{p+1}` per cell, `‖ρ_h−D²u‖₁ ≤ 2Ch|Ω||u|_{C³}` ⇒ O(h) rate, `|‖ρ_h‖₁−‖μ‖_TV| → 0` ✓. The key ingredient is exactly my exact-rational verification. Unstructured-complex caveat (dual-diamond pairing required) honest and correct |
| `Bprime(v)` resolution window | Constants re-derived: `‖D²φ_σ‖₁ = σ^{−2}‖D²φ‖₁` ✓; first-moment bound `|K|σM₃∫|z|φ` ✓; relative form `C[(h/σ)² + σ/L_var]` ✓; degenerate cases (M₂=0 or M₃=0) covered by the absolute estimate without taking the ratio ✓; fixed-h σ→0 limit is μ_h (facet measure), not the smooth density ✓ |
| `prop:seclaw` density | **Confirmed end-to-end numerically.** `defect(v)/h² → det D²u/(1+|∇u|²)^{3/2}` with O(h²) convergence (error ÷4 per doubling: 2.35e-4 → 5.9e-5 → 1.5e-5) for u = x²+y², xy, 2sin x sin y, Re z³ = x³−3xy² (harmonic but non-degenerate away from origin) at multiple points; truly degenerate example u = x²+(y−0.5)³ (det H = 12(y−0.5)): defect/h² = **exactly 0** at degenerate vertices (exact antisymmetric cancellation), ball masses converge to continuum 0 (diff −2.7e-4 → −1.7e-5 as h→0); rank-one u = exp(x+y)/3 (det H = 0): defect exactly 0 = density 0 ✓ |
| Sec-law algebra | `det D²u/(1+|∇u|²)^{3/2} = K·√(1+|∇u|²)` with `K = det D²u/(1+|∇u|²)²` ✓; `sec(tilt) = √(1+|∇u|²)` since cos(tilt)=1/√(1+|∇u|²) ✓; intrinsic-vs-projected curvature distinction correct; Gauss-map Jacobian identity re-derived |
| Fan/defect geometry | Crease eigenvalues `{0,√2}` / `{−1,0}` ✓; canonical fan area 0.5 ✓; `2/sin∠` law to 1.03e-12 over 400 fans, min ratio 2.0000 ✓; ∫₀¹√(x(1−x))dx = 0.392699 = π/8 ✓; d_BL = W₁ on unit-diameter domain ✓; C=2.49 ⇒ 6.34 decades and 2.49·E|N| = 1.987 ∈ [1.6, 2.1] ✓ |

**Retraction note.** Earlier in this audit I flagged apparent sec-law failures at degenerate points and for exp(x+y)/3. Both were **bugs in my own test formulas** (wrong Hessian determinants: Re z³ has det D²u = −36(x²+y²) ≠ 0 away from the origin; exp(x+y)/3 has a rank-one Hessian with det = 0, not e^{2(x+y)}/9). With corrected densities the paper's statements pass every test, including exactly at degenerate sets. No defect.

## 3. Verified correct — statistics and empirical accounting

- **Fisher regulon enrichment**: all 11 one-sided p-values reproduce exactly from 2×2 tables `[[top, K−top],[110−top, (424−110)−(K−top)]]`; folds ✓. BH over the declared m=31 family: **all 11 q-values match** (m=11 would not — the paper's m=31 is correct).
- **Primary association**: r=0.395, n=424 → p=2.558e-17 ≈ 2.58e-17 ✓; partial r=0.269 → 1.91e-8 ≈ 1.78e-8 ✓; Spearman ρ=0.442, n=66 → 2.03e-4 ≈ 2.05e-4 ✓; binomial P(X≥59|66,½)=2.383e-11 ✓.
- **All BH families internally consistent**: m=3 M3D diagnostics {2.58e-17, 1.78e-8, 1.31e-7} → q {7.74e-17≈7.75e-17, 2.67e-8≈2.68e-8, 1.31e-7} ✓; m=3 order tests {2.38e-11, 2.05e-4, 0.3755} → q {7.14e-11≈7.15e-11, 3.075e-4≈3.08e-4, 0.3755} ✓; m=4 branch cutoffs {0.0015→0.0060=4·p, 0.0174→0.0232=(4/3)·p} ✓.
- **Counts and accounting**: 433 = 424 + 9 zero-score genes ✓; 110/424 top-quartile ✓; 13 M1 records = 12 iML1515 + 1 iJO1366 (Table S1 matches: 10 runs at 1.000000, eno 0.934488 = lower end of "93.4–100.0%", aceA 0 events, iJO 0.009954 with 2 events) ✓; 2 nutrient sweeps + 10 titrations = 12 ✓; wall table top-10 sums 44.9%, top-20 = 59.7% ✓; reaction-class shares sum to exactly 100.0% (12.4+32.7+54.9; 3.9+20.7+75.4) ✓; 50/2712 = 1.84% ≈ 1.8% ✓; 101.3/770 ≈ 13% ✓; eno off-event rows 92–110 = 19 ✓, residual 1.336379−1.336375 = 4e-6 ✓; 16-triangle certificate face/vertex counts ✓; R² ladder (0.518→0.556→0.570; growth-loss 0.559; 10-bin max-flux control ΔR²=1e-6, CI [−0.288,0.280], p=0.98) internally consistent ✓; VIF≈38 ✓; CIs contain point estimates ✓.
- **Reproducibility**: the 372-check suite is explicitly disclosed as **not run** against a frozen v37 snapshot — honest.
- **Cross-references**: every checked label defined exactly once, no duplicates, no dangling refs.

## 4. Defects and issues found

### D1 — Minor numerical-reporting inconsistency: overlap/order Spearman triple (L981)
Reported: ρ = 0.07, p = 0.3755, BH q = 0.3755, for "active-set footprint overlap vs order asymmetry" in the same analysis family as the curvature test ("did not show **the same** association"), whose sample is the **66** non-degenerate closed loops.
- ρ=0.07 at n=66 ⇒ two-sided p ≈ **0.577** (t-approximation; permutation p ≈ 0.57–0.58; one-sided 0.288). No standard Spearman variant yields 0.3755 from (0.07, 66).
- p=0.3755 requires ρ ≈ 0.111 at n=66, or n ≈ 162 at ρ=0.07 — and **no other sample size appears anywhere in the paper** for this test.
- The q-value is consistent with the reported p (m=3, rank 3), so the defect is isolated to the raw p (or ρ, or n).
- Impact: none on conclusions (null result, explicitly exploratory, unused downstream). **Fix**: state the test's sample size, or correct ρ/p.

### D2 — Minor, suspect supplementary range claim: "generic smooth maps 3.6–4.4" (rem:tvcounter ~L2414; Bprime(iii) proof ~L2960)
Under the paper's **own verified convention** (entrywise-1-norm facet atoms — confirmed by the exact ratios 3−1/n, 1.4−1/n and the n=128 values 2.9922/1.3922, all of which I reproduced to 6 decimals), the per-cell ratio for quadratic cells,
`(|a−b| + |c−b| + 4|b|) / (|a| + |c| + 2|b|)`, is **bounded by 3** (max only at a=c=0, the pure cross term), and for smooth u the fine-mesh ratio converges to this per-cell bound. I tested 14 smooth maps (random and adversarial: cross-term-dominated, cubic, oscillatory `sin(4πx)sin(4πy)`, exp, tanh) at n = 4–16: **maximum observed ratio ≈ 1.77**; nothing approaches 3.6, let alone 4.4.
- The deposited probes are not specified in enough detail to re-run, so I cannot declare this a confirmed error — but the range **exceeds the structural bound** of the convention the paper itself verifies. The main TV-failure claims do not depend on it.
- **Fix**: specify the probe maps/mesh/convention behind 3.6–4.4, or correct the range.

### D3 — Very minor expository gap in written proof: Bprime(ii) KR flat norm (~L2930)
The proof extends weak convergence to the flat norm via a uniform ε-net of `{Lip ≤ 1, ‖·‖∞ ≤ 1}` and says convergence holds against net elements "by the first part of this item" — but that part establishes convergence only for `C_c^∞` tests, while net elements are merely Lipschitz. The **result is correct** and the fix is one line (mollify net elements; control the remainder by (iii)'s uniform mass bound, which is an independent estimate — so the (ii)→(iii) citation is **not circular**). Classification: exposition, not a theorem defect.

## 5. Honest caveats counted as strengths (not errors)

The paper repeatedly scopes claims precisely where an overreach would be natural: `thm:coupling` visibility is algebraic-only and explicitly does not classify events; `prop:dichotomy` states the Θ(ε) lower bound holds only with creases crossing every small ball; `ass:lex` is conditional outside the audited domain 𝒟; `Bprime(iv)` proves only the structured case and names the dual-diamond pairing required generally; `Bprime(v)` covers degenerate cases without the L_var ratio; `rem:tvcounter`(iii) separates fixed-complex defects from refinement limits; the previous coordinate-pinning proof is explicitly withdrawn with the reason; the reproducibility suite is disclosed as not run; and the empirical sections repeatedly state "not held-out predictive validation", "same-model, in-sample sensitivities", and "the data do not establish information beyond a flexible flux-level ranking". Implementation-deposited numerics that cannot be re-derived from the text alone (13 sec-law probes, crossover ε*/σ range, mass-stability 288.7689230, AUC/Mann–Whitney values, coupling-identity errors 1.1e-13/2.0e-13) are noted as unverifiable but internally plausible and consistently reported.

## 6. Bottom line

- **0 critical defects**, **0 substantive mathematical errors** found in the theory or proofs.
- **3 minor issues**: D1 (inconsistent p/ρ/n triple, no impact on conclusions), D2 (supplementary TV range claim exceeding the structural bound of the paper's own convention; probes unspecified), D3 (one-line expository gap in the flat-norm proof).
- Everything independently re-computable that I tested — exact TV ratios, atom formulas, patch sums in rational arithmetic, the sec law including at degenerate sets, fan/simplex-fan volumes, the 2/sin law, all Fisher/BH/binomial/Spearman p-values, all BH family arithmetic, and the full empirical count accounting — **reproduces**.
- Workspace artifacts: `audit_v37_stats2.py`, `audit_v37_stats3.py`, `audit_v37_bh31.py`, `audit_v37_mesh2.py` (exact-rational), `audit_v37_seclaw3.py`, `audit_v37_seclaw4.py`, `audit_v37_seclaw5.py` (corrected sec-law tests), `audit_v37_tv_generic.py`, `audit_v37_tv_coarse.py`, `audit_v37_tv_adv.py` (facet-level TV verification). (`audit_v37_mesh.py`, `audit_v37_seclaw.py`, `audit_v37_seclaw2.py` superseded — vertex-identification and density bugs; do not rerun.)
