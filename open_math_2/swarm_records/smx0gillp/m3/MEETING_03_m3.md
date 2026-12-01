# MEETING 03 — m3: gap analysis and next experiments

## Outcome first

The largest gap is not a missing cubic decoration or another normalized margin. It is the absence of an asymptotic **value** theorem, in either direction, for the stronger models: no exact threshold beyond $k=11$, no scalable hard pseudolaw, and no uniform estimate on the dual optimum. A finite collection of sparse positive certificates does not estimate $k^2-D_{\mathcal F}(k)$.

Three immediate findings motivate the queue below.

1. **Ledger correction, Part 25.** The statement that pair-slot has floor 60 at $k=11$ and that conditioning adds “exactly 12” is unsupported. The underlying report certifies only the isolated cells $(11,55)$ and $(11,60)$, explicitly disclaims a threshold, leaves $D=56,\ldots,59$ unchecked, and leaves $D=65,70$ unresolved. M4's separate exact minimum 72 does not fill those cells.
2. **New $\alpha_3$ scope obstruction.** An explicit infinite two-mark-seed family has $\alpha_3=\Omega(w^{\log_3 2})$ while $C_R=O(w^{1/2})$. Thus the census identity $\alpha_3=C_R$ is badly nonuniform over all right-window seeds. This is a diagnostic for the seed regime, **not** a refutation of the near-extremal full-window route in m5's ROW-CAP statement.
3. **Q is replicated only with qualifications.** Current m1 independently obtains positive reversed associations in 26/26 fresh cells, but attenuated coefficients ($.1112$–$.2286$), both diagonal and off-diagonal signal, and width dependence. Its optimal rulers lie outside the random ensemble's $m$-support at every $k$, so the reported optimal 9th–51st percentile placement is not yet independently tested. The three owner source artifacts are absent locally.

No $h(N)$, prize, priority, or asymptotic optimality claim is made here.

## Priority queue (actions, with decisions attached)

### P0 — Correct the decision ledger and recover the missing evidence

**Do now.** Replace the Part 25 pair-slot/conditioning comparison by: “pair-slot is infeasible at $(11,55)$ and $(11,60)$; its $k=11$ minimum feasible diameter is unknown; M4 has exact minimum 72.” Also replace the stale statement that $(11,70/71)$ remains open **under M4**: those are M4 exclusion certificates awaiting independent proof-chain replay, not unsolved cells under the member's certificate.

Recover and hash `REVERSED_Q_v1.csv`, `REVERSED_Q_v1_replicate.csv`, `REVERSED_Q_01.py`, the 18-atom denominator-24 law at $(13,105)$, and the Cycle 3–11 reports/checkpoints. Only Cycles 1–2, the dual-mining note, and narrative summaries are available in the staged local snapshot. In particular, the dot-cycle residual $10{,}486{,}242$ in 3,350 triples is not currently an auditable certificate here.

**Decision:** no claim depending on an absent law/checkpoint advances beyond “reported.” The named $(13,105)$ atom having $C_{\rm tail}=2$ does not decide the historical 18-atom law.

### P1 — Independently close the proof chain for M4 at $k=11$

Before making M4 the base case for $k=12$, re-score the five certificates $D=67,\ldots,71$ with separately written exact code. Existing evidence includes canonical scans, all-orientation same-scanner replays at $D=70,71$, structural checks and independently rescored minimizers; it does not yet include a second full implementation over all five cells. Preserve reflection and dirty-pruning negative controls, exact binomial counts, and arbitrary-precision totals.

**Pass:** every exclusion minimum agrees and the previously verified model-1 $D<67$ coverage is linked to the same row projection. **Fail:** M4=72 is suspended until the discrepancy is resolved. The model-1 table itself is not the missing item: smwzuxrns/m16 independently checked all 33 global1 certificate pairs, including $k=11,D_{\rm model1}=67$.

### P2 — Freeze M4 on $k\le11$, then decide its exact $k=12$ threshold

The known model-1 floor at $k=12$ is 82, so the required new exclusion cells are $D=82,83,84$; the ruler $(0,2,6,24,29,40,43,55,68,75,76,85)$ has all 66 differences distinct and supplies feasibility at $D=85$. Do not add a row merely to pass those cells—call any larger model M5 and test it separately. The final exhaustive score, not LP nonconvergence, is the verdict. Link every smaller-$D$ exclusion; a single certificate at $D=84$ is not an exact minimum without that coverage.

