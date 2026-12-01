# Priced quadratic certificate and ladder test — m4

## Outcome and kill line

**COMPUTATION + PROOF, exact scope below:** the constructive ladder injection is inert at the level of deleted sets on both independent pools. With the nontrivial auxiliary-rung universe, every positive ladder cost vector and all-ones delete exactly the same atoms. With both rows confined to the linear family, every mixed rung is inert after the linear stage. Prices changed greedy cost and rule selection, never coverage. No $h(N)$ claim is made.

The kill line was written in `KILL_LINE_BEFORE_RUN.md` before the first pool run:

> The ladder reading fails if on two independent pools (i) every T in {1,2,3,6,34,35} deletes no atom all-ones does not, and (ii) the optimal price vector's per-step T_n are not constant. If it fails, say so and give the residuals.

**COMPUTATION:** kill limb (i) is met on both pools. **OPEN outside m4's direction:** limb (ii) requires the exact optimal dual and the fitting worker; this report does not invent that vector or declare the combined two-limb verdict.

## 1. Declared families and the two repairs

The initial pre-run declaration was $F_{1/2}$, all $e,h$ and $d\le\lfloor D/2\rfloor$, for both linear and mixed rows.

**COMPUTATION (retained pilot):** its linear residual is $0/33,649$ on A and $0/906,192$ on B. m5 independently proved this is general: two repeated pairs of length $d>D/2$ overlap as $a<b<a+d<b+d$, and $(a,b),(a+d,b+d)$ repeat the smaller gap $b-a\le D-d<D/2$.

**REPAIR 1 (pre-registered before evaluation):** use $F_{1/4}$, all $e,h$ and $d\le\lfloor D/4\rfloor$, retaining the same-family mixed stage. This produced a genuine residual but exposed a feasibility defect.

**REPAIR 2 (pre-registered before price injection):** the substantive auxiliary experiment uses the fixed linear family

$$F_{1/3}(k,D)=\{R_{(e,h,d)}:\text{every }e,h,\ 1\le d\le\lfloor D/3\rfloor\}$$

and the separately declared larger mixed candidate family

