#!/usr/bin/env bash
# Build/check script for the independent proof-review Lean files.
#
# Requires a Lean 4.15 toolchain.  In this workspace the toolchain was
# built from source (see companion_v52_work/proof_review/
# INDEPENDENT_PROOF_REVIEW.md, "Toolchain"); override LEAN_BIN /
# LEAN_PATH to point at your own installation.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
LEAN_BIN="${LEAN_BIN:-$REPO/.proof-tools/lean4-4.15.0/build/release/stage1/bin/lean}"
LEAN_PATH="${LEAN_PATH:-$REPO/.proof-tools/lean4-4.15.0/build/release/stage1/lib/lean}"

if [ ! -x "$LEAN_BIN" ]; then
  echo "Lean binary not found at $LEAN_BIN (set LEAN_BIN)" >&2
  exit 2
fi

export LEAN_PATH
status=0
for f in Viability ZenoRate CommonFrame OpticCoherence; do
  echo "== $f.lean"
  if "$LEAN_BIN" "$HERE/$f.lean"; then
    echo "   OK"
  else
    echo "   FAILED" >&2
    status=1
  fi
done
exit $status
