# The doubled class at 319 cannot be split by changing 1--3 marks

## Result and scope

Let
\[
S=\{0,54,265,193,118,260,96,230,259,227,317,149,14,248,240,310\}\subset\mathbb Z_{319}.
\]
There is **no 16-mark directed-difference Sidon set obtained from S by changing one, two, or three of its marks**. This is a complete finite result about the stipulated repair neighbourhood. It does not assert that an unrestricted 16-mark Sidon set modulo 319 does not exist, and it makes no claim about the other moduli.

## 1. Exact collision

Sorting S gives
\[
(0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317).
\]
The 240 ordered off-diagonal differences occupy 238 residues. There are 236 singleton residues and two double residues:
\[
54=0-265=54-0,\qquad 265=0-54=265-0\pmod{319}.
\]
Thus there is one doubled undirected circular-distance class, namely distance 54 on the pairs `{0,54}` and `{0,265}`, represented by two repeated directed residues, as required by the 238/240 count.

`audit/CyclicSidon.lean` gives a zero-sorry Lean certificate of the 240-pair cardinality, injectivity of the 16 marks, non-injectivity of the directed-difference map, and image cardinality 238. It uses kernel `by decide`, not `native_decide`. Running `lean CyclicSidon.lean` in that directory exits 0.

## 2. Complete replacement argument

Fix an exact replacement size `r in {1,2,3}`. Remove an r-set R from S, put K=S\R, and add r genuinely new marks B, disjoint from S, to obtain K union B.

The Sidon property is hereditary. If the final set is Sidon, then K is Sidon and, for every a in B, K union `{a}` is Sidon. Define E(K) to be all genuinely new one-mark Sidon extensions of K. A necessary condition for a final replacement is therefore |E(K)| >= r. This condition is checked for every possible retained core, so failure of it in all cases is sufficient for nonexistence.

`audit/repair_audit.py` enumerates all 16, 120, and 560 choices of R, tests every K by the full directed-difference predicate, and tests all 303 values outside S as possible extensions. It applies no collision-vertex filter, no symmetry reduction, and no assumption about which cores fail. The results are:

| r | all cores | Sidon cores | histogram of |E(K)| | total extensions | max |E(K)| | required |
|---|---:|---:|---|---:|---:|---:|
| 1 | 16 | 3 | 0:3 | 0 | 0 | 1 |
| 2 | 120 | 42 | 0:41, 1:1 | 1 | 1 | 2 |
| 3 | 560 | 274 | 0:215, 1:56, 2:3 | 62 | 2 | 3 |

Here each histogram entry `j:c` means that c Sidon cores have exactly j genuinely new extensions. In every row the maximum is strictly less than r, contradicting the necessary condition. Hence no exact r-mark replacement exists. Together with the known collision for r=0, this covers all replacements using at most three marks.

The unique positive size-two row is R=(54,149), E(K)={40}. The three size-three rows having two extensions are
```
R=(14,54,317), E(K)={145,191}
R=(54,149,193), E(K)={40,184}
R=(54,149,240), E(K)={40,217}.
```
All three still have fewer than three allowed extensions.

Evidence and reproduction:
* `audit/repair_audit.out` records the exhaustive table and certificate hash `8dafd67ad35c5db67fc41d62416bb00a36bb285cfd22c60baa2393295d747f69`.
* `audit/repair_certificate.json` contains all 319 Sidon-core rows. An independent loop in my run recomputed every one-mark extension set for every row and compared it exactly with the recorded set; all 319 rows passed. A separate recursive final-pair search agrees (`full_recursion_crosscheck.out`, reproduced independently by m5/m10).

This enumeration is the completeness argument; the geometric considerations below are not needed for the negative result.

## 3. What Jeromie's Face Lab sees

The sorted cyclic gaps are
\[
g=(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7,2),\qquad\sum_i g_i=319.
\]
A circle of 16 marks has 16 gaps, so the fixed-sum tangent space has dimension 15. Fixing the wrap gap g15=2 gives the brief's literal 15-gap, dimension-14 model. Both models were built and checked with exact rational arithmetic.

There are C(120,2)=7140 pair-comparison walls before removing nested-support equalities, and 5339 nonnested mixed-sign walls. The unique active wall is
\[
w\cdot g=g_0+g_1-g_{13}-g_{14}-g_{15}=54-54=0,
\]
equivalently `(0,2)` versus `(0,13)` in lexicographically indexed unordered pairs. It is exactly the `{0,54}`/`{0,265}` defect. Its distance is zero. The closest nonzero walls have distances about 0.2773500981 in the full model and 0.2839809171 in the fixed-diameter model. Full and fixed projected active-normal squared norms are respectively 79/16 and 4.

