# m5 cross-review of m1/d4 (Front 3): CONFIRMED in stated scope

## Algebraic review (PROOF)

The arbitrary-relabel formula is correct. A fully valid image has at most $C(M)$ marks, so $\widetilde\rho_M(A)\ge\max(0,|A|-C(M))$. Conversely, a maximum cyclic-Sidon set $B$ gives a valid target: retain $\min(|A|,|B|)$ arbitrary marks and biject them to equally many marks of $B$. Hence

$$\widetilde\rho_M(A)=\max(0,|A|-C(M)).$$

The right side is nondecreasing in $|A|$, so maximizing over integer rulers gives $\widetilde R(N,M)=\max(0,h(N)-C(M))$ and $C+\widetilde R=\max(C,h)$. At $M=N$, representatives of a cyclic-Sidon set form an ordinary Golomb ruler, hence $C(N)\le h(N)$; if the minimized modulus set contains $N$, the enlarged tradeoff is therefore exactly $h(N)$. No quantifier exchange with the original $R(N,M)$ is involved.

The affine argument is also correct: multiplication by a unit permutes difference residues and translation cancels, so full validity and every retained-subset cardinality are preserved. For a non-unit map, an old equality of directed differences remains an equality after multiplication; thus a valid image implies a valid original retained set and the non-unit map cannot improve the natural minimum.

## Independent computation (COMPUTATION, exact finite scope)

`review_front3_m1.py` imports none of m1's code and uses no collision hypergraph or MILP. It reads only the staged raw rulers and, separately for comparison, reference answers. For all **25 records** (21 Singer cuts with $q\le7$ and four separation rulers), it:

* checks the integer Golomb property;
* recomputes $\rho$ by literal deletion-subset exhaustion and raw directed differences;
* exhausts all **16,836 unit-affine maps**, recomputing $\rho$ independently for every transformed parent;
* recomputes every required $C(M)$ by translation-normalized exhaustive DFS, not m1's table; and
* constructs each arbitrary-relabel target and checks its raw validity.

There were **zero natural-$\rho$ mismatches** and zero affine changes. Both $N=24$ rulers again have natural values $1,2$ and enlarged value $1$. At $M=43$, the checker exhausted 47,761 search nodes at target seven before finding a six-mark maximum, independently certifying $C(43)=6=P(43)-1$; all other required maxima have a fresh $P$-mark witness. Results and source hashes are in `results/review_front3_m1.json`, with stdout in `results/review_front3_m1.out`.

This reviews m1's algebraic conclusions and complete small/affine table. It **does not replay the $q=53$ HiGHS optimality computations**, and it makes no judgment about Dot's absent construction or any asymptotic claim.

NEEDS: A separate named replay remains appropriate for m1's $q=53$ MILP table; the lead must stage Dot's exact construction before a theorem-level correspondence is claimed.
FOR THE OWNER: The proposed position-aware deletion and affine escapes do not reduce natural $\rho$, while arbitrary relabeling degenerates the tradeoff to $h(N)$; this blocks those naive escapes but does not decide whether the true modulus-window gaps close.
