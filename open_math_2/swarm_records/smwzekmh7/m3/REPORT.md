# Compatible-capacity certificates: replay, overlapping conflicts, and the 2-shadow gap

All claims below are **PROOF** or **COMPUTATION**. There is no claimed asymptotic improvement for $h(N)$. Window endpoints are included, and every computation uses unordered sums **including doubles**.

## 1. Packet replay — COMPUTATION, COMPLETE for its stated finite searches

`python3 run.py > replay.txt` exited 0 in 3.15 s. Every required output and assertion reproduced exactly:

- 66,457 normalized rulers, 66,426 spectra classes, 31 ambiguous families, histogram `{2:31}`;
- padding rows $(18,8,7)$, $(21,14,13)$, $(23,16,15)$, $(20,16,13)$, $(22,20,17)$;
- training 14, probes $(2,8),(3,14),(4,10),(1,8)$, 14 separated; held out 17, 3 separated;
- all original, hard, fixed-endpoint, cyclic-cut and sharp-arity checks;
- on the hard controls, obstruction counts / pair bound / exact / matching bound are respectively $([36,0,0],1,1,5)$ and $([35,0,0],2,2,5)$.

No discrepancy was found.

## 2. Exact rank-four reduction — PROOF

Suppose $A\cup S$ is not Sidon. Choose two distinct unordered pairs of marks, allowing a repeated mark for a double, having equal sums. Their union has at most four marks. Put

$$T=(P\cup Q)\setminus A\subseteq S.$$

Then $A\cup T$ already has that collision. If $S$ is inclusion-minimal forbidden, necessarily $S=T$, so $|S|\le4$. Since $U$ contains only individually legal candidates, minimal stored edges have sizes 2, 3 or 4. A subset is feasible exactly when it contains no stored edge, so avoidance of this hypergraph gives all $c_j$ exactly.

Four is necessary: for $A=\{0,2\}$ and listed candidates $\{8,9,12,13\}$, every proper subset is compatible, while the quadruple fails through $8+13=9+12$. This is an exhaustive finite test in `capacity_verifier.py`; its scope is the listed candidate set, not an assertion that these are all legal candidates in a larger window.

## 3. A certificate that uses overlapping pair conflicts — PROOF + COMPUTATION

Let $G_2$ be the pair-conflict graph on $U$. Every fully feasible addition set is independent in $G_2$. If blocks $C_1,\dots,C_q$ **partition** $U$ and every block is a clique in $G_2$, then at most one selected mark lies in each block. Therefore

$$\operatorname{cap}(A,W)\le q,\qquad
c_j\le[z^j]\prod_{i=1}^q(1+|C_i|z).$$

Any proposed cover is certified by checking its pairs; no claim is made that finding an optimal cover is generally cheap. For an explicit cheap construction, `greedy_clique_cover` inserts each vertex in the given order into the first block where it conflicts with every incumbent, or starts a new block. This takes $O(|U|^2)$ pair-edge lookups after the pair graph is built, and gives a valid seed-dependent bound for every seed. In the natural candidate orders it returns bounds 1 and 2 on the hard controls. Starting with any pair matching $M$, its edges and the unmatched singleton vertices give a cover of cost $|U|-|M|$, so the **optimal pair-clique-cover bound is never worse than the pair-matching bound**. This does not assert domination of a matching that also uses higher edges: the triple and quadruple unit tests are counterexamples to that stronger statement.

The fractional version is also valid. If $y_C\ge0$ ranges over pair cliques and $\sum_{C\ni v}y_C\ge1$ for every $v\in U$, then for every independent set $I$,

$$|I|\le\sum_C y_C|I\cap C|\le\sum_C y_C,$$

so capacity is at most $\lfloor\sum_C y_C\rfloor$.

**Hard A.** $U$ has nine vertices and $G_2=K_9$. The single block $U$ is a certified clique. It gives bound 1 and polynomial $1+9z$, exactly the full spectrum.

**Hard B.** $G_2=K_9$ with only $\{-6,34\}$ absent. The partition

$$(U\setminus\{-6\})\ \sqcup\ \{-6\}$$

is a certified $K_8\sqcup K_1$ cover. It gives bound 2, exactly the capacity, and polynomial $(1+8z)(1+z)=1+9z+8z^2$. The full spectrum itself is $1+9z+z^2$; the cover is not claimed exact on $c_2$.

Both capacity bounds are strictly sharper than the matching bound 5. `capacity_verifier.py` checks every pair in both covers and enumerates all feasible subsets.

## 4. When the 2-shadow suffices — PROOF

Let $\alpha_2=\alpha(G_2)$ and let $\alpha_H$ be capacity in the full hypergraph. Then $\alpha_H\le\alpha_2$, and equality holds **iff some pair-independent set of size $\alpha_2$ contains no higher edge**. Consequences:

