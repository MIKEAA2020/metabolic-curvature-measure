# Audit tools — companion_categorical_v31

Read-only verification helpers for `AUDIT_companion_categorical_v31.md`.
Nothing here writes to any manuscript. Pure Python 3 standard library, no dependencies.

| script | what it checks |
|---|---|
| `structural_audit.py` | label/reference resolution, label-vs-environment coherence, wrong-type `\ref`s, citation coverage against the `.bib`, missing figure files, level-1 sections landing in the `\appendix` region. Prints JSON. |
| `loop_check.py` | re-integrates the Fisher-minimal lift of `prop:kkt` around small θ-squares (RK4) and reproduces the published coefficients `3/4` and `104/225`; shows the sign flipping under loop reversal. |
| `mc_check.py` | Monte Carlo for `lem:ito-expand` / `prop:brownian-chord-closure`: `Var G = 5/4`, `Var X₂ = 1/4`, `Var G_chord = 2`, zero covariances. ~40 s. |
| `so3_check.py` | closed form `‖R₁R₂−R₂R₁‖_F = 4√2·√(t(1−t))` and the small-angle coefficient `√2|ab|`. |
| `fisher_check.py` | superseded first bracket attempt, kept for the record. `loop_check.py` is the correct object. |

## Usage

From the repository root:

```bash
cd "arena agent companion workspace/v31_sweeping_wellposed_bridge"
python3 "../../audit round 2/tools/structural_audit.py"
python3 "../../audit round 2/tools/loop_check.py"
python3 "../../audit round 2/tools/so3_check.py"
python3 "../../audit round 2/tools/mc_check.py"
```

## Expected output

`structural_audit.py` on the audited revision (`b259af2`, source SHA-256 `350278e3…d6bfcf`):

```
labels: 438   refs: 587   missing_refs: 0   wrong_type_refs: 0
orphan_labels: 188   label_type_mismatch: 30   theorem_like_without_proof: 14
bib_not_cited: 19    figures_missing: 0        appendix_line: 11661
```

`loop_check.py`:

```
(1/3,1/3): dy/a^2 -> 0.7251 (a=0.02), 0.7372 (a=0.01)   published 0.750000
(1/4,1/10): dy/a^2 -> 0.4477 (a=0.02), 0.4548 (a=0.01)  published 0.462222
```

`so3_check.py`: max deviation 6.7e-16; ratio 0.99999 at a=0.01.
`mc_check.py`: 1.2430 / 1.9904 / 0.2483 / −0.0008 / −0.0019 against 1.25 / 2 / 0.25 / 0 / 0.
