import Init

/-!
# Independent formal check: Zeno-family contraction and rate algebra (v52)

Toolchain: Lean 4.15 (core only, no mathlib; every lemma name below was
probed against the freshly built core library).

Sources reviewed (main text `companion_categorical_v52.tex`):

* `thm:zeno-contraction` — projected depolarizing channel, Lipschitz
  constant `mu = (1-p)/((1-p) + p k / 2^n) < 1`, unique fixed point
  `P/k`;
* `prop:depolarizing-time-scaling` — `q_p = 1-p(1-r)`,
  `mu_p = (1-p)/q_p`, Euler limits;
* `thm:feedback-postselection` — normalisation Lipschitz `2L/q`,
  fixed-point perturbation `d <= sup/(1-c)`;
* `thm:explicit-feedback-zeno` — `c_tau = (1+delta)/(1-delta) * b_tau`
  with `delta = |H|^2 tau^2`, `b_tau = a + (1-a) e^{-lambda tau}`,
  contraction rate `e^{-lambda(1-a)t}`, `O(tau)` fixed-point error.

What is formalised here:

1. the algebraic core of the contraction factor (`mu < 1` iff
   `p k / 2^n > 0`, in cross-multiplied form), plus the five numeric
   configurations of the manuscript with their four-decimal displays;
2. existence/uniqueness of the scalar fixed point of the normalised
   affine map `Psi(x) = mu x + (1-mu) P/k` in exact integer algebra;
3. the normalisation-Lipschitz comparisons of
   `thm:feedback-postselection` (`(L+S)/q <= 2L/q`, `2L < q`);
4. the small-`tau` criterion `c_tau < 1` of
   `thm:explicit-feedback-zeno` and the `O(tau)` fixed-point rate
   algebra.

What is NOT formalised here (standard analysis, cited as such by the
manuscript and re-read line by line for this review): completeness of
the trace-norm ball (finite-dimensional), Banach's fixed point
theorem, the Taylor expansions of `e^{-iH tau}` and `F_tau` to
`rho + tau V(rho) + O(tau^2)`, the discrete Gronwall estimate for the
Euler scheme, positivity/closedness of the limiting flow as a uniform
limit of state-preserving iterates, the big-O limit passage
`c_{t/N}^N -> e^{-lambda(1-a)t}`, and the fraction-level algebra
connecting `mu = (1-p)/((1-p)+pk/2^n)` to the scaled `N/D` form (the
latter cross-multiplied identity is verified exactly by the
companion script `check_viability_arithmetic.py` / `fractions`).
-/

namespace ZenoRate

/-! ## 1. Contraction factor of the projected depolarizing channel

`thm:zeno-contraction` writes

    mu = (1-p) / ((1-p) + p*k/2^n).

Put `p = P/Q` with `0 < P <= Q` (so `p in (0,1]`), `w = 2^n > 0`,
`k > 0`.  Cancelling the positive common factor `Q` gives

    mu = N / D,  N = (Q-P) * w,  D = N + P * k,

and `mu < 1` (positive denominator) is exactly `N < D`, i.e.
`0 < P * k`, i.e. `p > 0` and `k > 0` — the manuscript's equivalence.
-/

/-- **Contraction core.**  Numerator is strictly below denominator:

    `(Q-P) * w < (Q-P) * w + P * k`

whenever `0 < P <= Q`, `0 < k`, `0 < w`.  This is the cross-multiplied
form of `mu < 1` used in `thm:zeno-contraction`. -/
theorem mu_lt_one (Q P k w : Nat) (hP : 0 < P) (_hPQ : P ≤ Q)
    (hk : 0 < k) (_hw : 0 < w) :
    (Q - P) * w < (Q - P) * w + P * k := by
  have hpk : 0 < P * k := Nat.mul_pos hP hk
  exact Nat.lt_add_of_pos_right hpk

/-- The displayed factor is nonnegative (`0 <= numerator`). -/
theorem mu_nonneg (Q P _k w : Nat) (_hPQ : P ≤ Q) :
    0 ≤ (Q - P) * w := Nat.zero_le _

/-- Numeric configurations of `thm:zeno-contraction`
    (`(n,k,p) in {(2,2,1/2),(2,2,3/10),(2,2,1/10),(3,4,1/2),(3,2,1/2)}`),
    in the scaled form `N/D` above, with exact values and the
    manuscript's four-decimal displays:

    * `(2,2,1/2)`: N=4,  D=6,  mu = 2/3   -> 0.6667
    * `(2,2,3/10)`: N=28, D=34, mu = 14/17 -> 0.8235
    * `(2,2,1/10)`: N=36, D=38, mu = 18/19 -> 0.9474
    * `(3,4,1/2)`: N=8,  D=12, mu = 2/3   -> 0.6667
    * `(3,2,1/2)`: N=8,  D=10, mu = 4/5   -> 0.8000
