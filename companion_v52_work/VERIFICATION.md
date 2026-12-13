# v52 verification environment

## One-command verification

From a full checkout of the repository:

```bash
bash companion_v52_work/verify_release_v52.sh
```

The wrapper creates `.venv` if needed,
installs the pinned verification dependency (`sympy==1.14.0`), and
runs `verify_release_v52.py` with that interpreter. Subsequent runs
reuse the environment. The directory is git-ignored.

The verifier can also be invoked directly:

```bash
python3 companion_v52_work/verify_release_v52.py
```

It bootstraps the same pinned environment when SymPy is missing or the
version differs. Set `V52_VERIFY_NO_BOOTSTRAP=1` to disable automatic
environment creation; then the caller must provide the dependencies.

## Options

- `V52_VERIFY_VENV=/path/to/venv` chooses a different environment
  location. The path must contain a Python with `sympy==1.14.0`.
- `V52_VERIFY_PYTHON=python3.12` selects the interpreter used to
  create the environment.
- `V52_VERIFY_NO_BOOTSTRAP=1` disables automatic creation and
  re-execution. Use this in a pre-provisioned offline environment.

## Requirements

- Python 3.9 or newer with `venv` support (on Debian/Ubuntu,
install `python3-venv` if it is not already present).
- Network access on the first run, unless `V52_VERIFY_VENV` points to
  an already provisioned environment with `sympy==1.14.0`.
- A full checkout. The v52 verifier also runs the v51 checker, which
  needs `companion_v50/`, `data/`, `download/`, and
  `selector_gap_work/` in addition to `companion_v51_work/` and
  `companion_v52_work/`. A sparse or filtered partial checkout is not
  sufficient.

## What is checked

- v52 source, bibliography, supplement, and synchronized exports;
- inherited v51 inputs and abstract are byte-identical;
- v52 manifest paths and hashes;
- exact semantic-cycle identities, fixed-point enclosure, and
  independent perturbation/Kraus checks;
- native RAF/IFS/Noether/BA checks;
- synthetic kinetic global-stability identities;
- the v51 release checker, including its evidence and certificate
  manifest.

The checks establish the declared finite identities and source
integrity. They do not constitute independent proof review, approval,
or biological validation.
