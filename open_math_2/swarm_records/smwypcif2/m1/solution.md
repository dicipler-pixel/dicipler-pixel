# Singer-lift bonus at $v=307$

## Exact construction and diameter

`python3 singer307.py` constructs $\mathbb F_{17^3}$ using the cubic
$x^3+x+3$ over $\mathbb F_{17}$. The script checks that this cubic has no root
(and hence is irreducible) and that $x^{4912}=1$, $x^{2456}\ne1$, and
$x^{16}\ne1$. Since $4912=2^4\cdot307$, $x$ is primitive.

Taking exponents modulo $307$ for which
$\operatorname{Tr}_{\mathbb F_{17^3}/\mathbb F_{17}}(x^i)=0$ gives
$$
D=\{1,13,17,41,73,83,106,177,183,191,192,194,221,228,241,246,267,289\}.
$$
There are $18$ marks. Enumeration of all $18\cdot17=306$ ordered differences
shows that every nonzero residue modulo $307$ occurs exactly once.

For any 18-subset of $\mathbb Z_{307}$, its minimum integer span over all cyclic
translates is $307-g$, where $g$ is its largest gap between consecutive cyclic
marks: rotate so that this gap is the omitted part at the end. The script finds
$g=71$ and therefore the **exact minimum translate diameter $236$** for $D$.
A minimizing translate is
$$
\{0,6,14,15,17,44,51,64,69,90,112,131,143,147,171,203,213,236\}.
$$
The diameter of the initially displayed representatives is $288$.

As an additional exhaustive computation, the script checks every nonzero
multiplier $u\in\mathbb Z_{307}$ (all $306$ are units, since $307$ is prime),
and determines every image's minimum over cyclic translates by the same gap
formula. The smallest diameter is **216**, attained at $u=61$ by
$$
B=\{0,2,10,22,53,56,82,83,89,98,130,148,153,167,188,192,205,216\}.
$$
All $153$ positive integer differences of $B$ are distinct, and all $306$
directed differences modulo $307$ are distinct. No multiplier/translate image
has diameter at most $153$. The best computed integer lift consequently works
only from $n\ge2(216)+1=433$, not throughout the band $307\ldots342$.

## Universal proof that the requested diameter $\le153$ is impossible

The negative conclusion does not depend on restricting to multipliers of one
Singer set. Suppose **any** 18-mark integer Sidon set $X=\{x_1,\ldots,x_{18}\}$
had diameter at most $153$. Its $\binom{18}{2}=153$ positive differences are
distinct integers in $[1,153]$, so its diameter is exactly $153$ and those
differences are precisely $1,2,\ldots,153$.

Put $S=\sum_i x_i$. Expanding the pairwise square identity gives
$$
\sum_{i<j}(x_j-x_i)^2=18\sum_i x_i^2-S^2.
$$
The left side would be
$$
\sum_{d=1}^{153}d^2=\frac{153\cdot154\cdot307}{6}=1,205,589\equiv3\pmod9.
$$
But the right side is $-S^2\pmod9$, which can only lie in
$\{0,2,5,8\}\pmod9$, never $3$. Contradiction. No 18-mark integer Sidon set
of diameter $\le153$ exists, Singer-derived or otherwise. In particular, the
proposed deduction $C(n)\ge18$ for every $n\ge307$ cannot be obtained from a
Singer translate of diameter $\le153$.

## Reproduction and scope

Run, from this member directory:

```sh
python3 singer307.py
```

Its complete checked output is in `singer307.out`. The key lines are:

```text
directed differences: 306 total, 306 distinct; all nonzero residues occur once
D: exact minimum integer diameter over all cyclic translates=236
306 unit multipliers checked; minimum of their minimum diameters=216
number of multiplier/translate equivalents with diameter <=153: 0
best integer lift: 153 positive differences, 153 distinct, diameter=216
universal diameter<=153 obstruction: sum squares=1205589 ==3 (mod 9), but -S^2 mod 9 lies in [0, 2, 5, 8]
```

This solves the bonus negatively. It does not settle any $16$-mark existence
question at $v=308,\ldots,342$, so those remain the band gap.
