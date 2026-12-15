import Init

/-!
# Independent formal check: common-frame / radial-gauge arithmetic cores (v52)

Toolchain: Lean 4.15 (core only, no mathlib).

Sources reviewed:

* `thm:common-frame-multiwall` (main text) — piecewise-connection
  bound `D <= (M₁ A_Σ + ½ (M₀ L)² e^{M₀ L ε₀}) ε²`;
* `thm:radial-gauge-conical-star` part (iv)
  (`conical_star_frame_v51.tex`) — `d_G(H_γ, I) <= M r ℓ / 2`;
* `whitney_common_frame_v51.tex` — conditional common-frame descent
  with gluing cocycle (`conj:incidence-common-frame`).

Machine-checked here (the arithmetic/combinatorial cores):

1. the constant-sum segment identity `Σᵢ c·ℓᵢ = c·ℓ` used to fill the
   cone in the radial-gauge bound (induction over the segment list);
2. the Riemann-sum bracket inequalities
   `(N-1)/(2N) ≤ 1/2 ≤ (N+1)/(2N)` for `N ≥ 1`;
3. the `ε²` bookkeeping: identical second-order factors add, i.e.
   `C₁ ε² + C₂ ε² = (C₁ + C₂) ε²`.

NOT machine-checked here (standard analysis / geometry, cited by the
manuscript and re-read for this review): the Dyson-series tail bound
`e^q - 1 - q ≤ q² e^q / 2`, the cone-filling area estimate
`A_Σ ≤ R L / 2`, the ODE-variation construction of the horizontal
lift `H_γ`, and the conditional gluing cocycle
(`conj:incidence-common-frame`, stated as an open conjecture with
restricted results proved — no unconditional theorem exists to
verify; the review report records this scoping exactly).
-/

namespace CommonFrame

/-! ## 1. Segment-sum identity (cone filling, radial gauge)

The proof of `d_G(H_γ, I) ≤ M r ℓ / 2` sums per-segment quadratic
contributions `Σᵢ c·ℓᵢ = c·ℓ` over a partition of the path into
segments of lengths `ℓᵢ` with `Σᵢ ℓᵢ = ℓ`.  The identity below is
that induction, for an arbitrary list of segment lengths and an
arbitrary constant `c` (the `c = M r / 2` instance is substitution).
-/

/-- Sum helper (local, so the file stays dependency-free). -/
def segSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + segSum xs

/-- **Segment-sum identity.**  For any list of lengths `ls` and any
    constant `c`:

    Σᵢ c·ℓᵢ = c · (Σᵢ ℓᵢ),

i.e. `segSum (map (fun x => c * x) ls) = c * segSum ls`.  Instantiated
with `c = M r / 2` and `segSum ls = ℓ` this is exactly the sum step
of the conical-star bound. -/
theorem seg_sum_const (c : Nat) : ∀ ls : List Nat,
    segSum (ls.map (fun x => c * x)) = c * segSum ls := by
  intro ls
  induction ls with
  | nil => rfl
  | cons a as ih =>
    show c * a + segSum (as.map (fun x => c * x)) = c * (a + segSum as)
    rw [ih, Nat.mul_add]

/-- Two-segment instance: `c·ℓ₁ + c·ℓ₂ = c·(ℓ₁ + ℓ₂)`. -/
theorem seg_sum_two (c l1 l2 : Nat) :
    c * l1 + c * l2 = c * (l1 + l2) := (Nat.mul_add c l1 l2).symm

/-! ## 2. Riemann-sum brackets

The trapezoid/Riemann factor in the radial-gauge estimate is bracketed
by the left and right Riemann sums of the linear integrand; with
`N ≥ 1` segments of equal width the exact bounds are

    (N-1)/(2N) ≤ 1/2 ≤ (N+1)/(2N),

in cross-multiplied form `2(N-1) ≤ 2N ≤ 2(N+1)` (denominator `2N > 0`).
-/

/-- Left bracket: `(N-1)/(2N) ≤ 1/2` for `N ≥ 1`. -/
theorem rsum_left (N : Nat) (hN : 1 ≤ N) : (N - 1) * 2 ≤ 2 * N := by omega

/-- Right bracket: `1/2 ≤ (N+1)/(2N)` for `N ≥ 1`. -/
theorem rsum_right (N : Nat) (_hN : 1 ≤ N) : 1 * (2 * N) ≤ 2 * (N + 1) := by
  omega

/-- The denominator `2N` is positive for `N ≥ 1` (validity of the
    cross multiplications above). -/
theorem rsum_den_pos (N : Nat) (hN : 1 ≤ N) : 0 < 2 * N := by omega

/-! ## 3. ε² bookkeeping (`thm:common-frame-multiwall`)

The multiwall bound collects second-order terms
`M₁ A_Σ ε² + ½ (M₀ L)² e^{M₀ L ε₀} ε²`; factoring the common `ε²`
is the algebraic step

    C₁ · ε² + C₂ · ε² = (C₁ + C₂) · ε²,
-/

theorem eps2_factor (C1 C2 eps : Nat) :
    C1 * (eps * eps) + C2 * (eps * eps) = (C1 + C2) * (eps * eps) := by
  rw [← Nat.add_mul]

/-- The wall term is monotone in the wall constant (larger `M₁` or
    `A_Σ` cannot shrink the bound): exact integer form of
    `C₁ ≤ C₂ → C₁ ε² ≤ C₂ ε²`. -/
theorem eps2_mono (C1 C2 eps : Nat) (h : C1 ≤ C2) :
    C1 * (eps * eps) ≤ C2 * (eps * eps) := by
  exact Nat.mul_le_mul_right (eps * eps) h

/- Sanity: kernel-checked, axiom-light. -/
#print axioms seg_sum_const
#print axioms rsum_left
#print axioms eps2_factor
#print axioms eps2_mono

end CommonFrame
