# v33 — complete selection analysis for sequential L1 adjustment

## Main advance

The v29 outer relaxation bounded all selected endpoints but was too loose to decide either model-specific sign. V33 adds an **exact finite representation of the whole two-stage selection relation** for nonempty closed polyhedral intervention sets and L1 nearest-point adjustment. The proof combines the first optimal face with primal-dual LP optimality at stage two. Enumerating complementary-zero patterns gives a finite union of projected polyhedra. Hence extrema of any affine endpoint readout, and independent forward-minus-reverse order extrema, reduce in principle to finitely many ordinary LPs. No big-M constant or guessed bound on multipliers is used. Rational data permit rational witnesses and exact finite extrema.

This is a constructive application of classical LP duality, not a claim to have invented complementarity theory or produced a scalable solver. The branch count can be as large as 2^(r+2n) for r second-stage inequalities in n dimensions. The theorem therefore gives an exact decision formulation, **not** a practical or completed solution for iML1515. A fixed finite number of stages can be treated analogously by imposing each stage's LP optimality conditions; complexity grows further. References to exact input, numerical certification and control-set nesting remain necessary.

## A substantive obstruction, proved exactly

With initial state (0,0), intervention A = {u,v ≥ 0; u+v ≥ 1}, B = {u,v ≥ 1/2}, and joint set B ⊂ A, any first A-optimal state has the form (h,1−h). The subsequent unique projection onto the joint set has readout u−v ranging over [−1/2,1/2]. B-first has the unique joint endpoint (1/2,1/2), readout zero. Therefore both signs **and zero** occur under legitimate ties, even for nested intervention sets, and release to supersets leaves the endpoint unchanged. This exact witness rules out a universal selector-independent sign from nesting and L1 adjustment alone. It does not show that both signs occur in the stored metabolic examples.

## Independent checks and integration

- `audit_review/selection_complete_toy.py` enumerates all 64 KKT complementarity patterns for each endpoint objective in the witness. Nine patterns are feasible for each; numerical LP extrema are −0.5 and +0.5. This independently checks the formulation on the example, not the general proof or biological system. Full output is `audit_review/selection_complete_toy_output.txt`.
- The source theorem, full algebraic proof and exact counterexample are `selector_complete_bridge.tex`; included in the main manuscript and propagated to abstract, contributions, plan, conclusion and future directions.
- Main source, BibTeX and repeated pdflatex passes succeeded; PDF has 150 pages. Final log showed no undefined references/citations, multiply-defined labels or overfull boxes. Supplement source rebuilt to a 16-page v33-labeled PDF.
- Structural scan over main plus included bridge files found 442 labels, 605 references, no missing references, wrong reference types, missing citation keys/figures, or detected theorem-like blocks without an immediate proof. This is a heuristic, not peer review.
- V32's data and audit work are preserved; v33 does not claim exact feasibility of the archived flux vectors, global metabolic sign robustness, verified model-specific branch solving, experimentally inferred dynamics, or independent biological validation.

## What would make this a model-specific result

First fix exact rational interpretation and certify or repair endpoint/reference feasibility without changing the intervention silently. Then exploit sparsity, LP presolve, symmetry, dual certificates or branch-and-bound to eliminate complementary patterns rigorously; avoid unsupported finite big-M constants. A certified interval excluding zero would establish a selector-independent sign for the *specified optimization model*, while witness solutions of both signs would refute it. Either outcome would still be a model result rather than a biological experiment.
