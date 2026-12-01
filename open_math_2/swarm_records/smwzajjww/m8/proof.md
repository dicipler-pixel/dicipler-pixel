# The exact cyclic Face Lab for 16 marks

## Scope and status

This note treats **odd** cyclic moduli, in particular $n=319$, and sorted
representatives
$$0=a_0<a_1<\cdots<a_{k-1}<n.$$
All positive integer clearances below are exact rational computations. The
wall-completeness and polar-facet statements have self-contained proofs. No
integer Hamming escape is claimed here.

The reproducible implementation is `cyclic_face_lab.py`; the standalone UI is
`cyclic_face_lab.html`. Its exact data files are `cyclic_walls_k16.json`,
`dihedral_classes_k16.json`, and `tangent_normals_k16.json`.

## 1. Every directed difference is a cyclic arc (PROOF)

Define all $k$ positive cyclic gaps by
$$g_i=a_{i+1}-a_i\quad (i\bmod k),\qquad \sum_{i=0}^{k-1}g_i=n.$$
For a start $s$ and length $1\leq\ell\leq k-1$, define the proper cyclic arc
$$A(s,\ell)=g_s+g_{s+1}+\cdots+g_{s+\ell-1},$$
with indices modulo $k$. Then
$$0<A(s,\ell)=a_{s+\ell}-a_s\pmod n<n.$$
Conversely each ordered pair of distinct marks determines exactly one such arc.
Because both arc sums are in $(0,n)$, their directed differences agree modulo
$n$ if and only if their **integer** arc sums agree. No wrap information is
lost.

For odd $n$, an ordered pair $(i,j)$ and its reverse $(j,i)$ cannot collide:
that would imply $2(a_j-a_i)=0\pmod n$. Hence every non-Sidon configuration in
the positive open gap simplex lies on a wall
$$w\cdot g=0,\qquad w=\mathbf 1_A-\mathbf 1_B,$$
for two non-reverse arcs $A,B$. Comparing every such pair and reducing $w$ by
sign and common divisor gives a complete wall catalogue. Conversely an active
mixed-sign wall gives two equal directed differences. A comparison of nested
arcs whose coefficients have only one sign can hold only on the positivity
boundary, not in the open simplex.

## 2. Exact catalogue for $k=16$ (COMPUTATION)

The enumeration has the following counts.

| Object | Exact count |
|---|---:|
| Oriented proper arcs | 240 |
| Non-reverse unordered arc comparisons | 28,560 |
| Unique primitive arc equations up to sign | 9,184 |
| Mixed-sign interior collision walls | 5,320 |
| Nested-arc degenerate equations | 3,864 |
| Collision-wall orbits under rotation, reflection and sign | 196 |

The orbit-size distribution for the 196 collision classes is
$$140\cdot32+49\cdot16+7\cdot8=5320.$$
Here $28,560=\binom{240}{2}-120$.

### Independent checks

`validate_against_direct` does not reuse the wall enumeration to define a
collision. It starts with all directed mark-pair differences, constructs a
primitive normal directly from each pair of colliding ordered pairs, and
requires exact equality of active-normal sets. The checks passed for:

* all 1,144 sorted rulers with $3\leq k\leq7$ and odd $n\leq12$;
* 100 deterministic random 16-mark rulers in $\mathbf Z_{319}$ (seed 31916);
* the supplied 16-mark object.

The mathematical argument above, rather than these tests, supplies general
completeness.

## 3. Fixed-diameter 14D distances (PROOF and exact formulas)

Let the first $15$ gaps be the internal gaps and write
$$D=\sum_{i=0}^{14}g_i,\qquad g_{15}=n-D.$$
Fixing $D$ leaves the 14-dimensional tangent space
$$T=\left\{\delta\in\mathbf R^{15}:\sum_i\delta_i=0\right\}.$$
For a full wall $w$, put
$$v_i=w_i-w_{15}\quad(i<15),\qquad b=nw_{15}.$$
On the slice its residual is
$$r=v\cdot(g_0,\ldots,g_{14})+b=w\cdot g.$$
Its tangent gradient and exact distance are therefore
$$p_i=v_i-\frac1{15}\sum_jv_j,\qquad
\operatorname{dist}=\frac{|r|}{\|p\|}
=|r|\sqrt{\frac{15}{15\|v\|^2-(\sum v)^2}}.$$
Equivalently, $q=15v-(\sum v)\mathbf 1$ is an integral normal vector and
$$\operatorname{dist}=\frac{15|r|}{\|q\|},\qquad
\operatorname{dist}^2=\frac{15r^2}{15\|v\|^2-(\sum v)^2}.$$
The closest in-slice displacement to that wall is
$$\delta_i=-\frac{rq_i}{15\|v\|^2-(\sum v)^2},$$
provided the denominator is nonzero. The only fixed-$D$ parallel catalogue
wall is the wrap-collapse direction; internal positivity walls $g_i=0$ are
also checked separately by the program.

