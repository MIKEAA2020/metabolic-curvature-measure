#!/usr/bin/env bash
# Clean-checkout entry point for the v52 verification suite.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
VENV="${V52_VERIFY_VENV:-$ROOT/.venv}"
PYTHON="${V52_VERIFY_PYTHON:-python3}"

if [[ ! -x "$VENV/bin/python" ]]; then
  "$PYTHON" -m venv "$VENV"
fi

if ! "$VENV/bin/python" -c 'import sympy; assert sympy.__version__ == "1.14.0"' 2>/dev/null; then
  "$VENV/bin/python" -m pip install --disable-pip-version-check \
    -r "$HERE/requirements-verify.txt"
fi

exec "$VENV/bin/python" "$HERE/verify_release_v52.py" "$@"
