# Both 3x3 tree bounds are refuted (simplified cluster star)

The claims are false. This file records a simplification of the accepted six-backbone-vertex witness: two internal unit edges can be contracted, leaving only a **three-leg cluster star**. No global minimality assertion is made.

The script `refute_star.py` is standalone and lists four disjoint groups `GROUPS` explicitly. Their sizes are
\[
(|G_0|,|G_1|,|G_2|,|G_3|)=(272,152,32,56),
\]
and their union is exactly all 512 matrices. Every matrix $x\in G_i$ is a distinct leaf attached to hub $h_i$ by an edge of weight $1$. There are three more edges $h_0h_i$ of weight $a_i>0$ for $i=1,2,3$. The resulting tree has $512+4=516$ nodes and $512+3=515$ edges, all of strictly positive weight.

For the primary certificate take
\[
(a_1,a_2,a_3)=(374,440,405).
\]
If $x\in G_i$ and $y\in G_j$ are distinct leaves, their distance is
\[
d(x,y)=2+\mathbf 1_{i\ne j}(a_i+a_j),\qquad a_0:=0.
\]
Equivalently, the cut decomposition consists of the 512 singleton cuts, each with weight $1$, and the three cluster cuts $G_1,G_2,G_3$, with respective weights $374,440,405$. The checker verifies these two descriptions against direct traversal of the actual 516-node tree for all 130816 unordered matrix pairs.

The exact original pair sums are
\[
Q_A(d)=-10208<0,\qquad Q_B(d)=-31712<0.
\]
Thus neither stated nonnegativity claim holds.

A second variant uses $(a_1,a_2,a_3)=(423,489,423)$ on precisely the same tree. It has only three distinct edge lengths, $1,423,489$, and gives
\[
Q_A(d)=-8448<0,\qquad Q_B(d)=-29952<0.
\]

## Reproduction

From `.ultramath/smwyex7pt/m4/` run:

```text
python3 refute_star.py
```

The complete output is saved in `star_verification_output.txt`. Its key lines are:

```text
cluster sizes (central,G1,G2,G3): (272, 152, 32, 56)
rank counts: [1, 49, 294, 168]
edge cuts: all 512 singleton cuts of weight 1, plus G1,G2,G3 with listed arm weights
arms (G1,G2,G3) = (374, 440, 405) ; nodes = 516; edges = 515; all weights positive
  all 130816 leaf pairs: actual-tree traversal = class formula = 515-cut reconstruction
  exact Q_A = -10208 ; exact Q_B = -31712
arms (G1,G2,G3) = (423, 489, 423) ; nodes = 516; edges = 515; all weights positive
  all 130816 leaf pairs: actual-tree traversal = class formula = 515-cut reconstruction
  exact Q_A = -8448 ; exact Q_B = -29952
VERDICT: simplified explicit tree metrics refute both claims
```

The minimum possible number of edges, weights, or distinct lengths over all counterexamples remains open; only simplification of this witness is claimed.
