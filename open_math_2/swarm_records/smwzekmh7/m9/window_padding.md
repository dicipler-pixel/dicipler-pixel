# Fixed-seed window padding: exact calculus and two no-go bounds

All statements below concern ordinary integer Sidon sets: different unordered
sums, **including doubles**, are distinct.  Let `A` be an `s`-mark Sidon seed
in a window `W` of `N` consecutive integers, let `U(A,W)` be its individually
legal candidate sites, and let `cap(A,W)` be its exact remaining capacity.
The asymptotic claims in Sections 4--5 are for a **fixed seed `A`** (or the
explicitly stated seed-size regime); they are not uniform in a growing seed
unless that is said explicitly.

## 0. Packet replay (COMPUTATION, COMPLETE)

`run.py` and `packet.md` were copied into this directory.  The command

```
python3 run.py > replay.txt
```

completed in 2.631 s, exit 0.  Every requested printed value and assertion
reproduced: 66457 normalized rulers, 66426 spectra classes, 31 ambiguous
families with histogram `{2:31}`; padding rows 18/8/7, 21/14/13, 23/16/15,
20/16/13, 22/20/17; training 14/frozen probes/14 separated and held-out 17/3;
both hard witnesses and their candidate lists; both unit tests; both cyclic
cut checks; original and fixed-endpoint controls; and matching-pilot rows
`[36,0,0],1,1,5` and `[35,0,0],2,2,5`.  There is no replay discrepancy.

## 1. Padding restricts one fixed integer-line system (PROOF)

The test for Sidonicity of `A union S` depends on `A,S`, but not on `W`.
Thus, for a fixed `A`, all windows give induced restrictions of one candidate
hypergraph on the integers.  If `W subset W'`, then

```
U(A,W) subset U(A,W'),    c_j(A,W) <= c_j(A,W')    (j>=0),
cap(A,W) <= cap(A,W').
```

Old candidates and old obstructions never change under padding; only new
vertices and obstructions incident to them appear.  Translation and reflection
of the seed together with the window preserve every `c_j`.

Consequently, no finite bound depending only on `s` and `diam(A)` can hold for
a fixed seed in arbitrarily padded windows (Sections 3 and 5 show capacity is
unbounded).  A bound must use window size or other data that changes with it.
Padding monotonicity also cannot be used to turn an extension in a larger
window into one in the original window.

## 2. The singleton candidates have an exact finite complement (PROOF)

Define

```
F(A) = {b+c-a : b,c,a in A}
       union { (a+b)/2 : a,b in A and a+b is even }.
```

The second set is integer-valued by definition.  Then, for every integer `x`,

```
A union {x} is Sidon and x not in A    <=>    x not in F(A).
```

Indeed, with one new mark the only possible collisions are `x+a=b+c` and
`2x=a+b` (including repeated old marks).  Sums `x+a` are automatically
distinct from one another.  The first equation is exactly `x=b+c-a`, and the
second is the half-sum condition.  Choosing `b=c=a=x` in the first formula
when `x in A` shows `A subset F(A)`.  Therefore

```
U(A,W) = W \ F(A),        c_1(A,W) = N - |W intersect F(A)|.       (1)
```

Let `m=min A`, `M=max A`, and `d=M-m`.  Directly from the formula,

```
F(A) subset [m-d,M+d],                                              (2)
|F(A)| <= s^2(s+1)/2 + s(s+1)/2 = s(s+1)^2/2.                       (3)
```

The first term in (3) counts unordered `(b,c)` and a choice of `a`; the second
counts unordered `(a,b)`.  In particular,

```
N - s(s+1)^2/2 <= c_1(A,W) <= N-s.                                  (4)
```

For a normalized seed `A=(0,...,d)` and symmetric padding
`W_p=[-p,d+p]`, (2) says that every integer outside `[-d,2d]` is individually
legal.  Once `p>=d`, the window contains all of `F(A)`, so (1) becomes the exact
affine formula `c_1=2p+d+1-|F(A)|`.

## 3. A compulsory lower bound for every capacity certificate (PROOF)

Let `S` be a largest feasible extension of `A`, and put `B=A union S`,
`k=|B|=s+cap(A,W)`.  No site of `W\B` can be individually legal for `B`:
otherwise it would enlarge `S`.  Applying Section 2 to `B` gives `W subset
F(B)`.  Hence, by (3),

