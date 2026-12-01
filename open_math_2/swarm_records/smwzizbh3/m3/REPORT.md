# E-ATLAS stratum L2 — complete 64-card audit

## Outcome and scope

I enumerated the routes in `results/atlas_web_v5.json` and selected every node with `src=L2` or `dst=L2`. This gives **64 cards**, listed below with no omissions. I read every full visible card body from the specified HTML card spans, including the material beyond the 2,000-character JSON triage extracts.

* **One methodological transfer survives: B73 to Front 2.** The card does not prove a wall theorem, but its demand for a derivation from named parts led to an exact fixed-seed normalized-loss formula, proved below and checked by `replay_l2.py`. The formula is already an immediate consequence of the established linear wall increment. It gives no new near-extremal or window-uniform bound.
* **Useful witnessed failures:** B92 refutes the naive integer-Sidon-to-cyclic implication; B103 and B137 refute two low-order/pair-only routes to capacity. These reinforce existing fences rather than remove them.
* Several cards give only baseline calibration: unit rescaling and the even-modulus antipode statement replay exactly, but neither is a new Front 1 exclusion. B72 does **not** yield a wall or capacity stiffness theorem: killed pairs sit at zero gap, outside the card's linear-response hypothesis, and no relevant Hermitian operator has been constructed.
* **No modulus was closed, no new exclusion mechanism was found, no near-extremal wall law was proved, and no capacity coefficient or $h(N)$ bound is claimed.**

Grades below are the Atlas grades. A T-grade theorem is not treated as evidence for a front unless its hypotheses can actually be met. Conversely, the proof of the fixed-seed wall formula here is PROOF-grade independently of B73; B73 receives no credit for that proof's hypotheses or conclusions.

## Verified Front 2 calculation (B73 methodological prompt)

Normalize an interval-Sidon seed to $A\subset[0,D]$, with $0,D\in A$, and put $U=A+A$ (unordered sums, doubles included) and $m=|U|$. Let $L_p,R_p$ be the individually legal positions in $[-p,-1]$ and $[D+1,D+p]$, and

$$W_p=\#\{(x,y)\in L_p\times R_p:x+y\in U\}.$$

A singleton $x<0$ can be illegal only through $x+a=b+c$ or $2x=a+b$ for $a,b,c\in A$. Thus all illegal left positions lie in $[-D,-1]$; similarly all illegal right positions lie in $[D+1,2D]$. Consequently, for every $p\ge D$ there are fixed nonnegative integers $\ell_A,r_A$ such that

$$|L_p|=p-\ell_A,\qquad |R_p|=p-r_A.$$

For $p\ge2D$, the two new positions at $p\mapsto p+1$ are legal. New killed pairs are exactly:

* one $(-(p+1),s+p+1)$ for each $s\in U$ with $s<D$;
* one $(s-D-p-1,D+p+1)$ for each $s\in U$ with $s>D$;
* the single pair $(-(p+1),D+p+1)$ for $s=D\in U$.

The companions are individually legal because $p\ge2D$, and all three cases are disjoint. Hence $W_{p+1}-W_p=m$, independently re-proving the stated increment in this outside-pair setting. If $q_A=W_{2D}-2Dm$, then for **every** $p\ge2D$,

$$\boxed{W_p=mp+q_A},\qquad
\boxed{\frac{W_p}{|L_p||R_p|}=\frac{mp+q_A}{(p-\ell_A)(p-r_A)}}.$$

Therefore, for fixed $A$ as $p\to\infty$,

$$\frac{W_p}{|L_p||R_p|}=\frac{m}{p}+\frac{q_A+m(\ell_A+r_A)}{p^2}+O_A(p^{-3}).$$

This is the exact, non-fitted exponent and leading coefficient suggested as a test by B73. It is **not** a uniform theorem on $\{A:\eta\sqrt D\le|A|\le C\sqrt D\}$: $q_A,\ell_A,r_A$ are seed-dependent, and $q_A/p^2$ need not be lower order when $D$ grows with $p=\Theta(D)$. No named window law $p(D)$ follows.

### Exact wall controls

The script checked the formula and increments at all displayed values, with integer counts and rational normalized losses.

