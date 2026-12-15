import Init

/-!
# Independent formal check: all-times viability arithmetic (v52)

Toolchain: Lean 4 (core only, no mathlib).  Every statement below is a
closed `Nat` equality or inequality; each is discharged by the kernel
via `decide`, i.e. it is independently re-derived here from the literal
integers — not quoted from the manuscript.

Source of each claim (byte-identical v51 input carried into v52):

* `manuscript/all_times_viability_bridge.tex`
  - `lem:within-stage-v51` (global speed bound, `D_F`, `S_F`),
  - `lem:readout-projection-v51` (`c_b <= 7051/10000`),
  - `thm:all-times-viability-v51` (K >= 9 / K >= 13 chains),
  - `rem:envelope-certificate-v51` (envelope certificate numbers),
  - `rem:all-times-margin-status-v51` (exact margin fractions),
  - `rem:all-times-correction-v51` (withdrawn K >= 6 claim:
    `j_6(1/2) > j_6(1)`).

Rational comparisons `a/b < c/d` (b, d > 0) are checked by cross
multiplication `a*d < c*b` on `Nat`.  Scales used:

* `c_b       = 7051/10000`
* `D_F       = 3533569/10^6`   (displayed as `3.533569`)
* `D_R       = 3494346/10^6`   (displayed as `3.494346`)
* `S_F       = 3523569/10^6`   (displayed as `3.523569`)
* `delta_2   = 10000/10^6`     (displayed as `0.01`)
* `eta_ref   = 0.43048181205 = 43048181205/10^11`
* `E(9)      = 5752849867537252/10^16`
* margin fraction `eta` and lower-bound fraction `y` are the exact
  long integers of `rem:all-times-margin-status-v51`.
* archived half-WT cut `= 7899288647189331/18014398509481984`.

The companion script `check_viability_arithmetic.py` re-derives the
same facts with exact `fractions.Fraction` arithmetic (corroboration,
not a proof); this file is the machine-checked proof.
-/

namespace Viability

/-! ## A. Displacement bound composition -/

/-- `S_F + delta_2 = D_F` at scale 10^-6:
    `3.523569 + 0.01 = 3.533569`. -/
theorem SF_plus_delta2 : (3523569 : Nat) + 10000 = 3533569 := by decide

/-- Order R displacement bound is strictly smaller than order F. -/
theorem DR_lt_DF : (3494346 : Nat) < 3533569 := by decide

/-! ## B. K = 9 chain (conservation-law projection bound)

Manuscript display (thm:all-times-viability-v51 proof):

    c_b * 3 D_F / (2*9)
      = 7051/10000 * 3533569/6000000
      = 24915195019/60000000000
      < 0.415254 < 0.43048181205 <= eta_ref.
-/

/-- Numerator product of the K = 9 display. -/
theorem k9_num : (7051 : Nat) * 3533569 = 24915195019 := by decide

/-- The displayed fraction identity:
    `(7051 * 3533569) / (10000 * 6000000) = 24915195019 / 60000000000`
    (checked by cross multiplication). -/
theorem k9_frac :
    (7051 * 3533569) * 60000000000 = 24915195019 * (10000 * 6000000) := by
  decide

/-- `c_b * 3 D_F / 18 < 0.415254` (order F). -/
theorem k9_below_0415254 :
    (7051 * 3533569) * 1000000 < 415254 * (10000 * 6000000) := by decide

/-- `0.415254 < eta_ref = 0.43048181205`. -/
theorem thresh_below_eta : (415254 : Nat) * 100000000000 < 43048181205 * 1000000 := by
  decide

/-- The same threshold bound for order R (its `D_R` is smaller, so the
    same `0.4154...` bound applies a fortiori). -/
theorem k9_orderR_below_0415254 :
    (7051 * 3494346) * 1000000 < 415254 * (10000 * 6000000) := by decide

/-! ## C. K = 13 chain (global-speed bound, no projection)

    3 D_F / (2*13) = 10600707/26000000 < 0.40772 < 0.41 <= eta.
-/

