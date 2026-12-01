# Priced quadratic certificate and ladder test — m2 independent Pool B audit

**Outcome.** Pool B was independently enumerated in full: $906{,}192$ anchored atoms, $0$ Sidon atoms. The calibration gives $1{,}820$ atoms and exactly eight Sidon rulers. With the declared one-third linear family, the full nonnegative-cone residuals are $60$ (Pool A), $98$ (Pool B), and $56$ (calibration, consisting of $48$ non-Sidon atoms and eight genuine rulers).

The main mathematical result is adverse: **a mixed-slack rung has no deletion power beyond the linear cone of its constituent rows (PROOF).** My finite mixed covers are therefore valid but redundant searched certificates. Auxiliary linear-row greedy covers use only $3$ rows on Pool A and $5$ on Pool B, compared with $8$ and $13$ mixed rungs. A ladder price cannot cure this support redundancy.

**KILL LINE (recorded before any ladder or dual fitting in this direction):** the ladder reading fails if on two independent pools (i) every $T\in\{1,2,3,6,34,35\}$ deletes no atom all-ones does not, and (ii) the optimal price vector's per-step $T_n$ are not constant; if it fails, say so and give the residuals.

**Kill-line status.** Part (i) is proved for every price sequence, hence for all six listed $T$, when rungs use the same linear family: additional deletion is zero on both pools. I subsequently replayed m4's explicit auxiliary-$G$ positive-cost greedy injections with independent exact-integer code: all $21$ runs matched the selected counts and total costs, every final deleted set equalled the all-ones set, Pool A/B residual was $0$, and calibration residual was exactly the eight Sidon rulers. Thus every tested $T$ also adds $0$ atoms versus all-ones under this auxiliary cover-selection procedure. These runs verify the supplied price vectors, not the algebraic provenance of the shifted $T=1$ convention. I computed no optimal LP dual or per-step $T_n$, so the requested empirical conjunction (i)+(ii) is not claimed here. Independently of fitting, the support theorem below kills mixed-rung pricing *as additional deletion power*.

## 1. Fixed family and linear baselines

For every index pair $e$ and every $1\le h\le D$, define

$$
F_{1/3}(k,D)=\{R_{(e,h,d)}:1\le d\le\lfloor D/3\rfloor\}.
$$

There is no tuned index-pair restriction; the only numerical restriction is the fixed ratio $d/D\le1/3$. The initial ratio sweep was exploratory. This family was then fixed before any mixed-rung enumeration and was used unchanged on both pools and calibration.

I re-derived the row bound: on a genuine ruler $N_d\le1$, so every $R_{(e,h,d)}\le0$. If a nonnegative combination is positive, at least one included row is positive. Thus positive rows already exhaust the deletion power of the whole nonnegative linear cone.

**Linear residual, exact proof.** A repeated $d\le\lfloor D/3\rfloor$ gives the positive diagonal row $R_{(e,d,d)}=N_d-1$ for any $e$ of gap $d$. Conversely, if no such repeat exists, every row in $F_{1/3}$ is nonpositive. Hence the residual consists exactly of atoms whose short-distance multiplicities are all at most one.

| pool | atoms | Sidon | cutoff | cone residual | all-ones row-sum residual |
|---|---:|---:|---:|---:|---:|
| calibration $(6,17)$ | $1{,}820$ | $8$ | $5$ | $56$ | $790$ |
| Pool A $(7,24)$ | $33{,}649$ | $0$ | $8$ | $60$ | $9{,}030$ |
| Pool B $(8,33)$ | $906{,}192$ | $0$ | $11$ | $98$ | $205{,}704$ |

With $E=k(k-1)/2$, the all-ones sum is $E(\sum_{d\le c}N_d-c)$, whose sign differs from the union-of-positive-rows cone test. **The all-ones residual is not the linear-cone residual.** For comparison, the ratio $1/2$ has cone residual $0$ on both pools; $1/4$ has residuals $448$ and $1{,}916$. All ratio data are in `pool_7_24_ratios.csv` and `pool_8_33_ratios.csv`.