The full active-wall normal lift is
\[
v=(17,17,1,1,1,1,1,1,1,1,1,1,1,-15,-15,-15),\qquad\sum_i v_i=0,
\]
with active residual derivative 79. Exact ray enumeration gives first new walls at t=1/48 in the +v direction and at t=1/49 in the -v direction. Thus small real deformations leave the active wall without hitting another wall, in the ranges 0<t<1/48 and -1/49<t<0. In the fixed-diameter model the corresponding intervals are 0<t<1/60 and -1/45<t<0.

Therefore the polytope does **not** trap the real gap vector, and the literal all-wall strict-increase LP having margin zero is not a rigidity theorem. Increasing all coordinate distances is already incompatible with the fixed-gap sum, and decreasing the distance to an inactive wall does not mean crossing it. On the other hand, these particular continuous collision-free rays contain no integral-gap point before their first new wall (lattice spacings 1 and 1/15 in the two models). Real wall steering supplies no repair here. See `audit/face_shape.out`, `audit/verify_rays.out`, and the wall TSV files.

## 4. What Jeromie's Eye 3 sees

### Unmodified readers

The 120 positive differences of the sorted **integer** marks are all distinct. Hence the original integer traces 2-4(b-a)^2 are all distinct: Eye 3 regards S as an integer Sidon ruler and misses the cyclic wrap defect.

Reducing this quadratic trace modulo 319 gives only 79 values among 120 pairs (39 singletons, 39 doubles, one triple). In particular trace 141 belongs to `(0,54)`, `(0,265)`, and `(118,317)`. This reader cannot certify cyclic Sidon: modulo 319=11*29 there are only 90 squares including zero, so only 89 possible traces of nonzero differences. Every 16-mark set consequently has at least 120-89=31 excess quadratic-trace occurrences. CRT creates equal squares without global equality or negation.

Cubing directed residues does not fix this: cubing permutes Z_319 because gcd(3,10)=gcd(3,28)=1. It merely relabels the same 238 directed difference residues.

### A separating modified charge reader

Assign
\[
q_a=(1,u_a),\qquad u_a=e^{2\pi i a/319},
\]
and use the squared-chord trace kernel
\[
\tau(a,b)=2-4|q_a-q_b|^2
 =8\cos(2\pi(a-b)/319)-6.
\]
This is explicitly a modified trace kernel, not a claim about unspecified original matrices M(q). For an unordered pair put
\[
\rho(a,b)=\min((a-b)\bmod319,(b-a)\bmod319)\in\{1,\ldots,159\}.
\]
Since cosine is strictly decreasing on [0,pi] and 2*pi*rho/319<pi, the trace is injective on all 159 undirected cyclic difference classes. Therefore a 16-mark set is directed-difference cyclic Sidon if and only if its 120 unordered-pair chord traces are distinct.

For S there are exactly 119 traces: 118 singleton traces and one double at rho=54, precisely on `{0,54}` and `{0,265}`. Its real value is approximately -2.1142515329930225. An exact finite-ring alternative is 2-4*rho^3 mod 319; its sole doubled value is 171.

The four-charge energy also separates the object:
\[
E(S)=16^2+236+2\cdot2^2=500,
\]
whereas every 16-mark cyclic Sidon set has E=16^2+240=496.

`audit/charge_reader.py`, `audit/reader_check.out`, and an independent standard-library recheck reproduce the counts 120 integer traces, 79 naive quadratic traces, 119 chord traces, 119 exact rho-cubic traces, and energy 500.

## 5. External constructions checked (not part of nonexistence)

The literature name for this object is a modular Golomb ruler. Buratti--Stinson, arXiv:2007.01908, gives the basic equivalences and near-k^2 nonexistence theorems; those theorems do not apply at (319,16). Davydov et al., arXiv:1312.3837, Table 6.1, records order-16 cyclic configurations at 313, 317, 318 and all 320--354, giving Ec(16)<=320 while leaving 319 outside the listed existence range. This omission is not a nonexistence theorem.

My scoped direct scans found no 319 witness among all unit multipliers and circle cuts of the published Bose--Chowla (255,16) or Ruzsa (272,16) families (best excess four directed differences in each). `ruzsa_scan.cpp` and `ruzsa19_319.log` additionally exhaust all 5,651,208 multiplier/cut/two-deletion choices from Ruzsa's 18-mark ruler modulo 342, finding best excess 12. These negative search results are computations only and prove nothing about arbitrary rulers.

## Evidence status

* **PROOF:** the hereditary-extension reduction and its completeness, chord-trace injectivity and criterion, the 89-square bound, cubing permutation, energy identity, and the explanation why real wall geometry is not integer rigidity.
* **COMPUTATION:** exhaustive core/extension table, independent certificate recheck, exact wall/ray calculations, trace spectra, Lean kernel decisions, and scoped published-family scans.
* **GUESS:** none. No unrestricted nonexistence result and no witness at the other moduli is claimed.
