# Matching-kernel clique certificates for compatible capacity

## Result

For every interval Sidon seed, an explicit partition of the individually legal candidates into pair-conflict cliques gives a rigorous bound on every $c_j$, not only on capacity. A slightly more general construction refines the packet's full rank-four matching polynomial coefficientwise. On hard controls A and B it lowers the capacity bound from $5$ to the exact values $1$ and $2$.

No asymptotic upper bound for the unrestricted $h(N)$ is claimed.

## 1. Replay (COMPUTATION, COMPLETE for the packet's stated searches)

`run.py` is the packet's fenced standard-library code, extracted without mathematical changes. `python3 run.py > replay.out` exited 0. All requested values agreed: $66457$ normalized rulers, $66426$ spectra classes, 31 ambiguous families with histogram $\{2:31\}$; padding triples $(18,8,7)$, $(21,14,13)$, $(23,16,15)$, $(20,16,13)$, $(22,20,17)$; training 14/frozen probes/held-out 3; all original, hard, fixed-endpoint and cyclic controls; both sharp-arity tests; and hard matching rows $([36,0,0],1,1,5)$ and $([35,0,0],2,2,5)$. No discrepancy was found.

## 2. Exact rank-four reduction (PROOF)

Suppose $S\subseteq U$ is inclusion-minimal with $A\cup S$ not Sidon. Choose one equality of two distinct unordered sums, doubles allowed. It has at most four endpoint marks. Let $T$ be the members of $S$ among those endpoints. Since $A$ itself is Sidon, $T\ne\varnothing$, and $A\cup T$ already has the collision. Minimality gives $T=S$, hence $|S|\le4$. Consequently a subset of $U$ is feasible exactly when it contains no stored minimal forbidden set. The supplied quadruple unit test proves that rank three would not suffice.

## 3. Clique partitions (PROOF)

Let $G_2$ have vertex set $U$ and an edge $\{u,v\}$ precisely when $A\cup\{u,v\}$ is not Sidon. Every fully feasible $S$ is independent in $G_2$; higher obstructions can only remove further subsets.

Suppose $U=C_1\sqcup\cdots\sqcup C_q$ and every $C_i$ is a clique in $G_2$. A feasible $S$ has at most one vertex in each block. Recording, in each block, either no choice or its one chosen vertex is injective, so

$$
\boxed{\quad c_j\le [z^j]\prod_{i=1}^q(1+|C_i|z),\qquad \operatorname{capacity}(A,W)\le q.\quad}
$$

The certificate is uniform in the seed: it is valid for every seed and window once the explicit blocks have been checked. Computing all $c_j$ or an independence number is unnecessary. In particular, if a feasible set of size $q$ is also exhibited, the capacity is exactly $q$.

This also explains the pair-matching slack. If $M$ is any matching in $G_2$, its matched pairs together with singleton blocks form a clique partition having $|U|-|M|$ blocks. Thus the best clique-partition capacity bound is never worse than the pair-matching bound $|U|-\nu(G_2)$. It can be strictly smaller; the controls below realize such strict improvements. This dominance statement does not by itself compare with a matching that also uses triple or quadruple edges; the next section does.

## 4. Coefficientwise refinement of the full matching bound (PROOF)

Start with **any** matching $M$ of the full minimal-obstruction hypergraph. Use each matched edge $e$ as a block and every unused candidate as a singleton. Since a matched edge is minimal, precisely its proper subsets are locally feasible, so its local polynomial is

$$P_e(z)=(1+z)^{|e|}-z^{|e|}.$$

Singletons have $P(z)=1+z$. Their product is exactly the packet's matching upper polynomial $P_M$.

Now repeat the following operation whenever possible: if every pair in the union $B\cup C$ of two blocks is a forbidden pair, merge them and use local polynomial $1+(|B|+|C|)z$. This remains valid because a feasible set takes at most one vertex from the union. Each pre-merge local polynomial has constant term 1 and linear term equal to its block size. Hence

$$P_BP_C=\bigl(1+|B|z+\cdots\bigr)\bigl(1+|C|z+\cdots\bigr)$$

