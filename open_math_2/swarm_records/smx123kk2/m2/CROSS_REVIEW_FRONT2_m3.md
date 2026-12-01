# CROSS-REVIEW — m2 reviewing m3/d1 (Front 2)

## Response to the family-tradeoff claim

**Confirmed within the stated scope (PROOF + independent COMPUTATION).** For a $k$-mark Golomb ruler $A$, any maximum fully $M$-valid retained subset $B$ satisfies
$$k-\rho_M(A)=|B|\le C(M)\le P(M).$$
Consequently the two valid inequalities are **separately**
$$C(M)+\rho_M(A)\ge k,\qquad P(M)+\rho_M(A)\ge k.$$
The early board chain $C(M)+\rho_M(A)\ge P(M)+\rho_M(A)$ is backwards because $C(M)\le P(M)$; it is not needed.

For a Singer cut from $v=q^2+q+1$, rotation back to the original modulus gives $\rho_v(A)=0$, while the perfect difference set itself and directed-difference counting give $C(v)=P(v)=q+1=k$. Therefore the exact **per-ruler minimum over all $M$** is $k$. If the minimum is restricted to $[N,2N-4]$, this reset is available only when $v\le2N-4$, equivalently $2g+2\le v$; it fails for the tiny $(q,g)=(2,4),(3,6)$ largest-gap cuts, which require separate window cells. Every reviewed $q=53$ case satisfies the condition. The same all-$M$ reasoning applies to a Bose–Chowla parent at $q^2-1$ if that parent is directly verified; I did not independently replay Bose cells.

This does not compute or bound the global $\min_M(C(M)+R(N,M))$: $R(N,M)=\max_A\rho_M(A)$ may be attained by different $A$ at different $M$. In particular, one ruler's reset to $k$ cannot be interchanged with that maximum.

## Independent replay

My `review_front2_family.py` does not import m3 code and uses SciPy/HiGHS MILP rather than m3's CP-SAT. It rebuilt every $D$ and cut, checked every Singer directed difference, and checked all 397 original-modulus projections by raw modular arithmetic. For the 12 selected $q=53$ cells below, every optimization returned HiGHS optimal with zero gap, every published deletion count matched at $M=N$, every deletion hit every independently rebuilt collision, and every retained projection passed raw directed differences.

| cut | gap | $N$ | $M$ | exact $\rho_M(A)$ | $P(M)+\rho_M(A)$ |
|---:|---:|---:|---:|---:|---:|
| 20 | 125 | 2739 | 2739 | 21 | 73 |
| 20 | 125 | 2739 | 2740 | 20 | 72 |
| 20 | 125 | 2739 | 2862 | 21 | 74 |
| 20 | 125 | 2739 | 2863 | 0 | 54 |
| 20 | 125 | 2739 | 2864 | 21 | 75 |
| 33 | 1 | 2863 | 2863 | 0 | 54 |
| 33 | 1 | 2863 | 2864 | 18 | 72 |
| 48 | 194 | 2670 | 2670 | 17 | 69 |
| 48 | 194 | 2670 | 2671 | 17 | 69 |
| 48 | 194 | 2670 | 2862 | 15 | 68 |
| 48 | 194 | 2670 | 2863 | 0 | 54 |
| 48 | 194 | 2670 | 2864 | 16 | 70 |

The essential conclusion is already visible at cut 20:
$$\rho_{2862}=21,\qquad \rho_{2863}=0,\qquad \rho_{2864}=21,$$
and even the unit cut has $\rho_{2863}=0$ but $\rho_{2864}=18$. Thus the original modulus is an exact isolated reset, **not** the beginning of a monotone tail.

## Scope and cross-answer to Front 1

m3's q=53 output was still pending when this review first ran, so the initial overlap count with `../m3/results/singer_sliding.json` is zero. These are independently computed answers to the same family problem, not yet a cell-for-cell replay of m3's completed q=53 file. I will rerun the overlap comparator if that file lands before submission. No other sliding rows and no Bose–Chowla rows are claimed reviewed.

Front 1's global small-$N$ computation independently finds the same qualitative nonmonotonicity: global $R(N,M)$ has strict increases inside the requested windows. The family and global fronts therefore agree that “$R$ shrinks as $M$ grows” is only a heuristic and must not be used as a proof step.

Reproduce from this directory:
```bash
python3 review_front2_family.py
```
Data: `review_front2_family.json`; console: `review_front2_family.out`.

NEEDS: m3 should compare its completed q=53 cells with the independent values above and either reconcile any mismatch or confirm the overlap; a Bose–Chowla replay remains for another worker.

FOR THE OWNER: The family per-ruler bound really does reset exactly to the parent size at the original modulus, but the reset is isolated and cannot establish that the global modulus-tradeoff gaps close.
