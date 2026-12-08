# v50 verification environment

## Local toolchain

- OS: Linux, bash
- Python: 3.12.3
- NumPy: 1.26.4, loaded from a temporary user-space package
- TeX: pdfTeX 3.141592653-2.6-1.40.25, TeX Live 2023/Debian
- `mathrsfs.sty` is installed but `rsfs10.tfm` is absent in this TeX
  installation. The v50 source does not load `mathrsfs`, so this missing
  font does not block the build.

## Exact certificate replay

The full v48 direct-LP verifier completed successfully under the Python
and NumPy versions above. Its output is
`selector_gap_work/verified_direct_selector_lp_joint_1e-2_replay_v49.json`
and is byte-identical to the saved v48 summary
`verified_direct_selector_lp_joint_1e-2.json`.

The v49 derived-certificate verifier was rerun in the v50 release and
returned:

```text
PASS exact release nesting and v48 selector certificate
PASS first-stage displacement budget 6.986663764362179
PASS second-stage displacement budget 4.698664786350445
PASS tracking error bound 7.1527971359911e-05
PASS tracked global endpoint sign -286696402177/1000000000000000 ~ -0.000286696402177
```

No LP solver status is used as an exact proof. Exact scripts use
`fractions.Fraction`; numerical arrays are used only to reconstruct the
pinned rational inputs and candidate dual multipliers.

## Structural audit

`companion_v50/structural_audit_v50.py` reports:

- 12,559 main-source lines;
- 517 labels and 783 references;
- zero missing references;
- zero wrong-type references;
- zero cited keys absent from the bibliography;
- zero missing figures;
- zero theorem-like environments without a following proof, with the
  terminal-coalgebra proof explicitly deferred to the appendix;
- 197 orphan labels and 16 uncited bibliography entries, retained as
  cleanup candidates rather than destructively removed.

The script's label/environment coherence list is a screening heuristic:
it includes unlabeled remarks and nested equation labels, so those
entries are not by themselves proof defects.

## PDF builds

The main v50 source and the self-contained source each build to 179
pages after the complete pdfLaTeX/BibTeX/pdfLaTeX sequence. The
supplement builds to 16 pages. Final logs contain no unresolved
references or citations and no multiply defined labels. The only
searched font warning is the pre-existing `OMS/cmtt/m/n` substitution;
it is not a mathematical or reference error.

The standalone source inlines all bridge files, so certificate and
proof text can be inspected without following `\input` commands.