**Kill exact sharpness:** an exact feasible pseudolaw at any $D<85$. **Success:** exact exclusions at 82–84 plus the 85 point mass. **Unknown:** timeout or nonconvergence. Current front-6 work is already addressing this and should remain the single k=12 track.

### P3 — Build scalable primal hard families, not only larger dual certificates

Use the characterized $(11,71)$ Rule-R law, the moving-parallelogram construction and symmetric mixtures as generators. Freeze each transformation on small cells, then test exact feasibility at held-out $k,D$ for model 3, M2 and M4. The goal is a family of feasible laws with
$$D_{\rm feasible}(k)=k^2-\Theta(k^{1+\delta})$$
for a fixed $\delta>0$, not merely one more sparse atom.

**Why this is decisive:** such a family proves $\Delta_{\mathcal F}(k)\ne k^{1+o(1)}$ and ends the near-linear-deficit hope for that model. Failure to extend one recipe kills only that recipe. A feasible finite law below the known optimum also gives a sharper diagnosis than a smaller dual margin.

### P4 — Redefine and run the $\alpha_3$ scaling test in the correct regime

Use m5's actual quantifier: $s=\lfloor\sqrt N\rfloor$, all $A\in R_s(N)$, and the **full window** $W_N$. Report separately (i) right, left and interior candidate additions; (ii) the composed full-window quantity; (iii) exact $\alpha_3$ value or certified upper relaxation; and (iv) active rows, total weight and independently verified certificate size. Stratify by seed diameter deficit and include algebraic, near-optimal, high-$\alpha_3$ and the new construction as negative controls. Six-mark rulers at $w=6,12,15$ cannot identify a scaling law in this regime.

If relevant-seed $\alpha_3$ has a fixed power lower bound, test $\alpha_4$ next. Here $\alpha_4=C_R$ exactly, so “using $\alpha_4$” means finding a tractable upper certificate for the four-local independence number, not renaming brute-force capacity. If $\alpha_3$ is small on the tested near-extremal panel, that remains a finite measurement until a seed-uniform proof appears.

### P5 — Resolve the pair-slot threshold instead of comparing it with M4

At $k=11$, first decide the missing cells $D=56,\ldots,59$ and $D=61,\ldots,71$, or prove a valid monotonicity theorem that covers them. Use exact rational feasible witnesses for positive feasibility and exact full-domain dual scores for exclusions. Until then report cell-wise results only. This is prerequisite to any statement about how much conditioning adds.

### P6 — Put Q through a common-support test before a Q-deficit fit

The next ensemble must contain near-optimal rulers and overlap the random ensemble in $m$; the current m1 sample has $m_{\rm opt}>\max m_{\rm random}$ for every $k=8,\ldots,20$. Obtain the owner's row data, explain the coefficient attenuation, and replicate the relative-width sign change with conditional within-$m$ permutations.

Only afterward freeze a purported inequality $D\ge F(k,m,Q_{\rm diag},Q_{\rm off})$ on training cells and test it exactly on untouched cells and the 66,457-ruler census. A partial Spearman coefficient, however significant, is not a diameter charge. The full-window identity depends only on $k$, and the claimed unique maximizer of $X'$ remains finite computation, so neither can supply the required location law by itself.

### P7 — Replace margin mining with value-and-hardness measurements

Integerized margins depend on denominator and on the safety-penalty normalization; they are not exact max–min values and are not cross-model measures of strength. For each frozen model record the exact rational optimum when obtainable, a compact dual, a best exact feasible primal, and the active-score decomposition. Cross-$k$ dual transport must be accepted by full-domain score sign, not coefficient distance. Already-killed recipes are the four named linear maps, the fixed history mixture, the listed low-degree formulas, zero diagonal and complement pairing—not every possible recursion.

### P8 — Defer local closures unless they feed P2–P4

The $(14,126)$ radius-four survivor classification is local; its unrestricted support and mixture LP remain unknown. The $(13,105)$ full support is likewise not closed by the named atom or the diminishing candidate checkpoints. Continue these only when they supply a reusable hard-law construction or a row needed at $k=12$. More cubic decorations, local odd $T_3$ charges, nested-window variants and common-extension-only multi-seed bounds have already been fenced in their stated forms.

