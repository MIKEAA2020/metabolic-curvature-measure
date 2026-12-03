# Claim G: reproduction and scope — checkpoint 7

## Evidence and reproduction

The original [Claim G script](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/scripts/claim_g_zeno_test.py) and [deposited CSV](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/download/claim_g_zeno_results.csv) are saved unchanged under `evidence/claim_g/`. The adapted script changes only the unavailable font registration and the output directory; the numerical model and fit code are unchanged. Run it with:

```
python evidence/claim_g/claim_g_zeno_test_adapted.py
python checks/claim_g_validation.py
```

All 30 reproduced CSV rows agree exactly, field by field, with the deposited CSV in this environment. The 15 points with τ ≤ 0.1 reproduce fitted exponents 1.9996591 (quantum) and 0.9695409 (classical). Executing the code verifies reproduction, not the broader physical conclusions printed by the original script.

## What is actually calculated

- Each τ starts again from the same initial qubit state |0⟩⟨0|. The script applies one unitary evolution followed by dephasing and one **nonselective** σz measurement. It is not a repeated-measurement trajectory and does not implement state-dependent prediction or feedback.
- For H=σx the reported post-measurement distance is exactly sin²τ. The extra dephasing operation affects coherences but not these post-measurement populations.
- The classical comparison is a deterministic matrix exponential of the symmetric two-state rate-2 generator. Its distance is (1−e⁻⁴τ)/2. There is no sampling uncertainty in its fitted exponent.
- The large-τ points do not establish an anti-Zeno regime. The code hard-codes ω=2 inside its evolution function despite accepting an H parameter, so its results should not be generalized to arbitrary input Hamiltonians.
- The code separately composes unitary and dephasing channels; because the generators do not commute, this is generally not the exact evolution under their simultaneous Lindblad sum. An independent matrix-exponential calculation found a maximum population difference about 0.0717 across the deposited τ grid. For the paper's small-τ fitting window its exact-sum exponent is about 1.99914 (a deterministic calculation, not a statistical estimate).

## Fixed-total-time comparison

For ideal unitary evolution with repeated nonselective measurements and total time t fixed, starting in |0⟩, the exact trace distance after N=t/τ intervals is `(1−cos(2t/N)^N)/2 = tτ + O(τ²)`. This is a new analytic comparison, not a rerun of the original code. The v16 figure distinguishes it from the deposited single-interval data.

## Remaining self-reference steps

The simulation check is complete for the deposited single-interval code and scalar results. It does not construct the manuscript's coupled predictor and measurement dynamics, prove those dynamics satisfy the feedback theorem, or construct the optic intertwiner. Those tasks remain open. In particular, no conclusion about general quantum versus classical dynamics follows solely from the two chosen curves.
