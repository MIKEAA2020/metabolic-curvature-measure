# Finite-envelope separation and Bregman obstruction: pass 3

## Decision and adjudication

The finite-envelope regularity, soft-min approximation and active-directional results remain in the main manuscript: they apply to general families rather than a hand-picked margin. The detailed bridge for margins deliberately defined by h_j=b−r_j, its switch-loop and pathwise estimates, and the inactive-branch counterexample now appear in the illustrative supplement. These formulas are valid as statements about that constructed choice under their stated hypotheses, but do not establish a bridge for a separately specified budget or physical viability margin. The main text explicitly preserves the distinction, the inactive-branch issue, and the fact that endpoint control alone does not supply pathwise safety.

The opposing consideration—that the selected bridge could be useful for connecting the envelope and ratio statistics—was not dismissed as false. It is retained in full in the supplement; it is not promoted to an application identification. This separation preserves the result while avoiding presenting a selected model as evidence for the intended bridge.

## Non-decorative result

The main manuscript now proves an obstruction for its already-declared Bregman budget h_B=b−D_phi(r,r(x_0)): its vertical derivative and ratio curvature at the baseline vanish for any smooth curvature action. Assuming a small-loop displacement ε²F+O(ε³), its relative endpoint loss has leading coefficient phi''(r_0)(D^Vr F)²/(2b) at order ε⁴, with o(ε⁴) remainder; a positive coefficient makes this the leading order. This shows the raw envelope statistic cannot generally be identified with that ratio at baseline when the former is positive. A one-code smooth surrogate and explicit connection witness demonstrate compatibility with the stated family, not physical applicability. The actual curvature sign convention and loop orientation are subsumed in the explicitly assumed displacement; the leading loss is squared. The conclusion does not rule out a different margin, non-baseline point, different normalization, or a higher-order theory.

## Verification

- Main: complete pdflatex/BibTeX/pdflatex/pdflatex build, 94 pages. Supplement: two pdflatex passes, 9 pages. Final logs show no missing or multiply defined references, missing citations, overfull boxes, or oversized floats under the searched warning patterns.
- `checks/envelope_separation_audit.py` and `envelope_separation_checks.txt`: all 8 labels removed from v19 main are in the supplement; each document has no duplicate or unresolved local labels; all 37 historical reconciliation anchors survive across the pair; 11 main and 1 supplement figures are referenced and their files exist. This is structural verification, not a full merit or proof audit.
- `checks/bregman_envelope_obstruction.py` and `bregman_envelope_obstruction_checks.txt`: 80-digit numerical sanity check of the explicit smooth surrogate and its quartic limit. This is not a substitute for the proof and does not validate the physical model.
- v19 remains unchanged. v20 is a checkpoint justified by moving a substantial theorem cluster and adding a substantive obstruction.

## Remaining scope

No claim is made that the general independently specified envelope-to-viability bridge, semantic optic realization, or application-specific M4a hypotheses are proved. A comprehensive merit audit of the remaining manuscript has not been completed. The supplement's small-loop use remains conditional on the stated displacement hypothesis, with a pointer to the main result.

## SHA-256 at completion of pass 3

The files were subsequently revised in the RAF merit pass; current hashes are in `RAF_MERIT_AUDIT_PASS4.md`.

- Main source: b4f635df46221f32d498895b62ac81328209abaaf900964428b5d828cc9dab99
- Main PDF: 15aaa5d0203eb781ae14445f15fd9f0f21403835754e33e40e5fc26cf669d4d1
- Supplement source: 5f30807fce3875c85fdb42b20a5fa9be4b969dc4161231b2d0f7bc837f8305ca
- Supplement PDF: 12bdec9d911d6e7f4839f8303064ebef7a66a99f52ec25c6200cfa425aa68c54
