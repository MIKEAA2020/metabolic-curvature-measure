# Version 46: global sign at a first-stage gap of 1e-6

**Historical status note:** v46's wider $10^{-5}$ first-stage gap was open at that version. The later direct-endpoint certificate closes it for this pinned case; see [`REPRODUCE_V47.md`](REPRODUCE_V47.md).

This supersedes the narrower certificate in v45 for the same pinned iML1515 zwf–gnd case at epsilon 1/8. For every feasible first-stage choice within 1e-6 of the exact L1 optimum in each order, and every feasible joint-stage choice within 1e-5 of its L1 optimum, the exact forward-minus-reverse biomass bound is -4137073611/10^15. This is a strict static sign result; neither 1e-5 first-stage tolerance nor any new global tracking result is established. Prior versions remain preserved.

The new branch and dual files are stored in repository commit `ac73f778d19be2d4952249720b537e1762a2a888` under `selector_gap_work/`; the broader prerequisite files are in its earlier history, including `selector_gap_work/` and `companion_v41/global_selector_explore/`. The scripts currently use absolute paths `/home/user/selector_gap_work` and `/home/user/companion_v41`; place them there, or edit the path constants consistently. Python 3 and NumPy are needed to replay; numerical candidate regeneration additionally needs SciPy/HiGHS. The rational verifier does not rely on numerical solver optimality.

From `/home/user/selector_gap_work`:

```sh
OPENBLAS_NUM_THREADS=1 python3 verify_near6_face_intervals.py
OPENBLAS_NUM_THREADS=1 python3 verify_near6b_face_branch_intervals.py
OPENBLAS_NUM_THREADS=1 python3 verify_near6b_face_sign_new_duals.py
```

The branch verifier invokes the interval verifier, which in turn independently rechecks exact first-stage primal–dual optima. The final sign verifier invokes branch replay and independently checks source certificates and exact residual-corrected bounds. Eleven binary splits cover two order domains, yielding thirteen leaves, twelve surviving and one removed by a rational row contradiction. All finite-box and competitor inequalities are checked rationally. Numerical dual suggestions and numerical exploratory split statuses are not evidence on their own. Two executions of the exact final verifier are logged separately; they are repeated runs of one implementation, not independent implementations.

The earlier unrefined 1e-6 tree produced a positive upper bound and an intentionally failed sign assertion; the deeper tree supersedes it, not a mathematical counterexample. Rebuild with `pdflatex companion_categorical_v46.tex`, `bibtex companion_categorical_v46`, and two further pdflatex passes; build `illustrative_supplement.tex` twice. Structural scan: `python3 structural_audit_v46.py`. See `REPRODUCE_V45.md` for historical detail.
