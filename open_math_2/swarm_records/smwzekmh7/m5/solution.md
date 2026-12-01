# Compatible capacity: mixed local-capacity covers

**Scope.** All sets below are ordinary integer interval sets. Sidon means that all unordered pair sums, **including doubles**, are distinct. No cyclic-set assertion is used. The result is a seed-by-seed finite capacity certificate, not an asymptotic improvement of $h(N)$.

## 1. Exact rank-four reduction

Let $A$ be a Sidon seed in $W$, let $U$ be its individually legal candidates, and let $H$ be the hypergraph of inclusion-minimal forbidden subsets of $U$.

**PROOF.** If $A\cup S$ is not Sidon, choose two different unordered pairs with the same sum. Their endpoints, together with $A$, already exhibit the collision. At most four endpoints occur, so the set $T\subseteq S$ of new marks among those endpoints has $|T|\le4$, and $A\cup T$ is already non-Sidon. Also $T\ne\varnothing$, since $A$ is Sidon. Thus every inclusion-minimal forbidden addition set has size at most four. Consequently, a subset of $U$ is feasible exactly when it contains no edge of $H$.

Four is sharp: for $A=\{0,2\}$ and candidates $\{8,9,12,13\}$, every proper subset is feasible while $8+13=9+12$ forbids all four. Three is sharp: for $A=\{0,3\}$ and $\{1,7,8\}$, every pair is feasible while $0+8=1+7$ forbids the triple.

## 2. A mixed fractional local-capacity bound

For $C\subseteq U$, suppose an integer $\beta_C$ has been certified so that every feasible $S$ satisfies

$$|S\cap C|\le\beta_C.$$

Take nonnegative weights $y_C$ satisfying the covering conditions

$$\sum_{C\ni v}y_C\ge1\qquad(v\in U).$$

**PROOF (cover bound).** Every feasible $S$ obeys

$$|S|\le\sum_{v\in S}\sum_{C\ni v}y_C
 =\sum_C y_C|S\cap C|
 \le\sum_C\beta_Cy_C=:B.$$

Hence

$$\boxed{\operatorname{cap}(A,W)\le\lfloor B\rfloor.}$$

Minimizing $B$ over a chosen family of certified blocks is an LP. Its dual is $\max\sum_vz_v$ subject to $z_v\ge0$ and $\sum_{v\in C}z_v\le\beta_C$ for every block. Any dual vector gives a lower bound on every cover value; equal primal and dual values certify the LP optimum exactly.

Two block types need no local independence computation:

* a clique $C$ in the pair-conflict graph has $\beta_C=1$;
* a forbidden $r$-edge $C\in H$ has $\beta_C=r-1$, since a feasible set cannot contain all of $C$.

Singleton blocks with $\beta=1$ are always allowed.

**PROOF (uniform domination of full matching).** Let $M$ be any pairwise-disjoint collection of forbidden edges, including edges of sizes 2, 3, and 4. Use each $e\in M$ as a block with weight 1 and local bound $|e|-1$, and use every leftover vertex as a singleton block of weight 1. These blocks cover $U$ and their total cost is

$$\sum_{e\in M}(|e|-1)+|U|-\sum_{e\in M}|e|=|U|-|M|.$$

Thus the optimum mixed-cover bound is at least as strong as the packet's full-hypergraph matching bound $n-\nu$, not merely the pair matching bound. Any integral or fractional pair-clique cover is feasible too, so the mixed LP also dominates those bounds.

For a pair-clique **partition** into blocks of sizes $n_1,\dots,n_q$, there is also the counting bound

$$c_j\le [z^j]\prod_{i=1}^q(1+n_iz),$$

because a feasible set chooses at most one vertex from each block. In particular, capacity is at most $q$.

**Complexity qualification.** Every displayed cover is cheap to verify from $U$ and $H$. Finding an optimum cover over all cliques can be exponential in $|U|$ and includes clique-cover/fractional-colouring problems; no general polynomial-time claim is made. A greedy collection of certified blocks still gives a valid uniform bound.

### Why the naive fractional edge packing is not enough

For comparison, the usual fractional matching $y_e$ on forbidden edges, with $\sum_{e\ni v}y_e\le1$, gives $\operatorname{cap}\le n-\nu_f$. Since every edge has at least two vertices,

$$2\nu_f\le\sum_v\sum_{e\ni v}y_e\le n.$$

