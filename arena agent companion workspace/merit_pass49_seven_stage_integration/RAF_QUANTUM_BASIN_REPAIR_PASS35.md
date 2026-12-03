# RAF–quantum fixed-point obstruction: basin repair — pass 35

## Result

The global multiple-fixed-point obstruction from pass 34 can be repaired **within each explicitly specified pruning basin**, without changing the deterministic RAF update or imposing complete dephasing.

For a fixed RAF or empty set Q, let the basin consist of all reaction subsets whose stabilized pruning result is Q, and consider quantum density matrices supported on the basis labels in that basin. Every CPTP channel satisfying the exact event-interface criterion of pass 34 preserves this state space. After at most `max(1, |U|)` updates it sends every such density matrix exactly to the pure encoded state Q. Thus the multi-step trace-distance contraction factor is zero.

The proof tracks off-diagonal basis operators. Any two distinct labels in the same basin eventually merge under pruning; at their first merger the pass-34 Gram-matrix condition forces their coherence factor to vanish. This gives an exact finite-time result for *every* channel satisfying the interface, not merely one chosen channel.

## One-step contraction and its meaning

One-step trace-distance strict contraction on a basin holds exactly when the pruning map sends the entire basin to one state in one step. Otherwise two labels with different images remain perfectly distinguishable after one update. Nevertheless, an explicit complete metric equivalent to trace distance, obtained by summing weighted norms of the first N iterates, makes the channel contract in one step by a factor at most 1/a for any a>1. This is an adapted mathematical metric; it does not make a false claim about one-step physical trace-distance contraction.

## What the repair costs

The unique fixed state is relative to a selected basin. Selecting or identifying that basin may require extra information or measurement, and a coherent state spanning multiple basins is not covered by a single-basin statement. Quotienting by basin still leaves one fixed point per stabilized RAF; collapsing distinct RAFs further discards their distinction. Inter-basin coherence may even oscillate rather than converge. Thus this does not establish a unique global fixed state, implement a physical predictive quantum channel, or construct the seven-stage semantic or higher-categorical optic.

## Verification

The proof and its limitations are integrated in the main manuscript and propagated to the semantic-functorial open problem. `checks/raf_quantum_basins_pass35.py` tests a finite CPTP example with two basins, two-step reset, unchanged one-step trace distance, adapted-metric contraction, and period-two inter-basin coherence. It is an illustration, not the proof. The main manuscript rebuilt in two passes (105 pages; supplement unchanged at 15). Searched final logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. The structural audit retains all 37 historical anchors and no missing referenced figures.
