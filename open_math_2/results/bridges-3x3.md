# Three bridge cards — the 3×3 rank scheme
*in the form of the Operator-First Atlas: route, grade, statement, way across, reason, worked example*

---

## B-3X3-1 · L1 → L2 · grade **T**

> **The cut bound is exactly the character mass of ranks two and three.**

Let $X=M_3(\mathbb F_2)$, $|X|=512$, and for $S\subseteq X$ let $S_k(S)=\#\{\{x,y\}\subseteq S:\operatorname{rank}(x-y)=k\}$. With $\widehat u(\chi)=\sum_x u(x)(-1)^{\langle\chi,x\rangle}$ and $\Sigma_r=\sum_{\operatorname{rank}\chi=r}|\widehat u(\chi)|^2$:

$$9S_1-S_2=\frac{128\,\Sigma_2+224\,\Sigma_3}{512}\ \ge 0,\qquad 6S_1-S_3=\frac{128\,\Sigma_2+160\,\Sigma_3}{512}\ \ge 0 .$$

Equality iff $\widehat u$ vanishes on every character of rank $\ge 2$; among the 512 linear cuts exactly **50** are tight — the cuts $\{X:\langle f,X\rangle=0\}$ with $\operatorname{rank}f\le 1$, i.e. $1+49$.

**The way across.** Put $u=1_S$ and $c(X)=9[\operatorname{rank}X=1]-[\operatorname{rank}X=2]$. Then
$$9S_1-S_2=\sum_{x\in S,\,y\notin S}c(x-y)=\sum_{x,y}u(x)c(x-y)-u^{\mathsf T}Cu=|S|\,\tilde c-u^{\mathsf T}Cu,\qquad \tilde c=\sum_z c(z)=9\cdot49-294=147 .$$
$C$ is a group-circulant on $X=\mathbb F_2^9$, so the characters diagonalise it: $u^{\mathsf T}Cu=\frac1{512}\sum_\chi\lambda(\chi)|\widehat u(\chi)|^2$ with $\lambda(\chi)=\sum_z c(z)(-1)^{\langle\chi,z\rangle}$. The rank-$k$ adjacency eigenvalues (exact character sums) are $49,17,1,-7$ and $294,6,-10,14$, so
$$\lambda=9\cdot(49,17,1,-7)-(294,6,-10,14)=(147,147,19,-77)\ \text{on ranks }0,1,2,3,$$
and $147+147\cdot49+19\cdot294-77\cdot168=0=512\,c(0)$, as it must be. Parseval gives $|S|^2+\Sigma_1+\Sigma_2+\Sigma_3=512|S|$, so
$$u^{\mathsf T}Cu=\tfrac1{512}\big[147(512|S|-\Sigma_2-\Sigma_3)+19\Sigma_2-77\Sigma_3\big]=147|S|-\frac{128\Sigma_2+224\Sigma_3}{512}.$$
Subtract. $\ \square$

Same computation with $c'=6[\operatorname{rank}1]-[\operatorname{rank}3]$: $\lambda'=6\cdot(49,17,1,-7)-(168,-24,8,-8)=(126,126,-2,-34)$, which is $126|S|-\frac{128\Sigma_2+160\Sigma_3}{512}$.

**The reason it holds.** $\lambda(0)=\lambda$ on rank $1$, so the rank-0 and rank-1 masses cancel against the constant term and only the rank-2 and rank-3 masses survive — and they survive with positive coefficients. Nothing about cuts is used: the inequality holds for every subset.

**Worked example.** $S=\{X:X_{11}=0\}$: $u=\tfrac12(1+\chi_f)$ with $\operatorname{rank}f=1$, so $\widehat u=256(\delta_0+\delta_f)$, supported on ranks 0 and 1 — hence $\Sigma_2=\Sigma_3=0$ and $9S_1-S_2=0$. Directly: $(S_1,S_2,S_3)=4096\cdot(1,9,6)$, so $9\cdot4096-36864=0$. All nine coordinate cuts behave this way.

*Prior art: the eigenvalues are the spectra of the rank graphs of $M_3(\mathbb F_2)$, the $q=2$, $n=3$ member of the rank-metric association scheme. The closed form appears to be new; the scheme is classical.*

---

## B-3X3-2 · L1 → L3 · grade **X (killed)**

> **Laminar pairs do not give the tree bound. The route I proposed is false.**

The natural next step is: a tree metric is $d=\sum_e w_e\mathbf 1_e$ with $w_e\ge0$, and $\mathbf 1_e\mathbf 1_f=\tfrac12(\mathbf 1_e+\mathbf 1_f-\mathbf 1_{e\triangle f})$, so $Q(d)=\sum_{e,f}w_ew_fQ(e,f)$; everything is non-negative if $Q(e,f)\ge0$ on laminar pairs — equivalently
$$\text{disjoint }A,B:\ q(A\sqcup B)\le q(A)+q(B),\qquad \text{nested }S\subseteq T:\ q(T\setminus S)\le q(S)+q(T).$$

**This is false.** Take $A=\{X:\operatorname{rank}X=2\}$ (294 points) and $B=\{0\}$ — disjoint, so laminar. Then

$$q(A\sqcup B)=22491\ >\ 21903=q(A)+q(B).$$

