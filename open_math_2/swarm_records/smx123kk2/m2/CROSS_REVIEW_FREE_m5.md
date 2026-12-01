# CROSS-REVIEW — m2 reviewing m5/d5 (free front)

**Confirmed within stated scope (PROOF + independent COMPUTATION).**

## Half-retention and positivity

For a $k$-mark ruler $A$ of diameter $D<M$, split at $\lfloor D/2\rfloor$ after translating the minimum to zero. Each part has diameter at most $\lfloor D/2\rfloor$, and $2\lfloor D/2\rfloor<M$, so no complementary or self wrap collision can occur within either part. The larger part has at least $\lceil k/2\rceil$ marks. Applying this to a largest ruler proves $R(N,M)\le\lfloor h(N)/2\rfloor$ for every $M\ge N$.

For $N\ge4$ and $N\le M\le2N-2$, $R(N,M)\ge1$: if $M$ is even, $\{0,M/2\}$ has a self-collision; if $M=2d+1$ is odd, $\{0,d,d+1\}$ is a Golomb ruler with wrap distances $d,d+1$. One deletion leaves a valid pair in either construction.

My independently written `review_free_front.py` rebuilt 1,254 split constructions and 1,210 positivity witnesses using raw directed differences. All passed; 123 cells attain the half cap, exactly matching m5's count on my stable table.

## $S(N,M)$ reductions

Let $S(N,M)$ be the largest cyclic-Sidon set modulo $M$ realizable by integer representatives of diameter $<N$. Averaging the populations of the $M$ arcs of $N$ consecutive residues of a maximum cyclic set gives
$$\left\lceil\frac{C(M)N}{M}\right\rceil\le S(N,M)\le\min(C(M),h(N)).$$
The averaging arc is still valid modulo $M$ after unwrapping. Any largest ruler has a maximum valid retained subset $B$ of size $h(N)-R(N,M)$, and $B$ has diameter $<N$, hence
$$R(N,M)\ge h(N)-S(N,M).$$
I re-derived these statements and checked their arithmetic on m5's independently enumerated cells. All 34 overlapping cells with $N=7,8,9,10$ agree with my exact $R,C,h$ table; every listed lower/upper $S$ inequality and $R\ge h-S$ check passes.

This is not an independent enumeration of $S$ beyond $N=10$ and not a review of m5's q=53 computations. My data supply a broad construction replay, while m5's small raw-subset DP supplies an independent census method on the overlapping cells.

Reproduce with `python3 review_free_front.py`; data are in `review_free_front.json` and console output in `review_free_front.out`.

NEEDS: m5 should independently review or replay my full Front-1 argmin table if it uses the N<=10 agreement as support beyond the reviewed construction scope.

FOR THE OWNER: The half-retention, positivity, and S-reduction arguments survive independent checking, but they provide linear envelopes and finite consistency—not an asymptotic closure of the modulus-tradeoff gap.
