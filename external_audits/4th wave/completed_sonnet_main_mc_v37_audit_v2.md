# Completed audit v2: Sonnet main-paper v37 (with independent checks)

**Source audited:** `arena agent main workspace/audit_package/journal_manuscript_v37_audit_implemented.tex` on branch
`arena/c19b87ca-metabolic-curvature-measure` (current commit `c273c10` after rebase/push).
**Audit reviewed:** `external_audits/4th wave/sonnet main mc v37 audit.txt` (77 lines).
**Status:** completed audit v2 with repairs and independent exact/numerical checks; prior audit and v1 report preserved. New file only.

---

## Bottom line

The Sonnet audit is largely correct and its substantive findings are valid. The most important repairs are:

1. **Boundary matching is not an independent hypothesis** within the paper’s own fixed-matrix lexicographic class; Hoffman’s lemma makes it follow from all-parameter uniqueness.
2. **The genericity condition should be projected onto the flux variables** `v`, because the split variables `(f,r)` have harmless slack directions with `d_v=0`.
3. **Theorem B’(iv)’s scalar quadratic-exactness claim is too broad**; it holds for the verified right-triangle pattern, but in general the cell operator is a linear map on symmetric matrices, not necessarily a scalar multiple of the identity.
4. **`prop:alex`’s “optimum at a vertex” statement needs a quotient by `ker S^T`** because dependent stoichiometric rows create a lineality space in the dual.
5. **`prop:seclaw` is planar (p = 2) despite appearing in the general-p bridge;** the stated spherical-Jacobian formula needs the `p = 2` restriction or a general-p replacement.
6. **The mollifier theorem should require `φ ∈ C_c^2`**, not merely compactly supported unit mass.
7. **The Glivenko–Cantelli constant for mean W1 is missing `√(2/π)`**; the source constant `∫√{F(1−F)} dx` must be multiplied by `√(2/π)` for the stated normalization.

None of these invalidate the paper’s central conditional framing: the value layer, flux layer, and empirical score are kept separate, and all global measure claims are scoped to the certified domain `D` and explicit regularity hypotheses.

---

## Finding-by-finding evaluation

### 1. Boundary matching follows from uniqueness — valid and important

**Source:** `prop:lexpwa` (lines 750–782), `ass:lex` (lines 796–811), technical proof (lines 3421–3461).

