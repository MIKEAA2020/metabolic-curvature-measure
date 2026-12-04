from pathlib import Path
p=Path('companion_categorical_v23.tex');s=p.read_text()
def once(old,new):
 global s
 assert s.count(old)==1,(old[:100],s.count(old))
 s=s.replace(old,new,1)
once('The SAVGS is the tuple $(B, E, \\mathcal P, \\varepsilon, \\Gamma)$:',r'The SAVGS data are $(B,\\pi:E\\to B,\\mathcal P,\\varepsilon,\\Gamma,\\mathcal W)$, where $\\mathcal W$ denotes the proposed boundary span:'.replace('\\\\','\\'))
once('At a constraint-switching boundary of the viability margin\n$\\varepsilon$ the smooth connection breaks down in the manner\ndescribed in \\S\\ref{sec:role}, and the holonomy of a\nboundary-crossing loop is defined only after the boundary behavior\nitself is specified.', 'At a constraint-switching boundary of the viability margin\n$\\varepsilon$, an active-set-derived connection may lose regularity or\nchange branch. Switching alone does not prevent a separately specified\nsmooth connection from extending across the wall. The holonomy of a\nboundary-crossing loop requires the chosen transport and boundary\nbehavior to be specified.')
once('$F_\\pm=(c_\\pm Z+[X,Y])\\,dx\\wedge dy$ can differ.', '$F_\\pm=(c_\\pm Z+[X,Y]+c_\\pm x[X,Z])\\,dx\\wedge dy$ can differ.\nAt the wall base point $x=0$ the last term vanishes, so the\nleading coefficient below is unchanged.')
once('For failure under idempotence alone, let $P=\\{0,1\\}$, $D(0)=1$,\nand let the two channels measure the standard basis of\n$\\mathbb C^3$ and reprepare labels according to $q_0=(0,0,2)$ and\n$q_1=(0,1,1)$.', 'For failure under idempotence alone, let $P=\\{0,1\\}$ and\n$D(0)=D(1)=1$. Let the two channels measure the standard basis of\n$\\mathbb C^3$ and reprepare labels according to the deterministic\nlabel maps $q_0=(0,0,2)$ and $q_1=(0,1,1)$.')
marker='\\begin{remark}[Ambient normalization and principal reduction]'
bridge=Path('new_transport_bridge.tex').read_text().replace('\\begin{example}[','\\begin{construction}[').replace('\\end{example}','\\end{construction}')
once(marker,bridge+'\n'+marker)
once('\\paragraph{Relation to the application paper.}',r'''\paragraph{A typed transport spine.}
The background-relative lift, locally maintained transport and a
specified readout yield a signed loop response
(Proposition~\ref{prop:maintained-readout-v23}). Exact or approximate
comparison maps transfer such responses with quantified defects
(Proposition~\ref{prop:response-comparison-v23}); existing optic and
classical--quantum interfaces supply selected comparisons, not a
universal identification. The Fisher example gives a nonzero
transverse readout in the very model whose constraint margin is blind
(Construction~\ref{ex:fisher-readout-v23}). These are mathematical
bridges; empirical realization remains a separate undertaking.

\paragraph{Relation to the application paper.}''')
once('\\begin{remark}[No automatic curvature or viability identification]',r'''\begin{remark}[RAF closure and catalytic startup]
The RAF definition used here takes the food closure of reactants
without requiring catalysts to be available at every production step.
For the eleven-reaction network, a separate exhaustive enumeration of
all $2047$ nonempty subsets finds no subset that can start by a
sequence in which every fired reaction already has an available
catalyst. Thus the $16$ RAFs and $21$ covers above coexist with the
absence of catalytic startup from the stated food. In that enumerated
model, adding $c$, $d$ or $e$ to the initial food enables startup of
the full set; these are altered initial conditions, not spontaneous
startup. The calculation distinguishes structural closure from a
stronger operational maintenance certificate; it does not establish
kinetic persistence or regeneration.
\end{remark}

\begin{remark}[No automatic curvature or viability identification]''')
p.write_text(s)
print('v23 source integrated')