/-- Fraction identity `3 * 3.533569 / 26 = 10600707 / 26000000`. -/
theorem k13_frac :
    (3 * 3533569) * (26 * 1000000) = 10600707 * (1000000 * 26) := by decide

/-- `10600707/26000000 < 0.40772`. -/
theorem k13_below_040772 : 10600707 * 100000 < 40772 * 26000000 := by decide

/-- `0.40772 < 0.41`. -/
theorem c040772_lt_041 : (40772 : Nat) * 100 < 41 * 100000 := by decide

/-! ## D. Exact reference-margin certificate

From `rem:all-times-margin-status-v51`, with

    den  = 41136698200622559371861636746838016000000000000000000000
    y    = 35747042544468823030619147272198942851986257450996770959
    eta  = 17708600383495830746057819558710472835986257450996770959
-/

/-- Margin identity: `eta = y - 877/2000`, i.e.
    `2000 * y = 2000 * eta + 877 * den`.  (The conservative cut
    `877/2000 = 0.43850` is subtracted from the exact lower bound `y`.) -/
theorem margin_identity :
    (2000 : Nat) * 35747042544468823030619147272198942851986257450996770959
      = 2000 * 17708600383495830746057819558710472835986257450996770959
        + 877 * 41136698200622559371861636746838016000000000000000000000 := by
  decide

/-- `eta > 0.43048181205`. -/
theorem eta_gt_display :
    17708600383495830746057819558710472835986257450996770959 * 100000000000
      > 43048181205 * 41136698200622559371861636746838016000000000000000000000 := by
  decide

/-- `eta > 0.41` (the simpler-constant hypothesis of the K >= 13
    consequence). -/
theorem eta_gt_041 :
    17708600383495830746057819558710472835986257450996770959 * 100
      > 41 * 41136698200622559371861636746838016000000000000000000000 := by
  decide

/-- Exact lower bound `y > 0.86898181205`. -/
theorem y_gt_display :
    35747042544468823030619147272198942851986257450996770959 * 100000000000
      > 86898181205 * 41136698200622559371861636746838016000000000000000000000 := by
  decide

/-- First-stage box: `x_bio = 21813099/25000000 = 0.87252396`. -/
theorem xbio_identity :
    (21813099 : Nat) * 100000000 = 87252396 * 25000000 := by decide

/-- Conservative cut: `877/2000 = 0.43850`. -/
theorem cut_identity : (877 : Nat) * 100000 = 43850 * 2000 := by decide

/-- Conservative cut dominates the archived half-WT cut
    `7899288647189331/18014398509481984`. -/
theorem cut_ge_archived :
    (877 : Nat) * 18014398509481984 ≥ 7899288647189331 * 2000 := by decide

/-- The archived cut's first ten decimals are `0.4384986067`, i.e. the
    manuscript's display `0.4384986067...` is a correct truncation:
    `0.4384986067 <= archived < 0.4384986068`. -/
theorem archived_cut_truncation :
    7899288647189331 * 10000000000 ≥ 4384986067 * 18014398509481984
    ∧ 7899288647189331 * 10000000000 < 4384986068 * 18014398509481984 := by
  constructor <;> decide

/-! ## E. Envelope certificate at K = 9

`rem:envelope-certificate-v51` records

    E(9)  <= 0.5752849867537252   (5752849867537252 / 10^16)
    c_b E(9) < 0.4056334432 < eta_ref

The deposited certificate `reference_biomass_envelope_certificate.json`
records `readout_envelope_upper = 0.4056334441600516`.  Exact
multiplication gives

    (7051/10000) * (5752849867537252/10^16)
      = 0.40563344416005163852...

so the manuscript's intermediate bound `0.4056334432` is too small by
about 9.6e-10: the product EXCEEDS it.  This file formalises both the
refutation and the corrected facts.  The remark's conclusion
(`c_b E(9) < eta_ref`, hence the K = 9 threshold) is unaffected.
-/

/-- **Finding (manuscript arithmetic).**  The exact product
    `c_b * E(9)` is *greater* than `0.4056334432`, so the displayed
    inequality `0.7051 * 0.5752849867537252 < 0.4056334432` in
    `all_times_viability_bridge.tex` (line 179) is false as written. -/
