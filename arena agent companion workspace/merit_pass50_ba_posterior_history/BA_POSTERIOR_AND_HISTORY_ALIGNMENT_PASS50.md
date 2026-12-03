# BA posterior and backward-history alignment — pass 50

## Outcome

The preceding integration audit identified a concrete gap in the selected finite rate–distortion model: the backward effect map depends on the prior that generated its channel, while an ordinary optic does not automatically synchronize that token with the forward run. This pass gives a Bayesian decoder and an explicit selected history mechanism, and separates two different notions of sequential use.

## 1. A genuine posterior for the selected Shannon model

For fixed source p, reproduction prior q, Gibbs channel `W_q(y|x)` and BA output `q'=T(q)`, the output law is q'. Hence

`B_q(x|y)=p_x W_q(y|x)/q'_y`

is normalized, obeys Bayes' joint-law identity and preserves the selected sector label. Averaging these posteriors against q' recovers p. In particular the denominator is the **updated output law**, not the previous reproduction prior. This is a posterior for the declared finite Shannon model, not an identification with the manuscript's intended RPSI posterior.

## 2. Explicit history-aligned adapters

When the source and reproduction alphabets are the same, let H_n consist of actual BA prior histories `(q_0,…,q_n)`. The forward map appends `q_{n+1}=T(q_n)`. The stage's backward map removes the last history element and pulls an effect back by the channel generated using q_n.

These maps are well-typed Set adapters. Composing n stages with the **forward-generated history selected as the backward token** yields the effect product `W_q0* W_q1* … W_q(n−1)*` in the correct reverse traversal order. The prior history need not be recovered by inverting T. The selection of the matching token is explicit extra data; an ordinary optic does not enforce it by itself.

## 3. A crucial interpretation distinction

The standard BA iteration keeps p fixed. In a selected fresh-source realization, each epoch draws a new independent input from p and observes it through `W_qn`; its output has law `q_(n+1)`. Given all outputs, the posterior on the independent inputs factors into the corresponding B_qn. Here the optimization prior schedule is deterministic: observations do not feed back into the update.

That is not the same as sending one evolving label through the channels successively. The latter's second output is `W_q1* q1` in distribution-pushforward notation, whereas BA's second prior is `W_q1* p`; they generally differ. The history-aligned single-effect product describes the sequential-channel interpretation; the fresh-source interpretation uses a product channel on the collection of inputs. This distinction avoids claiming that optimization epochs themselves are a physical feedback trajectory.

## 4. Scope and reconciliation

The manuscript's dependency map and earlier caveats now point to this **selected** decoder and history rule rather than saying no such construction exists. It still lacks an identification with the intended predictive agent, an observation-dependent posterior feedback law, the actual WCIG update and the Fisher-transport closing interface. The result therefore does not construct the semantic seven-stage loop.

## Verification

`checks/ba_posterior_history_pass50.py` verifies four Bayes decoders, backward-product order, a three-epoch product posterior, and a two-state counterexample distinguishing fixed-source BA from sequential channel propagation. Passes 44, 48 and 49 and the structural RAF audit were rerun. The checks illustrate the algebra and do not validate a physical predictor.

The runtime had restarted without its previously installed LaTeX and PDF utilities, so they were restored; the first attempted build did not run. Two subsequent LaTeX passes completed successfully. The main PDF is 125 pages; the supplement remains 15 pages. Searched logs show no undefined references/citations, duplicate labels, overfull boxes or oversized floats; all 37 historical anchors and referenced figures remain present.
