#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
: "${FAN_RUN_DIR:?Set FAN_RUN_DIR to a fresh output directory outside this bundle}"
RUN_DIR="$(python -c 'import pathlib,sys; print(pathlib.Path(sys.argv[1]).resolve())' "$FAN_RUN_DIR")"
PINNED_INPUT_DIR="$RUN_DIR/pinned_inputs/arena agent main workspace/audit_package/optimal_set_fan"
REGEN_RUN_DIR="$RUN_DIR/base_regeneration"
REGEN_FAN_DIR="$REGEN_RUN_DIR/arena agent main workspace/audit_package/optimal_set_fan"
MODEL_PATH="$REGEN_RUN_DIR/data/bigg_models/iJO1366.json"
DEPS="${DEPS:-$RUN_DIR/deps}"

for path in "$PINNED_INPUT_DIR" "$REGEN_FAN_DIR" "$MODEL_PATH"; do
  if [[ -e "$path" ]]; then
    echo "Refusing to overwrite existing replay path: $path" >&2
    exit 2
  fi
done

python - <<'PY'
import sys
if sys.version_info[:3] != (3, 11, 2):
    raise SystemExit(f"Expected Python 3.11.2, found {sys.version.split()[0]}")
PY

export PYTHONNOUSERSITE=1
lock_matches() {
  PYTHONPATH="$DEPS${PYTHONPATH:+:$PYTHONPATH}" python - "$ROOT/requirements-lock.txt" "$DEPS" <<'PY'
import importlib.metadata
import sys
from pathlib import Path
expected_root = Path(sys.argv[2]).resolve()
for line in Path(sys.argv[1]).read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    if "==" not in line:
        raise SystemExit(f"Unpinned requirement: {line}")
    package, expected = line.split("==", 1)
    try:
        distribution = importlib.metadata.distribution(package)
    except importlib.metadata.PackageNotFoundError:
        raise SystemExit(f"Missing locked package: {package}=={expected}")
    actual = distribution.version
    if actual != expected:
        raise SystemExit(f"Version mismatch: {package}=={actual}, expected {expected}")
    location = Path(distribution.locate_file("")).resolve()
    if location != expected_root and expected_root not in location.parents:
        raise SystemExit(f"{package} is not isolated under DEPS: {location}")
PY
}

if ! lock_matches; then
  mkdir -p "$DEPS"
  python -m pip install --disable-pip-version-check --no-input --upgrade \
    --target "$DEPS" -r "$ROOT/requirements-lock.txt"
fi
if ! lock_matches; then
  echo "The isolated dependency directory does not match requirements-lock.txt: $DEPS" >&2
  exit 3
fi
export PYTHONHASHSEED=0
export PYTHONPATH="$DEPS${PYTHONPATH:+:$PYTHONPATH}"

mkdir -p "$PINNED_INPUT_DIR" "$REGEN_FAN_DIR" \
  "$REGEN_RUN_DIR/data/bigg_models"
tar -xzf "$ROOT/inputs/fan-source-inputs.tar.gz" -C "$PINNED_INPUT_DIR"
cp "$ROOT/inputs/iJO1366.json" "$MODEL_PATH"
cp "$ROOT/scripts/"*.py "$PINNED_INPUT_DIR/"
cp "$ROOT/scripts/"*.py "$REGEN_FAN_DIR/"
cp "$ROOT/inputs/PROJECTED_FAN_CERTIFICATION_PLAN_2026-12-07.md" \
  "$REGEN_FAN_DIR/PROJECTED_FAN_CERTIFICATION_PLAN_2026-12-07.md"
python -B "$ROOT/tools/verify_bundle_inputs.py" "$ROOT" \
  "$PINNED_INPUT_DIR" "$MODEL_PATH"

: > "$REGEN_FAN_DIR/model-pipeline-linprog-trace.jsonl"
: > "$REGEN_FAN_DIR/audit-linprog-trace.jsonl"

# Regenerate the initial environmental fan, centroid probes, tighter
# normal recheck, and both adaptive refinement rounds with scripts pinned
# at commit 2f87a11.
python -B "$ROOT/tools/trace_linprog.py" \
  "$REGEN_FAN_DIR/model-pipeline-linprog-trace.jsonl" \
  "$REGEN_FAN_DIR/certify_ijo1366_projected_environmental_fan.py"
python -B "$ROOT/tools/trace_linprog.py" \
  "$REGEN_FAN_DIR/model-pipeline-linprog-trace.jsonl" \
  "$REGEN_FAN_DIR/audit_ijo1366_candidate_cell_interiors.py"
python -B "$ROOT/tools/trace_linprog.py" \
  "$REGEN_FAN_DIR/model-pipeline-linprog-trace.jsonl" \
  "$REGEN_FAN_DIR/audit_ijo1366_candidate_normal_changes.py"
python -B "$ROOT/tools/trace_linprog.py" \
  "$REGEN_FAN_DIR/model-pipeline-linprog-trace.jsonl" \
  "$REGEN_FAN_DIR/refine_ijo1366_candidate_directions_round1.py"
python -B "$ROOT/tools/trace_linprog.py" \
  "$REGEN_FAN_DIR/model-pipeline-linprog-trace.jsonl" \
  "$REGEN_FAN_DIR/refine_ijo1366_candidate_directions_round2.py"

# Rerun face feasibility and outer-vertex LP attainment on the regenerated
# partition, then replay exact pair-region geometry and enumerate the fan.
python -B "$ROOT/tools/trace_linprog.py" \
  "$REGEN_FAN_DIR/audit-linprog-trace.jsonl" \
  "$REGEN_FAN_DIR/verify_ijo1366_solver_pinned_face_cell_feasibility.py"
python -B "$ROOT/tools/trace_linprog.py" \
  "$REGEN_FAN_DIR/audit-linprog-trace.jsonl" \
  "$REGEN_FAN_DIR/certify_ijo1366_outer_vertex_attainment.py"
python -B "$REGEN_FAN_DIR/verify_ijo1366_outer_vertex_region_enumeration.py"
python -B "$REGEN_FAN_DIR/enumerate_ijo1366_projected_normal_fan.py"
python -B "$ROOT/tools/check_replay_outputs.py" "$ROOT" "$RUN_DIR" \
  "$PINNED_INPUT_DIR" "$REGEN_FAN_DIR"

printf 'Pinned inputs: %s\n' "$PINNED_INPUT_DIR"
printf 'Fresh replay outputs: %s\n' "$REGEN_FAN_DIR"
printf 'Run metadata: %s\n' "$RUN_DIR/REPLAY_SUMMARY.json"