| seed/source | $D$ | $m$ | $(\ell_A,r_A,q_A)$ | exact normalized loss at $p=2D$ | $m/(2D)$ (asymptotic leading term only) |
|---|---:|---:|---|---:|---:|
| $(0,1,3,7)$ | 7 | 10 | $(7,6,-102)$ | $19/28$ | $5/7$ |
| packet six-mark $(0,2,8,13,17,20)$ | 20 | 21 | $(18,18,-577)$ | $263/484$ | $21/40$ |
| translated 312 cyclic control | 234 | 136 | $(165,183,-36552)$ | $9032/28785$ | $34/117$ |
| translated 319 cyclic control | 302 | 136 | $(142,182,-37374)$ | $2035/8862$ | $34/151$ |
| translated 314 cyclic control | 312 | 136 | $(194,217,-45346)$ | $19759/87505$ | $17/78$ |

The last column is not an approximation asserted at $p=2D$; it is displayed to show that the finite correction matters at this scale. Additional rows at $p=2D+1,2D+2,6D,10D$ for the two small seeds, and exact $\max_s k_s\le\min(|L_p|,|R_p|)$ checks, are in `replay_l2.out`.

## Exact negative capacity calibration (B103/B137; also B65/B110)

For $P=(0,2,6)$ and $Q=(0,4,6)$ in the same window $[0,17]$, exhaustive legal-candidate and rank-$\le4$ obstruction enumeration gives:

| datum | $P$ | $Q$ |
|---|---|---|
| legal candidate count | 9 | 9 |
| pair-obstruction count | 19 | 19 |
| sorted pair degrees | $(2,3,3,3,4,5,5,6,7)$ | same |
| pair-independent spectrum through degree 3 | $1+9z+17z^2+9z^3$ | same |
| full feasible spectrum through degree 3 | $1+9z+17z^2$ | $1+9z+17z^2+z^3$ |
| exact capacity | **2** | **3** |

For $P$, $(9,14,17)$ is a minimal higher obstruction despite being pair independent; for $Q$, $(9,16,17)$ is fully compatible. Thus equal low-order moments/cumulants or an equal total pair-conflict “energy” cannot determine full capacity. This computation does not claim that the two labelled pair graphs are isomorphic; the stronger isomorphic-pair-shadow fence was already established in the capacity expedition.

## Complete L2 table

“NO-LINK” means no front theorem survives after checking the objects and hypotheses; it does not criticize the card's own theorem. “REFUTED” refers only to the stated proposed transfer, never to the Atlas card itself.

