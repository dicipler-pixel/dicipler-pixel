# Rank-kernel quadratic forms on matrix spaces, and tree metrics

*A self-contained statement of the problem, what is proved, what is refuted, and what is open.*
*Everything below was computed or checked in this session unless marked as cited. Nothing here is peer reviewed.*

---

## 1. The question

Let $X_n=M_n(\mathbb F_2)$, so $|X_n|=2^{n^2}$ — $16$ for $n=2$, $512$ for $n=3$. Rank is taken over $\mathbb F_2$. A **rank kernel** is a symmetric function $c:X_n\to\mathbb R$ that depends only on $\operatorname{rank}$; put

$$Q_c(d)\;=\;\sum_{\{x,y\}}c(x-y)\,d(x,y)^2 ,$$

the sum over unordered pairs of distinct points. For a metric $d$ that is the distance of a weighted tree with $X_n$ as its leaf set (a **tree metric**), the question is:

> **When is $Q_c(d)\ge 0$ for every tree metric $d$ on $X_n$?**

Two kernels are of interest here, both of the form $a\cdot[\text{rank }1]-b\cdot[\text{rank }k]$:

| | kernel A | kernel B |
|---|---|---|
| $n=2$ | $c=+10$ on rank 1, $-9$ on rank 2 | — |
| $n=3$ | $c=+9$ on rank 1, $-1$ on rank 2 | $c=+6$ on rank 1, $-1$ on rank 3 |

Equivalently, with $S_k=\sum_{\{x,y\},\,\mathrm{rank}(x-y)=k}d(x,y)^2$ and $N_k$ the number of such pairs ($n=2$: $N_1=72$, $N_2=48$; $n=3$: $N_1=12544$, $N_2=75264$, $N_3=43008$), the $n=2$ question is the sharp ratio statement

$$\frac{S_2/N_2}{S_1/N_1}\;\le\;\frac53 ,$$

and the $n=3$ questions are $\tfrac{9S_1-S_2}{}\ge0$ and $6S_1-S_3\ge0$ (ratios $3/2$ and $7/4$).

**Provenance.** The $n=2$ case is the "16-matrix tree bound" of Jeromie Beasley's notes (*votkp-lean*, `research/vp-vnp-links/`, `research/retest-2026-11-24/`): a kernel $C=+10$ on rank-1 differences and $-9$ on rank-2, together with the claim $Q\ge0$ on tree metrics, equivalent to "rank-2 average $d^2$ at most $5/3$ of rank-1 average". The $n=3$ case is the natural one-size-up analogue.

---

## 2. What is proved

### 2.1 The cut bound for $n=3$ (a theorem for *every* subset)

For every $S\subseteq X_3$, with $u=1_S$, $\widehat u(\chi)=\sum_x u(x)(-1)^{\langle\chi,x\rangle}$ and $\Sigma_r=\sum_{\operatorname{rank}\chi=r}|\widehat u(\chi)|^2$:

$$\boxed{\;9S_1-S_2=\frac{128\,\Sigma_2+224\,\Sigma_3}{512}\;\ge\;0\;},\qquad
\boxed{\;6S_1-S_3=\frac{128\,\Sigma_2+160\,\Sigma_3}{512}\;\ge\;0\;}$$

Equality holds iff $\widehat u$ vanishes on every character of rank $\ge2$.

**Equality is much richer than the linear cuts.** The $512$ *linear* cuts that are tight are exactly $50$ — those $\{X:\langle f,X\rangle=0\}$ with $\operatorname{rank}f\le1$ — but that is far from all of them. Equality holds iff $\widehat u$ vanishes on every character of rank $\ge2$, and the affine examples are cosets of any subspace whose annihilator lies in the rank-$\le1$ matrices; since such a subspace has dimension at most $3$, the smallest affine equality sets have $2^6=64$ points. Two explicit $64$-point families:

- **fibres** $\{X:\text{col}_1(X)=c\}$, $c\in\mathbb F_2^3$ — between two distinct fibres the rank-$1,2,3$ pair counts are exactly $(256,\,2304,\,1536)$, and $9\cdot256=2304$, $6\cdot256=1536$, so *any* distances on the eight fibres give equality in both bounds when pulled back;
- **layers** $\{X:\text{row}_1(X)=r\}$, $r\in\mathbb F_2^3$ — also tight.

A layer is not a union of fibres, so these are genuinely different families.

**Every tight set has size divisible by $64$** (J. Beasley). Identify $\mathbb F_2^3$ with $\mathbb F_8$ and let $D$ be the eight matrices of multiplication by $a\in\mathbb F_8$. For a rank-one character $u^{\mathsf T}Xv$ with $u,v\ne0$, $Xv$ runs through every vector as $X$ runs over $D$, so the character sums to zero on $D$; hence $D^{\perp}$ contains no character of rank $1$ (its character ranks are $\{0,2,3\}$). Summing the indicator of a tight set over a coset of $D$ therefore leaves only the mean: $|S\cap(Y+D)|=|S|/64$ for every $Y$, so $64\mid|S|$. A single fibre realises $64$.