Thus its raw upper bound can never be below $n/2$. For $n=9$, its integer bound cannot be below 4, so this LP alone cannot certify either hard control's capacity 1 or 2. Whole-clique local constraints avoid this barrier.

## 3. Exact finite computations

The script `local_lp.py`, together with `certificates.py`, uses only the Python standard library, exact integer Sidon tests, and exact `Fraction` arithmetic. It needs no LP solver: it verifies all primal and (where stated) dual certificates directly.

Run:

```bash
python3 certificates.py
python3 local_lp.py
```

Both displayed independent-set searches and matching/clique dynamic programs are **COMPLETE** on the stated finite candidate sets.

### Hard controls

For hard $A=\{0,2,7,18,22,31\}$ in $[-10,41]$,

$$U=(-10,-1,8,21,28,30,32,39,41),$$

all $\binom92=36$ pairs conflict. One pair clique $C=U$, $\beta_C=1$, $y_C=1$ gives capacity at most 1. Every singleton in $U$ is feasible, so capacity is exactly 1. The matching bound is 5.

For hard $B=\{0,2,15,20,24,31\}$ in the same window,

$$U=(-10,-8,-6,3,14,21,32,34,41).$$

Exactly 35 pairs conflict; the sole compatible pair is $\{-6,34\}$. The two pair cliques $U\setminus\{-6\}$ and $\{-6\}$, each with weight 1, give capacity at most 2. The pair $\{-6,34\}$ is feasible, so capacity is exactly 2. The matching bound is again 5.

The output table is:

| instance | matching | integral clique cover | mixed cover | exact capacity |
|---|---:|---:|---:|---:|
| hard A | 5 | 1 | 1 | 1 |
| hard B | 5 | 2 | 2 | 2 |
| triple unit test | 2 | 3 | 2 | 2 |
| quadruple unit test | 3 | 4 | 3 | 3 |

### A higher-edge example where the mixed LP strictly improves all listed bounds

Take the actual interval seed and window

$$A=\{0,2\},\qquad W=[0,8],\qquad U=\{3,5,6,7,8\}.$$

The complete minimal obstructions are

$$\{3,5\},\quad\{3,6\},\quad\{5,7\},\quad\{5,8\},\quad\{6,8\},\quad\{3,7,8\}.$$

There are five pair obstructions and one triple. Full matching, integral pair-clique cover, the degree-sequence bound, and the exact-inertia spectral bound all give 3. Pair independence is 3, witnessed by $\{3,7,8\}$, but that triple is forbidden. Full capacity is 2, witnessed by $\{3,7\}$.

The mixed LP is strictly sharper. Assign

$$\begin{array}{c|ccccc}
C&\{3,5\}&\{3,6\}&\{5,7\}&\{6,8\}&\{3,7,8\}\\
\beta_C&1&1&1&1&2\\
y_C&1/3&1/3&2/3&2/3&1/3 .
\end{array}$$

Every vertex has total weight exactly 1, and the cost is

$$B=\frac13+\frac13+\frac23+\frac23+2\cdot\frac13=\frac83.$$

Therefore capacity is at most $\lfloor8/3\rfloor=2$, which is exact.

Moreover $8/3$ is the actual optimum over all pair cliques together with the triple, not just one feasible cover. In the order $(3,5,6,7,8)$, the dual vector

$$z=\left(\frac23,\frac13,\frac13,\frac23,\frac23\right)$$

has value $8/3$. Each of the five pair constraints has sum exactly 1, every singleton constraint holds, and the triple constraint has sum exactly 2. Weak duality proves that no allowed cover costs less than $8/3$. Both certificates are checked rationally in `local_lp.py`.

As a separate exact check using the adjacency-inertia implementation in `m8/spectral_capacity.py`, this pair graph has inertia $(n_+,n_0,n_-)=(2,1,2)$ and hence spectral bound $1+\min(2,2)=3$.

## 4. Exactly when the 2-shadow suffices

Let $G$ be the pair-conflict graph and $\alpha(G)$ its independence number. Then

$$\operatorname{cap}(A,W)=\alpha(H)\le\alpha(G).$$

**PROOF (exact criterion).** Higher obstructions do not reduce capacity if and only if at least one pair-independent set of size $\alpha(G)$ avoids every size-3/4 edge. This is simply the equality condition $\alpha(H)=\alpha(G)$, stated constructively.

A useful non-tautological sufficient certificate is: produce a pair-clique cover of cost $q$ and a fully feasible set of size $q$. Then $q\le\alpha(H)\le\alpha(G)\le q$, so both capacities equal $q$. The hard controls are examples. Merely having a slack clique bound does not prove that higher edges reduce capacity.

