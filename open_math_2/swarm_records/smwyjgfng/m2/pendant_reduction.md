# Pendant reduction and an exact ordinary-star theorem

## Setup

Let $c(z)=10$ when $\operatorname{rank}z=1$, $c(z)=-9$ when
$\operatorname{rank}z=2$, and $c(0)=0$. Put
$K_{xy}=c(x\mathbin{\mathtt{\char94}}y)$ for $x,y\in M_2(\mathbf F_2)$.
Every row of $K$ has sum $9\cdot10-6\cdot9=36$.

Fix all edges of a tree except its 16 pendant edges. Let $p_x\ge0$ be the
pendant length at $x$, and let $D_{xy}$ be the distance between the two parent
vertices ($D_{xy}=0$ if the parents coincide). Thus the leaf distance is
$d_{xy}=p_x+p_y+D_{xy}$. Expansion gives

$$Q=\sum_{x<y}K_{xy}(p_x+p_y+D_{xy})^2
=p^T(36I+K)p+2\sum_xp_x\sum_{y\ne x}K_{xy}D_{xy}
+\sum_{x<y}K_{xy}D_{xy}^2.$$

In particular, the second-degree pendant block $P=36I+K$ does not depend on
the internal topology. For an ordinary one-hub star, $D=0$ and $Q=p^TPp$.

## Tight algebraic copositivity certificate

Let $A_r$ ($r=1,2$) be the $16\times16$ zero-diagonal matrices with
$(A_r)_{xy}=1$ exactly when $x-y$ has rank $r$. Let $J$ be the all-one matrix
and define

$$B=9I+A_1-3A_2.$$

There are nine additive characters $\chi_S(z)=(-1)^{\langle S,z\rangle}$ with
$S$ of rank 1. Direct association-scheme multiplication (checked below in
integer arithmetic) gives

$$B=\sum_{\operatorname{rank}S=1}\chi_S\chi_S^T,
\qquad 4P=9J+16A_1+15B.$$

Consequently $B$ is positive semidefinite, and for every $p\ge0$,

$$\boxed{\;
p^TPp=\frac94\Big(\sum_xp_x\Big)^2
+8\sum_{\substack{x<y\\\operatorname{rank}(x-y)=1}}p_xp_y
+\frac{15}{4}\sum_{\operatorname{rank}S=1}
 \Big(\sum_xp_x\chi_S(x)\Big)^2
\ge\frac94\Big(\sum_xp_x\Big)^2.\;}$$

Hence an ordinary star has $Q>0$ unless all pendant lengths vanish. The bound
is tight. There are exactly eight rank-2 four-cliques, listed by the script;
uniform mass on any one of them gives $p^TPp=9/4$ when $\sum p=1$. For example
$S=\{1,7,10,12\}$ has all six nonzero differences of rank 2, and the
corresponding principal matrix is $36I_4-9(J_4-I_4)$.

For reference, the unordered rank-2 pairs form the $4\times4$ rook graph:
the four-cliques are its four rows and four columns. The rank-2 spread lines
are $\{0,6,11,13\}$ and $\{0,7,9,14\}$.

## Independent exact checks

Run:

```sh
python3 verify_pendant_identity.py
python3 verify_pendant_copositive.py
```

The first command checks $4P=9J+16A_1+15B$, the character outer-product
formula for $B$, and all eight equality cliques using only integers. Its final
line is:

```text
STAR THEOREM: nonzero p>=0 gives Q=p^T P p >= (9/4)(sum p)^2 > 0
```

The second command independently checks strict copositivity by exact rational
KKT elimination over all $1511$ support orbits of the 72-element symmetry
(covering all $65535$ nonempty supports). It prints:

```text
nonempty subset orbits checked: 1511 (all 65535 supports)
negative interior KKT points: 0
least multiplier at an interior KKT point: 9/4
```

`cuts_exact.py` separately enumerates every split pseudometric and confirms
$Q(\delta_S)\ge24$ for every nonempty proper split (the empty split is zero).

## What this does not prove

For a general tree the linear pendant/internal cross term and the internal
constant term in the first displayed equation remain. Copositivity of $P$
alone does not control their sum, so this is not yet a proof for arbitrary
trees. A negative simplex stationary point with all 16 pendant edges active
was independently ruled out on the swarm board by summing pendant gradients;
the zero-pendant boundary remains open. No negative tree was found here.

## Laminarity is necessary

As a diagnostic, the statement does not extend unchanged to arbitrary sums
of cut pseudometrics. The incompatible cuts

```text
A = {2,7,8,12,13}, B = {8,9,10,11}
```

have $q(A)=56$, $q(B)=24$, and mixed coefficient $-66$. With normalized
nonnegative weights $(45/106,61/106)$, both stationary multipliers and the
quadratic form equal $-753/53$. The four sets $A\cap B$, $A\setminus B$,
$B\setminus A$, and their joint complement have sizes $1,4,3,8$, so the cuts
cannot occur together in one tree. This is an obstruction to an arbitrary
cut-cone proof, not a counterexample to the tree question.