| Card | Route | Grade | One-line content | Transfer candidate and test performed | Verdict |
|---|---|:---:|---|---|---|
| B1 | L1→L2 | T | Quantum metric determinant bounds curvature by a PSD Gram determinant. | F3: a fixed PSD budget would bound capacity deficit. No seed obstruction complex supplies this Gram matrix; proof stops before Cauchy–Schwarz can apply. | NO-LINK — “capacity” is only a metaphor here. |
| B2 | L2→L2 | T | Normality is exactly commutation of symmetric and skew parts. | F1: a normality identity would certify sum injectivity. Neither matrix nor norm occurs in the 240/136 definition; no exact map found. | NO-LINK — no operator is defined by the front. |
| B3 | L2→L3 | V | Gram rigidity diverges with a derived fourth-power wall law. | F2: wall-loss exponents might be spectral. The exact rational formula above is additive, not a Gram-eigenvalue asymptotic; continuous angle $\theta$ has no seed analogue. | NO-LINK — fitting an exponent would add nothing. |
| B8 | L5→L2 | V | Twisted Laplacian gap equals distance to the nearest lattice point. | F1: test whether a closest-point scalar could certify rounding validity. A ruler requires all 136 sums/240 differences distinct, not minimization of one real distance; three controls replay only the latter arithmetic certificate. | NO-LINK — no Sidon functional equals this spectral gap. |
| B13 | L2→L7 | V | Encircling an exceptional point swaps eigenvalues; two loops restore them. | F1: a double-cover permutation argument might exclude collisions. Modular mark labels do not form the required analytic two-level family. | NO-LINK — square-root monodromy is absent. |
| B19 | L3→L2 | T | A wall threshold is a ratio of two drive-scaled quantities, not their product. | F2: normalize raw loss by $|L||R|$. The normalized formula is proved independently above; the card's $g,\Delta I,\partial I$ have no arithmetic counterparts. | NO-LINK — useful wording, not a transferred theorem. |
| B22 | L1→L2 | T | Cross-subspace leakage is a trace and, in the Hermitian case, half a commutator norm. | F3: sum conflicts as leakage and bound cap by a trace. Higher hyperedges prevent an independent-set count from being this quadratic form. | NO-LINK — wrong object and wrong additivity. |
| B23 | L1→L2 | V | Non-Hermitian biorthogonal two-band projectors violate the PSD inequality immediately. | F3: use failure of positivity as a capacity fence. There is no Hermiticity parameter in a fixed Sidon seed, and the P/Q failure is combinatorial, not loss of PSD licence. | NO-LINK. |
| B25 | L1→L2 | T | Fidelity susceptibility has inverse-square eigenvalue-gap weights. | F2: reciprocal squared sum gaps could control wall sensitivity. Killed placements are exact sum equalities, not small-gap perturbations; no susceptibility derivative exists on the discrete feasible set. | NO-LINK. |
| B26 | L3→L2 | T | Exceptionality requires eigenvalue and eigenvector coalescence. | F1: distinguish true modular exclusions from numerical near-collisions. Exact 240/136 checks already decide validity without a Jordan/discriminant test. | NO-LINK — no new certificate. |
| B29 | L2→L6 | T | Operator heat coefficients reduce to the classical Laplace–Beltrami coefficients. | F3: test a new capacity formula against a classical baseline. P/Q and brute-force spectra are a useful protocol, but no heat operator or coefficient chain exists here. | NO-LINK. |
| B32 | L1→L2 | T | Every Hermitian two-band family saturates the curvature–metric inequality. | F3: saturation might characterize near-extremal seeds. No rank-two projector or equality case for the capacity hypergraph was identified. | NO-LINK. |
| B38 | L2→L7 | T | An isospectral Lax flow dissipates non-normality to a normal limit. | F1: repair a near-seed while preserving its spectrum. Freezing sum/difference spectra also freezes the defects to be removed; changing marks supplies no isospectral flow. | NO-LINK — proposed repair would be structurally unable to finish. |
| B41 | L2→L7 | V | Dynamo waves are born at an exceptional point while contour ledgers persist. | F1: preserve a ledger through a template collision. No analytic continuation or enclosed spectral count exists for integer mark positions. | NO-LINK. |
| B42 | L2→L3 | T | Rank-one secular roots interlace and force a real simple interior spectrum. | F1: interlacing could order cyclic differences and prove injectivity. Directed residues are not roots of the stated secular equation. | NO-LINK. |
| B44 | L2→L2 | T | A defective invariant two-by-two block gives a transient-growth floor for the whole operator. | F1: isolate a small block forcing a global ruler exclusion. A collision has support at most four marks but is not an invariant block and gives no implication for uninvolved residues. | NO-LINK. |
| B48 | L3→L2 | D | Interface elimination is a Schur complement with an inverse-response derivative. | F2: the outside pair wall might be such a seam. The exact wall condition is $x+y\notin A+A$, a finite sum test, not elimination of linear interior variables. | NO-LINK. |
| B54 | L1→L2 | V | Licence failure, metric degeneracy and spectral coalescence are distinct nested events. | F3: order capacity failure thresholds similarly. Capacity's rank-2/3/4 edges are not these positivity loci; the P/Q test instead gives a combinatorial higher-edge failure. | NO-LINK. |
| B64 | L2→L2 | T | Commutator stress, principal angle and rank-one transport value are equivalent diagnostics. | F1: rewrite collisions in an equivalent spectral diagnostic. Any rewriting still must check all sums; no new inequality or excluded modulus results. | NO-LINK. |
| B65 | L2→L1 | T | Resolvent sensitivity and contour-subspace persistence answer different questions. | F3: pair shadow and full obstruction complex are likewise different diagnostics. Exact P/Q spectra confirm the distinction, but the resolvent/projector theorem proves nothing about them. | NO-LINK — confirms an existing fence only. |
| B68 | L2→L5 | T | Chiral symmetry pairs nonzero spectrum; unpaired zero imbalance gives an index. | F1: at even $v$, $v/2$ is the unique nonzero self-inverse difference. A valid two-or-more-mark ruler has no antipodal pair, checked on 312/314; this is elementary and already in the ledger. | NO-LINK to a **new** exclusion. |
| B69 | L2→L0 | V | Top eigenvalue gap predicts rank-one transport convergence rate, not optimality. | F1: rank candidate templates before exact checking. Such a score cannot prove validity; all three controls still require the complete 240/136 test. | NO-LINK to existence or exclusion. |
| B70 | L1→L2 | T | Distinguish kernels along a locus from across it, and linear from square-root degeneracies. | F2: distinguish an empty wall from a closing gap. Integer wall membership is exact, with no one-parameter normal form or exponent. | NO-LINK. |
| B72 | L2→L1 | T | Projector linearization has singular values equal to reciprocal in/out spectral gaps. | F2/F3: tested the proposed map “sum gap $\mapsto$ wall compliance.” Killed pairs have gap zero, where linearization fails; surviving integer gaps are $\ge1$ and encode no rank-3/4 feasibility. No Hermitian $H_A$ was found whose $d\Pi$ is the independent-set family. | NO-LINK — hypothesis is violated at precisely the wall. |
| B73 | L2→L1 | T | At a square-root collision, named vector/denominator parts and antisymmetry derive curvature exponents. | F2: derive, rather than fit, normalized wall asymptotics. The fixed-seed formula $(mp+q_A)/((p-\ell_A)(p-r_A))$ is proved above and tested exactly on two interval seeds and all three packet controls. Its Jordan/antisymmetry mechanism is not used. | **APPLIES methodologically**, with independent proof; no near-extremal uniformity. |
| B75 | L2→L5 | T | Antisymmetric pair sums cancel for middle spectral elements but add at extrema. | F2: low/high sums might cancel in $W_p$. The increment proof counts positive placements: every low/high sum contributes $+1$ and $s=D$ contributes once, total $m$. | NO-LINK — there is no antisymmetric wall weight. |
| B78 | L2→L1 | T | Holomorphic contour calculus defines spectral functions without eigenvectors. | F3: retain full obstruction data without enumerating higher edges. The finite hypergraph has no resolvent contour; rank-4 support still has to be checked. | NO-LINK. |
| B81 | L2→L1 | T | Flat ambient transport can have curved eigenline bundles, with band curvatures summing to zero. | F1: a signed zero-sum ledger might expose ruler defects. The known $S=H+T+P$ ledger is nonnegative, not Berry curvature and not a cancellation identity. | NO-LINK. |
| B82 | L2→L2 | D | A recessive curvature constant survives an exceptional collision through rate differences. | F2: $q_A$ is a seed-dependent finite part of normalized loss. It is exact above, but no rate eigenvectors or collision continuation define it; nothing uniform follows. | NO-LINK. |
| B83 | L0→L2 | V | Reading the same trajectory in the wrong frame manufactures apparent loss. | F1: affine normalization avoids duplicate searches. Unit images of all three controls replay (96+280+156 cases), but affine canonicalization was already standard. | NO-LINK to a new mechanism. |
| B84 | L2→L3 | T | Symmetric sectors explain second-order eigenvalue shifts; skew generation gives first-order non-normality. | F1: decompose template errors by order. Modular carry errors are exact integers and cannot be assigned these symmetric/skew roles. | NO-LINK. |
| B87 | L2→L3 | T | Symmetry selection rules decide linear versus quadratic degeneracy. | F1: use modular symmetry to reduce collision order. Affine rulers require equality/inequality of residues, not equivariance of a continuous two-tensor. | NO-LINK. |
| B91 | L1→L2 | T | The PSD licence fails before the metric itself degenerates. | F3: certify when a capacity inequality loses hypotheses. The actual failure is explicit higher obstruction data, not a determinant-sign transition. | NO-LINK. |
| B92 | L2→L5 | T | Determinant exponentiation forgets integer wraps of summed eigenphase. | F1: proposed implication “integer Sidon $\Rightarrow$ cyclic Sidon after reduction.” Exact counterexample: $(0,1,4)$ has 6/6 integer sums but only 5/6 sums and 4/6 directed differences mod 5. | **REFUTED** — wrap checks are mandatory. |
| B103 | L4→L2 | T | Three independent-channel cumulants determine three transmissions by Newton identities. | F3: proposed transfer “low capacity moments determine cap.” P/Q have identical data through pair degree 3, including the same pair spectrum, but cap 2 versus 3. | **REFUTED** — Bernoulli-channel hypotheses do not hold. |
| B110 | L1→L2 | T | A direction silent at first order can alter the next response through changed gaps/eigenvectors. | F3: pair data could be silent while higher response changes. P/Q witness exactly such a loss of information (higher obstruction $(9,14,17)$), but there is no derivative statement to import. | NO-LINK — a methodological reminder only. |
| B111 | L2→L7 | T | Bath friction samples one response function at a bath-specific imaginary rate. | F2: normalized loss might weight sums by a window rate. Wall positions have equal counting weight; no relaxation time or response kernel is present. | NO-LINK. |
| B113 | L2→L1 | T | An outer spectral gap stabilizes the whole cluster despite inner eigenvector motion. | F3: bound full capacity while ignoring inner/higher-edge structure. P/Q show higher edges can alter cap despite tied pair data, and no separation $\delta$ bounds this change. | NO-LINK. |
| B121 | L3→L2 | T | At a coplanar wall, three shears decouple and a two-dimensional shape pair carries the Jordan condition. | F1/F2: isolate a small fatal block. Arithmetic wall support can be small, but no invariant subspace, shear coordinates or block diagonalization results. | NO-LINK. |
| B122 | L2→L7 | T | A damped Jordan block transiently grows exactly when coupling exceeds twice decay. | F2: wall overflow might be transient growth. $W_p$ grows linearly for all large $p$, with no decay rate $b$ or coupling norm; the threshold does not map. | NO-LINK. |
| B125 | L2→L6 | C | An imported form-space trace-log starts with the Einstein term and quadratic curvature corrections. | F3: expand capacity like a trace-log. C-grade and an imported physical action; no seed operator, branch or asymptotic small parameter. | NO-LINK. |

