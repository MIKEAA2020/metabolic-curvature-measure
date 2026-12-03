# v22 revision notes — first audit-driven implementation

This is a new, incomplete research revision, not a submission-ready certification. v21 and its supplement remain unchanged. The v22 folder retains an unchanged copy of the illustrative supplement and the figures used by the main manuscript.

## Implemented

- Corrected RAF food-closure recurrence and explicitly required finite reactant sets for the stated omega-stage least closure.
- Specified rate–distortion feasibility, empty-set, machine-convention and effective-admissibility assumptions.
- Removed the unsupported radial-depth/curvature equality; distinguished fiber/frame structure, conformal class versus Weyl data, and fixed-background Fisher selection.
- Added and proved a coordinate-independent background-relative constrained horizontal lift, with an explicit change-of-background formula. This elevates the local KKT construction without claiming background-independent canonicity.
- Corrected the introductory descriptions of viability, active-set switches and holonomy, and the selected group-valued versus simplex policy models.
- Aligned the application-paper description with v37's pathwise score/Hessian distinction and qualified protein-change evidence.
- Corrected the eight-call allocation narrative, highlighted the b0778/bioD name conflict and phosphate GPR defect, and marked affected archived outputs as requiring proper-GPR pFBA reconstruction.
- Independently reconstructed the pinned iJO phosphate −0.1 FBA LP with both Boolean and substring knockout semantics. As for iML, proper fabZ knockout yields zero growth at numerical precision; this does not certify pFBA flux scores or the prepatch history. Script and output are in this folder.
- Replaced the scale claim for exhaustive eleven-reaction RAF enumeration with a precise finite-example description; corrected the scope of the introductory closure assay.

## Checks and limits

PDF built with pdflatex/bibtex; no undefined reference/citation or overfull box warnings were found in the final build. Hyperref reports PDF bookmark-string warnings. Targeted source checks passed; the new theorem still needs independent expert proof review. Original v21 TeX/PDF and supplement TeX/PDF match their pre-audit SHA-256 hashes. A successful build does not validate every proof or empirical claim.

Remaining work includes a full ordered non-Abelian wall proof review, LP-to-geometric transport and empirical-score bridges, proper-GPR two-stage pFBA and original eight-call reconstruction, figure-internal corrections, full manuscript-wide propagation and application validation. Historical numbers remain in the text where qualified as reported; they are not all independently revalidated. The unchanged supplement has not yet been systematically reconciled to every v22 change. This is the first grouped implementation, not a claim that the complete implementation plan is finished.
