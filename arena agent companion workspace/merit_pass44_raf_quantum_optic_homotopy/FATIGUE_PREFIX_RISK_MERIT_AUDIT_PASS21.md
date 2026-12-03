# Fatigue threshold and prefix risk — merit pass 21

## Adjudication

The prior audit correctly found that the historical cumulative and product threshold times are derived from the same synthetic increments, not independent viability observations. It also established that unbounded Student-t increments can be negative or exceed one, and that the existing positive-increment product comparison does not apply almost surely to that source. Those findings remain unchanged.

The previous finite-variance Cantelli statement controlled the final sum; it did not generally control every prefix when increments may be negative. This pass closes that conditional mathematical gap without pretending that the source's assumptions or biological interpretation are established.

## Results added

1. For a specified deterministic baseline with positive threshold gap and square-integrable martingale noise, a bounded stopping-time/Cantelli argument bounds the probability of any prefix crossing by V/(V+gap^2). Increments may have either sign and may be dependent; conditional mean-zero martingale structure is required.
2. Without any moment or independence assumption, allocation of the threshold gap among increments and a union bound on their specified marginal tails gives a finite-horizon prefix-risk bound. This applies to infinite-variance tails, although it can be conservative and requires valid marginal tail information.

Neither statement validates a product as a physical viability fraction, proves a biological safety guarantee, or establishes that the historical code is a suitable real-world stochastic model. The text now distinguishes the finite-variance and tail-bound routes for Student-t degrees of freedom at or below two.

## Verification and limits

An exact four-path dependent martingale example verifies the stopping bound; an illustrative Student-t(df=1.5) marginal-tail calculation shows the second bound can be nontrivial despite infinite variance. See `checks/fatigue_prefix_risk_pass21.py` and its output. This is a model sanity check, not a statistical analysis of a new experiment. The structural check retains all 37 historical anchors with no missing/duplicate local labels or absent figures.

The main PDF compiled in two final LaTeX passes (96 pages); the unchanged supplement is 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared. The broader manuscript merit audit remains unfinished.