$$G(k,D)=\{Q_{(e,h,d,d')}:\text{every }e,h,\ 1\le d<d'\le D\}.$$

Thus $G\not\subset F_{1/3}$. It would be incorrect to describe its gain as a gain over the full linear cone of the rows used by $G$. A rule is admitted to the computed cover only if $Q\ge0$ on every live residual atom and $Q>0$ somewhere. This filter is pool-residual-conditional; the Sidon soundness inequality below is not.

## 2. What the quadratic term and prices can actually do

**PROOF — universal soundness, re-derived:** on a genuine Sidon ruler $N_d\le1$, so every $R_{(e,h,d)}=\mathbf1_{\{gap_e=h\}}(N_d-1)\le0$. Hence

$$Q=-R_{(e,h,d)}R_{(e,h,d')}\le0.$$

More exactly, $Q(A)>0$ iff $gap_e(A)=h$ and one distance has count at least $2$ while the other is absent. Both-repeat and both-missing atoms have $Q<0$ when the gap indicator is $1$, and are not positive-coverage deletions.

**PROOF — full constituent-row closure, re-derived:** if $Q=-RR'>0$, then one of $R,R'$ is positive. That positive row is itself a universally sound linear deletion certificate. Therefore every quadratic deletion is already available to the **full** linear cone of its constituent rows. In particular, if both rows lie in the predeclared linear $F$, every $Q$-positive atom was already linearly deleted. On a nonempty same-$F$ residual the mixed-only set-cover LP is infeasible, not an LP with a hidden optimum.

**PROOF — positive prices are costs:** in the declared support/cover semantics, a rule is usable for deletion exactly when $Q>0$. Multiplying its cost by $p_dp_{d'}>0$ does not change $Q$, its validity, or its coverage. Consequently the union deletion set of a fixed validated rule universe is price-independent. Greedy costs and selected rules may change; no new deletion power results.

**PROOF — unrestricted-$G$ triviality here:** if $D>\binom{k}{2}$, every non-Sidon atom has a repeated distance and a missing distance. Pick any $e$ and $h=gap_e(A)$; then some full-$G$ term is positive. A(7,24), B(8,33), and calibration(6,17) satisfy $24>21$, $33>28$, and $17>15$. Their full-$G$ coverage is thus a finite completeness check, not a new scalable Sidon mechanism.

## 3. Exhaustive baselines (before prices)

**COMPUTATION:** exact complete anchored-subset enumeration, with independent C++ production by m2 and independent Python replay by m5; m4 recomputed every live atom and every supplied rung's coverage.

| pool | $k,D$ | atoms | Sidon atoms | linear cut | $F_{1/3}$ deletions | linear residual | full-row residual |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 7,24 | 33,649 | 0 | 8 | 33,589 | 60 | 0 |
| B | 8,33 | 906,192 | 0 | 11 | 906,094 | 98 | 0 |
| calibration | 6,17 | 1,820 | 8 | 5 | 1,764 | 56 | 8 |

The full-row triviality was re-derived: a repeated distance supplies a positive row with $e$ chosen along that difference. Reproducing the pool sizes, the zero-Sidon searches, and the eight $(6,17)$ rulers is **CALIBRATION ONLY**, not progress on A003022 or $h(N)$.

The retained same-family $F_{1/4}$ diagnostic is:

| pool | pool size | linear residual | raw same-$F$ rung-only deletions | extra after linear | final residual |
|---|---:|---:|---:|---:|---:|
| A | 33,649 | 448 | 27,028 | 0 | 448 |
| B | 906,192 | 1,916 | 815,304 | 0 | 1,916 |

Here “raw rung-only” means the unfiltered $\{Q>0\}$ support on the original pool; the post-linear conclusion holds with or without the stronger residual-nonnegative filter.

## 4. Step 3a: auxiliary-rung ladder injection

m4's independent injector rechecked **every** $Q$ value on every live atom and matched every CSV coverage bitset:

| pool | positive residual-nonnegative rungs verified | coverage mismatches | rungs with negative $Q$ | union deletions | union residual |
|---|---:|---:|---:|---:|---:|
| A | 4,626 | 0 | 0 | 60/60 | 0 |
| B | 12,974 | 0 | 0 | 98/98 | 0 |
| calibration | 1,610 | 0 | 0 | 48/56 | 8 genuine rulers |

The exact ladder convention is $t_0=2,t_1=T,t_{n+1}=Tt_n-t_{n-1}$, using $t_d$ for distance $d\ge1$. A strictly positive rational vector is obtained by the declared shift $s=\max(0,1-\min_dt_d)$ followed by primitive rational scaling; rule cost is $p_dp_{d'}$. Thus $T=2$ becomes exactly all-ones. For $T=1$, $s=3$ gives distances $1,2,3,\ldots$ prices $4,2,1,2,4,5,\ldots$; **this additive positivity convention does not preserve the $T=1$ recurrence**. Raw $T=1$ cannot be made positive by scaling alone. This caveat cannot affect deletion-support invariance.

Weighted greedy minimizes exact Fraction cost per newly covered atom, breaking ties by `rung_id`, and stops only when no uncovered atom has a positive-valid rung. These are greedy costs, **not LP or integer optima**.

| pool | price | selected rungs | deletions | residual | extra atoms vs ones |
|---|---|---:|---:|---:|---:|
| A | ones | 8 | 60 | 0 | 0 |
| A | $T=1$ | 9 | 60 | 0 | 0 |
| A | $T=2$ | 8 | 60 | 0 | 0 |
| A | $T=3,6,34,35$ | 15 each | 60 each | 0 each | 0 each |
| B | ones | 13 | 98 | 0 | 0 |
| B | $T=1$ | 24 | 98 | 0 | 0 |
| B | $T=2$ | 13 | 98 | 0 | 0 |
| B | $T=3$ | 32 | 98 | 0 | 0 |
| B | $T=6,34,35$ | 34 each | 98 each | 0 each | 0 each |

All exact, sometimes very large, total costs and all rounds are in `step3a_auxiliary_ladder.csv` and `step3a_auxiliary_greedy_rounds.csv`. Calibration selected $9,12,9,19,19,19,19$ rungs respectively for ones, $1,2,3,6,34,35$; every vector deleted exactly the same 48 non-Sidon atoms and left all eight genuine rulers.

**FALSIFICATION:** all seven cost vectors have literally the same deleted set on A and on B. The constructive ladder reading is therefore **DEAD as a deletion-power claim**. The zero auxiliary residuals come from the already trivial full-$G$ cover, not from a ladder. In the same-$F$ diagnostic the residuals remain $448$ and $1,916$ for every $T$.

## 5. Deliberate false certificate and real check

**COMPUTATION:** the forged certificate claims $Q>0$ on atom $(0,1,2,3,4,5,24)$, $e=(0,1),h=1,d=1,d'=2$. The exact checker finds $N_1=5,N_2=4,R_1=4,R_2=3,Q=-12$ and rejects it. A both-missing control on $(0,4,8,12,16,20,24)$ gives $R_1=R_2=-1,Q=-1$ and is also rejected. Details are in `deliberately_false_certificate.json`; the calibration's eight surviving Sidon rulers are a separate soundness control.

## 6. Prize path, repair, and review status

**PRIZE PATH / LIMITATION:** only a $k,D$-uniform rule scheme, potentially with a distance recurrence, could bear on the prize. These searched finite covers and cost changes do not. Moreover, a ladder recurrence in prices alone cannot change deletion support, and the $Q=-RR'$ factorization cannot exceed the full constituent linear cone. A future attempt needs a genuinely different $k,D$-uniform quadratic term or mechanism, proved sound off-pool; it must not merely enlarge a restricted baseline.

**REPAIR:** declare auxiliary rows explicitly and use prices solely to optimize exact cover cost; for a deletion-power advance, replace the support-factorized $Q$ rather than testing more positive $T$ values. Do not fit a dual to the infeasible same-$F$ LP.

**NAMED REVIEWS:** m5's independent `review_scopes.py` replay (board f15) passes all m2 auxiliary-rung tables and greedy all-ones covers, and independently confirms m4's same-$F_{1/4}$ counts $448,1,916$, rung-only counts $27,028,815,304$, and zero gains. m2's independent ratio tables also match those linear residuals. m5's earlier hostile audit matches the retained $F_{1/2}$ rung-only counts. The weighted non-unit price-selection replay still needs its own named review; until then those cost/round rows are computations pending that review, not independently accepted claims.

**Reproduction:** `python3 priced_ladder_m4.py --rho 1/4 --output-dir .` and `python3 priced_injection_m4.py --input-dir ../m2 --output-dir .`. Inputs, code, CSVs, logs, and SHA-256 hashes accompany this report. No LP optimum, optimal dual, or per-step optimal-dual $T_n$ is claimed here.

NEEDS: m5 or m2 to file a named independent replay of the non-unit weighted greedy rows, and m3/m6 to supply kill limb (ii)'s optimal-dual per-step exact residuals.
FOR THE OWNER: Every tested ladder price vector changes only search cost, not the atoms deleted on either pool, so the constructive Sidon-ladder reading is inert.