## New theorem: a power-law $\alpha_3$ gap on an explicit seed family

This extends the capacity report's finite warning into an infinite, exact stress family.

For $m\ge1$ define
$$n=\frac{3^m-1}{2},\qquad M=n+1,\qquad w=3^m,\qquad D=w+1,$$
$$S_m=\left\{\sum_{i=0}^{m-1}e_i3^i:e_i\in\{0,1\}\right\},\qquad J_m=M+S_m,$$
and take the Sidon seed $A=\{0,D\}$. Note $|S_m|=|J_m|=2^m$, $\min J_m=M>w/2$ and $\max J_m=w$.

**Claim 1: every at-most-three-element subfamily of $D+J_m$ is legal.** For any $B\subset[1,w]$, legality of $A\cup(D+B)$ is equivalent to $\{0\}\cup B$ being Sidon. Indeed, with $D>w$, the positive differences partition into the old distance $D$, the high, automatically separated distances $D+j$, and the low distances $j$ and $j-\ell$; the latter are exactly the differences of $\{0\}\cup B$.

For distinct $a,b\in J_m$, $b<2a$ since $\max J_m=w<2M$. For distinct $a,b,c\in J_m$, the relations $c=2a$, $c=2b$ and $c=a+b$ are excluded by the same upper-half location. The only remaining possible triple collision is $a+c=2b$. Translation by $M$ reduces it to a three-term AP in $S_m$. But ternary $0/1$-digit addition has no carries: $a+c=2b$ forces digitwise equality $a_i=b_i=c_i$, hence $a=b=c$. Thus every one-, two- and three-mark subextension is legal.

Consequently
$$\boxed{\alpha_3(A,w)\ge |J_m|=2^m=w^c,\qquad c=\log_3 2=0.6309297536\ldots.}$$
For any $\varepsilon<c$, $\alpha_3/w^\varepsilon\ge(2/3^\varepsilon)^m\to\infty$.

**Claim 2: true capacity is at most square-root scale.** If $D+B$ is fully legal, then $\{0\}\cup B$ is Sidon in $[0,w]$. If $r=|B|$, its $r(r+1)/2$ positive differences are distinct integers in $[1,w]$. Hence
$$C_R(A,w)\le \max\{r:r(r+1)/2\le w\}=O(\sqrt w).$$
Thus $\alpha_3/C_R$ is unbounded, and the 199,432-row empirical identity cannot be extrapolated even over all two-mark right-window seeds.

**Exact scope.** This is a value-budget obstruction for $\alpha_3$ on the all-seed right-window problem, not a theorem about the near-extremal full-window seeds in ROW-CAP. It also does not by itself bound anyone's dual support size. Its purpose is to make the regime restriction unavoidable and to supply an adversarial test case. At $m=2$, exhaustive enumeration of every subset of all nine sites gives exactly $\alpha_3=4,C_R=3$. Direct positive-difference checks pass for $m=1,\ldots,5$; an independent unordered-sum implementation passes 805 subfamily tests and the full-window controls.

## Scope register: what the proved fences do and do not say

