from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
a=s.index('\\begin{remark}[Historical Phase III diagnostic]');b=s.index('\\end{remark}',a)+len('\\end{remark}')
s=s[:a]+r'''\begin{remark}[Historical Phase III diagnostic and targeted reruns]
\label{rem:phase3-operational}
For each Phase I failure, the deposited code computes the fraction of
$251$ recovery samples (including the reset initial state) strictly
above $0.1$, and compares mean, minimum and maximum of up to two
perturbed recoveries to the reference with relative tolerance $0.30$
and denominator floor $10^{-3}$. It accepts the historical Phase III
flag if the Phase I flag passes, or if the occupation fraction is at
least $0.4$ and all sampled summary comparisons pass. The latter
branch does not itself require a successful knockout. A fraction
threshold permits time below the viability threshold and is not a
pathwise viability condition; finite summary agreement is not a proof
of homotopy equivalence or contractibility of $\mathcal R(a,b)$.

We reran the pinned H/I/J functions for their three Phase I failures
using Python hash seeds $0$--$11$, retaining the deposited perturbation
seed and other parameters. In every tested process H/ALA passed with
fraction $125/251\approx0.498$, I/FBP passed with $214/251\approx0.853$,
and J/AcCoA failed with $69/251\approx0.275$. J's fraction falls below
$0.4$, so its perturbation branch was not run. For H the chosen five
related species came from $28$ candidates, with $12$ distinct subsets
in these runs; for I they came from six, with four distinct subsets.
The two H perturbed target traces nevertheless matched the reference
exactly at the recorded floating-point samples in all these runs; for
I the largest pointwise difference ranged from approximately
$0.00431$ to $0.0353$ over the $24$ perturbed traces. The initially
knocked-out target was zero, so multiplicative perturbation did not
perturb that target in any of these cases. Some other perturbed initial
coordinates exceeded the nominal $100$ cap before the first Euler
update; the recovery function retains that initial sample and clips
subsequent iterates.

These targeted source-function reruns reproduce the three displayed
classifications for the tested seeds, not the unspecified original hash
seed or all earlier networks. They demonstrate dependence of the
selected perturbations on process hash order, not a changed verdict in
the tested range or invariance for all seeds. They neither validate the
continuum model nor repair the baseline, reset, intervention or
path-space limitations in Remark~\ref{rem:projected-certificates}.
The scripts and run records are in \texttt{checks/phase3\_hash\_audit.py}
and \texttt{evidence/phase3\_pass11/}.
\end{remark}'''+s[b:]
s=s.replace('reported concentrations. Phase III perturbed trajectories were not\nreproduced.', 'reported concentrations. The three Phase III failure cases were later\nrerun for twelve hash seeds as described in\nRemark~\\ref{rem:phase3-operational}.')
s=s.replace('species from a set without sorting; process hash ordering can affect\nselection, but the impact on archived outcomes has not been tested.', 'species from a set without sorting; tested hash seeds change the\nselection but not these three resulting flags\n(Remark~\\ref{rem:phase3-operational}).')
s=s.replace('H/I/J Phase I rows were reproduced under the archived protocol;\nother rows and Phase III conversions were not independently reproduced.','H/I/J Phase I rows and the three H/I/J failure-case Phase III flags\nwere rerun under the archived code for the tested hash seeds; other\nnetwork rows were not independently reproduced. See\nRemark~\\ref{rem:phase3-operational} for what those reruns establish.')
p.write_text(s)
