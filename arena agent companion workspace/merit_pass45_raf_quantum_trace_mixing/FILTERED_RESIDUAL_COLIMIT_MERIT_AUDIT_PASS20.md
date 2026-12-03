# Filtered residual-dependent optic colimits — merit pass 20

## Result: the filtered boundary is now resolved negatively in general

Pass 19 gave a nonfiltered parallel-pair counterexample and deliberately left the filtered case open. That scope statement is superseded: the full Set coend-optic category also lacks some filtered colimits. The new proof gives a sequential diagram indexed by N, with every object the same two-bit interface and every arrow the same non-adapter idempotent. Its forward map is the identity under feedback 0 and sends both states to 0 under feedback 1; the backward map is the identity.

For cocones into (Y,1), feedback must be constant along the sequence. If it is 0, the compatible forward map is an arbitrary function from two points to Y; if it is 1, the maps are constant with one shared value. Therefore the cocone set has |Y|^2+|Y| elements for nonempty finite Y. A putative colimit (N,D) would have two backward elements from the |Y|=1 case and would require 2*2^|N|=6 from |Y|=2, impossible for finite or infinite N. This is a direct infinite-diagram proof, not an extrapolation from tests.

The earlier theorem for coherently adapter-presented diagrams remains valid; it is precisely the missing hypothesis in this construction. Some residual-dependent filtered diagrams may still have colimits, and finding useful sufficient criteria remains open. The noncartesian and strict-feedback representative-level questions are not decided by this counterexample. The main scope and future-direction remarks have been updated accordingly.

## Verification

A finite-prefix test initially exposed an important distinction: a finite chain has a terminal stage, so its cocone count need not equal that of the infinite chain. The corrected check reports both counts and verifies that imposing an extendible stable tail gives the infinite-chain count in the tested cases. See `checks/optic_no_filtered_colimit_pass20.py` and `optic_no_filtered_colimit_checks_pass20.txt`. The mathematical proof separately handles all stages of the infinite chain. The pass-19 coequalizer and earlier adapter-colimit checks were rerun. Structural reconciliation retains all 37 historical anchors, with no missing/duplicate local labels or absent figures.

The main PDF compiled in two final LaTeX passes (96 pages); the unchanged supplement is 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared. This targeted pass does not complete the whole-manuscript merit audit.