The audit is right: within `prop:lexpwa`’s class—fixed matrix `M`, right-hand side affine/Lipschitz in `θ`, nonempty compact fibers—Hoffman’s lemma gives
\[
d_H(P(q),P(q'))\le \kappa\|q-q'\|
\]
whenever both polyhedra are nonempty. Inducting over stages makes each value function and cutoff Lipschitz; at the final singleton face, Hausdorff distance equals the Euclidean distance between selected points. Hence uniqueness plus the fixed objective class implies Lipschitz continuity and boundary matching automatically.

**Steelman/repair:** Keep the counterexample `max θx` as a warning, but note that it puts `θ` in the stage-1 objective and is outside `prop:lexpwa`’s fixed `c_k` class. Add an explicit corollary:

> Corollary. For the fixed-matrix lexicastic construction, if every final face `F_K(θ)` is a singleton, then the selected map `x*(θ)` is Lipschitz on `Θ`. Boundary matching is therefore automatic; it is only an additional assumption when all-parameter uniqueness is not known.

This does **not** prove uniqueness outside the 16-triangle domain `D`; that remains a finite certificate obligation.

### 2. Split-variable genericity mismatch — valid

**Source:** Methods engine (lines 2407–2462) and `prop:lexpwa`.

The final objective is `w^T v`, acting only on flux variables `v=f-r`, while the stage-3 budget permits `f+r` to increase up to `s_2^* + δ_s max(1,|s_2^*|)`. Because `δ_s>0`, directions with `d_v=0` and `(d_f,d_r)=(t,t)` can be feasible without changing `v`. Thus the full variable `x=(v,f,r)` need not be a singleton even when `v*` is unique. The generic condition should exclude only edge directions with `d_v≠0` and `w^T d_v=0`.

**Repair:** Restate the sufficiency condition as
\[
w^T d_v\ne0\quad\text{for every edge direction }d\text{ of the final optimal face with }d_v\ne0.
\]
Directions with `d_v=0` may be excluded from the genericity hyperplane arrangement. This is cheaper than the paper’s current condition and is the correct condition for flux-selector uniqueness.

### 3. Theorem B’(iv) quadratic exactness — valid, repair available

**Source:** `thm:Bprime` (lines 2701–2763), technical proof (lines 3463–3531).

The paper’s step “scaling homogeneity gives `S_C(q_H)=c(P)h^p H`” is valid only for isotropic cell patterns. In general, `q↦S_C(q)` is linear on symmetric matrices, so
\[
S_C(q_H)=h^p L_P(H)
\]
for some linear map `L_P`; `L_P=I` is an additional isotropy property of the cell pattern, verified for the right-triangle lattice but not general structured complexes.

**Repair:** Prove the structured case by periodicity: for a lattice translation `τ_a`, `q∘τ_a−q` is affine, and P1 interpolation is translation-equivariant and exact on affine functions, so `∇u_h−∇q` is lattice-periodic. On a fundamental domain `Q`, facet-jump sums reduce to boundary fluxes of `∇q`; periodic error cancels opposite faces, giving
\[
\int_Q D^2u_h = |Q|H.
\]
Boundary cells contribute only `O(h)` to the reconstructed `L^1` error and do not change the stated `O(h)` rate. Unstructured complexes need the discrete-duality/dual-diamond pairing already mentioned in the source.

### 4. Theorem B’(ii) flat-norm convergence — substantially valid

**Source:** `thm:Bprime(ii)` and proof (lines 3247–3273).

The audit’s concern is minor. Uniform mass bound plus weak convergence against a uniform ε-net of the KR test class implies weak convergence for all `C_c^0` tests by density. The proof does not use convergence of total variation, and quasi-uniformity is stronger than needed. Suggested edit: state weak convergence first for `C_c^∞`, extend to `C_c^0`, and note the mass bound holds under shape regularity alone.

### 5. `prop:alex` dual vertex claim — valid with quotient caveat

**Source:** `prop:alex` proof (lines 3082–3155).

If stoichiometric rows are dependent, the dual feasible set has lineality `ker S^T` in the `y` variables and no vertices in the unquotiented space. The objective is independent of that lineality, so after quotienting `y` by `ker S^T` the resulting pointed polyhedron has an optimal extreme point whenever the dual optimum is finite. The conclusion survives.

**Repair:** Add one sentence: “Quotient dual variables by `ker S^T`; lineality directions have zero objective cost and do not affect attainment.”

### 6. Theorem B’(iii) one-dimensional TV — valid with a short extension

**Source:** `thm:Bprime(iii)` (lines 3298–3311).

The extension to LP value functions is short: for concave piecewise-affine data, the P1 interpolant is concave/piecewise affine in one dimension, its slope process is monotone, and total variation telescopes to the net slope change. State this as a lemma rather than advertising it under `u∈C²`.

### 7. `prop:alex` / `prop:dualface` compactness — valid

**Source:** lines 3082–3207.

Same repair as finding 5. The numerical “machine-verified to …” statements are external certificate claims and were not rerun here; they support the example only.

---

## Minor items (wording/notation)

- **Path decomposition:** second differences over `j=1..N−1` fully count interior events; boundary/first-last cell events receive one-sided or partial weight. Say “interior events `(t_1,t_{N−1})`,” not just “interior.”
- **Mollifier regularity:** Theorem B’(v) and corollaries use `‖D²φ‖_{L¹}`, so state `φ∈C_c^2`, not merely nonnegative compactly supported unit mass.
- **`prop:maatom` wording:** “three facets meet” should be “three cells meet” at `p=2`; `n_i` is used both as gradients and unit normals; `|det D²f({v})|` denotes the Monge–Ampère atom, not a determinant of a Hessian measure.
- **`prop:seclaw`:** the formula `det D²u/(1+|∇u|²)^{3/2}` and “three facets meet” are `p=2` statements. Restrict the proposition to `p=2` or give the general-p spherical Jacobian.
- **“Finite” measures:** Props. `twolayer(i)` and `alex` are finite on the compact domain `Ω`; globally they are locally finite unless the domain is bounded.
- **TV ratios:** `3−1/n` and `1.4−1/n` evaluate correctly at `n=128` (`2.9922`, `1.3922`); no change needed.

---

## Not checked / external-certificate caveat

The following were not independently rerun and remain dependent on the deposited artifacts:

- All numerical “machine-verified” values, including the 16-triangle primal–dual certificate on `D`.
- The full 372-check suite and byte identity of frozen inputs.
- The cited convergence theorem in `prop:seclaw(c)` (Cheeger–Müller–Schrader).
- The Glivenko–Cantelli constant: the source uses `C = ∫√{F(1−F)} dx`. For mean W1 the Brownian-bridge limit has expectation `√(2/π)∫√{F(1−F)} dx`, so the source constant is missing `√(2/π)`. An independent uniform-distribution simulation supports the corrected constant.

---

## Independent exact/numerical checks

The accompanying `verify_v37_audit_math.py` and
`v37_audit_verification_output.json` reproduce the following checks:

- `3−1/128 = 383/128 = 2.9921875`, matching the reported `2.9922`.
- `7/5−1/128 = 891/640 = 1.3921875`, matching the reported `1.3922`.
- For uniform samples on `[0,1]`, the source constant is `π/8 = 0.3926990817`, while the corrected mean-W1 constant is `√(2/π)·π/8 = 0.3133285343`.
- Direct simulation of `√n W1` gives `0.31195 ± 0.00299` at `n=1000` (2,000 repetitions) and `0.30311 ± 0.00610` at `n=10000` (500 repetitions), consistent with the corrected constant and inconsistent with the source constant as an exact asymptotic prediction.

These checks do not prove the general mesh theorems; they verify the two quoted TV ratios and resolve the GC normalization.

---

## What was deliberately not changed

The audit’s spirit is already reflected in the source: the value layer, selected-flux layer, and empirical score are separated; global claims are explicitly conditional on `Assumption 1`, the 16-triangle certificate on `D`, and stated regularity hypotheses. No claim was softened merely because it required a qualification; qualifications were attached to the objects the mathematics or artifacts actually support.

---

## Recommended release actions

1. Apply repairs 1–7 above.
2. Re-run the full LaTeX build and verification suite on the frozen v37 source.
3. Correct the GC constant to `√(2/π)∫√{F(1−F)} dx` for the stated mean-W1 normalization.
4. Tag/archive the frozen v37 source, PDF, scripts, inputs, and checksums as a version-specific release.