has the same constant and linear terms as $1+(|B|+|C|)z$, and nonnegative additional terms. Every merge therefore lowers the certificate coefficientwise (padding with zeros as needed). The final polynomial $P_{\mathrm{hyb}}$ satisfies

$$
\boxed{\quad c_j\le[z^j]P_{\mathrm{hyb}}\le[z^j]P_M\quad\text{for every }j.\quad}
$$

In particular, the degree bound for capacity is no worse than $|U|-|M|$. Taking a maximum full-hypergraph matching proves dominance over the corresponding maximum-matching certificate; validity and improvement over the supplied starting matching do not require solving maximum matching or maximum independent set.

## 5. Exact control computations (COMPUTATION, COMPLETE on the listed instances)

Run `python3 hybrid_cert.py`. It enumerates all minimal obstructions, computes an exact maximum matching by DP, verifies every displayed coefficient bound, and independently recomputes every exact $c_j$ using the full unordered-sum table including doubles. Matching enumeration and subset enumeration are COMPLETE for these listed instances; no timeout or early stop is involved. The DP is for evaluation/comparison, not required by the proof of an explicitly supplied certificate.

Coefficient lists below start at the constant term and omit trailing zeros.

| instance | matching $P_M$ | hybrid $P_{\mathrm{hyb}}$ | exact $\sum c_jz^j$ | capacities: matching / hybrid / exact |
|---|---|---|---|---|
| hard A | $(1,9,32,56,48,16)$ | $(1,9)$ | $(1,9)$ | 5 / **1** / 1 |
| hard B | $(1,9,32,56,48,16)$ | $(1,9,14)$ | $(1,9,1)$ | 5 / **2** / 2 |
| original A | $(1,5,8,4)$ | $(1,5)$ | $(1,5)$ | 3 / **1** / 1 |
| original B | $(1,5,8,4)$ | $(1,5,4)$ | $(1,5,1)$ | 3 / **2** / 2 |
| fixed-endpoint A | $(1,10,40,80,80,32)$ | $(1,10)$ | $(1,10)$ | 5 / **1** / 1 |
| fixed-endpoint B | $(1,10,40,80,80,32)$ | $(1,10,16)$ | $(1,10,1)$ | 5 / **2** / 2 |
| triple-only unit test | $(1,3,3)$ | $(1,3,3)$ | $(1,3,3)$ | 2 / 2 / 2 |
| quadruple-only unit test | $(1,4,6,4)$ | $(1,4,6,4)$ | $(1,4,6,4)$ | 3 / 3 / 3 |

The structural reason on the hard controls is unusually simple:

* **Hard A:** all 36 candidate pairs conflict, so $G_2=K_9$. One clique gives $P=1+9z$, proving the entire generating function and capacity 1.
* **Hard B:** exactly 35 of the 36 pairs conflict; the sole nonedge is $\{-6,34\}$. Two cliques give capacity at most 2, and the displayed compatible pair $\{-6,34\}$ gives equality.

The other four controls have the same complete-graph or one-nonedges structure. In contrast, the two sharp-arity unit tests have no pair edges: pair-only clique capacities are 3 and 4, whereas full capacities are 2 and 3. The hybrid bound stays exact there because it retains the matched triple/quadruple. `clique_cert.py` and `clique_cert.out` separately display this pair-only limitation and the simpler certificates.

## 6. Scope and unresolved uniform step

These are proved seed-wise bounds and exact finite computations, not a new numerical bound depending only on $(|A|,|W|)$, and not a universal small-kernel theorem. The partition size can vary among seeds with identical basic parameters. Thus this work does **not** supply the every-seed quantitative hypothesis needed in the seed/ruler double count and does not improve any coefficient or error term for $h(N)$.

The useful open question left by this direction is whether interval/difference structure can force a small pair-clique partition (or a small-degree hybrid polynomial) for every seed in a suitable family. No such structural bound was proved here, and none is inferred from the controls.

## Files

* `run.py`, `replay.out`: required packet replay.
* `hybrid_cert.py`, `hybrid_cert.out`: main proof computation and independent sum-table verification.
* `clique_cert.py`, `clique_cert.out`: simpler pair-clique certificates and sharp higher-arity comparisons.