theorem envelope_product_exceeds_manuscript_bound :
    (7051 * 5752849867537252 * 10000000000 : Nat)
      > 4056334432 * 100000000000000000000 := by decide

/-- Corrected: the product is below `0.4056334441600517`, consistent
    with the certificate's `0.4056334441600516`. -/
theorem envelope_product_correct_bound :
    (7051 * 5752849867537252 : Nat) < 4056334441600517 * 10000 := by decide

/-- The conclusion used by the remark still holds:
    `c_b * E(9) < eta_ref`. -/
theorem envelope_below_eta :
    (7051 * 5752849867537252 * 100000000000 : Nat)
      < 43048181205 * 100000000000000000000 := by decide

/-- Weaker but sufficient: `c_b * E(9) < 0.41`. -/
theorem envelope_below_041 :
    (7051 * 5752849867537252 * 100 : Nat) < 41 * 100000000000000000000 := by
  decide

/-- The envelope is sharper than the global-speed bound:
    `E(9) < 3 D_F / 18`. -/
theorem envelope_sharper_than_globalspeed :
    (5752849867537252 : Nat) * 6000000 < 3533569 * 10000000000000000 := by
  decide

/-- Global-speed display: `3 D_F / 18 < 0.588929`. -/
theorem globalspeed_below_0588929 :
    (3533569 : Nat) * 1000000 < 588929 * 6000000 := by decide

/-! ## F. Interior vs. endpoint stage error (withdrawn K >= 6 claim)

`rem:all-times-correction-v51` states `j_6(1/2) ~ 0.205508 >
j_6(1) ~ 0.111662`, which withdraws the earlier `K >= 6` all-times
claim.  The closed form (verified symbolically by
`check_viability_arithmetic.py`) is

    j_6(s) = 6 * ∫_0^s e^{-6(s-u)} u (1-u) du
    j_6(1)   = 1/9  + (2/9) e^{-6}
    j_6(1/2) = 7/36 + (2/9) e^{-3}

so the difference is exactly `1/12 + (2/9)(e^{-3} - e^{-6})`.  Writing
`e^{-3} = a/n` and `e^{-6} = c/n` on a common positive denominator,
positivity of the difference (after clearing denominators
`108 n > 0`) is the linear fact below; `0 < e^{-6} <= e^{-3}` are the
standard monotonicity facts about `exp` on the reals (outside core
Lean, recorded as hypotheses).
-/

/-- `1/12 + (2/9) * (a - c)/n > 0` whenever `0 < n` and `c <= a`,
    cleared by the positive factor `108 n`.  Instantiated with
    `a/n = e^{-3}`, `c/n = e^{-6}` this is exactly
    `j_6(1/2) - j_6(1) > 0`. -/
theorem j6_interior_gt_endpoint (a c n : Nat) (hn : 0 < n) (_h : c ≤ a) :
    9 * n + 24 * (a - c) > 0 := by
  -- `omega` uses only `0 < n`: with Nat subtraction the statement holds
  -- unconditionally; `_h : c <= a` records the intended instantiation
  -- (a/n = e^{-3}, c/n = e^{-6}) where no truncation occurs.
  omega

/-! ## G. Chain summaries -/

/-- The K = 9 sufficient-threshold chain, assembled: the exact
    projection-bound value is below `0.415254`, which is below the
    displayed `eta_ref` bound. -/
theorem k9_chain :
    (7051 * 3533569) * 1000000 < 415254 * (10000 * 6000000)
    ∧ (415254 : Nat) * 100000000000 < 43048181205 * 1000000 := by
  exact ⟨k9_below_0415254, thresh_below_eta⟩

/- Sanity: these checks are kernel-reduced closed facts and depend
   on no axioms beyond Lean's standard ones. -/
#print axioms k9_chain
#print axioms margin_identity
#print axioms envelope_product_exceeds_manuscript_bound
#print axioms j6_interior_gt_endpoint

end Viability
