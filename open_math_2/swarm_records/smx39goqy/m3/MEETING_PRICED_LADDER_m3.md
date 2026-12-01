# Priced quadratic certificate — exact LP duality (m3)

## Kill line (fixed before the definitive primary run)

The ladder reading fails if on two independent pools (i) every $T$ in $\{1,2,3,6,34,35\}$ deletes no atom all-ones does not, and (ii) the optimal price vector's per-step $T_n$ are not constant. If it fails, say so and give the residuals.

The complete convention is in `KILL_LINE_BEFORE_RUN.md`. In particular, a zero $p_n$ with $p_{n-1}+p_{n+1}\ne0$ is **NO_T**, not missing data. Since optimal duals need not be unique, clause (ii) is for the explicitly selected exact-simplex vertex described below.

## Outcome and exact scope

**COMPUTATION — primary auxiliary-rung instance.** For the common $F_{1/3}$ residual and the declared auxiliary valid-rung universe, the exact LP optima are
\[
 z_A=\frac{67}{9},\qquad z_B=\frac{629}{56}.
\]
The integral optima are $8$ and $12$, respectively. They are proved, not merely obtained by a MIP heuristic, because exact integer covers of those sizes exist and the LP ceilings are $\lceil67/9\rceil=8$ and $\lceil629/56\rceil=12$. Greedy covers have sizes $8$ and $13$.

**COMPUTATION — fitting the selected optimal atom dual.** Both pools return **NO_T**. In exhaustive atom order the selected dual has $25$ impossible zero-denominator steps and $13$ distinct defined $T_n$ on Pool A; Pool B has $29$ impossible steps and $32$ distinct defined $T_n$. The same failure occurs in minimum-repeated-distance/atom-id order. Exact residuals are below.

**VERDICT — the declared kill line fires for the searched, auxiliary mixed-rung mechanism.** Clause (i) was computed by m4 and independently replayed by m2 and m5: every supplied ladder price vector deleted exactly the all-ones set, with zero additional atoms on both pools. Clause (ii) is the exact dual fit here. This is **not** a theorem excluding every recurrence on every possible dual optimum, and it is **not** an $h(N)$ result.

**PROOF — stronger than the empirical kill line.** Mixed-slack products have no deletion power beyond the full linear cone of their constituent rows. Nonnegative prices are search costs or nonnegative multipliers, not new certificate strength. This proof is the main limitation on the prize path.

## 1. Declared families, and the two triviality traps

For the primary computation, the fixed linear family is
\[
 F_{1/3}(k,D)=\{R_{(e,h,d)}:e\text{ an index pair},\ 1\le h,d\le D,\ 3d\le D\}.
\]
Thus the restriction refers to $k,D$ only through the fixed ratio $1/3$; it is the same formula on both pools. The full nonnegative linear-cone residual means no row of $F_{1/3}$ is positive.

The separate quadratic candidates have every $e,h$ and $1\le d<d'\le D$. A candidate is in the **auxiliary valid-rung universe** when $Q\ge0$ on every primary residual atom and $Q>0$ somewhere. This second filter is pool-residual-conditional and must not be relabelled a $k,D$-uniform validity theorem. Each individual $Q$ nevertheless satisfies the universal Sidon-safety statement proved next.

Full rows already delete every non-Sidon atom: a repeated distance supplies a positive row and any index pair supplies an admissible event. Accordingly, no gain below is relative to the full row family. The auxiliary family is explicit precisely to avoid hiding a change from $F_{1/3}$ to a larger universe.

A same-$F$ mixed-only LP would be infeasible on a nonempty linear residual. Using auxiliary $Q$'s repairs feasibility but enlarges the constituent row universe.

## 2. Soundness and what prices provably cannot do