It fails by 588, which is exactly $2\beta(A,B)$ with $\beta(A,B)=\sum_{a\in A,b\in B}\kappa(a-b)$ and $\kappa=147$ at $0$, $-9$ on rank 1, $+1$ on rank 2, $0$ on rank 3: every one of the 294 differences has rank 2, so $\beta(A,B)=294$ and the excess is $2\cdot294=588$. (For the second kernel this particular pair happens to hold.)

**What this kills and what it does not.** It kills the pairwise route: a negative pair value is not by itself a counterexample to the tree bound, and positive pair values are not available either. The tree bound itself survived the pair it was built from: the tree containing it gives $Q_A=259308$.

---

## B-3X3-3 · L1 → L7 · grade **C**

> **Every tree metric in the 3×3 rank scheme has $Q\ge0$ — and nobody has proved it.**

$$Q_A(d)=\sum_{\{x,y\}}c_A(x-y)\,d(x,y)^2\ \ge 0,\qquad c_A=9[\operatorname{rank}1]-[\operatorname{rank}2],$$
for every tree metric $d$ on the 512 matrices; likewise $c_B=6[\operatorname{rank}1]-[\operatorname{rank}3]$.

**A sharpened form (an identity, not a guess).** Since $\sum_\chi\chi^{\mathsf T}D\chi=512\sum_xD_{xx}=0$ for $D=d^2$,
$$Q_A(d)=\frac1{512}\sum_{\chi\ne0}\big(\lambda(\chi)-147\big)\,\chi^{\mathsf T}D\chi=\frac1{512}\Big[-128\!\!\sum_{\operatorname{rank}\chi=2}\!\!\chi^{\mathsf T}D\chi-224\!\!\sum_{\operatorname{rank}\chi=3}\!\!\chi^{\mathsf T}D\chi\Big].$$
So the conjecture is exactly: **the rank-2 and rank-3 character energy of the squared tree distance is non-positive.** Rank-1 characters carry weight zero and may be anything. For a single cut this is immediate ($\chi^{\mathsf T}D\chi=-\tfrac12\widehat s(\chi)^2\le0$), which is why the theorem above holds; for a general tree it is not, and individual characters can be positive (a random spanning tree shows $\max\chi^{\mathsf T}D\chi=664558>0$ on 12 characters). Only the weighted sum stays negative.

**The evidence (§ measured).**

| test | result |
|---|---|
| single cuts, all 512 linear cuts | theorem (B-3X3-1) |
| all 1023 laminar pairs of linear cuts | min exactly 0, no violation |
| 2000 random laminar pairs | no violation |
| adversarial tree containing the failed pair | $Q_A=259308$, min over 189 weightings $259308$ |
| subtrees $=$ rank-1 set, rank-3 set, all nonzero | $168903$, $197568$, $151263$ |
| 12 random spanning trees on all 512 points | min $11525214$ |

**Why it is not proved.** Both natural routes fail: the pairwise (laminar) route is false as a statement, and the character-wise route is false for general trees; only the weighted sum survives, and that is the conjecture restated. The honest next move is an induction over the tree (peel a leaf and track the change in the rank-2 and rank-3 masses), or a direct argument that the rank-1 characters absorb whatever mass the higher ranks need.

---

## B-3X3-3 · **AMENDED 2026-11-27 · grade C → X (REFUTED)**

> **The tree bound is false. There is an explicit weighted tree with $Q_A=-8001$ and $Q_B=-29610$.**

Found by swarm member m6 (`smwyex7pt`), verified independently by me in fresh code.

**The tree.** Partition the 512 matrices into six classes of sizes $264,56,8,152,1,31$; hang every matrix off its class vertex by an edge of weight 1 (512 pendant edges, 518 nodes); join the six class vertices by

| backbone edge | weight | matrix side of the cut |
|---|---:|---|
| $v_0v_2$ | 1 | $C_1\cup C_2$ |
| $v_0v_3$ | 392 | $C_3$ |
| $v_0v_5$ | 448 | $C_4\cup C_5$ |
| $v_1v_2$ | 420 | $C_1$ |
| $v_4v_5$ | 1 | $C_4$ |

All 517 weights positive, graph connected with 517 edges on 518 nodes — a tree. With $d(x,y)=2+\mathrm{bd}(v(x),v(y))$ and exact integer arithmetic over all 130816 pairs:

$$Q_A=-8001,\qquad Q_B=-29610 .$$

**Why my earlier verification missed it.** Every tree I had tested was a star or a shallow cluster star with few edge types; the negative pair values $Q(e,f)$ were always swamped by the positive pendant terms. Here a 264-point class sits behind a weight-448 edge next to a weight-420 edge, and the negative laminar pairs are multiplied by weights large enough to dominate. That is a search gap, not an arithmetic one — the arithmetic here is exact and reproduced digit for digit.

**What survives.** B-3X3-1 (the cut bound) is an identity and is untouched: $9S_1-S_2=(128\Sigma_2+224\Sigma_3)/512\ge0$ for every subset. What dies is the passage from cuts to trees. Consequently $3/2$ and $7/4$ are the maximum over **stars and cuts**, not over trees, and the true extremum over trees is now an open question — the value $-8001$ is a witness, not a bound.

**Implication for the 2×2 record.** The published $5/3$ for the 16-matrix case is described there as search-only. This construction is a cluster tree of the type that search would plausibly miss at 16 points too, so $5/3$ over trees should be re-attacked with the same method before it is relied on.
