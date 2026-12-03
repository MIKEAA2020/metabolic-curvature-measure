from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('therefore do not verify the matched theorem. Treat them as candidate\nphysical-reset computations pending independent code, orientation,\nand observable checks.', 'therefore do not verify the matched theorem. They are candidate\nphysical-reset computations; selected source, orientation and\nobservable checks are reported below, while the full simulation\nbattery has not been independently reproduced.')
a=s.index('The abelian verification of Remark~\\ref{rem:2cat-gluing-numeric}');b=s.index('\nThis historical calculation does not establish',a)
s=s[:a]+r'''The historical calculation uses the $SO(3)$ generator matrices and
an equal symmetric-gauge connection on both strata,
$A_\pm=(F/2)(x\,dy-y\,dx)T_z$, with the independent reset
$g_{+-}(x,0)=\exp(a_1xT_y)$. The archive reports agreement between
an ordered-product expression and its segmentwise implementation at
five loop sizes. These are consistency checks for that reset model,
not verification of the matched wall theorem.

The reported off-diagonal entry $H_{02}$ is not, by itself, a
noncommutativity witness. In the deposited rectangular formula,
setting $F=0$ makes every stratum transport the identity but yields
$H=\exp(-a_1\varepsilon T_y)$ and
$H_{02}=-\sin(a_1\varepsilon)$. Thus its leading reset contribution
is $-a_1\varepsilon$, already present with zero curvature, rather
than the previously claimed order-$a_1F\varepsilon^3$ mixing slope.
An order-sensitive witness must compare reversed products or subtract
an explicitly defined commuting/reset baseline. The statement follows
exactly from the source's two reset points and has also been checked
against its analytic function at selected sizes.'''+s[b:]
s=s.replace('comparison to the historical\nreported sign requires checking its orientation convention; (d) the non-abelian feature is detected\n($H_{\\mathrm{num}}[0,2] = 0$ at $a_1 = 0$, grows linearly in $a_1$).', 'the source labels the vertex order counterclockwise and compares\nagainst the opposite sign, despite executing the clockwise order.\nAt $F=2$ and $\\varepsilon=0.2$, the source numeric output differs\nfrom its printed opposite-sign target by about $0.451$ in Frobenius\nnorm and from the correct signed-area formula by $1.4\\times10^{-13}$.\nIts printed PASS for this comparison is unconditional. The nonzero\nentry $H_{02}$ is not alone a witness of noncommutation.')
s=s.replace('Historical reported outputs,\nnot independently reproduced here: (a)', 'The archive reports: (a)')
s=s.replace('($\\alpha = 0$, $\\beta \\neq 0$) recovers $H =\n\\exp(-F\\varepsilon^2 T_z) \\cdot \\Lambda(b_1 \\varepsilon)$ to machine\nprecision (rotation holonomy composed with uniform scaling).', '($\\alpha = 0$, $\\beta \\neq 0$) reports the comparison with\n$H=\\exp(-F\\varepsilon^2 T_z)\\cdot\\Lambda(b_1\\varepsilon)$\n(rotation holonomy composed with uniform scaling).')
a=s.index('For each shape, the historical calculation was reported');b=s.index('Outputs:\n\\texttt{two\\_cat\\_gluing\\_so3\\_topology',a)
s=s[:a]+r'''For each shape the archived code takes the same two-stratum setup,
$F=2$ and $\alpha(x)=1.5x$, and reports the listed five $\varepsilon$
values. For the circle and ellipse it first forms an inscribed
$200$-vertex polygon; its nominal $2000$- and $8000$-step calculations
then linearly subdivide the \emph{same} polygon, and the ``analytic''
reference calls the same numerical routine. Their agreement below
$10^{-10}$ tests subdivision consistency, not convergence to the smooth
curve or independence of the two implementations.

For $\alpha=0$ the signed polygon area controls the exact abelian
rotation. At $\varepsilon=0.8$, separate execution of the source
functions gives Frobenius errors about $9.35\times10^{-4}$ for the
circle and $4.68\times10^{-4}$ for the ellipse against the smooth
area formulas, despite same-polygon subdivision agreement near
$10^{-13}$. Thus the archive's unconditional printed PASS does not
establish machine-precision smooth-area recovery. These discrepancies
are consistent with $200$-gon area discretization, not a contradiction
of Stokes' theorem. The code's strict sign-change crossing detector
also misses a transverse crossing when the crossing is exactly a
sample vertex; its reported two crossings apply to its chosen grids,
not arbitrary polygonal inputs. Neither this diagnostic nor the
reported off-diagonal entries establish matched wall gluing or general
geometry-independence.
'''+s[b:]
p.write_text(s)