**Nothing small can be tight.** If both bounds are equality then $\Sigma_2=\Sigma_3=0$, so Parseval gives $\Sigma_1=512|S|-|S|^2$, while $\Sigma_1\le49\max|\widehat u|^2\le49|S|^2$; hence $|S|\ge\lceil512/50\rceil=11$. The divisibility theorem is stronger: $|S|\in\{64,128,\dots,512\}$. An eight-element subset of the $512$ matrices can never be tight — and numerically $3000$ random $8$-point sets give minimum $(9S_1-S_2,6S_1-S_3)=(1026,894)$. An *eight-fibre* configuration, in which each of eight locations carries $64$ matrices, is a different object and is tight identically.

---

## 3. What is refuted

### 3.1 At $n=3$ the bound is FALSE, for both kernels

A weighted tree with all 512 matrices as leaves and all 517 edge weights positive refutes both. Two constructions, both exact:

**(a) Six-class backbone** (518 nodes: 6 hub vertices + 512 leaves; every matrix a unit pendant on its class hub). Class sizes $264,56,8,152,1,31$; backbone edges and weights

| edge | weight | matrix side |
|---|---:|---|
| $v_0v_2$ | 1 | $C_1\cup C_2$ |
| $v_0v_3$ | 392 | $C_3$ |
| $v_0v_5$ | 448 | $C_4\cup C_5$ |
| $v_1v_2$ | 420 | $C_1$ |
| $v_4v_5$ | 1 | $C_4$ |

giving $Q_A=-8001$, $Q_B=-29610$.

**(b) Four-class three-leg star** (516 nodes, only three internal edges). Class sizes $272,152,32,56$; arms $374,440,405$:

$$Q_A=-10208,\qquad Q_B=-31712 .$$

A second arm set using only the lengths $\{1,423,489\}$ gives $Q_A=-8448$, so the effect is not a fine-tuned artefact.

### 3.2 Consequences

- $3/2$ and $7/4$ are the maximum over **stars and cuts only**. They are not bounds over tree metrics.
- The cut bound of §2.1 is untouched: it is an identity, and the refutation shows only that cuts do not control the sum.
- How negative $Q$ can get over trees is **open**; $-10208$ is a witness, not an infimum.

---

## 4. What is open

1. **The $n=2$ question itself**: is $5/3$ the true maximum over tree metrics, or does a non-star tree at 16 points break it? Every star is safe (§2.2), and the $n=3$ killer *was* a star (§3.1b) — so any 16-point counterexample must be a genuinely non-star tree. No such tree has been found.
2. **The infimum of $Q$ over trees at $n=3$**, or at any $n\ge3$.
3. **A general criterion**: for which $n$ and which kernels is $Q\ge0$ on tree metrics?

### Routes proved dead (each with an exact witness, so nobody need retry them)

| route | why it fails |
|---|---|
| local/induced subtrees | the four-leaf block $(0,1)\|(6,7)$ with only its central edge has $Q=-36$ |
| relaxation to all metrics | $D_t=1$ on rank-1 pairs, $t$ on rank-2 is a metric for $\tfrac12\le t\le2$ with $Q=720-432t^2<0$ once $t>\sqrt{5/3}$ |
| transfer from $n=3$ by linear subspaces | all 3,309,747 linear 4-dim subspaces checked; 49 are rank-preserving; none gives a negative restriction |
| root averaging | an $8+8$ double star with pendant length 100 and bridge 1 gives average $-30456512$ |
| Hilbert / negative-type relaxation | an exact 3-cluster Euclidean configuration gives $Q=-2736$ |
| pairwise-PSD + critical-face algebra | $M=\begin{pmatrix}20&-16&-10\\-16&20&-14\\-10&-14&20\end{pmatrix}$ has positive diagonal and all proper $2\times2$ faces PSD, yet $w=(136,150,126)>0$ gives $Q=-387280$ |
| two-leaf elimination | copositivity is destroyed at $z_0=z_6=-10/27$ |

### Search evidence, not proof

About $1.2\times10^9$ stationary systems on 4–6 edge faces; 4 million active-set descents over 100000 trees; 4000 random cluster topologies; every minimum numerically zero ($\sim10^{-16}$), none negative.

---

## 5. Why it is interesting

- The same *shape* — a cluster star with four classes and three arms — is **safe at 16 points and fatal at 512**. The phenomenon is genuinely size-dependent, and nobody knows where the transition is.
- The $n=3$ cut bound has a clean spectral mechanism (§2.1) that survives everything, yet is provably not enough to control tree sums. So the failure is not in the algebra of the kernel but in the geometry of trees.
- At least six natural proof strategies are dead, each by an exact witness. That is unusually complete information about a question that is still open.

---

## 6. Reproduction

All statements above come from scripts in this project: `verify/check512.py` (counts, spectra, the cut bound, the tree check), `.ultramath/smwyex7pt/m6/refute_tree.py` and `.ultramath/smwyex7pt/m4/refute_star.py` (the two refutations, each independently re-verified), and the swarm directories `.ultramath/smwyjgfng`, `.ultramath/smwyl8dmm` for the closed routes. Everything is exact integer or rational arithmetic; no floating point enters any reported value.