```
N <= |F(B)| <= k(k+1)^2/2.                                          (5)
```

Define `rho(N)` to be the least positive integer `k` satisfying
`k(k+1)^2 >= 2N`.  Then, uniformly over all `s`-mark seeds,

```
cap(A,W) >= rho(N)-s.                                               (6)
```

(The right side can of course be clipped at zero.)  For fixed `s`,
`rho(N)=(2N)^(1/3)+O(1)`, so every seed has capacity at least
`(2N)^(1/3)+O_s(1)`.  In particular, a proposed upper bound `Q(N,s)` valid for
**every** `s`-mark seed must satisfy `Q(N,s)>=rho(N)-s`.  For fixed `s`, an
`O(N^epsilon)` upper estimate with `epsilon<1/3` is impossible.

For an upper comparison, a `k`-mark ruler in an `N`-site interval has
`binom(k,2)<=N-1`, because all positive directed differences are distinct.
This gives the elementary range

```
rho(N)-s <= cap(A,W) <= floor((1+sqrt(8N-7))/2)-s.                 (7)
```

Equation (7) is a limitation/result on fixed-seed capacity, not a new upper
estimate for `h(N)`.

## 4. Pair shadows become arbitrarily loose under padding (PROOF)

For `x<y` in `U(A,W)`, exhaustive inspection of collisions with exactly two
new marks leaves only

1. `y-x=delta` for some positive `delta in Delta(A)` (`x+a=y+b`);
2. `x+y=sigma` for some `sigma in A+A` (doubles in `A+A` included);
3. `2x=y+a` or `2y=x+a` for some `a in A`.

Every other collision is either impossible, uses only one new mark (already
excluded by `F(A)`), or uses at least three new marks.  These three forms
therefore define exactly the pair-conflict graph `G_2(A,W)`.

For a fixed vertex `x`, form 1 supplies at most `2|Delta(A)|=s(s-1)` neighbors,
form 2 at most `|A+A|=s(s+1)/2`, and form 3 at most `2s` (the neighbor on either
side of each equation).  Thus

```
Delta(G_2) <= s(s-1)+s(s+1)/2+2s = 3s(s+1)/2.                       (8)
```

Writing `n=c_1`, Caro--Wei (or just greedy independence) gives

```
alpha(G_2) >= sum_x 1/(deg(x)+1) >= n/(Delta(G_2)+1)
            >= 2n/(3s^2+3s+2).                                      (9)
```

Every fully feasible extension is independent in `G_2`, so
`cap<=alpha(G_2)`.  Moreover, every certificate `B` that upper-bounds pair
independence--the exact shadow bound, matching, clique covers, pair-only LP,
or spectral/inertia certificates--has `cap<=alpha(G_2)<=B`.  It therefore also
satisfies the lower bound (9).

Now take any sequence of seeds with `s=o(N^(1/4))`.  Equations (3)--(4) imply
`n=N-O(s^3)=(1-o(1))N`, while (9) gives
`alpha(G_2)>=2n/(3s^2+3s+2)=omega(sqrt N)`.  On the other hand, the elementary
difference count gives `cap=O(sqrt N)`.  Consequently, uniformly in this
regime,

```
cap(A,W) / alpha(G_2(A,W)) -> 0.                                   (10)
```

This is a proved asymptotic failure mode: pair-only certificates cannot be
sharp, or even have the `O(sqrt N)` scale of true capacity, for fixed seeds or
more generally for seed sizes `s=o(N^(1/4))`.  Higher obstructions must
destroy the large independent sets guaranteed by (9).

**Exact scope.**  When `s` is comparable to `sqrt N`, (9) is only a constant
lower bound and (10) does not follow.  This argument does not rule out useful
pair certificates in the near-maximal-seed regime, does not contradict their
exactness on the two hard controls, and does not solve any upper estimate for
`h(N)`.

## 5. All fixed-order extension counts have generic leading terms (PROOF)

Fix `A` and `j`, and let the window length `N` grow.  Let `E_m=E_m(A,W)` count
minimal forbidden `m`-sets.  Minimality gives `2<=m<=4`.  Each such set
satisfies a nontrivial integer affine collision equation whose coefficients
and constant come from one of finitely many patterns (for fixed `A,m`).  One
new-mark variable can be eliminated from each equation, so

```
E_m = O_{A,m}(N^(m-1)),      m=2,3,4.                              (11)
```