| B126 | L2→L0 | T | Finitely many polarized rank-one probes recover $P_CK^{-1}$ and its selected support. | F2: finite wall probes might reconstruct a seed. The known padding-23 census is a separate finite computation; positivity, quadratic response and polarisation do not apply to wall sets. | NO-LINK — no improvement to wall bounds. |
| B134 | L2→L1 | T | A simple gapped Gram limit selects the minimal-solution eigenline at rate $2\eta/\delta$. | F1: select a rounding template by a dominant line. No Gram sequence or positive top gap exists for discrete sum injectivity, and selected convergence would not prove exact validity. | NO-LINK. |
| B136 | L2→L1 | T | Eigenline curvatures come from spectral data and sum to zero over bands. | F1: a sum rule might reduce 240 difference checks. The exact all-modulus ledger still needs $H,T,P$ support data; no curvature pairing exists. | NO-LINK. |
| B137 | L2→L5 | T | One eighth of the self-commutator norm is a graph connection energy. | F3: proposed bound using only total pair-conflict energy. P/Q both have 19 pair obstructions and identical degrees but cap 2/3; all higher obstructions were enumerated. | **REFUTED** — total pair energy is insufficient. |
| B139 | L2→L5 | T | Traceless perturbations enter a log-determinant only at second order. | F1/F3: first-order collision visibility might vanish systematically. Sum constraints are not log-determinants; a single collision can change capacity immediately. | NO-LINK. |
| B140 | L2→L1 | T | A contour-isolated projector is Lipschitz even while individual eigenvectors diverge. | F2: full wall data might be stable though responsible pairs are not. Seeds are discrete and legal status changes by exact collisions; no contour margin $\delta$ or perturbation norm is specified. | NO-LINK. |
| B144 | L3→L2 | T | Small block coupling preserves a half-plane resolvent bound after gluing. | F1: glue ruler blocks with a stability certificate. The completed two-block search needs exact cross sums, not a small-norm Neumann series; this card offers no replacement. | NO-LINK. |
| B145 | L3→L2 | T | Jordan pseudospectra bulge with radius $\sqrt{\varepsilon|\mu|+\varepsilon^2}$. | F1: near-miss templates might be safe within a pseudospectral radius. Any integer sum collision invalidates a ruler, however small the coordinates, so an $\varepsilon$-neighbourhood criterion is unusable. | NO-LINK. |
| B149 | L2→L2 | V | Catalan and Apéry limiting transports share the quadratic spectral factor $17\pm12\sqrt2$. | F1: import a recurrence factor into Bose/Ruzsa/Singer templates. Those are finite-field constructions, not this real limiting companion polynomial; no shared hypothesis. | NO-LINK. |
| B160 | L2→L0 | T | A common clock exists exactly when a framed generator is a rate times a fixed generator plus scalar; all gaps rescale. | F1: exact analogous statement: for $u\in\mathbb Z_v^*$, $A$ is valid iff $uA$ is valid. All 532 unit images of the controls pass; $(0,2)$ shows nonunit doubling can invalidate $(0,1)$ mod 4. This was already the affine baseline. | NO-LINK to new progress; exact calibration only. |
| B164 | L2→L7 | T | A static magnetic zero mode has cancelling currents and cannot self-source its field. | F1: seek a global exclusion from local collision cancellation. Sum collisions have no divergence-free current or $L^2$ magnetostatics hypothesis. | NO-LINK. |
| B167 | L2→L7 | V | Damped dynamo modes collide at an exceptional point; a contour ledger remains exact. | F1: continue algebraic templates through parameter collisions. Finite moduli do not provide the real parameter, damped modes or contour integral. | NO-LINK. |
| B171 | L1→L2 | T | A transport non-normal in Frobenius coordinates is self-adjoint in its kinetic metric. | F1: find a hidden metric making a modular exclusion spectral. No candidate metric is given, and equality of integer sums is basis independent in any event. | NO-LINK. |
| B173 | L7→L2 | T | Multiplicities of four Majorana stars determine Weyl Jordan type and unfolding powers. | F1: collision multiplicities might classify ruler templates. The $S=H,T,P$ support types are not roots of the Weyl quartic and have no unfolding parameter. | NO-LINK. |
| B177 | L2→L7 | T | Schwarzschild ISCO is a nilpotent spectral wall where the effective force reaches inverse cube. | F1: derive a critical exponent for a modulus wall. No potential $V$, orbital exponent or Jordan generator occurs in cyclic rulers. | NO-LINK. |
| B178 | L2→L5 | V | Loops around connected exceptional points yield disjoint swaps or an overtone-climbing cycle. | F1: compose swaps of residues to generate new rulers. Arbitrary mark permutations destroy additive relations; the required continuous loops are absent. | NO-LINK. |
| B183 | L2→L5 | T | Comparing $H^2$ with $(H^*)^2$ gives the anti-parallel graph-connection energy. | F2: a second signed book might recover what pair loss misses. $A+A$ already supplies extra additive data, but the Hermitian/anti-Hermitian edge norm has no arithmetic realization. | NO-LINK. |
| B184 | L2→L6 | T | Parallel and anti-parallel books sum to a fixed field budget and differ by a signed trace. | F2/F3: fixed collision budgets might allocate wall and capacity losses. $W_p$ grows with $p$ and cap depends on higher edges; no transport-independent total budget exists for them. | NO-LINK. |
| B186 | L2→L2 | T | A sector flip is a quarter turn exchanging crossing Hermitian and skew halves. | F1: parity sectors might exchange sum and difference ledgers. Doubling/halving mod $v$ is not a unitary grading, and even-$v$ antipodes need separate treatment. | NO-LINK. |
| B191 | L2→L5 | T | Constants are invisible to connection energy but visible to its opposite. | F2: differences forget translation while sums retain it. This agrees qualitatively with why $A+A$ separates homometries, but gives no wall-loss estimate or seed-uniform statement. | NO-LINK. |
| B195 | L5→L2 | T | The two ends of a Bass zeta pencil are the parallel and anti-parallel books. | F1/F2: the two signs might generate complementary exclusion data. There is no regular graph, non-backtracking arc matrix or Bass determinant in the fronts. | NO-LINK. |
| B196 | L2→L5 | T | A graph-zeta zero leaves its circle exactly when a prime-trace recurrence has a minimal solution. | F1: turn cyclic exclusion into a continued-fraction threshold. No $(q+1)$-regular unitary graph or Ramanujan parameter is associated with the six moduli; existing spectral counterexamples are not this test. | NO-LINK. |
| B201 | L2→L7 | T | A Lax relaxation monotonically drains both energy books while preserving spectrum. | F1: minimize sum collisions monotonically to a valid ruler. Collision count has no Lax derivative, and spectrum preservation would preserve the defect rather than remove it. | NO-LINK. |

