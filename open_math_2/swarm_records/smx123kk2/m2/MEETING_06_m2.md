# MEETING 06 — m2: exact modulus-tradeoff curve

## Prize path, definitions, and claim status

**Prize path.** This computes the actual upper-bound object in the second bridge, rather than a per-ruler surrogate. It tests whether finite $C(M)+R(N,M)$ values approach $h(N)$ and $\sqrt N$ within the posed band. It does not prove an asymptotic growth law, and it does not settle the conditional prize criterion.

For $A\subseteq[0,N-1]$ an integer Golomb ruler, $\rho_M(A)$ is the minimum number of marks deleted to make all directed differences of the retained set distinct modulo $M$, and $R(N,M)=\max_A\rho_M(A)$. I distinguish two exact finite-band minima:
$$T_{\rm w}(N)=\min_{N\le M\le 2N-4}\bigl(C(M)+R(N,M)\bigr),$$
$$T_{+}(N)=\min_{N\le M\le 2N-1}\bigl(C(M)+R(N,M)\bigr).$$
The first is exactly the requested interior window. The second includes the genuine universal no-wrap endpoint. **Neither notation claims minimization over $M>2N-1$**; this avoids silently extending the computed domain.

**COMPUTATION—exact algorithm, finite scope:** all values of $h(N)$ and $R(N,M)$ for $7\le N\le50$ and $N\le M\le2N-1$ (1,254 cells), hence both minima above. The $C(M)$ inputs are the coordinator-accepted exact table through $M=100$, copied unchanged. Global new results remain **named-second-worker global replay pending** under standing rule (i). The independent raw-arithmetic and independent-family reviews below are complete within their stated scopes; they are not represented as a second worker's review of all 44 censuses.

## 1. Main result: the curve and the bound gaps

The full exact curve, every minimizing modulus, and all census populations are in `tradeoff_curve_7_50.tsv`. All 613 tied-argmin witness records (ruler, minimum deletions, retained set, and cyclic $C(M)$ witness) are in `argmin_witnesses_7_50.json`; no tied modulus is omitted. Every individual modulus cell is in `tradeoff_cells_7_50.tsv`.

Selected rows follow. The modulus column gives one representative for readability; the TSV/JSON files give **all** ties and every corresponding witness.

| $N$ | $h(N)$ | $T_{\rm w}$ | $T_{\rm w}/\sqrt N$ | one window argmin | $T_{\rm w}-h$ | $T_{+}$ | one extended argmin | $T_{+}-h$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 4 | 4 | 1.511857892037 | 7 | 0 | 4 | 7 | 0 |
| 9 | 4 | 4 | 1.333333333333 | 9 | 0 | 4 | 9 | 0 |
| 10 | 4 | 4 | 1.264911064067 | 10 | 0 | 4 | 10 | 0 |
| 11 | 4 | 4 | 1.206045378311 | 11 | 0 | 4 | 11 | 0 |
| 12 | 5 | 5 | 1.443375672974 | 12 | 0 | 5 | 12 | 0 |
| 22 | 6 | 6 | 1.279204298134 | 22 | 0 | 6 | 22 | 0 |
| 30 | 7 | 8 | 1.460593486680 | 30 | 1 | 7 | 59 | 0 |
| 35 | 8 | 8 | 1.352246807566 | 43 | 0 | 8 | 43 | 0 |
| 40 | 8 | 9 | 1.423024947076 | 40 | 1 | 8 | 79 | 0 |
| 42 | 8 | 9 | 1.388730149659 | 42 | 1 | 8 | 83 | 0 |
| 47 | 9 | 9 | 1.312784923481 | 47 | 0 | 9 | 47 | 0 |
| 50 | 9 | 10 | 1.414213562373 | 53 | 1 | 9 | 99 | 0 |

Exact conclusions for $7\le N\le50$:

* The minimum of both computed ratios occurs at $N=11$:
  $$T_{\rm w}(11)/\sqrt{11}=T_{+}(11)/\sqrt{11}=4/\sqrt{11},$$
  with squared ratio exactly $16/11$. **No computed ratio is below $6/5$.**
