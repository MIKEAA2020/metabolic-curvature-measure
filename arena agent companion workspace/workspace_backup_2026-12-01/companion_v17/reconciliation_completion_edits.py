from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
old='where the box-invariance paragraph\nabove verifies $T:X\\to X$ and hence $T_{\\mathrm{reg}}:X\\to X$,\nbecause $\\Lip(T_{\\mathrm{reg}})<1$.'
new='where the box-invariance paragraph establishes $T:X\\to X$, and\nRemark~\\ref{rem:km-instantiation} separately verifies\n$T_{\\mathrm{reg}}:X\\to X$. The strict Lipschitz bound then gives\ncontraction on that invariant complete space.'
assert old in s;s=s.replace(old,new,1)
notes={
'fig:claimF':'Figure~\\ref{fig:claimF} displays the historical Claim F source trials and their restricted comparison.',
'fig:n4':'Figure~\\ref{fig:n4} summarizes the synthetic $n=4$ tests with the limitations described above.',
'fig:stress':'Figure~\\ref{fig:stress} displays the reproduced historical stress grid and its paired-threshold statistics.',
'fig:levy-3half':'Figure~\\ref{fig:levy-3half} plots the analytic total and component standard deviations.',
'fig:zeno':'Figure~\\ref{fig:zeno} contrasts the deposited single-interval curves with the separate fixed-time calculation.',
'fig:titer-conv':'Figure~\\ref{fig:titer-conv} shows the historical base and control cloud iterations.',
'fig:titer-d10d20':'Figure~\\ref{fig:titer-d10d20} displays the axis-aligned extension runs.',
'fig:titer-rotated':'Figure~\\ref{fig:titer-rotated} displays the rotated extension runs.',
'fig:hasse':'Figure~\\ref{fig:hasse} displays the five-reaction Set-level inclusion diagram.',
'fig:hasse-extended':'Figure~\\ref{fig:hasse-extended} displays the eleven-reaction Set-level inclusion diagram.'}
for label,text in notes.items():
 pos=s.index('\\label{'+label+'}'); start=s.rfind('\\begin{figure}',0,pos); assert start>=0
 s=s[:start]+text+'\n\n'+s[start:]
s=s.replace('Other material, including the abstract and later categorical, stochastic, and benchmark claims, remains under audit and must not be interpreted as having been revalidated in this checkpoint.', 'The recorded prior findings have been reconciled by topic, but open constructions, historical datasets, and proofs still require the separate verification and review identified below; this is not a submission-ready certification.')
p.write_text(s)
