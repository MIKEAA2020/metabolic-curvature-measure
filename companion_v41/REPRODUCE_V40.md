# V40 build, exact verification, and release identity

The v40 main source is `companion_categorical_v40.tex`, its generated PDF is `companion_categorical_v40.pdf`, and the companion supplement is `illustrative_supplement.tex` / `.pdf`. The bibliography is `companion_refs_v40.bib`. The main PDF identifies itself as Version 40; the supplement explicitly accompanies v40. The historical Zenodo record discussed in the paper contains v14, not v40. A Git commit and this package's SHA-256 manifest are not a substitute for an independently deposited, version-specific archive.

## Rebuild

A successful build used pdfTeX 3.141592653-2.6-1.40.26, BibTeX 0.99d, TeX Live 2025/dev/Debian and its installed packages. The main paper requires the LaTeX base, recommended, extra and recommended-font collections; the unused `mathrsfs` dependency was removed in v39. From this directory:

```
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v40.tex
bibtex companion_categorical_v40
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v40.tex
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v40.tex
pdflatex -interaction=nonstopmode -halt-on-error illustrative_supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error illustrative_supplement.tex
```

Exact PDF bytes can differ across TeX distributions and build times; verify the distributed PDF against the manifest, not against an independently rebuilt byte-for-byte hash. Check final logs for unresolved labels/citations and package/font warnings. Optional image and text extraction checks require Poppler tools.

## Verify the global selector certificate

The successful independent check used Python 3.13.18 and NumPy 2.3.5. NumPy is the only non-standard Python dependency used by this verification path; SciPy and highspy are not needed to verify the certificate. In an appropriate Python environment:

```
python -m pip install 'numpy==2.3.5'
python global_selector_explore/stoichiometric_propagation/verify_propagated_global_bound.py
```

The checker independently replays the exact stoichiometric propagation trace and reruns base, coordinate and competitor verification before checking rational outer-LP residuals. Its expected final result is `362419216553/200000000000000`, approximately +0.001812096082765, strictly less than +0.002. **It does not prove a negative sign.** The script writes verification summaries, which should be deterministic for the pinned inputs. An LP solver and additional packages are needed only to regenerate floating-point candidates, not to verify them.

The 16 numerical competitor NPZ inputs are checked against the exact feasible repaired competitors; floating-point candidates and multipliers are not themselves treated as exact feasibility or optimality evidence. The stated bound applies only to the pinned iML1515 model, pair, intervention semantics and near-optimal sublevels described in the manuscript.

## File integrity

`release_manifest_v40.json` records SHA-256 hashes and byte sizes of the checkpoint files, excluding itself, ephemeral build outputs and designated helper artifacts. To verify the local package:

```
python audit_review/check_release_manifest_v40.py
```

The immutable GitHub commit containing this manifest is recorded separately in the independently downloaded GitHub-verification report; the commit cannot be embedded in a file whose own contents determine that same commit without creating a self-reference. The copied original audits remain separate in `audit_review/` and their joint adjudication is `V39_JOINT_AUDIT_ADJUDICATION.md`.

## Scope

The clean build, structural scans and exact certificate rerun do not establish correctness of every proof, validate the archived biological pipelines, or settle the global order sign. The version-specific external archival deposit, date/clock reconciliation, journal selection, and full submission review remain open.
