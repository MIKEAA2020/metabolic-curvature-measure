# Review of GitHub manuscript prose and Gemini rewrite

## Sources checked

The relevant target is the GitHub repository `MIKEAA2020/metabolic-curvature-measure`, not just the similarly numbered local `audit_package` snapshots. I reviewed:

- [`scripts/journal_manuscript_v5.tex`](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/scripts/journal_manuscript_v5.tex) and [`scripts/journal_manuscript_v6.tex`](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/scripts/journal_manuscript_v6.tex) (the earlier, more formal prose);
- [`download/journal_manuscript_v7.tex`](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/download/journal_manuscript_v7.tex) (the later in-repository prose version);
- the Gemini portion of [`external_audits/humanized/curvature humanized.txt`](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/external_audits/humanized/curvature%20humanized.txt) (the attempted complete humanized draft); and
- [`download/Humanized_Versions_Evaluation_and_Synthesis_Plan.md`](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/download/Humanized_Versions_Evaluation_and_Synthesis_Plan.md) (the repository's own evaluation record for the Qwen, Gemini, and Grok attempts).

The local v22–v25 files reviewed in the preceding pass are a separate set of snapshots; they were not a substitute for checking this GitHub material. That earlier review's two adopted edits remain reasonable, but its source scope was incomplete.

## Editorial assessment

The rewrite has real strengths in reader accessibility: it gives verbal explanations after equations, explains what a facet atom combines, and makes the objective/flux-layer distinction more intuitive. Those are useful goals. The Gemini draft should not be used as a base, however. Its prose often makes the score an integral of the ambient facet measure, asserts unconditional continuity/uniqueness for the selected map, describes associations as predictions, and presents protein buffering and post-translational memory as mechanisms. Those claims do not match the audited manuscript. The attempted file also mixes Markdown and LaTeX and contains known cross-citation and structural problems, as detailed in the repository evaluation note.

### Worth carrying over, with revisions

1. **Opening context.** The earlier drafts and v7 lead with environmental change and pathway redistribution. v29 now says that changed nutrient or enzyme-capacity bounds can shift *predicted* pathway flux allocation. This keeps the reader-facing context without implying direct observation or a biological control mechanism.
2. **Claim structure.** v5/v6/v7 use an explicit claim sequence. v29 adapts that signposting into three short questions aligned with the current paper: regularity/continuity of the selected LP map, map versus path-corner sources of sampled events, and the gene-level association/protein evidence.
3. **Atom gloss.** The Gemini draft's explanation that an atom combines the gradient jump, orientation, and facet size is useful. v29 adds that gloss, while correcting the measure notation: in dimensions above one, $\delta_F$ is the normalized facet measure, not a point Dirac mass.
4. **Value-layer visibility.** The rewrite tries to explain the coupling identity in words. v29 adds a strictly scoped gloss: the value-slope jump sees the objective-weighted projection, and a component in the null space of $c^\top$ is invisible at that event. It does not generalize this into the attempted degenerate-face/zero-cost-pathway dichotomy.
5. **Object separation.** The earlier v6/v7 and v23/v25 prose distinguishes ambient curvature, pathwise scores, and value-layer diagnostics. The current draft keeps this separation and improves it by defining score scaling and separating peak, event-TV, and movement controls.
6. **Map/path split.** A one-sentence reading of the symmetric split now says that the map term evaluates the Jacobian change at the average tangent, while the path term evaluates the tangent change under the average Jacobian. This is the exact algebraic content of the decomposition, not an additional mechanism.

### Not carried over

- “True curvature,” unconditional continuity of the selected flux map, or the assertion that active-set switches necessarily produce abrupt flux jumps. The paper states uniqueness and continuity assumptions separately and scopes the certificate to the specified domain.
- Defining $\kappa^\mu$ by integrating $\mu$ along a path. The locked score is a sampled peak statistic with a selector, path parameterization, event geometry, and gene aggregation; only the explicit event decomposition supports a narrower connection.
- Claims that the association demonstrates transcriptional prediction, translational buffering, or a particular physical memory substrate. The evidence is within-panel/observational, cross-platform results are mixed, and the protein result is not a mechanism test.
- The Gemini rewrite's universal claims about objective-invisible events, degenerate optimal faces, and zero-cost substitutions. The coupling identity alone does not establish those classifications.
- Changelog/meta wording, internal version labels, ASCII diagrams, Markdown–LaTeX hybrids, and broad phrases such as “the framework unifies” without a specific theorem-level statement.

## Resulting file

A separate v29 draft applies the selectively useful prose ideas above to v28. No numerical results, proofs, or scope claims were changed. v28 and all earlier local manuscript files remain untouched. The v29 source and PDF are accompanied by `BUILD_v29.md` and `v29_audit_manifest.sha256`.
