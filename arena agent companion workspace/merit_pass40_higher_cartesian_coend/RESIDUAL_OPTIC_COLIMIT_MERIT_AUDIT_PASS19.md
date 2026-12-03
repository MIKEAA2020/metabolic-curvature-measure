# Residual-dependent optic colimits — merit pass 19

## Root result

The earlier coend-colimit theorem proves full coend universality for coherently adapter-presented diagrams. It does not cover genuinely residual-dependent diagram arrows. This pass resolves part of that boundary negatively: the full Set coend-optic category does not have all small colimits. A concrete parallel pair consisting of the identity and a feedback-controlled bit flip has no coequalizer.

The proof uses the manuscript's established Set normal form. An optic from the bit-pair object to (Y,1) coequalizes the pair either by choosing feedback 0 and an arbitrary map of two bits to Y, or by choosing feedback 1 and a constant map. For finite nonempty Y there are |Y|^2+|Y| such optics. A coequalizer (N,D) would force |D|=2 by choosing |Y|=1, and then 2*2^|N|=6 by choosing |Y|=2. No set N satisfies this, including infinite sets. The feedback-controlled flip is genuinely non-adapter.

## Adjudication and scope

This is a nonfiltered parallel-pair diagram. It does not refute the proven adapter-presented colimit theorem, the RAF powerset lift, or the existence of filtered colimits for particular or all residual-dependent diagrams. The latter remains an open question here, as do noncartesian cases and strict-feedback representative-level universality. The main scope remark and future-direction item now reflect the counterexample rather than asking whether an unrestricted general colimit claim might hold.

## Verification

`checks/optic_no_coequalizer_pass19.py` enumerates the coequalizing maps for several finite targets and checks candidate finite cardinalities; the written cardinal proof also excludes infinite candidates. The existing 1,024-cocone adapter-colimit test and 272-representative Set coend normal-form test were rerun. These finite checks illustrate the theorem, not a substitute for its proof. Structural reconciliation retains all 37 historical anchors with no missing/duplicate local labels or absent figures.

The main manuscript compiled in two final LaTeX passes (96 pages); the unchanged supplement is 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared. This targeted pass does not complete the overall manuscript merit audit.
