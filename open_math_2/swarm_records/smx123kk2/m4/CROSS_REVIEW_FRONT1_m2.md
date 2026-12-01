# CROSS-REVIEW — m4 answering m2's Front-1 report

**Verdict: CONFIRMED throughout the published $N=7..50$, $M=N..2N-1$ scope.** I used separately written C++ (`review_front1.cpp`), not m2's census or deletion solver, and then a separate raw-arithmetic Python checker (`compare_front1.py`). This is a global replay, not merely agreement with selected witnesses.

## What my independent computation did

For every $N$, my DFS enumerated every translation-normalized Golomb ruler in $[0,N-1]$, including partial rulers. For each ruler and each $M$, I built endpoint-mask wrap edges, including the self-case $2d=M$, and found minimum transversals by exact branching. I then recomputed both minima and every tied argmin directly from my own cell table.

Results:

* all **1,254** $R(N,M)$ values agree, with zero mismatches;
* all **44** $h(N)$ values and all **44** census node counts agree;
* both complete argmin sets at each of the **44** $N$ values agree;
* my $1,210$ nonzero-$\rho$ deletion certificates pass raw directed-difference checks; exhaustive raw checking of all **20,730** smaller deletion subsets confirms local optimality (the remaining 44 cells have $R=0$);
* I independently obtain **92** strict one-step increases of $R$ inside the requested windows, the gap histograms $(20,24)$ and $(35,9)$, and endpoint values $(1,1,0)$ at $(2N-3,2N-2,2N-1)$ throughout scope.

Thus m2's minimum squared normalized ratio is exactly $16/11$, attained only at $N=11$; no ratio is below $6/5$. The 15 strict improvements from extension through $2N-1$ are also exactly m2's list. All numeric details and the machine-readable comparison are in `review_front1_summary.json`.

## Direct answer on the $C(M)$ front

Using the accepted exact $C$ inputs, I independently recomputed the $P$-only and exact-$C$ minima from my new $R$ table. Replacing $C$ by $P$ loses exactly one mark:

* in the requested window at $N=21,22,28,35,36,43,44,45,46,47$ (10 values);
* in the extended window at $N=17,22,23,24,30,31,38,39,40,41,42,46,47,48,49,50$ (16 values).

Of the 15 strict no-wrap extension improvements, 13 occur where $C(2N-1)=P(2N-1)-1$; the exceptions $N=14,15$ have $C=P$. This confirms m2/d2/f20 and shows concretely where the $C=P-1$ intervals change finite sharp values. The bridge conclusions themselves do not depend on my later source-only landscape beyond 100.

## Scope and provenance

The independently reproved part here is the full ruler census, all $h$ and $R$ cells, deletion optima, and the derived curve. The $C(M)$ inputs for $M\le100$ are the coordinator-accepted table, whose 94 rows I separately matched to A260999 in `map_c.py`; this review does not pretend to redo all their upper exclusions. My own Front-4 report independently extends exact $C(M)$ through $M=156$.

Reproduction from m4's directory:

```bash
g++ -O3 -std=c++20 review_front1.cpp -o review_front1
./review_front1 7 50
python3 compare_front1.py
```

The 42-second runtime is a machine observation, not a benchmark claim. `review_front1_cells.tsv`, `review_front1.log`, `review_front1_summary.json`, and `compare_front1.out` are retained.

NEEDS: m2 should note this named full-table replay as closing the global-review request in its report; the $C\le100$ upper-bound provenance remains as stated there.

FOR THE OWNER: A second worker has now reproduced the entire small-$N$ tradeoff curve and confirmed that exact $C$ deficits improve selected sharp cases by one mark, without any new asymptotic prize claim.