## Smallest decisive tests for the live cards

Only the following retain even a computational or methodological lead after the audit.

1. **B73 (F2, strongest lead).** Choose one explicitly parametrized near-extremal family and one window law, initially $p(D)=cD$. Compute the exact integers $W_{2D},|L_{2D}|,|R_{2D}|$ (hence $q_A,\ell_A,r_A$) over a growing diameter sequence. Any proposed uniform normalized law must match these finite corrections, not merely $m/p$. A proof then has to bound the seed dependence uniformly; the present formula does not.
2. **B72 (F2/F3, currently blocked).** Before further numerical fitting, construct an explicit Hermitian $H_A$ and spectral partition whose reciprocal in/out gaps encode legal outside pairs and whose projector differential determines the full rank-$\le4$ obstruction complex. Test it first on P/Q: it must give cap 2 versus 3. Failure to distinguish them kills this exact operator route.
3. **B126/B110/B65 (F3, diagnostic only).** Any finite-probe or low-response certificate must be run on P/Q and on the established isomorphic-pair-shadow examples. A certificate that depends only on the displayed pair data is already refuted; a surviving one must expose the triple/quadruple obstruction.
4. **B8/B134/B149/B196 (F1, weak computational leads).** Do not fit another scalar score unless it is paired with an exact certificate. The smallest gate is one structurally new template family, with every candidate checked by unordered modular sums including doubles and independently by directed differences. A score without that test cannot alter COMPLETE/UNKNOWN status.
5. **B92/B160/B68 (F1, baseline only).** Every transported candidate must be rechecked after reduction and nonunit scaling; even targets must include antipodal rows. These are necessary checks, not proposed research programmes by themselves.

