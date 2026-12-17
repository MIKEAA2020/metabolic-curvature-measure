# Revision Plan for ∞-Coherent Assembly and Gluing Cocycle

**Source:** `external_audits/4th wave/companion paper audit/astra gluing.txt` (2043 lines, Parts I–X, Theorems A–G)
**Tested against:** branch `arena/9dd14687-metabolic-curvature-measure`, `companion_v52_work/manuscript/companion_categorical_v52.txt` (audit examined higher-optics constructions at lines 8227–8460 and stratified descent at lines 792–1130)
**Prioritization:** rigorous elevation over regressing — promote proved items, keep genuine conjectures conjectural, never weaken or delete an existing result.

**Scope boundary (governing rule):** This plan changes **no manuscript file**. All "promote to theorem" actions are recommendations recorded in revision notes, proof-status artifacts, and executable certificates for a future v53 revision. Nothing in `companion_categorical_v52.tex` or any other manuscript input is edited by this plan.

---

## 1. Executive summary

The audit recommends replacing the proof strategy rather than patching sketches. Against the audit's own executive table (9 rows): **6 items closable**, **1 requires additional proof**, **2 remain open/independent**.

| Obligation (audit's executive table) | Audit status | Plan disposition |
|---|---|---|
| Cartesian homotopy-coend ∞-coherent assembly (Theorem A) | Closable — presheaf slices of trivial bundles | **Recommend promotion to theorem** |
| General monoidal homotopy-coend optics (Theorem B) | Closable — Day convolution + free modules | **Recommend promotion, gated on independent Day review** |
| Compatibility of co-Yoneda normalization with composition | Closable — transport of enriched structure along quiver equivalence | **Recommend promotion (Theorem A, step A6)** |
| Selected higher feedback over arbitrary cartesian bases | Additional proof required | **Remain open** |
| Nonabelian gluing cocycle on finite incidences (Theorem C) | Closable — exact cycle obstruction | **Recommend promotion to theorem** |
| Common-frame construction on finite polyhedral/smoothly conical stars (Theorem D) | Closable — radial gauge | **Recommend promotion to theorem** |
| Distributional derivative and weak Stokes (Theorem F) | Closable under explicit regularity | **Recommend promotion to theorem** |
| Arbitrary finite Whitney stratification (as currently formulated) | Not reliably closed | **Remain open, reframed per §2.11** |
| Seven-domain semantic realization | Independent obligation | **Remain open** |

Derived items also promoted: Theorem E (quadratic holonomy, gated on D), Theorem G (groupoid descent, gated on D), controlled-contraction generalization (§15, conditional).

**No regression:** every currently proved theorem, counterexample, finite selected-feedback comparison, and scope limit is preserved verbatim. The audit's non-claims (Theorem G does not settle gerbes/higher bundles; Theorems A/B do not prove selected-feedback coherence; Whitney regularity is a genuine open problem) are preserved as non-claims.

---

## 2. Part-by-part audit extraction and incorporation

### 2.1 Part I, §§1–3 — Theorem A: cartesian optic assembly by indexed trivial bundles

**The root defect being fixed (audit §2).** The current v52 proof identifies the prospective mapping spaces but "the end of its proof appeals to a co-Kleisli construction and effectively asserts that the assembly has been obtained." The audit's boxed diagnosis: natural equivalence of mapping spaces ⇏ equivalence of enriched categories. The fix reverses the strategy: construct the ∞-category first (ambient construction), then compute its mapping spaces.

**Construction.** $\operatorname{Opt}_\times(\mathcal C) := \int_{\mathcal C^{op}}\mathcal T$ (cocartesian Grothendieck construction), where $\mathcal T_C$ is the full subcategory of the presheaf slice $\mathcal P(\mathcal C)_{/yC}$ spanned by trivial projections $yM\times yC\to yC$. Substitution coherence is inherited from pullback along the Yoneda embedding ($\mathcal T:\mathcal C^{op}\to\mathrm{Cat}_\infty$ is a genuine functor); composition is inherited from the slice; the structure is transferred to the homotopy coends by transporting the **entire associative algebra structure** (not just the binary operation) along the quiver equivalence $\eta:Q_{coend}\simeq Q_{normal}$.

**Incorporate as-is:**
- The boxed mapping-space ⇏ enriched-equivalence diagnosis.
- "No assumption of cartesian closedness... arbitrary pullbacks in $\mathcal C$... truncation to ordinary categories is required" — none needed.
- Steps A1–A6 as the proof skeleton.
- The audit's remark that associativity/unitality including all higher homotopies "follow from the Grothendieck construction. They do not require an additional coherence induction."
- Enriched-∞-category setting via nonsymmetric ∞-operads (Gepner–Haugseng reference below).

**Modifications/corrections before theorem status:**
- Step A2 interface-ordering check: $\operatorname{Map}_{\mathcal T_C}(yM\times yC, yM'\times yC)\simeq\operatorname{Map}_{\mathcal C}(M\times C,M')$ must match the manuscript's $(M,C)$ convention.
- Product-order check: the theorem statement writes $\operatorname{Map}(M\times C',M')\times\operatorname{Map}(C',C)$; step A4 writes $\operatorname{Map}(C',C)\times\operatorname{Map}(M\times C',M')$. Equivalent up to product symmetry, but the final write-up must fix one order and state the equivalence.
- Composition formula $(u_2,v_2)\circ(u_1,v_1) = (u_2\circ\langle u_1\circ(\mathrm{id}_M\times v_2),\pi_{C''}\rangle,\, v_1\circ v_2)$ with identity $(\pi_M,\mathrm{id}_C)$ must be checked against the manuscript's representative composition exactly.

**Plan actions:**
- P1.1: Draft Theorem A as a promotion recommendation (revision note only), citing the manuscript mapping-space formula as derived.
- P1.2: Keep the co-Kleisli reference in the manuscript as representative-level evidence; note supersession in the revision note; delete nothing.
- P1.3: Add verification artifact `cartesian_indexed_slice_proof.md` recording the two checks above.

### 2.2 Part II, §§4–5 — Theorem B: optics as opposite of free modules

**Construction.** $\mathcal D=\mathcal V\times\mathcal V^{op}$ (componentwise monoidal; same tensor order on the second factor). Day convolution $\star$ on $\mathcal P(\mathcal D)$: $y(d)\star y(e)\simeq y(d\otimes e)$, separate colimit preservation. Canonical presheaf $A(C,M)=\operatorname{Map}_{\mathcal V}(C,M)$ with multiplication by tensoring arrows and unit $\mathrm{id}_{\mathbb 1}$; $A\in\mathrm{Alg}_{E_1}(\mathcal P(\mathcal D))$. Identification $A\simeq\int^R y(R,R)$ (twisted-arrow coend). Free right modules $F_X=y(d_X)\star A$; $\operatorname{Opt}_{\mathcal V}=\mathcal F_A^{op}$ (the opposite is essential for the manuscript's variance convention).

**Incorporate as-is:**
- Structural identity: full-residual optics = opposite of the free-module sector of a canonical Day algebra.
- Hypothesis table: cartesian tensor, symmetry, closed monoidal structure, dualizable objects, colimits in $\mathcal V$, colimit-preservation by the original tensor — **none needed**; only suitable smallness/universe convention.
- Representative composition formulas: $\widetilde f=f'\circ(f\otimes\mathrm{id}_S)\circ\alpha^{-1}_{M,R,S}$, $\widetilde g=\alpha_{C,R,S}\circ(g\otimes\mathrm{id}_S)\circ g'$, unit $[\mathbb 1,\rho_M,\rho_C^{-1}]$ — these are "precisely the formulas in v52"; the promotion must verify this match.

**Modifications/corrections before theorem status (audit itself flags these):**
- "I would nevertheless subject the nonsymmetric Day-convolution conventions and the identification of algebra multiplication with the diagonal generators to dedicated independent proof review before final publication."
- Step B2: $A\simeq\int^R y(R,R)$ must be the coend of the two-variable representable diagram (twisted-arrow model), not a covariant diagonal functor.
- Step B5: the α associativity coefficients in the representative composition must be derived from the algebra multiplication, not asserted.
- Variance check on mapping spaces: $\int^R\operatorname{Map}(M\otimes R,M')\times\operatorname{Map}(C',C\otimes R)$ — confirm the $(C,M)$ vs $(M,C)$ ordering of $d_X$ and the opposite-category step yield the manuscript's variance convention.

**References to check during review (from the audit):**
- Gepner–Haugseng, *Enriched ∞-categories via nonsymmetric ∞-operads* (enriched setting for step A6).
- Day convolution / operadic framework: arXiv:2101.09538.
- Twisted-arrow ∞-categorical coends: arXiv:2008.03758.

**Plan actions:**
- P2.1: Draft Theorem B promotion recommendation, gated: status "proposed, pending independent Day review" until P2.2 completes.
- P2.2: Independent categorical review artifact (`day_algebra_free_module_proof.md` + `variance_and_coherence_audit.md`): verify the Day algebra, free–forgetful adjunction computation, the three corrections above, and the exact-formula match on a finite nonsymmetric fixture.
- P2.3: Record the categorical dependency hierarchy (§2.13) in the revision note.

### 2.3 Part II, §6 — What Theorem B does not solve (selected feedback)

**Incorporate verbatim:**
- Selected higher-feedback mapping spaces $\operatorname*{colim}_{R\in\mathcal C^\simeq}\operatorname{Map}(M\times R,M')\times\operatorname{Map}(R\times C',C)\times\operatorname{Map}(C',R)$ retain residual automorphisms; the coend imposes relations from arbitrary residual morphisms — the two constructions differ.
- The finite counterexample in v52 is important and must be preserved verbatim.
- Hierarchy: selected feedback → coend optics → normal-form semantics; the first comparison need not be an equivalence.
- "Neither Theorem A nor B should be used to claim that selected-feedback coherence has automatically been proved."

**Plan actions:**
- P3.1: Add an explicit non-implication clause to the revision note; keep general selected higher feedback **open**.

### 2.4 Part III, §§7–8 — Theorem C: exact nonabelian incidence-cocycle criterion

**Incorporate as-is:**
- Four equivalences under connected incidence graph $\Gamma_x$: (1) all closed paths have trivial product ⟺ (2) path-independent transitions ⟺ (3) $g_{ij}(x)=h_i(x)h_j(x)^{-1}$ ⟺ (4) transformed frames $\widetilde e_i=e_i h_i$ agree.
- Spanning-tree reduction: $E-V+1$ fundamental-cycle tests suffice at a fixed point.
- Defect $\mathfrak D_e(x)=G(p_e;x)$ transforms by conjugation at the cycle's base vertex, so $\mathfrak D_e(x)=I$ is gauge invariant.
- No commutativity of $G$ required.

**Modifications/corrections before theorem status:**
- Frame convention $e_j=e_i g_{ij}$ must be checked against the manuscript's transition convention.
- The proof's path-independence step ($h_j=g_{ij}^{-1}h_i$ ⟺ $g_{ij}=h_ih_j^{-1}$) must be written with the manuscript's convention consistently.

**Plan actions:**
- P4.1: Draft Theorem C promotion recommendation with the finite $E-V+1$ certificate.
- P4.2: Implement and execute the audit's exact integer SO(3) fixture verifier (§2.12).

### 2.5 Part III, §9 — Counterexample: pairwise matching without junction cocycle

**Example.** Three planar sectors at the origin, $A_1=A_2=A_3=0$, constant transitions $g_{12}=I$, $g_{23}=I$, $g_{31}=Q\ne I$. Every pairwise tangential matching equation holds ($0=g_{ij}^{-1}0g_{ij}+g_{ij}^{-1}dg_{ij}$), yet $g_{12}g_{23}g_{31}=Q\ne I$: no consistent identification at the common vertex.

**Incorporate as-is (this is a strengthening, not a regression):**
- The audit's assessment: "This is not a small technical defect. It separates three genuinely different sources of order effects: smooth curvature; physical resets; inconsistent incidence identifications."
- An unsatisfied junction cocycle can produce a nonvanishing limiting loop transformation even when every chamber connection is zero — qualitatively different from bounded-curvature small-loop holonomy.

**Plan actions (respecting the no-manuscript-change boundary):**
- P5.1: Encode as an executable falsification fixture (`nonabelian_obstruction_fixture.json`): pairwise matching passes; junction cocycle fails; no common frame at the apex.
- P5.2: Record in the revision note a recommendation to include the counterexample as a formal example in a future manuscript revision (no edit now).

### 2.6 Part IV, §10 — Theorem D: constructive common-frame descent by radial gauge

**Hypotheses (state verbatim).** $U=B_\rho(0)\subset\mathbb R^d$; finite face-to-face conical chamber decomposition $U=\bigcup_i K_i$; radial invariance ($x\in K_i$, $0\le t\le1$ ⟹ $tx\in K_i$); matrix Lie-group connections $A_i$ extending $C^1$ to closure with uniformly bounded coefficients and first derivatives; transitions $g_{ij}$ extending regularly to closed walls; tangential matching $\iota^*A_j=g_{ij}^{-1}(\iota^*A_i)g_{ij}+g_{ij}^{-1}d_Wg_{ij}$; apex incidence graph connected with trivial transition cocycle; no independent physical reset maps.

**Conclusion (state verbatim).** Compatible sidewise $C^1$ frames $h_i$ with $h_i^{-1}g_{ij}h_j=I$ on every shared wall; transformed $B_i=h_i^{-1}A_ih_i+h_i^{-1}dh_i$ have matching tangential traces and satisfy the radial gauge $B_i(x)[x]=0$; distributional exterior derivative bounded with no singular interface contribution.

**Incorporate as-is:**
- The apex-propagation computation (Step D3): $\frac{d}{dt}[g_{ij}(tx)P_j(t,x)H_j]=-A_i(tx)[x][g_{ij}(tx)P_j(t,x)H_j]$ with initial value $H_i$, so $g_{ij}(tx)P_j(t,x)H_j=P_i(t,x)H_i$ by ODE uniqueness — the mathematical heart.
- Step D5's weak-sense identity $dB_i=h_i^{-1}F_{A_i}h_i-B_i\wedge B_i$, avoiding any claim that $C^1$ inputs give a $C^2$ radial gauge.
- Step D6's interface-distribution elimination: jump is conormal-valued, so $\nu^\flat\wedge(B_i-B_j)=0$; no lower-dimensional term for finite regular decompositions.

**Modifications/corrections before theorem status:**
- Explicit constants for the $C^1$ bounds on $h_i$ and $h_i^{-1}$: audit gives $\|P_i(t,x)\|,\|P_i^{-1}\|\le e^{M_0t|x|}$ and the derivative estimate $\|D_x(A_i(tx)[x])[w]\|\le(M_0+\rho M_0')\|w\|$ via variation of constants — write these out.
- Expand the finite closed-cover pasting continuity argument (Step D4) for $P\simeq U\times G$.

**Plan actions:**
- P6.1: Draft Theorem D promotion recommendation on finite polyhedral/smoothly conical stars, hypotheses verbatim.
- P6.2: Computational radial-gauge fixture (§2.12) asserting $g_{ij}h_j=h_i$ on walls and $B_i(x)[x]=0$.

### 2.7 Part IV, §11 — Apex-only cocycle check

**Incorporate as-is:**
- Apex cocycle consistency ⟹ full radial incidence consistency (once tangential matching holds).
- Ray-defect conjugation: $\mathfrak D_p(tx)=P_i(t,x)\mathfrak D_p(0)P_i(t,x)^{-1}$, so $\mathfrak D_p(0)=I$ ⟹ $\mathfrak D_p(tx)=I$.
- Converts an infinite family of compatibility requirements into a finite nonabelian consistency certificate; clarifies "what a computational verifier should test."

**Plan actions:**
- P7.1: State as a corollary in the revision note; the computational check reduces to $E-V+1$ apex fundamental-cycle products.

### 2.8 Part V, §12 — Theorem E: quadratic holonomy from radial curvature control

**Statement.** Under Theorem D with $\|F_B\|_\infty\le K$; loop $\gamma_\varepsilon$ in $B(0,R\varepsilon)$ with length $\le L\varepsilon$:
$$\|H_\varepsilon-I\|\le\exp\!\left(\tfrac{KRL}{2}\varepsilon^2\right)-1.$$
Requirements removed: bounded chamber-crossing count, transverse crossings, independently constructed filling surface, general position, commutativity of $G$.

**Incorporate as-is:**
- The audit's assessment: "arguably the strongest geometric improvement" — bypasses weak Stokes for the principal scaling result; constants become curvature-controlled in the radial frame.
- The explicit list of removed requirements.

**Modifications/corrections before theorem status (real gap in the audit's proof as written):**
- The reconstruction identity $B_i(x)[v]=\int_0^1 tF_{B_i}(tx)[x,v]\,dt$ is obtained by differentiating the radial-gauge condition; under $C^1$ inputs the audit says it follows "by differentiation of radial parallel transport, or by smooth chamberwise approximation." The final write-up must either assume $C^2$ connections or carry out the approximation argument explicitly. **Do not promote until this is resolved.**
- Verify $\sup_t|\gamma_\varepsilon(t)|\le R\varepsilon$ and the chain $\int_{\gamma_\varepsilon}\|B\|\le\frac K2\sup|\gamma|\cdot\mathrm{Length}\le\frac{KRL}2\varepsilon^2$, then the ordered-exponential estimate $\|H_\varepsilon-I\|\le\exp(\int\|B\|)-1$.

**Plan actions:**
- P8.1: Draft Theorem E promotion recommendation gated on Theorem D **and** resolution of the reconstruction-identity regularity point.
- P8.2: Keep the existing multiwall estimate as a retained theorem; Theorem E supplements it with a curvature-controlled constant (no replacement).
- P8.3: Record the regularity resolution in `verify_radial_gauge.py` output.

### 2.9 Part VI, §13 — Theorem F: weak Stokes on arbitrary Lipschitz simplices

**Statement.** Finite polyhedral decomposition; piecewise continuous matrix forms $B_i, D_i$ extending continuously to closed cells; $dB_i=D_i$ distributionally per chamber; tangential traces of **both** $B_i$ and $D_i$ agree on every incidence; uniform boundedness. Then $\int_{\partial\Delta^2}\sigma^*B=\int_{\Delta^2}\sigma^*D$ for every compactly supported Lipschitz singular 2-simplex, and for finite chains.

**Incorporate as-is:**
- The essential trace distinction: an ambient $L^\infty$ class alone does not canonically specify its pullback to a lower-dimensional surface; **matched stratified representatives** are what make the assertion meaningful. This closes the general-position gap in the manuscript's finite-cell proposition.
- Application to Theorem D: $D_i=h_i^{-1}F_{A_i}h_i-B_i\wedge B_i$; matching connections induce matching tangential curvature on shared faces.

**Modifications/corrections before theorem status:**
- The mollification-convergence argument on strata traces must be written as a full dominated-convergence argument: at a.e. differentiability point $z$ with $\sigma(z)$ in stratum $S$, $D\sigma_z(T_z\Delta^2)\subseteq T_{\sigma(z)}S$ (via local defining functions); finitely many cells + agreement on tangent vectors gives a.e. convergence of pullbacks on strata; uniform boundedness + Lipschitz σ gives dominating functions. The "analogous statement on the boundary" must be explicit.
- The audit's own caveat: "For clean implementation, I would explicitly require the regularity needed to differentiate the restricted matching identities, or derive them distributionally on each face."

**Plan actions:**
- P9.1: Draft Theorem F promotion recommendation with the trace-matching hypotheses explicit (including $D_i$ matching, not just $B_i$).
- P9.2: Position weak Stokes as a complementary theorem; Theorem E remains the direct route for small-loop scaling.

### 2.10 Part VII, §14 — Theorem G: effective incidence descent as groupoid equivalence

**Incorporate as-is:**
- $\mathsf{PWConn}_G(|K|)\simeq\mathsf{Desc}_G(K)$ under the local conical hypotheses, with essential surjectivity via Theorem D's local triviality and full faithfulness via quotient-respecting isomorphisms.
- Higher-coherence interpretation: the nerve of a groupoid is 1-truncated; "no independent higher automorphism data are required beyond the groupoid descent laws"; "the categorical dimension is dictated by the geometric objects actually being glued."
- The non-claim, verbatim: "It does not claim descent for arbitrary higher bundles, noninvertible transitions, gerbes, or an unrestricted stratified 2-stack."

**Modifications/corrections:**
- The groupoid objects and morphisms must use the declared piecewise-$C^1$ regularity; the equivalence preserves exactly that regularity class.

**Plan actions:**
- P10.1: Draft Theorem G promotion recommendation (ordinary principal bundles, groupoid scope only), gated on Theorem D.
- P10.2: Record the non-claim explicitly in the revision note.

### 2.11 Part VIII, §15 — Beyond conical stars: controlled contractions

**Incorporate as-is:**
- Generalization: incidence-preserving contraction $H:[0,1]\times U\to U$, $H(t,K_i)\subseteq K_i$, with $\|\partial_tH\|\le a|x-x_0|$, $\|D_xH\|\le b(t)$, $b\in L^1$; frames transported along $t\mapsto H(t,x)$; bound $\|B(x)\|\le aK\|b\|_{L^1}|x-x_0|$; holonomy $\|H_\varepsilon-I\|\le\exp(aK\|b\|_{L^1}RL\varepsilon^2)-1$. Radial case recovered by $a=1$, $b(t)=t$.
- **The Whitney caveat, verbatim:** "What I would not do is claim that every finite Whitney stratification automatically has a contraction satisfying all these metric and derivative estimates. Topological conicality and quantitatively controlled differentiable conicality are different statements... That is where a genuine remaining mathematical problem lies."
- Status table: finite polyhedral stars — proved; controlled conical stars — proved under explicit regularity; controlled stratified contractions — proved under explicit regularity; arbitrary finite Whitney stratifications — unresolved.

**Plan actions:**
- P11.1: Draft the controlled-contraction result as a conditional theorem under the listed assumptions.
- P11.2: Keep arbitrary Whitney stratifications **open** with the audit's framing verbatim.
- P11.3: Propagate the "topological ≠ quantitative differentiable conicality" distinction through all revision documentation.

### 2.12 Part IX, §16 — Computational certificate and falsification strategy

**Artifact layout (adopt for v53):**
```
companion_v53_work/
  higher_optics/
    cartesian_indexed_slice_proof.md
    day_algebra_free_module_proof.md
    variance_and_coherence_audit.md
    residual_composition_fixture.py
    independent_optic_checker.py
  incidence_descent/
    incidence_descent_theorem.md
    controlled_contraction_theorem.md
    incidence_schema.json
    verify_incidence_cocycle.py
    verify_radial_gauge.py
    verify_distributional_matching.py
    independent_incidence_checker.py
  certificates/
    nonabelian_positive_fixture.json
    nonabelian_obstruction_fixture.json
    junction_cycle_certificate.json
    radial_curvature_bounds.json
  proof_status/
    dependency_graph.json
    theorem_acceptance_matrix.md
    independent_review.md
```

**Exact SO(3) fixture (audit-provided).** Integer-matrix verifier: `check_so3` (transpose-product = I, det = 1), BFS frame propagation $H_j=H_i g_{ij}^{-1}$, defect $D_{ij}=H_i^{-1}g_{ij}H_j$, connectivity check; noncommuting rotations $R_x, R_y$; positive fixture $g_{ij}=H_iH_j^{-1}$; negative fixture replaces $(3,1),(1,3)$ by identity. Audit states: "I have not executed or committed this code" — the plan requires execution before theorem promotions.

**Falsification matrix (incorporate verbatim; 11 tests):**
| Test | Required outcome |
|---|---|
| Consistent noncommuting transitions | Pass |
| Single corrupted transition with matching inverse | Fail |
| Correct pairwise wall matching but incorrect junction cycle | Fail |
| Gauge conjugation of consistent data | Pass |
| Gauge conjugation of inconsistent data | Fail |
| Disconnected incidence graph | Report insufficient connectivity |
| Physical reset presented as a transition | Reject or separately classify |
| Normal jump with matched tangential traces | Pass |
| Tangential jump | Fail distributional matching |
| Residual permutation symmetry in selected optics | Retain automorphism |
| Full finite cartesian coend normalization | Homotopically discrete |

The last two tests preserve the manuscript's demonstrated non-equivalence (selected feedback ≠ coend optics) — they are guards against over-claiming, and must pass as tabulated.

**Plan actions:**
- P12.1: Execute the audit's exact SO(3) verifier; store positive/negative results as certificates.
- P12.2: Implement the 11-test falsification matrix; every test must produce its tabulated outcome.
- P12.3: Adopt the artifact layout for the v53 work directory.

### 2.13 Part X, §§17–18 — Dependency hierarchies and final disposition

**Categorical hierarchy (record in revision note):**
Day convolution → canonical mapping-space algebra → free-module optic construction → full-residual monoidal optic ∞-category → cartesian co-Yoneda normal form → indexed trivial-bundle interpretation.

**Geometric hierarchy (record in revision note):**
Incidence graph and transition data → exact nonabelian cycle obstruction → compatible initial frames → controlled parallel-transport extension → effective principal-bundle descent → radial curvature reconstruction → quadratic multiwall holonomy. Weak Stokes appears as a complementary theorem, not the only route to small-loop scaling.

**Final disposition table (the plan's status register):**

| Current v52 result | Disposition |
|---|---|
| Homotopy-coend optics in a monoidal ∞-category | Replace conjecture with Theorem B, gated on independent categorical review |
| Homotopy coend normal form over a cartesian higher base | Upgrade to coherent assembly theorem via Theorem A |
| Finite selected-feedback comparison | Retain |
| General selected higher feedback | Keep separate until residual-groupoid coherences established |
| Local one-wall clutching | Retain as elementary special case |
| General incidence-common-frame conjecture | Split: exact obstruction (C), constructive descent (D), Whitney regularity open |
| Finite-cell weak Stokes | Strengthen via matched traces and mollification (F) |
| Common-frame multiwall estimate | Retain and supplement with direct radial curvature estimate (E) |
| General stratified categorical gluing | Prove ordinary bundle-groupoid descent on controlled stars (G) |
| Seven-domain common realization | Keep as independent construction obligation |

**Audit's bottom line (record verbatim):**
> "I would regard the cartesian ∞-coherent assembly and the finite controlled-incidence gluing problem as mathematically closable, rather than as speculative future work. The stronger unrestricted Whitney assertion should remain a precisely isolated open question until its geometric regularity assumptions are independently resolved."

---

## 3. Corrections to the audit before any promotion (blockers vs. improvements)

**Blockers (must resolve before the corresponding promotion):**
1. **Theorem E reconstruction identity** (§2.8): $B_i(x)[v]=\int_0^1tF_{B_i}(tx)[x,v]dt$ under $C^1$ inputs requires the smooth chamberwise-approximation argument written out, or an explicit $C^2$ hypothesis. Promotion of E is gated on this.
2. **Theorem B Day conventions** (§2.2): nonsymmetric Day-convolution conventions, the twisted-arrow coend identification $A\simeq\int^R y(R,R)$, and derivation of the α coefficients. Promotion of B is gated on the independent review artifact (P2.2). The audit itself demands this review.
3. **Fixture execution** (§2.12): the audit's SO(3) verifier has not been executed ("I have not executed or committed this code"); promotions of C/D-dependent items are gated on the certificates.
4. **Theorem F DCT argument** (§2.9): the mollification-convergence and boundary-convergence arguments must be written in full, with the $D_i$ trace-matching hypothesis explicit.
5. **Theorem A ordering checks** (§2.1): interface ordering and product-order fixes; representative composition match against the manuscript.

**Improvements (strengthen but do not block):**
- Theorem D: explicit constants for $h_i$/$h_i^{-1}$ $C^1$ bounds; expanded Step D4 pasting argument.
- Theorem C: manuscript-convention consistency for $e_j=e_ig_{ij}$ and defect gauge-invariance phrasing.
- Theorem G: declare the piecewise-$C^1$ regularity class in the groupoids.
- §15: state the parameter-derivative assumptions for parameter-dependent parallel transport explicitly.

**Preserved as-is (no weakening needed):** three-source separation (curvature / resets / inconsistent identifications); the Whitney caveat; the groupoid-scope limitation; the selected-feedback non-equivalence; the no-regression guarantee.

---

## 4. Execution order (dependency-correct, rigorous elevation first)

1. **Certificates first:** execute the SO(3) fixture verifier (P12.1) and the 11-test falsification matrix (P12.2). No promotion is claimed until these pass.
2. **Finite-combinatorial layer, in dependency order:** Theorem C (P4.1) → Theorem D (P6.1, gated on C certificates) → Theorem E (P8.1, gated on D **and** the §3 blocker) → Theorem G (P10.1, gated on D) → Theorem F (P9.1, gated on its DCT blocker).
3. **Controlled contraction:** P11.1 conditional promotion; Whitney stays open (P11.2).
4. **Cartesian assembly:** Theorem A (P1.1) after the ordering checks (P1.3).
5. **Monoidal optics:** Theorem B (P2.1) **only after** the independent Day review (P2.2) completes; held at "proposed, pending review" until then.
6. **Documentation:** split the bundled conjecture per the §2.13 disposition table; add the non-implication clause (P3.1); record both dependency hierarchies (P2.3); record the bottom-line assessment.
7. **Deferred (no action):** selected higher feedback coherences; arbitrary finite Whitney stratifications; seven-domain semantic realization.

---

## 5. Risk register

| Risk | Mitigation |
|---|---|
| Day-convolution review finds a variance/convention error in Theorem B | B stays "proposed, pending review" until P2.2 passes; no downstream claim depends on B except the monoidal conjecture replacement |
| $C^1$ reconstruction identity (Theorem E) fails without $C^2$ | E gated on the approximation argument; fallback: state E under $C^2$ connections (weaker promotion, still non-regressive) |
| Falsification test fails unexpectedly (e.g., gauge-invariance of defects) | Halt all C/D-dependent promotions; investigate before proceeding; record in `independent_review.md` |
| Product-order/interface-ordering mismatch vs. manuscript formulas | Fix the write-up order and state the product-symmetry equivalence explicitly; verify against manuscript lines 8227–8460 |
| Over-claiming: Theorems A/B read as proving selected-feedback coherence | Non-implication clause (P3.1) + last two falsification tests guard this |

---

## 6. Acceptance criteria

- All 11 falsification tests produce their tabulated outcomes; the SO(3) positive and negative fixtures produce exact boolean certificates with no floating-point tolerance.
- Mapping-space formulas in Theorems A and B match the manuscript's displayed formulas (lines ~8227–8460), with any product-order differences stated as equivalences.
- Representative composition formulas in Theorem B match the manuscript's $\widetilde f,\widetilde g$ and unit $[\mathbb 1,\rho_M,\rho_C^{-1}]$ exactly.
- Every blocker in §3 is either resolved in the corresponding artifact or explicitly converts the promotion to a weaker conditional form (e.g., E under $C^2$).
- No previously proved result changes status downward; no existing statement, counterexample, or scope limit is deleted or weakened; the manuscript is not edited by this plan.
- Theorem B's promotion occurs only after the independent Day-convolution review artifact is complete.
- Whitney stratifications and selected higher feedback remain explicitly open, with the audit's framing verbatim.
- The revision note records: the §2.13 disposition table, both dependency hierarchies, the non-implication clauses, and the audit's bottom-line assessment.

---

## 7. Verification targets in the current manuscript (for the review artifacts)

- Higher-optics constructions: `companion_categorical_v52.txt` lines ~8227–8460 (mapping-space equivalences, coend normal form, conjecture labeling, representative composition).
- Stratified descent problem: lines ~792–1130 (one-wall clutching, multiwall conditional theorem, the bundled incidence-common-frame conjecture, finite-cell weak Stokes with its general-position assumption).
- Cross-checks: abstract's higher-coherence proof-status wording; the finite selected-feedback counterexample; the claim ledger's conditional/open rows.