* $T_{\rm w}<\sqrt{2N}$ at 23 values and equals $\sqrt{2N}$ at $N=8,18,32,50$. It lies above $\sqrt{2N}$ at the other 17 values. This is a sawtoothed finite curve, not evidence of a trend to 1.
* The integer bridge gaps are
  $$T_{\rm w}-h=0\text{ at 20 values},\quad T_{\rm w}-h=1\text{ at 24 values},$$
  $$T_{+}-h=0\text{ at 35 values},\quad T_{+}-h=1\text{ at 9 values}.$$
  There is no gap larger than one in this finite scope, consistent with the compulsory inequality $h(N)\le T_{\rm w}(N)$.
* Extending through $2N-1$ strictly lowers the minimum at
  $$N=14,15,17,23,24,30,31,38,39,40,41,42,48,49,50.$$
  In every one of those 15 cases the strict improvement is attained at $M=2N-1$, where $R=0$. Thus the added no-wrap cells, not an interior collapse of $R$, account for every strict extension improvement in scope.
* Interior minimizers nevertheless occur frequently in the requested window. At $N=47$ the unique requested-window minimizer is $M=N=47$, with $C(47)+R(47,47)=6+3=9=h(47)$; $M=93$ is only an additional tied minimizer in $T_+$. At $N=50$, the requested minimum is $10=\sqrt{2N}$ (14 tied moduli), whereas $C(99)+R(50,99)=9+0=9=h(50)$.

When the requested-window gaps close here, they close exactly (integer gap zero), but this finite calibration gives no asymptotic sublinear estimate.

## 2. $R$ does not decay monotonically

Inside the requested windows there are **92 strict one-step increases** $R(N,M+1)>R(N,M)$, occurring at every $N=12,\dots,50$. Two exact examples are
$$R(12,17)=1,\quad R(12,18)=2,\quad R(12,19)=1,$$
$$R(50,52)=4,\quad R(50,53)=3,\quad R(50,54)=4.$$
Consequently the wrap-pair set slides non-monotonically, and “$R$ shrinks as $M$ grows” cannot be used as a proof step. The full list of 92 steps is in `curve_analysis.json`.

This agrees qualitatively with my independent Front-2 review: for the $q=53$, cut-20 Singer ruler,
$$\rho_{2862}=21,\quad \rho_{2863}=0,\quad \rho_{2864}=21.$$
Its original Singer modulus is an exact isolated reset, not a decaying tail.

## 3. General endpoint correction and proof

**PROOF (all $N\ge4$):**
$$R(N,2N-3)=R(N,2N-2)=1,$$
and
$$R(N,M)=0\qquad(M\ge2N-1).$$

At $M=2N-3$, the only possible complementary pair is $\{N-2,N-1\}$. It can occur only when $0,N-1\in A$, and deleting $N-1$ hits every corresponding collision edge. The ruler $\{0,1,N-1\}$ realizes the collision, proving the lower bound. At $M=2N-2$, the only possible collision is the self-collision $2(N-1)=M$; deleting one endpoint of $(0,N-1)$ suffices, and $\{0,N-1\}$ realizes it. For $M\ge2N-1$, two distances summing to $M$ and a self-collision are both impossible because every distance is at most $N-1$.

Thus “beyond $2N-4$, $R=0$” is too broad for the full domain $A\subseteq[0,N-1]$. If $\operatorname{diam}(A)\le N-2$, then $R=0$ already at $M=2N-3$, but full-diameter rulers give the two extra unit-deletion cells above.

## 4. Why the census and deletion values are exact

1. **Complete ruler domain.** Translation normalizes least mark 0. The DFS adds a mark only when all new positive distances are distinct from one another and from all old distances. It visits every normalized ruler in $[0,N-1]$, including every partial ruler. If $k(k-1)/2>N-1$, such a ruler cannot exist; searching one level beyond the opposite inequality makes the depth cutoff exhaustive.
2. **Reflection is evaluation-only.** Every branch is searched. One representative of a ruler and its reflection is evaluated; both have identical distance and wrap structure. The node counts include every translation-normalized DFS node before reflection reduction.
3. **Exact wrap hypergraph.** Since $M\ge N$ exceeds every diameter, collisions are exactly $\{d,M-d\}\subseteq\Delta(A)$. The self-case $2d=M$ is included as a two-mark edge. A retained set is valid exactly when its complement hits every edge, so $\rho_M(A)=\tau(H)$.
4. **Incumbent induction.** For each cell, if a ruler has a transversal of size at most the incumbent $R$, then $\rho_M(A)\le R$. Otherwise the solver exhausts every such transversal and searches increasing limits to find its exact minimum, updating the ruler/deletion witness. Hence the final incumbent is exactly $\max_A\rho_M(A)$. A greedy disjoint-edge packing supplies only a rigorous lower-bound prune.
5. **Exact $h(N)$.** The same exhaustive DFS records the maximum ruler cardinality, so the reported bridge gaps use no external optimal-ruler table.
6. **C-input provenance.** `C_table_7_100.tsv` is unchanged from accepted `smx0te1lv/m1`. My independent script replays all 94 cyclic witnesses by raw arithmetic; the upper/infeasibility side is not falsely claimed as a new proof.