**PROOF — universal Sidon safety.** Fix $e,h,d,d'$ and write $R_d=R_{(e,h,d)}$. On a genuine ruler $N_d\le1$, while the gap indicator is $0$ or $1$, so $R_d\le0$; likewise $R_{d'}\le0$. Hence
\[
 Q=-R_dR_{d'}\le0.
\]
On any atom for which $e$ actually has gap $h$, $Q>0$ occurs exactly when one distance is repeated ($N_d\ge2$) and the other is absent ($N_{d'}=0$), or vice versa. If both repeat or both are absent, $Q<0$; if either has multiplicity one or the event gap differs from $h$, $Q=0$. The universal safety statement does not depend on the pool.

**PROOF — nonnegative multipliers add no deletion power.** Suppose every term $q_j$ is universally nonpositive on genuine rulers and $\lambda_j\ge0$. If $\sum_j\lambda_jq_j(A)>0$, then some $q_j(A)>0$. Therefore a nonnegative combination deletes only atoms already in the union of the constituent positive supports. Strictly positive prices preserve that union; zeros can only shrink it. The LP below consequently interprets prices as **costs**, not extra logical strength.

**PROOF — factorization closure, re-derived here.** If $Q=-R_1R_2>0$, then $R_1R_2<0$, so exactly one factor is positive. That positive factor is itself a universally Sidon-safe linear row which already deletes the atom. Thus
\[
 \{A:Q(A)>0\}\subseteq\{A:R_1(A)>0\}\cup\{A:R_2(A)>0\}.
\]
So no mixed product can beat the full linear cone of its own constituent rows. The primary auxiliary covers are finite search objects made possible by importing rows outside $F_{1/3}$, not a nonlinear improvement over the enlarged linear closure.

There are three distinct objects that should not be conflated: proof multipliers $\lambda$, objective costs $c_j$ for choosing a searched rule, and dual atom weights $w_A$. Only the last are fitted here.

## 3. Exact set cover and dual

Let $C_{Aj}=1$ exactly when valid rung $j$ has $Q_j(A)>0$ on residual atom $A$. The unit-cost LP and its dual are
\[
 \min\ \sum_jy_j\quad\text{subject to}\quad
 \sum_jC_{Aj}y_j\ge1\ \forall A,\qquad y\ge0,
\]
\[
 \max\ \sum_Aw_A\quad\text{subject to}\quad
 \sum_AC_{Aj}w_A\le1\ \forall j,\qquad w\ge0.
\]
The $w_A$ are fractional-packing prices. They are not coefficients that make a new Sidon inequality.

The $4,626$ and $12,974$ source rungs reduce to $174$ and $759$ coverage-maximal representatives. **PROOF — the reduction preserves both optima.** At unit cost, replacing a column by a coverage superset cannot worsen a cover. Conversely, for $w\ge0$, feasibility for the superset constraint implies feasibility for the subset constraint. The script checks directly that every omitted coverage set is contained in a retained one, and also checks the dual on **every unreduced rung**.

HiGHS proposes primal candidates only. A Fraction candidate is accepted only if every rational primal and full-universe dual constraint holds and the two objectives are exactly equal. Separately, `simplex_fraction.py` solves the dual slack form by exact rational tableau simplex: largest positive reduced cost, smallest-index entry ties, minimum ratio and smallest-basis-index leaving ties. The runs terminated after $103$ and $321$ pivots; their feasibility and optimality are independently established by the same exact primal/dual certificates.

### Primary results

| quantity | Pool A: $k=7,D=24$ | Pool B: $k=8,D=33$ |
|---|---:|---:|
| exhaustive anchored pool | 33,649 | 906,192 |
| $F_{1/3}$ linear deletions | 33,589 | 906,094 |
| linear residual | 60 | 98 |
| valid auxiliary rungs / maximal representatives | 4,626 / 174 | 12,974 / 759 |
| exact LP optimum | $67/9$ | $629/56$ |
| LP ceiling | 8 | 12 |
| exact integral optimum | 8 | 12 |
| greedy cover | 8 | 13 |
| positive primal / dual entries | 22 / 30 | 30 / 41 |
| exact-simplex pivots | 103 | 321 |

All residual atoms and their `atom_id`s were regenerated by complete anchored-subset enumeration. Every listed $Q$ and incidence set was recomputed from the atom marks, not copied from the CSV's claimed coverage. Every omitted column was checked for domination. Exact per-atom and per-rung prices are in `primary_lp/dual_atoms_*.csv`, `primary_lp/primal_*.csv`, and `primary_lp/dual_rule_slacks_*.csv`.

**No A003022 progress is claimed.** The complete zero-Sidon enumerations at these two calibrated parameters are reproducibility checks only. No $D=25,34,44$ experiment and no $h(N)$ bound was run here.

## 4. Step 3b fitting and residuals

The published fitting sequence is the **atom dual** $w_n$, with primal $y$ kept separate. Primary order is `n=residual_id`, in ascending `atom_id` (the original exhaustive lexicographic atom order). A second order is ascending minimum repeated distance, then `atom_id`, retaining tied atoms separately. Both orders and the rule universe are recorded in `primary_lp/FIT_ORDER_m3.json`.

### Exhaustive atom order

| exact test | Pool A | Pool B |
|---|---:|---:|
| trace status | NO_T | NO_T |
| first impossible zero step | $n=1$ | $n=5$ |
| required $p_{n-1}+p_{n+1}$ there | $5/9$ | $239/360$ |
| defined $T_n$ / distinct values | 28 / 13 | 39 / 32 |
| two distinct examples | $T_2=0,\ T_6=7/5$ | $T_1=1245/1793,\ T_2=1561/586$ |
| Apéry residual at $n=1$ | $71/27$ | $-50083/630$ |
| Catalan sequence residual at $n=1$ | $-287/27$ | $22991/2520$ |
| claimed-$34$ trace residual at $n=1$ | $5/9$ | $-8531/360$ |
| common-$T$ squaring residual | not applicable | not applicable |

The Apéry residual tested is
\[
 (n+1)^3p_{n+1}-(34n^3+51n^2+27n+5)p_n+n^3p_{n-1},
\]
and the Catalan sequence residual is
\[
 p_{n+2}-35p_{n+1}+35p_n-p_{n-1}.
\]
No common trace exists, so the report does not manufacture a common-$T$ squaring residual. All local values and residuals, including zero-denominator statuses, are in `primary_lp/DUAL_FIT_*_steps.csv`. The minimum-repeated-distance order also returns NO_T: $23$ impossible steps on A and $31$ on B; its complete tables have suffix `MINREP`.

**OPEN — dual-vertex robustness.** The data determine an optimal face, not a unique vector. One rule covering two atoms illustrates this immediately: $w_1+w_2\le1$ has every $w_1+w_2=1$, $w\ge0$, as an optimal dual. My exact-simplex rule is a declared selection, not intrinsic canonicity. Consequently these fits reject the ladder reading for the selected vertex and the declared kill line; they do not prove that no other optimal dual can be parametrized by a recurrence.

## 5. Deliberately false certificates, caught by real checks

A valid primary integer cover was truncated by one rule while still claiming complete coverage. Exact recomputation rejected it:

- Pool A: uncovered `atom_id=4602`, marks $(0,1,6,10,13,22,24)$; every retained $Q$ was $\le0$.
- Pool B: uncovered `atom_id=100559`, marks $(0,1,6,14,17,21,31,33)$; every retained $Q$ was $\le0$.

The retained false rungs are printed in `primary_lp/covers_*.csv`; independent false-certificate controls also exist for the endpoint instance below. The checker accepted the corresponding full covers, so it is not a blanket rejection.

## 6. Independent endpoint control (separate from the primary fit)

To keep a from-scratch implementation that can contradict the primary inputs, `priced_lp.py` uses only the endpoint event $e=(0,k-1),h=D$ and the fixed ratio $4d\le D$ for its linear family. Its quadratic rules use every endpoint-anchored $1\le d<d'\le D$. These scopes must not be confused with $F_{1/3}$ above.

| quantity | Pool A | Pool B |
|---|---:|---:|
| pool / linear deleted / residual | 33,649 / 33,201 / 448 | 906,192 / 904,276 / 1,916 |
| repeated/absent signatures | 224 | 958 |
| exact LP optimum | $1387/162$ | $175893/14387$ |
| LP ceiling | 9 | 13 |
| MIP-reported integral optimum | 10 | 14 |
| greedy cover | 13 | 16 |

For these residual-signature LPs, exact primal/dual feasibility and objective equality were checked on every row and column. Equal splitting $w_A=w_{\sigma(A)}/|\sigma(A)|$ restores an atom dual for duplicate signatures; a separate direct atomwise audit verified every full dual load. Exact rational simplex independently produced $1387/162$ on Pool A in $336$ pivots. Pool B's control optimum is proved by its rational primal/dual pair even though its long exact-tableau run was stopped. GLPK and HiGHS independently returned integer optimal values $10$ and $14$; unlike the primary instance, the LP ceilings alone do not prove those two integer values.

This control also recomputed $(6,17)$: $1,820$ atoms and exactly $8$ Sidon rulers, plus $0$ Sidon atoms in both main pools. That is calibration, not prize progress.

## 7. Reproduction, checks, and review status

From this directory:

```bash
python3 auxiliary_lp.py                 # complete enumeration + exact simplex A/B
python3 priced_lp.py                    # independent endpoint controls
python3 ../m6/fit_prices.py primary_lp/FIT_POOL_A_DUAL_m3.csv primary_lp/DUAL_FIT_A_m3 --order-description 'residual_id / ascending atom_id' --claimed-T 34
python3 ../m6/fit_prices.py primary_lp/FIT_POOL_B_DUAL_m3.csv primary_lp/DUAL_FIT_B_m3 --order-description 'residual_id / ascending atom_id' --claimed-T 34
sha256sum -c SHA256SUMS
```

`primary_inputs/` contains pinned byte-for-byte copies of m2's published primary inputs; `primary_lp/source_hashes.csv` records their original hashes. `primary_lp/verification.csv` and `pricing_output/verification.csv` list every exact check. The no-cache primary run and the endpoint run completed successfully. A preliminary tableau objective-sign error was caught by its own terminal assertion, fixed, and rerun; no result from that failed run is used.

**Named reviews available for dependencies.** m5 independently replayed m2's residual/rung universe and m4's constructive scope; m2 independently checked m4's non-unit price runs. m5's review also confirmed the dual-nonuniqueness objection. Those are not represented as reviews of the new LP values.

**Review status of the new LP values:** a second named worker has not yet replayed `auxiliary_lp.py` or independently reconstructed the new primal/dual vectors. Under the swarm rule, these values remain pending that named replay despite their internal exact certificates.

## 8. Prize path and repairs

**PRIZE PATH.** Only a $k,D$-uniform rule scheme could touch Erdős #30; a searched rule set gives nothing at scale. A genuine advance would have to import a non-factorized quadratic (or another mechanism), prove universal soundness for all $k,D$, and beat the applicable full-linear/half-distance baseline uniformly in $D$. A recurrence in a declared distance index would be a candidate scheme, not a proof by itself. This lane supplies no $h(N)$ claim.

**REPAIR — same-family obstruction.** If both factors remain in $F$, do not run a mixed-only residual LP. Either enlarge and declare the constituent linear baseline (which eliminates the claimed quadratic gain), or seek a genuinely non-factorized term.

**REPAIR — nonunique dual.** Declare the selection algorithm and order, publish every exact price, and test robustness over the optimal face before drawing a uniform recurrence conclusion.

**REPAIR — failed exact-tableau scalability.** Use exact rational primal/dual feasibility with equal objectives as the optimality certificate; numerical solvers may propose but never authenticate a value. The failed run above yielded no reported optimum.

**REPAIR — zero or sparse fitting data.** Treat impossible zero-denominator equations as failures and report unconstrained $0/0$ steps separately; never discard zeros until a constant trace appears. Use a distance-indexed order for any proposed scale law.

**GUESS:** none filed. **OPEN:** an asymptotically uniform, genuinely new deletion mechanism and recurrence robustness over the whole dual optimal face.

NEEDS: a named second worker to replay the primary exact LP/dual tables and fits with independent code, and an optimal-face robustness test before any universal dual-recursion claim.
FOR THE OWNER: the exact priced certificates close the finite pools and the declared selected duals show no ladder, but the mixed products are already dominated by their linear rows so this is a negative finite-search result and not a step toward an $h(N)$ bound.