The seed $A=\{0,2\}$ in $[0,8]$ above shows strict higher-edge loss: $\alpha(G)=3$, while $\alpha(H)=2$; its unique maximum pair-independent triple is the forbidden $\{3,7,8\}$. The supplied triple and quadruple unit tests show the same phenomenon with empty pair shadows: pair bounds 3 and 4 become exact capacities 2 and 3 only after the higher edges are retained.

## 5. Uniform double-counting step, with all quantifiers

Fix an $N$-site interval $W$. Let $\mathcal R_s$ be all $s$-mark Sidon subsets of $W$, and put $M_s=|\mathcal R_s|$. For $0\le s<k$ and $t=k-s$,

$$\boxed{\sum_{A\in\mathcal R_s}c_t(A,W)=\binom{k}{s}M_k.}$$

**PROOF.** Every $R\in\mathcal R_k$ and every $s$-subset $A\subseteq R$ gives precisely one extension $S=R\setminus A$ counted by $c_t(A,W)$. Conversely, every counted extension gives one such pair $(R,A)$.

This gives three exact routes to exclude size $k$.

1. **Seed-uniform vanishing.** If, for one $s<k$,
   $$\operatorname{cap}(A,W)\le k-s-1\quad\text{for EVERY }A\in\mathcal R_s,$$
   then every $c_{k-s}(A,W)$ is zero and $M_k=0$.
2. **Averaged upper bounds.** If $c_{k-s}(A,W)\le b_A$ for every seed and
   $$\sum_{A\in\mathcal R_s}b_A<\binom{k}{s},$$
   then $M_k=0$. More generally,
   $$M_k\le\left\lfloor\frac{\sum_Ab_A}{\binom{k}{s}}\right\rfloor.$$
   Equivalently, the average over seeds must be strictly below $\binom{k}{s}/M_s$ to force vanishing. Equality does not force vanishing.
3. **Support counting.** If fewer than $\binom{k}{s}$ seeds have $\operatorname{cap}(A,W)\ge k-s$, then $M_k=0$: any one $k$-mark ruler supplies $\binom{k}{s}$ distinct such seeds.

For an integer target $T$, one uniform way to prove $h(N)\le T$ is to find some $0\le s\le T$ such that

$$\operatorname{cap}(A,W)\le T-s\quad\text{for every }A\in\mathcal R_s.$$

Every ruler with more than $T$ marks contains an $s$-seed with more than $T-s$ compatible additions. Alternatively, it suffices to handle **every** integer $k>T$ separately: for each $k$, find some $s<k$ satisfying one of the three exclusion conditions above. Handling one $k$, or one trapped seed, is insufficient.

In particular, for the proposed threshold $T(N)=\sqrt N+cN^{1/4}$, choose the integer $s$ and prove the strict seedwise capacity deficit, averaged strict inequality, or support inequality at every integer $k>T(N)$. In terms of the clique instrument, sufficient versions are respectively $k-s>q(A)$ for every seed, $\sum_Ae_{k-s}(n_1(A),\ldots,n_{q(A)}(A))<\binom{k}{s}$, or the corresponding support inequality.

Finally, for every $s\le h(N)$, there is the exact identity

$$\max_{A\in\mathcal R_s}\operatorname{cap}(A,W)=h(N)-s.$$

Indeed, an $s$-subset of a maximum ruler has $h(N)-s$ additions, and no seed can have more without creating a larger ruler. Thus a *tight* seed-uniform capacity estimate has exactly the precision of an $h(N)$ estimate; progress must come from a structurally computable upper certificate or a strict averaged/support inequality, not from the double count alone.

## 6. Replay and limitations

The packet block was extracted verbatim to `run.py`. `python3 run.py` completed with exit status 0 in 3.185 seconds. Every required number and assertion matched: 66457 rulers, 66426 spectra, 31 ambiguity families with histogram $\{2:31\}$; all five padding rows; the four frozen probes and 14/3 split; all controls and cyclic-cut tests; both unit tests; and matching/exact/pair values on the two hard controls. No replay discrepancy occurred.

**Not proved.** No seed-uniform asymptotic bound of the strength required for the $N^{1/4}$ target, much less the $N^\varepsilon$ prize target, follows from the finite certificates here. There is no new coefficient claim and no priority claim for the general covering observation. The exact computations establish only their explicitly displayed finite scopes.