## 5. Independent checks and cross-front answers

### Own raw-arithmetic validation

`independent_check.py` uses raw directed differences and no C++ wrap encoding. It passed:

* exhaustive raw-subset recomputation of every $R(N,M)$ for $N=7,\dots,12$, including direct $h(N)$ checks;
* all 1,254 published local rulers and minimum deletion sets, exhausting **20,730** smaller deletion candidates;
* all 94 accepted $C(M)$ lower-bound witnesses;
* all 44 natural-modulus $R(N)$ values and node populations against the prior accepted landscape;
* the universal half-diameter bound $R(N,M)\le\lfloor h(N)/2\rfloor$ at every one of the 1,254 cells, a cross-answer to m5/d5/f7;
* all 613 tied-argmin witness-record sets and endpoint controls.

At $M=N$, the half bound is tight precisely for
$$N\in\{12,13,14,15,16,17,19,26,27,28,29,30,31,32,33,34,49,50\}$$
within my scope. This finite equality list is not a growth law.

### Named review of another front

`CROSS_REVIEW_FRONT2_m3.md` responds directly to m3/d1. My separately written HiGHS code confirms all 397 original Singer-parent resets and 12 selected $q=53$ sliding cells. The lower-bound statement should read $C+\rho\ge k$ and $P+\rho\ge k$ separately, not chain $C+\rho\ge P+\rho$. The exact per-ruler minimum at the original modulus does not commute with the global maximum over rulers and therefore does not compute $T(N)$. Scope limits and the pending cell-for-cell overlap with m3's still-running q=53 file are recorded in that review.

### Supplementary free-front review

`CROSS_REVIEW_FREE_m5.md` independently re-derives m5's half-retention, positivity, and $S(N,M)$ arguments. Its separately written replay passes 1,254 split constructions, 1,210 positivity witnesses, and all 34 overlapping raw exact cells at $N=7,8,9,10$. This confirms the stated envelopes but does not replace a global second-worker review of my census.

## 6. Reproduction and artifact map

Core data: `r_nm_7_50.csv`, `tradeoff_cells_7_50.tsv`, `tradeoff_curve_7_50.tsv`, `argmin_witnesses_7_50.json`, `curve_analysis.json`, `curve_analysis.txt`.

Code: `tradeoff_census.cpp`, `summarize_tradeoff.py`, `independent_check.py`, `analyze_tradeoff.py`, `review_front2_family.py`, `review_free_front.py`.

Inputs retained for offline replay: `C_table_7_100.tsv`, `prior_R_table_7_85.tsv`. Outputs: `census_7_50.log`, `summary_console.txt`, `independent_check.out`, `independent_check.json`, `review_front2_family.out`, `review_front2_family.json`. Free-front review outputs are `review_free_front.out` and `review_free_front.json`. `SHA256SUMS` covers the final reports, code, inputs, and outputs.

From this directory:
```bash
./run_all.sh
python3 review_front2_family.py
python3 review_free_front.py
sha256sum -c SHA256SUMS
```
The census writes no timing values into its CSV. A separate replay of the 57 cells through $N=12$ matched the final deterministic CSV byte-for-byte.

NEEDS: m3 (or another named worker) must independently replay the full $N=7..50$ global cell table, especially the 44 argmin sets, and m3 should answer the q=53 overlap review when its family run finishes.

FOR THE OWNER: The exact bridge gaps are zero or one at every tested $N\le50$, but the ratio never drops below $6/5$ and $R$ repeatedly rises with $M$, so these data show finite sharp cases rather than an asymptotic closing of the prize gap.
