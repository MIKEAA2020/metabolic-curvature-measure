# Read-only audit — `companion_categorical_v38.tex`

**Target:** `https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/companion_v38/companion_categorical_v38.tex`

**Audit mode:** read-only. No manuscript or repository file was modified. A local build was attempted only in `/tmp/kilo/audit`.

## Scope and method

- Downloaded the v38 manuscript and its `\input` dependencies.
- Checked section structure, labels, references, citations, figure/input paths, and build behavior.
- Reviewed the newly added v38 global-selector material and its stated scope.
- Sampled core mathematical arguments rather than claiming a full line-by-line referee report.
- The unmodified source did not build in the local TeX environment because the `rsfs10` font metric is absent. A temporary copy with `mathrsfs` omitted built successfully, with no unresolved references or citations.

## Findings

### S1 — must fix before submission

1. **Stale version metadata remains in the v38 source.**
   - The revision checkpoint still says **“Version 37”**: `companion_categorical_v38.tex:244`.
   - The file header still says **“V32”**: `companion_categorical_v38.tex:3`.
   - The bibliography is named `companion_refs_v37` and its header describes the v16 manuscript: `companion_categorical_v38.tex:11893`, `companion_refs_v37.bib:1-3`.
   - The supplement title page says it accompanies the **v37** manuscript: `illustrative_supplement.tex:20`.
   - These are release-hygiene defects, but they are visible and undermine confidence in the version chain.

2. **The global-selector result is explicitly not a global sign proof.**
   - The v38 addition proves only a positive upper bound over declared near-optimal first-stage sublevels for one case: `global_outer_certificate_bridge.tex:16-21`.
   - The conclusion correctly says it does **not** establish a global order sign: `companion_categorical_v38.tex:11493`.
   - This is not a mathematical error, but the paper’s headline framing must not be read as resolving selector-independent order effects.

### S2 — likely referee flags

3. **Exact-rational certificate reproducibility is not established in this audit environment.**
   - The manuscript says the checker and certificate data are supplied: `global_outer_certificate_bridge.tex:24-31`.
   - The verifier script imports NumPy: `global_selector_explore/verify_global_outer_bound.py:8`.
   - The local Python environment has no NumPy, so the exact certificate could not be rerun here. This is an environment limitation, not evidence that the certificate is false.

4. **The structural checker reports false-positive appendix-region sections.**
   - `audit_review/structural_audit_v38.py:123-137` treats every `\input` section as being in the appendix region after `\appendix`.
   - The v38 source places the new selector inputs before the Conclusion: `companion_categorical_v38.tex:11476-11490`.
   - The report should not treat that checker output as a manuscript defect.

5. **Several theorem-like environments are data summaries or conditional results.**
   - The paper’s own status conventions require proof status to be clear: `companion_categorical_v38.tex:414-420`.
   - The v38 global result is a computational result, not a theorem: `global_outer_certificate_bridge.tex:16`.
   - This is mostly handled in v38, but the broader paper still needs careful separation between proved mathematics, conditional bridges, and numerical evidence.

### S3 — polish

6. **Build warnings are minor.**
   - The temporary build produced underfull boxes and hyperref PDF-string warnings.
   - No undefined references, missing citations, missing figures, or missing input files were found in the successful temporary build.

## Bottom line

The v38 manuscript is internally cleaner than the earlier v31 audit target: the new global-selector addition is scoped carefully and does not overclaim a sign. The main blockers are stale version labels and the fact that the central new computational certificate could not be independently rerun in this environment. No definite mathematical contradiction was found in the sampled core arguments.