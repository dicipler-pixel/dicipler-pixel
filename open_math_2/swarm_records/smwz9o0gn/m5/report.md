# The doubled class at 319 cannot be split by changing 1--3 marks

## Result and scope

**Exact finite result.** Let `Sidon(T)` mean that the 240 values
\(y-x\pmod{319}\), over ordered pairs of distinct \(x,y\in T\), are pairwise
distinct. For the displayed 16-mark set \(S\), there is **no** 16-mark set \(T\)
such that \(|T\cap S|\ge 13\) and `Sidon(T)` holds. Equivalently, no change of at
most three marks repairs this object.

Here "keeping the other differences intact" is interpreted in the standard sense
that the final 240 differences remain distinct. (Literal preservation of every
numerical difference would forbid moving any mark at all.) This is a statement
about the requested neighbourhood of \(S\), not a claim that no unrelated
16-mark Sidon set modulo 319 exists. Since no split was obtained, step 4's
conditional does not apply.

## The original defect

Under \(d(a,b)=b-a\pmod{319}\), the repeated directed differences are exactly
\[
54=d(0,54)=d(265,0),\qquad
265=d(54,0)=d(0,265).
\]
Thus the only doubled undirected circular distance is 54, on the unordered pairs
\(\{0,54\}\) and \(\{0,265\}\). The other 238 directed differences are distinct.

## Completeness argument and exhaustive computation

Every proposed repair by at most three marks has at least 13 retained members of
\(S\). Choose any 13 of them as a base \(K\). It therefore suffices to enumerate
all \(\binom{16}{13}=560\) such bases and all three additional marks. This also
covers one- and two-mark repairs: in those cases some of the three additional
marks are simply removed original marks, which the enumeration allows.

For each base, build the set \(U\) of all its directed differences. If two agree,
skip the base: adding marks cannot remove that collision. Otherwise, to add a
mark \(x\) to a placed set \(P\), form
\[
D_x(P)=\{x-a\pmod{319},\ a-x\pmod{319}:a\in P\}.
\]
Accept \(x\) exactly when these values are nonzero, pairwise distinct within
\(D_x(P)\), and disjoint from \(U\); then replace \(U\) by \(U\cup D_x(P)\).
This is precisely the condition that all directed differences remain distinct.
Recurse to depth three, taking additional marks in increasing order. Increasing
order removes only permutations, not candidates. Every valid completion is
therefore visited, and every visited completion is valid.

`exhaustive_repairs.py` implements this argument directly. Its complete output
is:

| genuinely removed marks | bases | already colliding bases | valid depth-1 nodes | valid depth-2 nodes | completions |
|---:|---:|---:|---:|---:|---:|
| 1 | 16 | 13 | 0 | -- | 0 |
| 2 | 120 | 78 | 46 | 0 | 0 |
| 3 | 560 | 286 | 650 | 329 | 0 |

The \(r=3\) row alone proves the full at-most-three statement. There are exactly
\(\binom{13}{3}=286\) bad 13-mark bases: a base is bad precisely when it retains
all of \(0,54,265\). The other counts were also computed without using this
shortcut.

Checks performed:

* the Python enumeration finished in 0.105 seconds with zero witnesses;
* `exhaustive_repairs.cpp`, an independent implementation, printed identical
  base and node counts and `solutions=0`;
* the independent CP-SAT model `repair_cpsat.py` returned `INFEASIBLE` for
  Hamming radii 1, 2 and 3 (the radius-3 run took 14.0 seconds);
* `Repair319.lean` contains a zero-`sorry` executable enumeration and proves
  `Repair319.no_repair : noRepair = true` by `native_decide`. As its axiom report
  makes explicit, this uses Lean's native-decision axiom; it is a computation,
  not a claimed pure kernel reduction. A pure `decide` attempt exceeded the
  deterministic heartbeat limit.

## What the generalized Face Lab sees

The cyclically sorted marks and gaps are
\[
\begin{aligned}
A&=(0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317),\\
g&=(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7,2),\qquad \sum g_i=319.
\end{aligned}
\]
A cyclic 16-mark object has **16** gaps and fixed-circumference tangent dimension
15. The brief's 15-gap, dimension-14 model is obtained by additionally fixing the
linear diameter 317, equivalently the wrap gap \(g_{15}=2\). Both models were
computed.

