# iJO1366 projected-fan rerun record

This directory contains the pinned inputs, software lock, replay command, fresh run summaries, and compressed outputs for the tolerance-scoped two-dimensional projection audit of the iJO1366 primary-biomass face onto `(PGI, G6PDH2r)` over `q_glc in [1,5]` and `q_O2 in [5,22]`.

## Pinned model and source

The exact model file is the public repository file `data/bigg_models/iJO1366.json` at commit [`2f87a11d09e32b7bef72526feafd4b28a55551c2`](https://github.com/MIKEAA2020/metabolic-curvature-measure/commit/2f87a11d09e32b7bef72526feafd4b28a55551c2). It is 1,955,286 bytes with SHA-256 `2ae842782a7321a29389eb668eb397939a048c7d1e1aa27958375e8ecb61871f`. The input archive `inputs/fan-source-inputs.tar.gz` has SHA-256 `5cd1ff4d00526c22759f3730d80fb9e8bfaa7789e7350aceaad291f658a56c98`. It contains the frozen base environmental-fan artifact, interior-normal recheck, two adaptive-refinement artifacts, prior attainment/geometry records, and the pinned environmental-fan script. The companion `inputs/IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json` is a separately pinned reference artifact. All nine analysis scripts are copied from the same public commit; their individual hashes are in `MANIFEST.json` and `MANIFEST.sha256`.

The replay regenerates the initial model-based environmental fan, the interior-cell centroid probes, the tighter normal recheck, both adaptive-refinement rounds, the face-feasibility LPs, the outer-vertex attainment LPs, exact pair-region geometry, and the projected-fan enumeration from the pinned model and scripts. Archived artifacts are hash-verified reference inputs for comparison; the fresh run does not rely on the archived round-one or round-two outputs as computational inputs. This is content-level rerun evidence, not a claim of byte identity with an earlier archive.

## Software and numerical settings

The lock targets Python 3.11.2, COBRApy 0.32.1, NumPy 2.4.6, SciPy 1.17.1, and its bundled HiGHS 1.12.0. The audit uses `scipy.optimize.linprog(method="highs")`; each final feasibility/attainment LP is required to use presolve with primal and dual feasibility tolerances `1e-10`. HiGHS' unmodified defaults are probed at runtime and recorded in `ENVIRONMENT.json`; notably `random_seed=0`, `threads=0`, and `ipm_optimality_tolerance=1e-8`. The pinned support-LP retry sequence is presolve-off `highs` then `highs-ds`, with `1e-8` primal and `1e-9` dual feasibility tolerances; actual retries are counted in the run record. `PYTHONHASHSEED=0` is set by the runner; the nine pinned analysis scripts contain no explicit random sampling.

Declared numerical gates are `1e-6` for primary/support gaps, projected dimension, and outer-vertex coordinate matching, and `2e-7` for primal equality/bound residuals. The adaptive-refinement scripts use a `1e-7` centroid support-gap threshold and `1e-3` direction-distance threshold. Geometric pair-region intersections and slack tests use exact `Fraction` arithmetic over stored binary-float data. This is not an exact-rational certificate of the primary optimal set or a certificate in all 2,583 reaction coordinates.

## Reproduce

Run from this directory with Python 3.11.2. Choose a fresh external run directory. If the locked packages are not already present under `DEPS`, the script installs them from `requirements-lock.txt` using pip.

```bash
FAN_RUN_DIR=/tmp/ijo1366-fan-replay \
DEPS=/tmp/ijo1366-fan-replay-deps \
bash REPRODUCE.sh
python tools/build_manifest.py /tmp/ijo1366-fan-replay
```

The runner verifies the model, source archive, all nine pinned scripts, and archived-input hashes before running; checks package versions; regenerates the base fan, interior probes, normal recheck, and both adaptive refinements; traces SciPy `linprog` calls; executes the final feasibility, attainment, geometry, and fan audits; and fails if expected statuses, numerical gates, counts, or solver options do not match. It writes `REPLAY_SUMMARY.json` and `ENVIRONMENT.json` under `FAN_RUN_DIR`. `tools/check_replay_outputs.py` verifies the final count tuple and its source links. The fresh outputs are bundled under `outputs/`; `outputs/OUTPUTS.sha256` lists hashes of the uncompressed members. `MANIFEST.json` records those per-output hashes and the compressed archive hash. Run `sha256sum -c MANIFEST.sha256` from this directory to check the packaged files; after extracting the replay-output archive, verify its members against `outputs/OUTPUTS.sha256`.

## Provenance limits

The Results counts come from the regenerated 187-cell refinement and the rerun LP-feasibility, outer-vertex-attainment, and exact pair-region geometry stages. The archived base, interior-probe, interior-recheck, and refinement artifacts are hash-verified comparison references. The independent geometry verifier replays the pair-region construction and checks linkage to stored LP witness flags; it does not rerun the 8,323 witness LP solves. All LP primal/optimality claims remain subject to the stated floating-point tolerances.

No version-specific Zenodo DOI, `v53` tag, or repository release is assigned to this replay record. `MANIFEST.sha256` is the checksum manifest for this bundle; it is not a claim of an external manifest-backed deposit.