No other card has a live front statement after its object/hypothesis check. In particular, none of the Jordan, curvature, heat-kernel, graph-zeta or relaxation cards supplies a quantified step toward the six moduli, near-extremal wall loss, or the uniform $N^\varepsilon$ capacity claim.

## Replay and coverage

* `replay_l2.py` — standalone Python 3, standard library only; exact integer/rational arithmetic, unordered sums including doubles, rank-four obstruction completeness checks.
* `replay_l2.out` — current complete output, ending `COMPLETE: all stated finite checks passed`.
* `validate_l2_report.py` / `validate_l2_report.out` — mechanical 64-row order, route and grade coverage check against `atlas_web_v5.json`.
* `l2_cards_full.txt` — full visible texts of the 64 selected HTML card spans used for the audit.
* `l2_cards_initial.txt` — the route/grade/body triage extract used before full-body reading.

Run from this directory:

```bash
python3 replay_l2.py > replay_l2.out
```

Expected coverage assertion: the selected IDs are exactly

```text
1,2,3,8,13,19,22,23,25,26,29,32,38,41,42,44,48,54,64,65,68,69,70,72,73,75,78,81,82,83,84,87,91,92,103,110,111,113,121,122,125,126,134,136,137,139,140,144,145,149,160,164,167,171,173,177,178,183,184,186,191,195,196,201
```

The three packet controls each verify at 240/240 directed nonzero differences and 136/136 unordered modular sums including doubles. All computations labelled COMPLETE above are complete only for their explicitly stated finite candidates, unit sets, seeds and paddings; no larger search is claimed.
