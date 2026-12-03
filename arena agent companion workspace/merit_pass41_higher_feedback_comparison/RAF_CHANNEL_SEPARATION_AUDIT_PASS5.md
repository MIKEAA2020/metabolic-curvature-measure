# RAF/channel separation and order criterion: pass 5

## Decision

The food-anchor reachability channel and its selected strict-feedback, residual-dependent coend, effect decoder, convergence, pruning-event, fixed-versus-reselected feedback, and RAF-specific state-carrying constructions were moved into the illustrative supplement. Their proofs, scope caveats, and labels are preserved. The supplement now states the RAF pruning assumptions and Set coend normal-form and composition conventions needed to read those results. The previously moved pinned-network calculation remains in the supplement. References in the main Hasse caption and future-directions section were rewritten to describe the supplement without claiming that its selected channel is biologically or semantically canonical.

The finite-pruning coreflection stays in the main manuscript. So does the generic state-carrying adapter result: unlike the selected food-reset encoding, it identifies a reusable composition-order condition. This resolves the pass-4 concern that simply deleting the full cluster might erase a real distinction between static and dynamically selected feedback.

## Substantive strengthening

The main result now works for any index set P, any update D, and arbitrary finite-dimensional CPTP channel family. It explicitly distinguishes the reverse order of the adapter's iterated backward map from the actual adjoint of the coupled forward dynamics. Equality of the two superoperator products is necessary and sufficient for agreement at a given step for all input states and effects. Pairwise commutation along the orbit is sufficient; it requires neither projections nor monotonicity nor stabilization. The prior nested absorption theorem follows as a special case. A noncommuting pair of individually idempotent measure-and-prepare channels supplies a two-step counterexample to treating idempotence alone as sufficient.

This order condition applies to this specific adapter and explicitly matched boundary, not to all optics, all feedback mechanisms, or domain semantics. Pairwise commutativity is sufficient, not asserted necessary. Agreement on a restricted set of states/effects may hold even if the superoperators differ. The supplement retains the prior narrower theorem under the same local label for its standalone derivations; the stronger result is in the main document.

## Verification

- Main built with pdflatex/BibTeX/pdflatex/pdflatex: 91 pages. Supplement built with two pdflatex passes: 14 pages. Searched final logs for unresolved references/citations, duplicate labels, oversized floats and overfull boxes; none found.
- `checks/raf_separation_audit.py` / `raf_separation_checks.txt`: all eight labels removed from v20 main survive in the supplement; local labels and references are resolved, all 37 historical reconciliation anchors survive across the pair, and all 12 referenced figures exist. Structural checks are not a full proof or merit audit.
- `checks/channel_order_audit.py` / `channel_order_checks.txt`: 3,645 finite deterministic-map orbit cases, including the idempotent counterexample; also checks a commuting, non-idempotent channel pair. These classical diagonal tests are sanity checks, not proofs of the quantum statement.
- The change moves a substantial cluster, so v21 was created as a safety checkpoint; v20 remains unchanged.

## Remaining scope

The synthetic model supplies no physical reset law, no canonical domain-derived feedback selector, and no realization of the other six semantic interfaces. Independently specified physical or algorithmic channels must satisfy the theorem's hypotheses or order criterion. A complete merit audit of all remaining sections is not claimed.

## SHA-256

- Main source: 6603b4677543185b5807a9cc433cbcf253d1e46aa4dc34e615426f37f17eb695
- Main PDF: 4d82aba5062b94712bfdaced4bd1ac69c328ee2c943b6020e0cae7b655de4c3e
- Supplement source: 32ff33ec8b75c3bf74516ce64604eb06f05069254049d216b0ef5e8ad829458b
- Supplement PDF: 48dacbe1d53dc53dba63cda65174d4cefb75ef8666ad550d8dd9720dd9249aab
