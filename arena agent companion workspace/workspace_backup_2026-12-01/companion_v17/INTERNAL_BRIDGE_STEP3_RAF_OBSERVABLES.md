# Internal bridge step 3 — RAF pruning, coend composition, and event dynamics

## Purpose and dependencies
The manuscript already contained a coreflection from RAF pruning, a synthetic reachability channel, a residual-dependent coend optic, and a separately coupled matched-feedback update. This step connects their *observable behavior* and tests whether ordinary coend composition implements the dynamically reselected update. It does not claim a new biological channel or that all semantic optics have been constructed.

## Proved transfer from pruning to events
`thm:raf-pruning-event-dynamics` uses S_n=Dⁿ(S₀), C_n=cl_{S_n}(F), C_{−1}=X, anchor f₀, and μ(B)=tr(Π_Bρ₀). In the existing coupled model (S,ρ)↦(D(S),E_Sρ), for every B⊆X and n≥0,

    p_{n+1}(B)−p_n(B) = −μ(B∩(C_{n−1}\C_n))        if f₀∉B,
                        +μ((C_{n−1}\C_n)\B)        if f₀∈B.

Hence non-anchor event probabilities decrease and anchor-containing event probabilities increase, with exact increments determined by initial probability mass in each lost reachability layer. The formula connects the combinatorial pruning stages to the event decoder of the declared channel and its limiting coreflection. Reaction deletion need not shrink closure, so probability need not change at each pruning step. These are probabilities in the synthetic measure-and-prepare encoding, not concentrations or a biological knockout prediction.

## A non-decorative obstruction
`prop:raf-static-coend-feedback` calculates the actual n-fold Set coend normal-form composition of the existing residual-dependent RAF optic:

    u_n(S,(A,B)) = Dⁿ(S∩A),    v_n(A,B) = (A,q_A⁻¹(B)).

The feedback reaction set A remains fixed through this coend composition. With S=A=S₀, its forward output agrees with n pruning steps, but its backward event remains q_{S₀}⁻¹(B). In the coupled model, the selection A=S is renewed at each update, producing q_{S_{n−1}}⁻¹(B). If closure shrinks, these can differ. Thus forward agreement does **not** establish an intertwiner of the complete forward/backward behavior, and repeated external feedback selection is not automatically the same operation as coend composition. This refines the categorical open problem rather than treating a selected feedback convention as canonical.

## Explicit pinned-network instance
Use the manuscript's 11-reaction network, food {a,b}, and S₀=U\{r₃}. Independent food-closure pruning gives:

- S₀={r₁,r₂,r₄,r₅,r₆,r₇,r₈,r₉,r₁₀,r₁₁}; closure {a,b,c,d,f,g,h,i,j,k,l,m}.
- S₁={r₁,r₂,r₅,r₆,r₇,r₈,r₉,r₁₀,r₁₁}; closure {a,b,c,d,g}.
- S₂={r₁,r₂,r₅}=P(S₀); closure {a,b,c,d,g}.

For anchor a, an initial uniform density on the 13 labels, and B={f,h,i,j,k,l,m}, the model gives p₁(B)=7/13 and p₂(B)=0. The fixed-feedback coend square instead gives 7/13 for its event pullback, although its forward reaction output is S₂. This is a theoretical intervention on the stated network and synthetic channel, not an experimental metabolic result.

## Checks and build
`checks/raf_pruning_optic_dynamics.py` imports the independent pinned-network food-closure checker and exhaustively checks all 2,048 reaction subsets and 54,067 singleton-event/stage instances of the layer identity and scheduled pullbacks. Of these initial subsets, 640 have strict food-closure shrinkage at the first pruning step. It independently recomputes the stated intervention and checks 150 randomly selected normal-form coend compositions for n=1,…,4. The proof covers all events; singleton checks alone do not constitute the proof. `bridge_raf_dynamic_observables_checks.txt` also records the pre-existing 80-random-network coreflection/channel audit and reconciliation anchor/figure checks.

The first build exposed an overfull display; it was reflowed. Final pdflatex → BibTeX → pdflatex ×2 succeeded at 96 pages with no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Source SHA-256 `229b01b1ef040607ce8f6bf28413977b67b75f9af6d8ff9f44ccbfa03c57d52c`; PDF SHA-256 `b9102f8204defab86032057f6d82c6fd3b30d2b79de92f1b6cbbb8f681ee1934`. Independent review of the new mathematics remains appropriate.

## Next dependency
To obtain a genuine categorical realization of the dynamically reselected model, construct a typed mechanism that carries the evolving reaction set and event feedback through composition, then prove its forward AND backward behaviors commute with the coupled update. The result here gives an explicit obstruction that any such construction must overcome; it does not prescribe a unique solution.