## 4. The exact aligned 14D solid (PROOF)

Projection makes some full-space walls parallel. There are exactly **4,200**
distinct primitive tangent-normal directions among the 5,320 collision walls.
The coalescence census is
$$3185\cdot1+910\cdot2+105\cdot3=5320.$$
All 15 internal positivity directions occur among these 4,200 directions.

Let $U$ contain one unit vector for each unoriented tangent direction and
define
$$Z=\operatorname{conv}\{\pm u:u\in U\},\qquad
Q=Z^\circ=\{x\in T:|u\cdot x|\leq1\ \text{for all }u\in U\}.$$
The normals have rank 14 modulo $1,000,003$, hence rational rank 14 and $Q$ is
bounded. For each $u\in U$, the point $x=u$ satisfies its own supporting
equation $u\cdot x=1$ and every other slab **strictly**, since no other normal
is parallel and Cauchy--Schwarz gives $|u'\cdot u|<1$. A sufficiently small
neighbourhood inside $u\cdot x=1$ consequently remains feasible. The same
argument applies to $-u$. Therefore these are genuine facets, and
$$\boxed{Q\text{ has exactly }2(4200)=8400\text{ facets}.}$$
This is an exact H-representation; no vertex enumeration is needed. Using the
facet normals as sample directions has zero alignment overestimate by
construction. This generalises the normal-alignment mechanism of the 34-face
five-mark lab; it does not claim the same combinatorics or number of vertices.

## 5. Exact measurements on the 238/240 object (COMPUTATION)

The 16 cyclic gaps are
$$(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7,2),$$
so $D=317$ and the wrap gap is $2$. Exactly one catalogue wall is active:
$$(g_0+g_1)-(g_{13}+g_{14}+g_{15})=54-54=0.$$
Its two arc witnesses have values $54$ and $54$, independently giving the
known repeated directed classes $54$ and $265$ and no others.

After eliminating the wrap gap its residual is
$$r=2(g_0+g_1)+\sum_{i=2}^{12}g_i-319,$$
and its primitive tangent normal is
$$(1,1,0,\ldots,0,-1,-1),$$
of Euclidean norm $2$. Any integer deformation off this wall makes the integer
residual nonzero, so its distance from the original point is at least $1/2$.
This is only a local metric lower bound, **not** a Sidon construction.

The three nearest non-active collision comparisons are:

| Arc values compared | Residual | Exact squared clearance | Decimal clearance |
|---|---:|---:|---:|
| $54\to230$ ($176$), $240\to96$ ($175$) | $-1$ | $5/62$ | $0.283980917$ |
| $14\to193$ ($179$), $193\to54$ ($180$) | $1$ | $5/58$ | $0.293610110$ |
| $0\to118$ ($118$), $193\to310$ ($117$) | $1$ | $15/164$ | $0.302429189$ |

Thus the nearest **non-active** collision wall has exact clearance
$$\boxed{\sqrt{5/62}\approx0.283980917}.$$
The unrestricted collision clearance is of course zero because the supplied
object lies on its known wall. For the first comparison the exact closest
rational tangent displacement is recorded in `cyclic_wall_results.json`; it
sums to zero and has squared norm $5/62$. Its coordinates are not integers and
landing on the comparison wall is not an escape.

## 6. What is and is not established

* **PROOF:** arc/wrap completeness at odd modulus; the distance formulas; the
  8,400-facet aligned polar construction once its normal set is supplied.
* **COMPUTATION:** all integer counts, the exact normal catalogue, rank and
  orbit checks, active-wall equality, and the three exact clearances above.
* **NOT CLAIMED:** a new Sidon ruler, a reciprocal-map invariant, or
  Hamming-4/5 rigidity. The HTML is a measurement and visualisation tool; an
  integer candidate still requires the separate directed-difference check.

The UI computes the same formulas in JavaScript and embeds all 5,320 collision
walls. Its three displayed axes are selectable orthonormal Helmert projections
of the exact 14D normals. Dots in that view are explicitly projections, not a
claim that a three-dimensional hull reproduces 14D geometry.

## Reproduction

```bash
python3 cyclic_face_lab.py
python3 build_face_lab.py
sha256sum -c SHA256SUMS
```

The generator uses only the Python standard library. The HTML needs no server,
package, network, or external JavaScript library. The embedded script passed a
QuickJS 1.19.4 syntax check and executed its default calculation and all three
draw modes under DOM/canvas mocks, producing 238 directed classes, one active
wall, non-active clearance 0.283981, and positivity clearance 1.035098. Real
browser rendering and pointer interaction remain untested.
