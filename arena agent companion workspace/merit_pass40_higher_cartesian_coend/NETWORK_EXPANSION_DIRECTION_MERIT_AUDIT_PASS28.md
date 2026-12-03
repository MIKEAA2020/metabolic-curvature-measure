# Network-expansion direction and seed audit — pass 28

## Outcome and adjudication

Pass 27 identified that the historical E14 expansion ignores reaction direction bounds. This pass tests whether that issue actually changes its reported comparison, rather than treating a theoretical implementation difference as evidence of a changed result.

Using the repository's `data/bigg_models/iJO1366.json`, the independently written qualitative expansion reproduces the historical 18-member seed, 45-member scope, three in-place passes including the final unchanged pass, and all 50 reported negative benchmark memberships. The alternative rule admits the written forward direction only when the upper bound is positive and the reverse direction only when the lower bound is negative. **For this particular deposited model and seed, its scope is identical.** Therefore reaction-direction handling alone does not explain the historical benchmark outcome in this reconstruction. The result does not prove equivalence for other seeds, bounds, networks, or implementations.

The source resets all exchange uptake bounds and reopens 18 named exchanges, omitting proton and water. The deposited model file has lower bound -1000 for each of `EX_h_e` and `EX_h2o_e` before that reset. As a declared sensitivity experiment, adding `h_e` to the seed produces a 60-member direction-aware scope, including cytosolic glucose, but still zero of the 50 benchmark metabolites. Adding `h2o_e` alone gives 48; adding both gives 60. These are qualitative seed substitutions, not a reconstruction of an experimental medium, an FBA solution, or proof of viability. They reveal seed dependence but do not repair or validate the comparison.

## Verification and limits

`checks/network_expansion_direction_pass28.py` performs both fixed-point expansions and tabulates the archived 50 rows. Its inputs are packaged in `evidence/structural_pass27/` and `evidence/structural_pass28/`. The model JSON SHA-256 is `2ae842782a7321a29389eb668eb397939a048c7d1e1aa27958375e8ecb61871f`; its repository history last changed at `c6c05d1d63cf5160bea485eae030168eb847007d`. The original script dynamically called `load_model`, so exact byte identity with its historically loaded model is not established merely by this reproduction.

The manuscript's E14 source-validity remark now incorporates the negative finding and seed sensitivity. The broader source audit's COT-domain and zero-flux limitations remain unchanged. The revised main PDF rebuilt in two passes (99 pages; supplement unchanged at 15); searched logs contain no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. The structural audit retained all 37 historical anchors and found no missing referenced figures. Neither this pass nor the preceding E14 pass supplies validated causal labels or a complete empirical audit.
