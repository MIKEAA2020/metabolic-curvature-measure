# Reproducing v43

This compact package contains the v43 manuscript source, included TeX files, figures, bibliography, built PDF, supplement, structural scan and integrity inventory. Compile the main source with pdflatex, bibtex, then two pdflatex passes; compile the supplement twice. `release_manifest_v43.json` excludes itself and transient build files.

Scientific evidence is not duplicated here. Retrieve `companion_v41/` at immutable GitHub commit `da6ecab42d676d4e478bb947845a636b61554f59` and `selector_gap_work/` at commit `2f94ca5c678a0027e4e144acac5ede11db75ecf8`, in the same `/home/user/` layout. This preserves the v41 inputs and two separate v38 audit accounts, and the v42–v43 exact candidates and verifiers. The absolute paths in the research scripts need adaptation for a different layout.

From the workspace with NumPy/SciPy installed, run:

- `OPENBLAS_NUM_THREADS=1 python3 /home/user/selector_gap_work/verify_exact_first_stage_optima.py`
- `OPENBLAS_NUM_THREADS=1 python3 /home/user/selector_gap_work/optimal_face_local_bridge.py`
- `OPENBLAS_NUM_THREADS=1 python3 /home/user/selector_gap_work/verify_local_exact_optima.py`
- `cd /home/user/companion_v41 && OPENBLAS_NUM_THREADS=1 python3 global_selector_explore/verify_local_anchor_robustness.py`
- `OPENBLAS_NUM_THREADS=1 python3 /home/user/selector_gap_work/verify_round2_branch_global_bound.py`

The global replay invokes earlier verifiers and takes several minutes. These computational checks do not establish the entire mathematical manuscript, independent biological validity, or a global sign. The new face lemma is proved symbolically in the manuscript. See `INTEGRATION_AND_NEXT_STEPS.md` for the targeted audit trace and open issues. A version-specific independent archival DOI remains outstanding.
