# A — WCIG update and semantic optic interfaces (v51 pass 1)

## What was constructed

`wcig_candidate_bridge.tex` defines a concrete forward
worldview-constrained information-gain update on the fixed-sector BA
prior manifold:

```
Phi_W(q, ell) = argmin_{r in W} { KL(r || q) - sum_y r_y ell_y }
```

where `W` is a compact convex worldview in the fixed-sector simplex,
`ell` is a score/log-likelihood, and `q` is the current prior. The
objective is the negative ELBO: expected score minus information gain.

Proved in the bridge:

1. **Existence and uniqueness** for every positive prior and finite
   score (strict convexity on the compact convex worldview).
2. **Unconstrained worldview = sector-wise Gibbs/Bayes posterior**
   `r_y = p_c q_y exp(ell_y) / Z_c`; zero score gives the identity.
3. **Zero score = I-projection** onto `W`; affine worldviews give the
   exponential-tilt form with dual parameters, connecting the update
   to the Fisher metric through the log-partition Hessian.

## What remains open

The forward update is not by itself an optic morphism. A strict
feedback representative still needs:

- a typed residual object (the score space is a candidate, not yet a
  residual with the required maps);
- a backward decoder `g : R x C' -> C` (the BA posterior decoder is a
  candidate only after identifying the WCIG output with the BA output
  prior and supplying the channel and source law);
- compatibility `A_6 = M_7` with the Fisher--Rao transport arc,
  including the identification of the policy connection with
  Levi--Civita transport;
- the other six semantic interfaces with analogous typed data.

The construction is therefore a candidate forward operation for
`O_6`, not a proof of semantic identification or of a seven-stage
fixed point.

## Verification

The bridge compiles standalone (pdfLaTeX, 2 pages). It is written to
be input into a future manuscript version after independent proof
review.