- If there are no minimal edges of size 3 or 4, the whole independence complex is determined by $G_2$.
- For every seed, $c_0,c_1,c_2$ are already exact from the 2-shadow.
- If $\alpha_2\le2$, then $\alpha_H=\alpha_2$: a maximum pair-independent witness has too few vertices to contain a higher edge. This covers both hard controls.
- If $\alpha_2\ge3$, neither its value nor its degree sequence alone determines $\alpha_H$, as the next section shows.

For general interval seeds there is no additional sufficiency theorem claimed here.

## 5. Higher edges strictly change tied pair data — COMPUTATION, exhaustively certified examples

### Restricted arity tests

For $A=\{0,3\}$ and listed candidates $\{1,7,8\}$, all pairs fit and the sole minimal obstruction is $\{1,7,8\}$ ($0+8=1+7$). Thus $\alpha_2=3$ and $\alpha_H=2$.

For $A=\{0,2\}$ and listed candidates $\{8,9,12,13\}$, the sole minimal obstruction is the full quadruple, so $\alpha_2=4$ and $\alpha_H=3$.

These prove that checking pairs, or pairs and triples respectively, cannot be generally sufficient.

### Same window, seed size, candidate count, pair-edge count, pair degrees and pair capacity

In $W=[0,17]$ take

$$P=\{0,2,6\},\qquad Q=\{0,4,6\}.$$

For both seeds, $|U|=9$, there are 19 pair obstructions, the sorted pair degrees are

$$(2,3,3,3,4,5,5,6,7),$$

and $\alpha_2=3$. The exact pair-independent spectra (through degree 4) are both

$$1+9z+17z^2+9z^3.$$

Yet the full spectra begin

$$P:\ 1+9z+17z^2,\qquad Q:\ 1+9z+17z^2+z^3,$$

so their exact capacities are 2 and 3. For $P$, $\{9,14,17\}$ is pair independent but is a minimal higher obstruction. For $Q$, $\{9,16,17\}$ is a fully compatible triple. All subsets, not just these witnesses, were enumerated. This example concerns these pair summaries; it does not claim that the two pair graphs are isomorphic.

### Complete bounded census

`python3 search_degree_ties.py > degree_ties.txt` enumerates every normalized Sidon seed with minimum 0, sizes 2 through 5 and diameter at most $N$, in every window $[0,N]$ for $N=4,\dots,18$. This is **COMPLETE** for 4,983 seed-window instances (the same seed in different windows counts as different data). In 499 instances, $\alpha_H<\alpha_2$. Exactly one class tied by the displayed key $(N,|A|,|U|,\text{pair degree sequence},\alpha_2)$ had varying exact capacities together with an instance of this strict improvement: the $P,Q$ class above. Runtime was 27.3 s. No claim is made outside this scope.

## 6. Failure barrier for fractional obstruction packing — PROOF + COMPUTATION

This section concerns fractional packing of **forbidden hyperedges**, not the different fractional clique-cover LP in Section 3. Put $n=|U|$. A feasible set $S$ has complement $R=U\setminus S$ meeting every forbidden edge. Thus if $\tau(H)$ is the minimum hitting-set size,

$$\operatorname{cap}=n-\tau(H).$$

Let $\tau_f$ be the fractional hitting-set value, equal by LP duality to the fractional edge-packing value $\nu_f$. Then

$$\operatorname{cap}\le n-\tau_f=n-\nu_f.$$

But every edge has size at least 2, so for fractional edge weights $y_e$,

$$2\nu_f\le\sum_{v\in U}\sum_{e\ni v}y_e\le n.$$

Consequently this LP's real-valued capacity upper bound is always at least $n/2$, and after using integrality its certified integer bound is at least $\lfloor n/2\rfloor$. With $n=9$, it can never certify either hard control's capacity 1 or 2; it cannot certify any integer bound below 4. This is a witnessed method limitation, not a lower bound on actual capacity.

On hard A, all 36 pair edges may be assigned weight $1/8$. Every vertex has load 1 and total weight $36/8=9/2$, attaining the above maximum. Hence the fractional packing bound is exactly $9/2$, or integer upper bound 4: it improves the integral matching bound 5 but remains far from exact capacity 1.

## 7. Scope relative to the prize problem

These are valid seed-dependent certificates. A single trapped seed, and all finite examples above, leave $h(N)$ unchanged. To affect a proposed threshold through the packet's double count, one needs bounds for the relevant class of seeds with explicit quantifiers (for example, the same capacity bound for every $s$-mark seed in the window), or an aggregate bound strong enough in that identity. No such seed-uniform consequence is claimed here.

## Replay files

- `run.py`, `replay.txt`: verbatim packet replay.
- `capacity_verifier.py`, `capacity_verifier.out`: standard-library exact checks for all named controls, arity examples, covers, spectra and the $P,Q$ example; runtime about 0.1 s.
- `search_shadow.py`, `search_degree_ties.py`, `degree_ties.txt`: the complete bounded census and its output.
