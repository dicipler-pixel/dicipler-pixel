# Exact refinement theorem around the equality zero faces

## Scope

This is a new finite exact exclusion, **not** a proof of the full 16-point
assertion.  It looks for a negative tree pseudometric.  Such a negative could
be approximated by a positive-edge tree metric, rationalised and scaled.

For a split use any of its two complementary indicator sets.  Put

\[
 q(A)=\sum_{x\in A,y\notin A}c(x-y),\qquad
 H(A,B)=\frac{q(A)+q(B)-q(A\triangle B)}2.
\]

For edge cuts \(A_e\) with weights \(w_e\),
\(Q=\sum_e q(A_e)w_e^2+2\sum_{e<f}H(A_e,A_f)w_ew_f\).
The code computes \(q(A)=36|A|-1_A^TC1_A\) by exact integer dynamic
programming.  Split masks are canonicalised by the absence of point 15.
Compatibility is tested by disjointness after optional complementation.

## Equality bases and symmetry

`find_zero_bases.py` enumerates all
\(\binom{16}{7}280=3,203,200\) cluster stars of class sizes \((7,3,3,3)\).
Exactly 32 unlabelled split bases have \(S_1=81,S_2=90\), hence \(Q=0\) for
internal weights \((1,1,1)\).  `zero_bases.txt` lists them and includes the
archived base `(50,1284,28663)`.

`zero_base_orbits.py` constructs all 72 invertible linear rank-preserving
maps and all 16 translations.  Under the resulting 1152 permutations these 32
bases form **one orbit**.  It therefore suffices to test representative
`(7,4672,30591)`.  Every base has 526 other compatible splits (including
singleton pendant cuts).

## Exact active-set test

For a fixed laminar family, minimise its quadratic form on the projective
simplex \(w_e\ge0\).  On a nonsingular active principal block \(M\), KKT gives
\(Mw=\lambda1\).  If \(R=\operatorname{adj}(M)1\) and \(S=1^TR\), then
\(w=R/S\) and the value is \(\det(M)/S\).  The code rejects a candidate unless
all \(R_i/S\) are strictly positive and reports a negative iff the value is
negative.

Singular blocks need no omission argument based on numerical ranks: on an
interior minimiser, motion along a nonzero kernel vector leaves the
homogeneous form constant.  Follow that line until a weight becomes zero and
renormalise.  A negative minimum therefore reaches a strictly smaller active
face.  Ultimately it reaches a nonsingular tested block (a one-edge block has
\(q\ge24>0\)).

All determinants use exact fraction-free Bareiss arithmetic in signed 128 bit.
An independent permutation-expansion determinant agreed on 20,000 pseudo-
random matrices at every tested order through seven.

## Exhaustive results

Each entry below concerns the zero base plus the stated number of *additional*
pairwise-compatible splits.  Proper faces with fewer additional splits were
already tested at the preceding level.

| additional splits | compatible families | exact active supports tested | negative |
|---|---:|---:|---:|
| 2 | 35,751 | 1,108,281 (all subfaces) | 0 |
| 3 | 1,024,260 | 8,194,080 | 0 |
| 4 | 16,947,726 | 135,581,808 | 0 |

The four-split run therefore includes forms with seven total active cuts.
By the one-orbit calculation the conclusion applies to every one of the 32
bases.  `zero_refine2_all` independently repeated the pair calculation on all
32 bases (35,464,992 supports); `zero_refine3_all 32` did so for triples
(262,210,560 supports), with the same result.

Exact commands and terminal outputs:

```text
$ python3 find_zero_bases.py
partitions 3203200 zero bases 32
contains archive base True

$ python3 zero_base_orbits.py
linear rank-preserving 72
affine permutations 1152
orbits 1 sizes [32]

$ g++ -O3 -std=c++17 zero_refine2_all.cpp -o zero_refine2_all
$ ./zero_refine2_all
SELFTEST determinant matrices=20000 mismatches=0
DONE bases=32 pairs=1144032 supports=35464992 negative=0

$ g++ -O3 -std=c++17 zero_refine3_all.cpp -o zero_refine3_all
$ ./zero_refine3_all 32
SELFTEST determinant matrices=20000 mismatches=0
DONE bases=32 triples=32776320 supports=262210560 negative=0

$ g++ -O3 -std=c++17 zero_refine4.cpp -o zero_refine4
$ ./zero_refine4
SELFTEST determinant matrices=20000 mismatches=0
DONE quadruples=16947726 supports=135581808 negative=0
```

Full logs are in `zero_refine2_all.out`, `zero_refine3_all.out`, and
`zero_refine4.out`.

## Exact remaining gap

No counterexample was found.  This says nothing about tree forms unrelated to
these equality bases or requiring five or more additional compatible splits;
consequently arbitrary non-star trees are still open.  Neither this
enumeration nor the supplementary random searches is a global copositivity
proof.

For reference, a separate recurring positive non-star face had cut matrix

\[
\begin{pmatrix}
36&-9&-9&-9&-15\\-9&36&-9&-9&-15\\
-9&-9&36&-9&-15\\-9&-9&-9&36&-15\\
-15&-15&-15&-15&108
\end{pmatrix}.
\]
At four pendant weights \(41\) and one internal weight \(23\), direct exact
substitution gives \(Q=4488\); with weights normalised to sum one this is
\(24/187=0.1283422459893048\), the minimum seen in those searches, not a
lower bound for all trees.