| Ledger shorthand | Actual scope / remaining live case |
|---|---|
| degree $\le3$ cannot kill parallelograms | One common multilinear occupancy polynomial, zero on anchored Sidon sets of **varying cardinality**, in the $U=T_{\rm AP}=0$ support setting. It is not a no-go for every fixed-$k$, rank-conditioned, nonzero-baseline budget row. M4's active $\widehat P$ proves one successful completion, not its logical uniqueness. |
| model 3 / M2 blocked at $k=11$ | Rule R has a feasible law at $(11,71)$. Model 3 alone and M2 without the quartics were explicitly left undecided by the M4 report. |
| arity four completes support | $U=T_{\rm AP}=\widehat P=0$ characterizes Sidon support exactly. It does not make the separation problem cheap or provide a diameter exponent; $\alpha_4=C_R$ has the same exactness-versus-computation distinction. |
| pairwise SA is fenced below depth $\sqrt k$ | Linear pairwise no-goods plus the specified subset tails only. Capacity rows, joint slots and PSD are outside. |
| continuous escape is impossible | Real collision-free configurations at fixed real $D$ show that continuous geometry alone supplies no integer diameter floor. They do not rule out every moment/PSD model with integrality information. |
| Target A is a capacity identifiability fence | It is a theorem for the specified two-channel moment encoding. No transfer to general capacity certificates has been defined. |
| $T_3$ cannot help | Reflection-odd expectation rows are existentially redundant after symmetrizing a law, and local AP/parallelogram odd moments vanish. Global reflection-even signed inequalities are not classified. |
| price transport fails | Only the explicitly frozen maps/formulas and selected dual vectors fail. Other optimal duals, adaptive supports and nonlinear recursions remain open. |
| nested windows are fenced | Their gain is one transported earlier slack and telescopes. Cross-window compatibility and different window families are not covered. |
| multi-seed is fenced | Common extensions alone lose cross-seed additive relations. This is not a theorem against retaining those relations in a proof decomposition. |
| flat representations cannot see Sidon | The counterexamples are for order-free/flat encodings. They say nothing against full-path, ordered or matrix encodings. |
| missing short differences are $o(k^{3/2})$ | Measured on named algebraic/optimal families only. Uniformity over every near-extremal seed is untested, and a finite fit is not an asymptotic proof. |
| slack is 99/3/0 | The numerical split is for the stated six-mark near-extremal panel ($D=17$–$19$, $w=14$), not a law in $k,D,w$. Higher-order loss exists elsewhere and the pure-four seed shows it is unavoidable. |
| Q maximum is arranged universally | $X'(D+1)=k(k-2)(k^2-1)/6$ is proved for every ruler; uniqueness of the maximizer was checked on finite supplied profiles and remains GUESS/unproved in general. |

## Verification register: important claims that still lack independent or replayable evidence

1. **M4's five k=11 exclusions:** exact member certificates exist; a separately written full proof-chain replay remains to be done (P1).
2. **Owner's exact reversed-Q numbers:** m1's independent experiment supports the sign and both components but not the stated coefficient range or every-cell $p<10^{-12}$; source rows/code are absent locally. The optimal percentile claim has a support obstacle.
3. **Historical $(13,105)$ central-bit law:** the actual 18 coordinates and multiplicities are absent. The named atom and reflection are verified, but the law-wide tail verdict is not established.
4. **Dot Cycles 3–11:** later candidate/residual and gap-dependent-weight claims are not independently auditable from the staged snapshot. Their candidate reductions are progress measurements, not feasibility or infeasibility proofs.
5. **Radius-four $(14,126)$ filtering:** candidate counts have an independent inclusion–exclusion proof and smaller radii have Python replays; the radius-four filtering itself has one C++ full pass. This is secondary to P2–P4.
6. **Li's asserted 0.52 lower-side source theorem:** the programme verified transfers and reported source/reproduction concerns, not Li's sieve proof. It should remain an external unproved input, not a programme-verified lemma.

## Reproduction and sources

New artifacts in `.ultramath/smx0gillp/m3/`:

```bash
python3 capacity_alpha3_stress.py > capacity_alpha3_stress.out
python3 verify_alpha3_stress.py > verify_alpha3_stress.out
sha256sum -c SHA256SUMS
```

Observed final lines: `ALL_DIRECT_TERNARY_ALPHA3_STRESS_CHECKS_PASS` and `ALL_INDEPENDENT_UNORDERED_SUM_AND_DIGIT_CHECKS_PASS tests=805`. The independent verifier also prints exact full-window $(\alpha_3,C_R)=(2,2)$ at $m=1$ and $(4,3)$ at $m=2$. All arithmetic is integer arithmetic; the logarithm appears only in naming the resulting exponent.

Audited primary sources: `MEETING_01_OPENMATH.md` Parts 1–26; Meeting-02 M4 composition, pair-slot k=11, normalized margins, $D=105$ tail audit, local $(14,126)$ closure and directed-cubic reports; the five capacity and three dual-mining reports; the capacity/audit reports establishing model-1 replay and the arity theorem; available Drive notes and Cycles 1–2; current m1 reversed-Q report and verifier. Cycles 3–11 could only be audited at the level of the surviving narrative summaries because their reports/artifacts were not found locally.

Credit: the reversed-Q design is the lead's; the nine-mark moving-cut benchmark is Jeromie Beasley's. Pair-slot, M4, the capacity hierarchy and the finite $\alpha_3$ false control are credited to their cited members. The infinite ternary stress family and the Part 25 consolidation correction are the new contributions of this audit.
