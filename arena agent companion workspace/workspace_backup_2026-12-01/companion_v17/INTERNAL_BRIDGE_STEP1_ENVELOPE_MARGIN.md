# Internal bridge step 1 — finite envelope, curvature and endpoint erosion

## Purpose and interface
This step connects three existing manuscript components rather than juxtaposing them: the finite-code envelope and active-gradient statistic (`thm:smooth-envelope`), ratio-form curvature vulnerability (`def:kv`), and the small closed-loop displacement (`thm:smallloop`). The bridge uses the **same** fiber point, vertical curvature action, base metric and unit simple bivectors on both sides. Its margins are deliberately constructed from the envelope, not assumed to be independently measured physical viability margins.

## Proved result
For a finite family of C² branches r₁,…,rₙ, set E=max rⱼ, choose a constant b>E(x), and define hⱼ=b−rⱼ and h=b−E=min hⱼ. Let A(x) be the envelope-active branches at x. For the ratio-form curvature κ_A using only the smooth margins hⱼ indexed by A(x), the new `thm:envelope-margin-bridge` proves exactly

    κ_A(x) = V_max K_E(x)/(b−E(x)).

All active hⱼ have the same positive denominator at x, and the finite directional max formula identifies the numerator. If one branch is uniquely active, finiteness gives a neighborhood where it remains active; the envelope margin h is C² there and κ_A is the ordinary single-margin ratio-form curvature. At a tie, h can be nonsmooth. The theorem instead uses the individual smooth active-branch margins, so it does not silently apply the smooth-margin definition to h itself.

`prop:envelope-switch-loop` makes the connection operational: if the stated local transport gives Δp=ε²F₁₂+O(ε³), with returned base and fixed auxiliary state, then the relative positive endpoint loss of h equals

    ε² [max_{j∈A(x)} Dᵛrⱼ(F₁₂)]⁺/(b−E(x)) + O(ε³).

For a unit coordinate bivector the leading coefficient is bounded by κ_A, hence by the normalized envelope statistic above. The finite inactive-branch gap and C² Taylor expansions justify the remainder even at a tie. This is an endpoint guarantee, not pathwise viability.

## Nontriviality and limits
A counterexample distinguishes active branches from the full collection: at p=0, E=max(0,p−1), b=2 and curvature actions ±1, the active-envelope statistic and κ_A are zero, while the full family of smooth margins has ratio-form κ=1/3 due to the inactive branch. Thus the identity is not an unrestricted identification of independently specified margins with an envelope, and an all-branch bound may be strictly more conservative.

The construction does not identify b−E as biological viability, identify the finite-code envelope with discrete algorithmic distance, establish the measure-theoretic active-atom correspondence, handle arbitrary infinite branch families at ties, or establish positivity throughout a loop. The future-directions text has been updated to identify exactly what is proved and what remains open.

## Checks and build
`checks/envelope_margin_bridge.py` checks a unique-active example, both orientations at a branch switch, the endpoint scaling, and the inactive-branch counterexample; results are in `bridge_envelope_margin_checks.txt`. Existing reconciliation and pathwise-audit checks were also rerun. These are finite numerical sanity checks, not the proof.

The prior TeX installation was not present in the current runtime, so it was reinstalled before building. Full pdflatex → BibTeX → pdflatex ×2 succeeded: 94 pages and no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Source SHA-256 `b29b5b28234fc4eed68db0623896e423a350df8247527190608a8c6e9a5ef69c`; PDF SHA-256 `b5624228d94b5a8990ea0a31947ad08427990e50c533e2613ab59555262510c6`. Independent mathematical review remains appropriate.

## Next connection
A dedicated next step can combine this endpoint bound with the independently verified horizontal pathwise margin bound, with an explicit admissible loop-size condition and auxiliary-state assumptions. This should preserve the distinction between endpoint erosion and intermediate-path safety.
