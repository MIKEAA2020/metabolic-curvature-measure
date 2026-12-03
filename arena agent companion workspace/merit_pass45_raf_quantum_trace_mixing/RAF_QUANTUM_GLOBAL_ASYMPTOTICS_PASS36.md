# Global asymptotics of the exact RAF–quantum interface — pass 36

## Result

Pass 35 repaired contraction inside one selected basin but left coherent superpositions across basins unresolved. This pass gives their exact global dynamics for every channel satisfying the pass-34 event interface.

After at most `N=max(1,|U|)` updates, the channel's output is supported on fixed RAF/empty-set labels. If `A=E^N(rho)`, then for fixed labels Q and R and n≥N,

`(E^n rho)[Q,R] = Gamma[Q,R]^(n-N) A[Q,R]`.

The diagonal weight at Q is exactly the input probability of the entire pruning basin of Q. Thus the classical distribution over final RAFs stabilizes after N steps even if quantum coherences continue to evolve.

## Exact convergence and structural classification

Ordinary channel iterates converge for every state **if and only if** every Gram coefficient between fixed labels with modulus one equals 1. Coefficients of modulus below one decay; coefficient 1 preserves the corresponding coherence; a nontrivial unit phase causes persistent oscillation for a suitable state. The Cesàro means always converge to the CPTP idempotent that keeps precisely the coefficient-1 entries after the first N steps. It commutes with E and is fixed by E.

The condition `Gamma[Q,R]=1` is an equivalence relation on fixed labels, because the associated unit environment vectors are identical exactly in that case. The fixed-operator space is the direct sum of full matrix blocks indexed by the equivalence classes. This improves the prior basin-by-basin account without identifying distinct RAFs or discarding possible coherence.

## Scope

This is an exact mathematical classification for the declared finite deterministic RAF event interface, not a demonstrated physical channel or seven-stage semantic realization. Cesàro averaging is a mathematical limiting operation, not an established biological selection mechanism. The global channel generally retains multiple fixed states; no unconditional unique fixed point is claimed.

## Verification

`checks/raf_quantum_global_limit_pass36.py` exercises a period-two phase, a decaying coherence, preserved basin probabilities and a surviving fixed coherence on small CPTP channels. The proof—not the examples—establishes the general result. The main manuscript rebuilt in two final LaTeX passes (105 pages; unchanged supplement 15); searched final logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Structural checks retained all 37 historical anchors and found no missing referenced figures.