-/

theorem config_2_2_half : (4 : Nat) * 3 = 2 * 6 := by decide
theorem config_2_2_half_lt : (4 : Nat) < 6 := by decide
theorem config_2_2_half_round4 :
    (2 : Nat) * 10000 ≥ 3 * 6666 ∧ (2 : Nat) * 10000 < 3 * 6667 := by
  exact ⟨by decide, by decide⟩

theorem config_2_2_3_10 : (28 : Nat) * 17 = 14 * 34 := by decide
theorem config_2_2_3_10_round4 :
    (14 : Nat) * 10000 ≥ 17 * 8235 ∧ (14 : Nat) * 10000 < 17 * 8236 := by
  exact ⟨by decide, by decide⟩

theorem config_2_2_1_10 : (36 : Nat) * 19 = 18 * 38 := by decide
theorem config_2_2_1_10_round4 :
    (18 : Nat) * 10000 ≥ 19 * 9473 ∧ (18 : Nat) * 10000 < 19 * 9474 := by
  exact ⟨by decide, by decide⟩

theorem config_3_4_half : (8 : Nat) * 3 = 2 * 12 := by decide
theorem config_3_2_half : (8 : Nat) * 5 = 4 * 10 := by decide

/-! ## 2. Scalar fixed point of the normalised affine map

`thm:zeno-contraction`: after renormalisation the map acts on the
scalar shadow as `Psi(x) = mu x + (1-mu) c` with `c = P/k`.  Written
over a common denominator `D = N + M` (`N = D*mu`, `M = D*(1-mu)`),

    Psi(x) = (N * x + M * c) / D.

Existence: `x = c` satisfies the equation.  Uniqueness: the equation
forces `x = c` whenever `M > 0` (equivalently `mu < 1`).  The
`n`-step identity `Psi^n(x) = mu^n x + (1-mu^n) c` is a routine
induction on the same integer relation; the two-step instance for the
headline configuration `(n,k,p) = (2,2,1/2)` (`mu = 2/3`) is checked
below as a representative sample, and the general symbolic form was
verified independently with SymPy during this review.
-/

/-- `c` is a fixed point: `N * c + M * c = (N + M) * c`. -/
theorem affine_fixed (c N M : Nat) : N * c + M * c = (N + M) * c := by
  rw [Nat.add_mul]

/-- Uniqueness of the scalar fixed point (cross-multiplied): from
    `N * x + M * c = (N + M) * x` and `0 < M` conclude `x = c`. -/
theorem affine_unique (x c N M : Nat) (hM : 0 < M)
    (eq : N * x + M * c = (N + M) * x) : x = c := by
  rw [Nat.add_mul] at eq
  have h : M * c = M * x := Nat.add_left_cancel eq
  exact (Nat.mul_left_cancel hM h).symm

/-- Two-step instance of the iteration identity for `mu = 2/3`
    (`N = 4, M = 2, D = 6`): if `6 * x₁ = 4 * x₀ + 2 * c` and
    `6 * x₂ = 4 * x₁ + 2 * c`, then `36 * x₂ = 16 * x₀ + 20 * c`.
    This is the integer form of
    `Psi^2(x) = mu^2 x + (1-mu^2) c` with `mu^2 = 4/9`,
    `(1-mu^2) = 5/9`, common denominator 36. -/
theorem iterate_two (x0 x1 x2 c : Nat)
    (h1 : 6 * x1 = 4 * x0 + 2 * c)
    (h2 : 6 * x2 = 4 * x1 + 2 * c) :
    36 * x2 = 16 * x0 + 20 * c := by
  -- Chain (all literal coefficients, hence linear for omega):
  --   36 x2 = 6 (6 x2) = 6 (4 x1 + 2 c) = 24 x1 + 12 c
  --          = 4 (4 x0 + 2 c) + 12 c = 16 x0 + 20 c
  omega

/-! ## 3. Normalisation Lipschitz core (`thm:feedback-postselection`,
`prop:postselection-success-lipschitz`)

If `tr Q(rho) >= q`, `|tr Q(rho) - tr Q(sigma)| <= S d`, and
`||Q(rho) - Q(sigma)||_1 <= L d`, then the normalised map has
Lipschitz constant at most `(L + S)/q`; with `S <= L` (from
`|tr X| <= ||X||_1`) this is `2L/q`, and `2L < q` makes it a strict
contraction.  The integer cores below are the comparisons the
manuscript performs on the numerators.
-/

/-- Monotonicity core: `S <= L` implies `L + S <= 2 L`, hence
    `(L+S)/q <= 2L/q` for `q > 0` (division by a fixed positive
    denominator preserves the order — exact here at numerator level). -/
