# Manuscript Build Resolution (review item 22)

**Status: RESOLVED.** `manuscript/companion_categorical_v53.tex` compiles to a PDF
with `pdflatex` (two passes), exit 0, zero LaTeX errors.

## Dependencies

The main `.tex` pulls in 29 `\input{}` fragments and 14 figure images that are
not stored inside this review branch (they live in the local `companion_v50`,
`v51`, `v52` work trees). Every one of the 29 inputs and all 14 figures were
located in the local tree and copied next to the main file; after that the build
is clean.

Reproduce:

```
# from a directory containing companion_categorical_v53.tex
# copy in the 29 \input fragments + 14 figures resolved from the local v50/v51/v52 trees
pdflatex -interaction=nonstopmode companion_categorical_v53.tex
pdflatex -interaction=nonstopmode companion_categorical_v53.tex
```

`companion_categorical_v53.pdf` in this directory is the compiled result.

## Note

The build artifacts (`\input` fragments, figures, `.aux`/`.log`/`.out`) are not
part of the branch's review contents; only the main `.tex` and the compiled
`.pdf` are retained here. The branch manifest does not cover the PDF (it is a
derived artifact).
