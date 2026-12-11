# A — WCIG update and semantic optic interfaces (v51, independently refined)

## What was constructed

`wcig_candidate_bridge.tex` defines the forward update

```
Phi_W(q, ell) = argmin_{r in W} { KL(r || q) - sum_y r_y ell_y }
```

on the closed fixed-sector simplex, with a strictly positive prior and
a finite score. The KL objective is continuously extended to boundary
points using `0 log 0 = 0`. For every nonempty compact convex worldview,
existence and uniqueness follow from compactness and strict convexity.

The bridge proves:

1. **Existence and uniqueness** for the stated closed-simplex domain.
2. **Full worldview = sector-wise Gibbs posterior**
   `r_y = p_c q_y exp(ell_y) / Z_c`; this optimizer is strictly
   positive, and zero score returns the prior.
3. **Zero score = I-projection** onto `W`. For an affine worldview and
   an interior optimizer, KKT gives an exponential tilt. Boundary
   projections remain defined, but a finite-parameter tilt is not
   claimed there. The log-partition Hessian is Fisher information in
   identifiable natural-parameter directions.

This corrects two first-pass formal issues: the full positive sector
manifold is open and noncompact, so it could not be used as the compact
`W` in the existence proposition; and the affine-tilt multiplier sign
is now consistent with the displayed exponential. The boundary case is
explicitly separated from the finite-tilt formula.

## Output-carrier condition

The analytic definition permits boundary outputs for a constrained
`W`. If a future O6 interface uses the positive carrier
`Q_p^circ`, it must additionally establish positivity for the selected
`W` and inputs. This holds for the full Gibbs update and for a compact
worldview contained in the positive interior. Otherwise the semantic
carrier must be extended to the closed simplex. This output typing is
not yet instantiated in a domain-derived optic.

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

## Verification status

The source-level arguments were reviewed and the domain/sign repairs
were made. The reported standalone TeX build could not be reproduced in
this workspace because no TeX engine is installed. A mathematical
proof review and manuscript build remain necessary before integration.