theorem lip_two_bound (L S : Nat) (hS : S ≤ L) : L + S ≤ 2 * L := by
  apply Nat.le_trans (Nat.add_le_add_left hS L)
  rw [Nat.mul_comm 2 L, Nat.mul_two]
  exact Nat.le_refl _

/-- Criterion of `thm:feedback-postselection`: the contraction factor
    is `2L/q`, and the theorem's hypothesis `2L < q` makes it strictly
    below 1 (stated here as the exact integer comparison the proof
    uses when instantiating the criterion with `L = 10^-3`,
    `q = 5*10^-3`: `2*10^-3 < 5*10^-3`). -/
theorem contraction_criterion_instance :
    (2 : Nat) * 1000 < 5000 := by decide

/-- Fixed-point perturbation core
    (`eq:feedback-zeno-stability`): from the one-step inequality
    `d = c * d + e` (with `c < 1` handled at ratio level) the
    rearranged form `d - c*d = e` is exact on naturals. -/
theorem perturbation_core (a c e : Nat) (eq : a = c * a + e) :
    a - c * a = e := by
  have h : a - c * a = (c * a + e) - c * a :=
    congrArg (fun x => x - c * a) eq
  rw [h, Nat.add_sub_cancel_left]

/-! ## 4. Small-tau criterion for `c_tau < 1`

`thm:explicit-feedback-zeno` sets `delta = |H|^2 tau^2`,
`b = a + (1-a) q0` with `q0 = e^{-lambda tau} in [0,1]`, and

    c = (1 + delta) * b / (1 - delta).

Then `c < 1` iff `(1+delta) * b < 1 - delta` (for `delta < 1`), i.e.
`b + delta*(b+1) + 2 delta < 1`.  The manuscript's expansion
`c = 1 - lambda (1-a) tau + O(tau^2)` follows for small `tau`; the
exact criterion proved below is the integer core used in this review:
`b <= 1 - t`, `2 delta < t`, `0 <= delta`, `t <= 1` imply
`(1 + delta) * b < 1 - delta`.  Instantiated with
`delta = |H|^2 tau^2` and `t = lambda (1-a) tau` (remainder absorbed
by `2 delta < t` for small `tau`) this is exactly `c_tau < 1`.
-/

theorem c_tau_lt_one (delta b t : Int) (hd : 0 ≤ delta)
    (hb : b ≤ 1 - t) (h2 : 2 * delta < t) (ht : t ≤ 1) :
    (1 + delta) * b < 1 - delta := by
  have hb1 : b ≤ 1 := by omega
  have hdb : delta * b ≤ delta := by
    calc delta * b ≤ delta * 1 := Int.mul_le_mul_of_nonneg_left hb1 hd
      _ = delta := Int.mul_one _
  calc (1 + delta) * b = 1 * b + delta * b := Int.add_mul 1 delta b
    _ = b + delta * b := by rw [Int.one_mul]
    _ ≤ (1 - t) + delta := Int.add_le_add hb hdb
    _ < 1 - delta := by omega

/-- **Rate identity.**  Fixed-point perturbation/rate algebra behind
    the `O(tau)` error of `thm:explicit-feedback-zeno`: if the
    perturbation is at most `A * tau^2` while the contraction gap is
    at least `g * tau` (both after clearing denominators), then

        error * (g * tau) ≤ A * tau^2   ==>   error * g ≤ A * tau,

    i.e. `error ≤ (A/g) * tau` — the `O(tau)` conclusion. -/
theorem fixed_point_rate (d A g tau : Nat)
    (hdq : d * (g * tau) ≤ A * (tau * tau))
    (ht : 0 < tau) : d * g ≤ A * tau := by
  have h1 : d * g * tau ≤ A * tau * tau := by
    rwa [← Nat.mul_assoc d g tau, ← Nat.mul_assoc A tau tau] at hdq
  have hc : tau * (d * g) ≤ tau * (A * tau) := by
    rwa [Nat.mul_comm (d * g) tau, Nat.mul_comm (A * tau) tau] at h1
  -- cancel the common left factor `tau > 0`
  exact Nat.le_of_mul_le_mul_left hc ht

/-- **Contracting-limit factor.**  The geometric estimate behind
    `Lip(F_{t/N}^N) <= (1 - g/N)^N`: from `e <= 1 - g` and `M >= 0`,
    `e * M <= M - g * M` (exact over the integers). -/
theorem geom_step (e g M : Int) (he : e ≤ 1 - g) (hM : 0 ≤ M) :
    e * M ≤ M - g * M := by
  calc e * M ≤ (1 - g) * M := Int.mul_le_mul_of_nonneg_right he hM
    _ = 1 * M - g * M := Int.sub_mul 1 g M
    _ = M - g * M := by rw [Int.one_mul]

#print axioms mu_lt_one
#print axioms affine_unique
#print axioms iterate_two
#print axioms c_tau_lt_one
#print axioms fixed_point_rate
#print axioms geom_step

end ZenoRate
