# Reproduce the v49 mathematical and certificate checks

## What is new in v49

The v49 source is a new version; v46 and its addenda are unchanged.
The main source is `companion_v49/companion_categorical_v49.tex`, and
the plain-text body export is
`companion_v49/companion_categorical_v49.txt`.
`companion_v49/companion_categorical_v49_standalone.tex` and its
plain-text export inline all 18 bridge files, including the exact
selector certificates and the v49 tracking proof, so the mathematical
content can be audited from one source file.

The principal additions are:

1. The small-loop endpoint and margin expansions retain their
   $O(\varepsilon^3)$ remainders under explicit $C^3$ hypotheses, with
   a proof that uses the corresponding third-order Taylor bounds.
2. The sequential tangent theorem has an explicit positive radius
   $\varepsilon_{\rm in}$ computed from inactive slacks, matrix rows,
   and competitor bounds.
3. The algorithmic code-length residual is defined on the extended
   nonnegative reals, including $+$\infty, without applying an ordinary
   real Bregman divergence outside its domain.
4. Static maintenance-flux feasibility is separated from, and then
   connected to, a positive nonlinear steady state by an explicit
   kinetic-realization condition.
5. Low-growth essentiality calls have a three-valued
   tolerance-adjudication rule and an interval-propagation method.
6. The full v48 near-optimal selector class now has an exact
   final-time constrained-tracking theorem. The new bound is
   $$
   z_{\rm F,bio}(4T)-z_{\rm R,bio}(4T)
   \le -\frac{286696402177}{10^{15}}
   =-0.000286696402177<0
   $$
   for every $K\ge5$.

## Requirements

- Python 3 with NumPy for loading the pinned binary64 reference and
  exact multiplier arrays.
- A TeX installation for rebuilding the PDF.
- No LP solver is needed by the exact verifiers. Numerical LP outputs
  are treated only as candidate multipliers.

## Quick exact v49 derived-certificate check

From this release directory:

```sh
OPENBLAS_NUM_THREADS=1 python3 \
  selector_gap_work/verify_v49_global_tracking.py
```

Expected final lines include:

```text
PASS exact release nesting and v48 selector certificate
PASS first-stage displacement budget 6.986663764362179
PASS second-stage displacement budget 4.698664786350445
PASS tracking error bound 7.1527971359911e-05
PASS tracked global endpoint sign -286696402177/1000000000000000 ~ -0.000286696402177
```

The output is
`selector_gap_work/verified_v49_global_tracking.json`.

This check validates:

- the 16-leaf v48 cover (five forward and eleven reverse leaves);
- the exact order-component maxima and their sum
  $-358296402177/10^{15}$;
- exact nesting of the joint intervention box in the baseline and both
  single-intervention release boxes;
- the first-stage displacement budget
  $D_0<6.986664$;
- the second-stage displacement budget
  $D_1<4.698666$ at joint tolerance $10^{-2}$;
- the rational bounds $e^{-5}<1/100$ and $J(5)<3/20$;
- the exact tracking-error budget and the final strict sign.

## Full exact v48 direct-LP replay

The lightweight v49 check uses the saved v48 leaf certificate. To
regenerate that certificate from the exact model inputs and candidate
multipliers, run:

```sh
OPENBLAS_NUM_THREADS=1 python3 \
  selector_gap_work/verify_direct_selector_lp.py \
  --joint-stage-tolerance 1/100 \
  --output verified_direct_selector_lp_joint_1e-2.json
```

This is the expensive step. It reconstructs every direct-LP row,
rechecks all 34 forward and 30 reverse exact joint competitors, replays
interval propagation and the complete 16-leaf cover, and applies exact
rational weak duality with finite-box residual correction. Solver
status is never used as a proof. Use the default output path only if
you intentionally want to replace the saved summary; choose a temporary
path for a non-destructive replay.

A complete v49 replay finished successfully with the strict negative
bound $-358296402177/10^{15}$. Its output is byte-identical to the
saved v48 summary and is preserved as
`selector_gap_work/verified_direct_selector_lp_joint_1e-2_replay_v49.json`.

## Build the manuscript

```sh
cd companion_v49
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v49.tex
bibtex companion_categorical_v49
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v49.tex
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v49.tex
```

The v49 build has 177 pages and no unresolved citations, references, or
duplicate labels. The self-contained source
`companion_categorical_v49_standalone.tex` was independently built with
the same result; replace the basename in the commands above to rebuild
that version.

## Scope of the tracking result

The v49 theorem quantifies over the exact pinned iML1515
`zwf--gnd` class at depth $1/8$, first-stage gap $10^{-5}$, and
conditional joint-stage gap at most $10^{-2}$. It proves a final-time
sign for the ideal moving-polyhedron controller. It does not prove an
all-times viability margin, identify physiological kinetics, or extend
to another model, gene pair, or intervention depth.

## Integrity manifest

`SHA256SUMS_v49.txt` records hashes of the source, certificate
summaries, and verification scripts. From the release directory, run:

```sh
sha256sum -c SHA256SUMS_v49.txt
```