Every forbidden `j`-subset of `U` contains at least one minimal obstruction.
Union counting, followed by (11), yields

```
0 <= binom(n,j)-c_j
  <= sum_{m=2}^{min(4,j)} E_m binom(n-m,j-m)
  = O_{A,j}(N^(j-1)).                                               (12)
```

Since `n=N+O_A(1)` by (1), this proves, for every **fixed** `j`,

```
c_j(A,W) = N^j/j! + O_{A,j}(N^(j-1)).                              (13)
```

In symmetric normalized padding, equivalently,
`c_j=(2p)^j/j!+O_{A,j}(p^(j-1))`.  Thus `c_j>0` eventually for every fixed
`j`, independently confirming that fixed-seed capacity is unbounded under
padding.  The constants in (11)--(13) are not asserted uniform in `A` or `j`;
(13) cannot be extrapolated to the prize regime `j~sqrt N` or `j~N^(1/4)`.

The pair classification gives a more explicit second-order statement.  For
normalised `A` and large symmetric padding `p`, each difference template adds
two pair edges per unit of `p`, each sum template adds one, and each double
template adds one, apart from finitely many exclusions caused by `F(A)` and
finite overlaps between templates.  Hence there are `p_0(A)` and an integer
`beta_A` such that for `p>=p_0(A)`

```
m_2(p) := |E(G_2)| = K_s p + beta_A,
K_s = 2 binom(s,2)+binom(s+1,2)+s = s(3s+1)/2,
c_2(p) = binom(2p+d+1-|F(A)|,2)-m_2(p).                            (14)
```

For six-mark seeds, `K_6=57`.  No universal value of `p_0(A)` is claimed here.

## 6. Exact computations and explicit higher-arity witnesses

Run

```
python3 padding_calculus.py > padding_calculus.out
```

The final checked run completed in 69.305 s, exit 0, using only the standard
library.  It establishes the following, with the stated finite scopes.

* **COMPLETE:** formula (1) was independently checked against the unordered-sum
  test for every one of the 66457 census rulers at all five packet paddings:
  332285 seed-window instances.  The largest observed `|F|` was 94, versus the
  proved six-mark bound 147.
* **COMPLETE:** the three-form pair test was checked pair by pair against the
  independent unordered-sum test for all 62 rulers in the 31 ambiguous
  families at all five paddings: 310 graphs and 35623 total graph edges.  The
  largest observed degree was 32, versus bound 63.
* For each hard seed, `|F|=66`.  At `p=124,125,126`, direct brute-force pair
  counts confirmed (14) and `m_2(p+1)-m_2(p)=57`.  The respective rows
  `(p,c_1,m_2,57p-m_2)` for seed `A={0,2,7,18,22,31}` are
  `(124,214,5003,2065)`, `(125,216,5060,2065)`,
  `(126,218,5117,2065)`.  For `B={0,2,15,20,24,31}` they are
  `(124,214,5010,2058)`, `(125,216,5067,2058)`,
  `(126,218,5117,2058)`.  These three consecutive checks per seed do not by
  themselves identify a general affine-stabilization point.
* In `W=[-248,279]` (528 sites), each hard seed has `c_1=462`.  A deterministic
  greedy construction produced a 27-mark `G_2`-independent set; every one of
  its pairs was then independently checked with the seed.  In contrast, (7)
  gives `cap<=26`.  Both sets contain a certified **minimal** higher
  obstruction, with every proper subset independently checked Sidon:

  - for `A`, `T={-244,-236,-219,-211}` is a quadruple obstruction and
    `(-244)+(-211)=(-236)+(-219)=-455`;
  - for `B`, `T={-247,-226,-19}` is a triple obstruction and
    `(-247)+2=(-226)+(-19)=-245`.

  These are exact finite witnesses of (10)'s mechanism, not asymptotic
  computations of `alpha` or `cap` in these windows.  The greedy independent
  sets are not claimed maximum, and no large-window capacity is claimed exact.

## 7. Bearing on the uniform step

For a putative `k`-mark ruler, every `s`-subseed still has to have a feasible
`(k-s)`-extension in the **original** window.  The results here supply exact
padding identities, compulsory lower behavior of any uniform capacity bound,
and a regime where pair shadows provably cannot provide the desired scale.
They do not supply the required upper bound for all seeds, do not make any
double-counting sum vanish, and do not improve the published upper coefficient
or the prize estimate.
