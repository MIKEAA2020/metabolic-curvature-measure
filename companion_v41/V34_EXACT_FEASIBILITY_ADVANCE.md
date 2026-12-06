# v34 — exact rational feasibility and a dynamical consequence

## The advancement

The previously archived wild-type and selected metabolic states have small, nonzero floating-point mass-balance residuals. V34 constructs a **different rational wild-type reference** and independently checks it against every equation and every reaction bound in the pinned iML1515 file. The exact-rational comparisons with the archived binary64 input prove L1 distance < 4×10⁻¹² and L∞ distance < 4×10⁻¹³. The two norms are checked using the exact binary floating-point inputs, not a printed decimal approximation.

We then construct six exactly mass-balanced rational joint-control witnesses, one for each of two gene pairs and ε = 1/8, 1/16, 1/32. The independent verifier checks each witness against the baseline box, both individual-gene boxes, and the joint box, and verifies biomass above the specified half-archived-WT cutoff. All seven rational states have exact margin > 0.314; all six L1 distances from the rational reference are < 102.4.

These witnesses yield exact, C1, positive-margin reference paths for **both intervention orders**: use the rational reference initially and the same appropriate witness thereafter, with common smoothstep interpolation of state and bounds. The earlier fixed-matrix moving-polyhedron result now applies to this explicitly witnessed construction. With common stage duration T, zero disturbance, and initial state equal to the rational reference, normalized gain kT ≥ 490 is a rigorously sufficient (conservative) condition for positive biomass margin throughout the ideal constrained tracking dynamics. This is a substantive existence-and-transfer result, not simply a smaller numerical residual.

## Six certified joint witness biomass values

| Pair | ε | Biomass, approximate |
|---|---:|---:|
| sdhD–nuoG | 1/8 | 0.7532242578845 |
| sdhD–nuoG | 1/16 | 0.8151586717180 |
| sdhD–nuoG | 1/32 | 0.8461258786348 |
| zwf–gnd | 1/8 | 0.8409147737938 |
| zwf–gnd | 1/16 | 0.8589559506466 |
| zwf–gnd | 1/32 | 0.8679765390730 |

The certificate is the rational vector and exact comparisons, not the rounded values in this table. Construction used SymPy exact row reduction on the WT support (441 touched metabolite rows, 436 active reactions, exact rank 432), numerical search in the resulting four-dimensional nullspace and rational reconstruction. Search used an L1 objective relative to the new reference and deliberately tightened inequalities; **no claim of global L1 optimality** is made. The separate verifier uses Python `Fraction` and a separate AST-based Boolean gene-rule evaluator rather than the generator's DNF parser, checks all 1,919 equations and all 2,719 bounds for each relevant set, and verifies the margin and distance inequalities. Input files are hash-pinned in `exact_reference/wt_rational_reconstruction.json`.

## Exact semantics and limitations

JSON model numeric tokens are interpreted as exact decimal rationals. Archived binary64 WT components are interpreted as exact binary rationals, and WT-relative intervention bound multiplication is then performed exactly. Consequently the precise bounds can differ in their last bits from archived floating-point multiplication. This declared interpretation is necessary and is not claimed to reproduce a particular floating-point solver run bit-for-bit. The full reaction rules and original input data are preserved.

The new witness is **not** the same as the archived numerical WT, nor is its optimality certified. The six witnesses are not repaired versions of the archived L1-selected endpoints. Using the same witness in both orders deliberately produces no reference endpoint difference, so this result neither validates nor refutes the earlier selected order effects; it does not transfer their convolution thresholds. A positive model biomass margin is not independent evidence of viable organisms, and the ideal normal-cone controller and gain are not calibrated biological dynamics. Exact certification of the archived selected paths and selector-independent metabolic sign remain open.

## Reproduction and build

From `companion_v34`:

```
python3 exact_reference/reconstruct_wt.py
python3 exact_reference/verify_wt_exact.py
python3 exact_reference/build_joint_witnesses.py
python3 exact_reference/verify_joint_exact.py
```

The last two verification scripts do not invoke an optimizer. Full rational witnesses and captured outputs are shipped under `exact_reference/`. The main document integrates the result in its abstract, contributions, plan, body, conclusion and open problems. The manuscript compiled with BibTeX and repeated pdflatex passes to 151 pages; the v34-labeled illustrative supplement compiled to 16 pages. The final main build reported no undefined references/citations, multiply-defined labels or overfull boxes. A heuristic structural scan found 445 labels, 614 references, no missing references, wrong reference types, missing figures or cited bibliography entries, and no detected theorem-like block without an immediate proof. These checks are not an external mathematical review.

## Workspace preservation

To prevent overbudget loss, only the older v30 and v31 local manuscript PDF copies were pruned, after freshly downloading each from its immutable GitHub commit and matching its SHA-256 byte-for-byte. Their sources and reports remain; v32 and v33 PDFs remain locally. See `/home/user/HEADROOM_V34_CLEANUP.json` for exact restore URLs and hashes. No unique material was deleted.