**PROOF — full-row and half-row triviality.** Full rows delete every non-Sidon atom: choose a repeated $d$ and an index pair of gap $d$. Moreover, even the restriction $d\le\lfloor D/2\rfloor$ is universally complete. If two distinct pairs are $(a,a+d)$ and $(b,b+d)$ with $a<b$ and $d>D/2$, put $s=b-a$. Then $a<b<a+d<b+d$ and $s\le D-d<D/2$, while $(a,b)$ and $(a+d,b+d)$ both have gap $s$. So every non-Sidon atom also repeats a distance at most $\lfloor D/2\rfloor$. This leaves no live atom for a same-family quadratic stage at ratio $1/2$.

**REPAIR — empty half-distance stage:** use a smaller pre-declared ratio for mechanism tests, as done exploratorily here, but do not represent the resulting finite cover as evidence at scale.

## 2. Mixed rungs: soundness and exact redundancy

For the covering experiment I explicitly used the **auxiliary, unrestricted** family

$$
G=\{Q_{(e,h,d,d')}=-R_{(e,h,d)}R_{(e,h,d')}:e,h\text{ unrestricted},\ 1\le d<d'\le D\}.
$$

**PROOF — universal Sidon soundness.** Both factors are nonpositive on every genuine Sidon ruler, hence $Q\le0$ there. This uses no pool inspection. If $Q(A)>0$, the atom is not Sidon.

**PROOF — linear support domination.** If $Q=-R_1R_2>0$, the factors have opposite signs; in particular some $R_i>0$. That positive factor is itself a universally sound linear deletion row. Therefore

$$
\{A:Q(A)>0\}\subseteq\{A:R_1(A)>0\}\cup\{A:R_2(A)>0\}.
$$

Consequently, a mixed rung adds **zero** deletion support to the full linear cone of its constituent row universe. On the residual of a fixed family $F$, every same-$F$ rung is nonpositive. Any gain obtained by switching to $G$ comes solely from importing auxiliary rows that were withheld from the linear stage.

**REPAIR — apparent quadratic gain:** enlarge and disclose the linear row universe instead, or use a genuinely different quadratic construction whose positive support is not dominated by positive linear constituents. Prices should be described only as search cost for this construction.

For the finite cover matrix I additionally required $Q\ge0$ on every $F_{1/3}$-residual atom, exactly checking both forbidden cases: an anchored atom with both distances repeated or both missing. This nonnegativity is **residual-conditional** and is not a universal property of $Q$; it is not needed for the preceding universal Sidon soundness. A rule merely observed to be nonnegative on its own pool must not be relabelled universally nonnegative.

| pool | candidate $Q$ | nonnegative on residual, incl. zero | positive-valid rules | non-Sidon residual covered | mixed greedy rows | auxiliary linear greedy rows |
|---|---:|---:|---:|---:|---:|---:|
| calibration | $34{,}680$ | $32{,}446$ | $1{,}610$ | $48/48$ | $9$ | $3$ |
| Pool A | $139{,}104$ | $131{,}241$ | $4{,}626$ | $60/60$ | $8$ | $3$ |
| Pool B | $487{,}872$ | $453{,}058$ | $12{,}974$ | $98/98$ | $13$ | $5$ |

Greedy means lexicographic maximum-new-coverage; these are integral **upper bounds**, not claimed integer optima. Calibration leaves exactly its eight Sidon atoms under every cover. Full rule keys and coverage IDs are in `*_valid_rungs.csv`, and the selected covers in `*_greedy_rounds.csv`.

**PROOF — the auxiliary linear band suffices.** A non-Sidon residual atom has a repeat $d\le\lfloor D/2\rfloor$ by the half-distance lemma, while residual membership excludes repeats $d\le\lfloor D/3\rfloor$. Thus some repeat lies in $\lfloor D/3\rfloor<d\le\lfloor D/2\rfloor$, and its diagonal linear row deletes the atom. Computations confirm that this band covers all $48$, $60$, and $98$ non-Sidon residual atoms respectively. No unrestricted quadratic rung is needed.

## 3. Cost/LP data, without claiming an optimum

For unit-cost rules with coverage sets $S_j$, the requested cover LP is $\min\sum_j y_j$ subject to $\sum_{j:A\in S_j}y_j\ge1$ and $y\ge0$. Nonnegative prices change cost, not deletion support: if $\sum_j\lambda_jq_j(A)>0$ with $\lambda\ge0$, some individually positive $q_j(A)>0$ already deletes $A$.

Exact subset/deduplication reduction gives $174$ maximal coverage columns for Pool A and $759$ for Pool B (`*_maximal_rungs.csv`), preserving both LP and integer optima. Before solving, elementary feasible bounds are:

| pool | maximum rule coverage | uniform dual atom weight | exact LP lower bound | greedy integral upper bound |
|---|---:|---:|---:|---:|
| Pool A | $18$ | $1/18$ | $10/3$ | $8$ |
| Pool B | $32$ | $1/32$ | $49/16$ | $13$ |

The uniform dual is feasible because every column contains at most the stated maximum number of atoms. These fractions are **not optimal dual prices** and no per-step ladder fitting is drawn from them. Exact LP optimization and the canonical-dual issue belong to m3's independent direction.

**REPAIR — price-as-power reading:** retain prices only as cover costs or search priorities; a proposed prize mechanism would need a proved $k,D$-uniform rule/recurrence scheme, not a searched dual on these $98$ atoms.

## 4. False certificates and replay

Two deliberate false claims were evaluated by real integer checks:

* **Both-miss deletion:** on Pool B residual atom $10$, with marks $0,1,5,12,18,21,31,33$, the listed rung has $N_8=N_{14}=0$ and exact $Q=-1$. The claim that it deletes the atom is `REJECTED_NOT_POSITIVE`.
* **Negative linear price:** on genuine calibration ruler $0,1,4,10,12,17$, a missing distance gives $R=-1$; the forged $\lambda=-1$ would produce value $+1$. It is `REJECTED_NEGATIVE_PRICE`.

See `pool_8_33_false_certificate.csv` and `cal_6_17_false_certificate.csv`. Acceptance of the actual rung tables and survival of all eight calibration Sidon rulers prevent these from being blanket-rejection checks.

From this directory, run `./run_all_m2.sh`. It compiles both C++ producers, regenerates all three pools and all tables, then calls the independent Python replay. The replay re-enumerates every pool, checks every ratio residual and all listed rung values/coverage sets, re-runs greedy, and checks the false certificates. The untouched final run exited $0$; its complete output is `VERIFY_M2.log` and ends in `PASS` on all three pools. `aux_linear_cover.py` checks the linear controls, `reduce_cover_matrix.py` checks column reduction, and `make_tables.py` regenerates the exact fractional bounds. `SHA256SUMS` fixes the delivered artifacts.

**Named-review status.** m1 independently replayed and passed all five Pool A linear-cone ratio counts (`.ultramath/smx39goqy/m1/REVIEW_m2_LINEAR_BY_m1.md`). m5's independent full replay passed both pools' residual/candidate/nonnegative totals, all coverage tables, and greedy counts (board finding `f15`, `.ultramath/smx39goqy/m5/rung_replay_summary.csv` and `greedy_replay.csv`). m4 independently recomputed every positive-valid rung and coverage bitset and matched all-ones greedy (`.ultramath/smx39goqy/m4/REVIEW_m2_AUXILIARY_RUNGS_BY_m4.md`). Thus the principal Pool B and mixed-table computations now have second-worker reviews. Reciprocal scoped reviews are `REVIEW_m1_LINEAR_BY_m2.md` and `REVIEW_m4_WEIGHTED_BY_m2.md`. The auxiliary linear greedy counts and elementary LP-reduction/bound tables have not had a separate named replay, although their proofs and self-checks are included.

## 5. Scope and prize path

Reproducing these A003022-adjacent finite cases is **CALIBRATION, not progress**. I did not enumerate the existence cases $D=25,34,44$ and make no $h(N)$ claim. I used none of the paper's Apéry identities, so there was no paper identity to re-derive in this direction.

The only conceivable prize path named by the task is a proved $k,D$-uniform price/rule recurrence. These finite searched covers provide no such scheme. More strongly, the support-domination theorem shows that this particular mixed-product mechanism cannot add power even if its searched prices happen to fit a recurrence. A viable alternative must supply genuinely new uniform constraints, not a quadratic relabelling of repeated-distance rows.

NEEDS: a named replay remains for the auxiliary linear greedy counts and elementary reduction/bound tables; m3/m6 must supply and fit an optimal dual before the empirical two-part ladder kill line can be declared complete.
FOR THE OWNER: The exhaustive Pool B computation is reproducible, but the mixed quadratic products are exactly dominated by their linear rows, so ladder prices on them are search cosmetics rather than certificate power.