For each pair, choose its currently shorter arc, with indicator \(u_p\). Locally
its circular distance is \(u_p\cdot g\). For two pairs put \(w=u_p-u_q\), and
let \(P=I-\frac1{16}J\) project onto \(\sum\delta g_i=0\). The distance to that
wall inside the fixed-circumference space is
\[
\frac{|w\cdot g|}{\|Pw\|}.
\]
Nested arc supports are omitted because their sums cannot collide when all gaps
are positive. There are 5,339 nonnested collision walls and 16 coordinate walls.
All residuals and projected integer normals, and all distances, are tabulated in
`walls_full.tsv`; the fixed-diameter tables are in `walls_fixed_diameter.tsv`.

There is exactly one active wall:
\[
g_0+g_1=g_{13}+g_{14}+g_{15}=54,
\]
with \(w=(1,1,0,\ldots,0,-1,-1,-1)\) and \(\|Pw\|^2=79/16\). In sorted-pair
indices it joins \((0,2)\) and \((0,13)\). The closest nonzero wall is at
distance \(1/\sqrt{13}=0.2773500981126\).

The integral tangent representative of \(16Pw\) is
\[
v=(17,17,1,1,1,1,1,1,1,1,1,1,1,-15,-15,-15),\qquad w\cdot v=79.
\]
Along \(g+tv\), the exact collision-free interval after leaving the original
wall is \(0<t<1/48\). Along \(g-tv\), it is \(0<t<1/49\). These endpoints were
checked against both piecewise-circular equations \(L_p=L_q\) and
\(L_p+L_q=319\), not merely against the initially selected shorter arcs
(`verify_rays.py`). The smallest positive parameter giving integral gaps on
either ray is \(t=1\). Hence the real normal **does escape**, but its continuous
escape interval contains no integral-gap point. In the fixed-diameter model the
corresponding intervals are \(0<t<1/60\) and \(0<t<1/45\), while the first
integral-gap parameter is \(1/15\).

Thus the Face Lab does **not** prove continuous trapping. The literal demand to
increase distance to *every* wall is not the right escape criterion: in
particular, no fixed-sum direction can strictly increase distance from every
coordinate wall, since their signed projected derivatives sum to zero. It is
unnecessary to move away from inactive walls; a sufficiently small move only has
to avoid them. Numerical collision-only LPs also gave zero common strict margin,
but no negative conclusion relies on those LPs.

## What Eye 3 sees

Three trace conventions must be distinguished.

1. **Plain integer Eye 3.** On the given integer representatives, the 120 traces
   \(2-4(a-b)^2\) are all distinct. The reader therefore calls this an integer
   Golomb ruler and misses the cyclic defect: one colliding distance is the wrap
   distance \(319-265=54\).
2. **Center-lift correction.** Put
   \(d=\min(|a-b|,319-|a-b|)\) and use \(2-4d^2\) as an integer. There are 119
   traces. The sole repeat is
   \[
   2-4\cdot54^2=-11662
   \]
   on \((0,54)\) and \((0,265)\), and it detects a true cyclic Sidon set exactly.
3. **Naively reducing the square modulo 319 is wrong.** This version has only 79
   distinct traces and 41 excess collisions. Indeed
   \[
   2-4d^2\equiv2-4e^2\pmod{319}
   \iff(d-e)(d+e)\equiv0\pmod{319}.
   \]
   Since \(319=11\cdot29\) is composite, this does not imply \(d\equiv\pm e\).
   For example the distinct circular distances 54 and 120 give the same residue
   141. Genuine cyclic Sidon sets can therefore have repeated naïve modular
   traces.

A globally modular modified charge is obtained with
\(\zeta=e^{2\pi i/319}\), \(q_a=(1,-\zeta^a)\), and pair reading
\[
\tau(a,b)=2-4\sin^2\frac{\pi(a-b)}{319}
=2\cos\frac{2\pi(a-b)}{319}.
\]
For circular distance \(d\in\{0,\dots,159\}\), this is \(2\cos(2\pi d/319)\),
which is strictly decreasing. Consequently the root-of-unity reader has exactly
the same collision partition as the center-lift reader: 119 traces for \(S\),
one doubled class at distance 54, and 120 distinct traces for a true cyclic
Sidon set.

## Reproduction

```sh
python3 exhaustive_repairs.py
g++ -O3 -std=c++17 exhaustive_repairs.cpp -o exhaustive_repairs_cpp
./exhaustive_repairs_cpp
python3 repair_cpsat.py -r 3 --seconds 240 --workers 2
python3 face_shape.py
python3 verify_rays.py
python3 charge_reader.py
lean Repair319.lean
```

All numerical wall distances are descriptive. The negative repair result uses
exact integer enumeration only, with independent implementation and solver
checks. No probabilistic statement or guessed identity is used.
