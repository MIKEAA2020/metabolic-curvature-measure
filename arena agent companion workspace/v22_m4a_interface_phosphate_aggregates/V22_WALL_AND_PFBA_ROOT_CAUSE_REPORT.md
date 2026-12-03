# v22 follow-up: ordered wall proof and pFBA selection mechanism

## 1. Ordered matched-wall holonomy

The v22 proof of the matched non-Abelian second-order coefficient now explicitly identifies the two lobe transports based at the same wall crossing: `(U+ W)(W⁻¹ U−)=U+ U−`. The common tangential connection supplies the same wall transport on both sides. The revised proof gives the ordered-integral expansion under the manuscript's `dU=−A U` convention and shows how the commutator contributes `−[A₁,A₂] Area`; it distinguishes the `C¹` little-o remainder from the higher-regularity cubic remainder.

Added an explicitly matched two-sided non-Abelian model `A±=X dx+(Y+c±xZ)dy`, with noncommuting matrices and different side curvatures. For a counterclockwise square crossing y=0, the predicted coefficient is `−2h²[(c+ + c−)Z+2[X,Y]]`. `wall_ordered_transport_check.py` calculates its segment transport with matrix exponentials and sees residual halving ratios approaching eight as h halves, consistent with a cubic remainder. This is an independent check of a selected model, not a general proof beyond the manuscript's stated argument or evidence of biological transport.

## 2. Why the iML pFBA score can change while pFBA objectives agree

An AST-isolated rerun executes the three original archived iML phosphate patch functions without executing their file-writing code. Using the pinned JSON, SciPy 1.17.1 and COBRApy 0.32.1, it returns the same `253.49910396` score as the independent reconstruction, not the archive note's `253.5509`. The historical environment and archived WT/KO flux vectors have not been recovered, so this does not identify the actual historical cause.

The pinned iML stoichiometric columns for `GLCtex` and `GLCtexi` are exactly identical. Their bounds allow transferring a positive WT flux amount t from the former to the latter while leaving the combined mass balance, biomass objective and L1 norm unchanged over an admissible interval. Thus **L1-minimal pFBA alone does not select a unique representation whenever such a nonnegative-flux solution lies on an exact optimum**. The rerun's floating-point WT solution has approximately 1.452758 on `GLCtex` and zero on `GLCtexi`; its KO has approximately 0.291915 on `GLCtex` and zero on `GLCtexi`.

Using these numerical vectors, a transfer of `t≈1.182739789` produces the archive's four-decimal score `253.5509`, preserving the returned WT biomass and L1 to numerical precision. This gives a concrete, mechanistically sufficient selection explanation and shows why a score match is possible; it does **not** establish that the archived run actually selected this particular WT vector. A separate directional-LP probe found several near-optimal WT vectors within an L1 band of 1e−8 with selected scores from approximately 253.61 to 254.46; these are numerical sensitivity checks, not exact optimality certificates.

The exact equality of the two model columns is a source-level fact; transfer-invariance is an algebraic statement conditional on feasibility and nonnegative flux; the particular optima, score values and tolerance bands are floating-point results. GPR over-deletion remains a method error even though in the tested phosphate condition the proper-GPR and substring selected pFBA solutions agree numerically.

Scripts and logs: `phosphate_archive_function_rerun.py`, `phosphate_pfba_near_optimal_selection.py`, `phosphate_pfba_selection_details.py` and their `_output.txt` files. The source/model SHA-256 and software versions appear in the archive-function output. No archived result files were modified.

## 3. Files and verification

The main manuscript incorporates the proof, example and numerical distinction. The local v22 supplement copy was updated to say it accompanies v22 and rebuilt; v21 and its original supplement remain unchanged. This minor supplement update is not a complete supplement re-audit.

The main PDF and supplement PDF both built twice with no undefined-reference/citation or overfull-box warnings; hyperref bookmark warnings remain. The old v21 source/PDF and original supplement source/PDF still match their baseline hashes. Remaining submission work includes historical input/flux recovery, downstream statistics, source-to-figure review beyond the two replots, application-specific LP/geometry and empirical bridges, and independent mathematical and domain review. The manuscript is not yet submission-ready.
