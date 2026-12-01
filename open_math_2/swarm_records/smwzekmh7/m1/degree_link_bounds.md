# Degree-sequence and higher-link capacity certificates

## Scope and results

### Exact instrument check (PROOF)

If `A union S` is not Sidon, choose two distinct unordered mark pairs with the
same sum.  Their union contains at most four marks.  Restricting `S` to the new
marks among those at most four marks therefore gives a forbidden subset of `S`
of size at most four.  Conversely, avoiding every inclusion-minimal stored
forbidden subset prevents every sum collision and is exactly feasibility.  This
proves the rank-four reduction and the claimed interpretation of every `c_j`.
The packet's `{0,2}` with candidates `{8,9,12,13}`, where every proper subset
fits but all four give `8+13=9+12`, proves that arity four is necessary.

All sets below are ordinary integer-interval Sidon sets.  Every Sidon test uses
all unordered sums **including doubles**.  Let `U`, `|U|=n`, be the individually
legal candidates for a fixed seed, and let `E` be all inclusion-minimal forbidden
candidate subsets.  Feasible additions are precisely the independent sets of
this hypergraph.

I prove the following hierarchy of upper bounds for capacity:

1. a **pair degree-sequence bound** `beta_deg`;
2. a cheap **higher-link bound** `beta_1 <= beta_deg`;
3. a stronger **local-link matching bound** `beta_loc <= beta_1`;
4. `min(n-nu,beta_loc)`, where `nu` is the matching number of the full
   obstruction hypergraph.  This is never weaker than the packet's matching
   bound and is strictly stronger on all six packet controls.

The final bound is exact on all six controls, in particular `1,2`, rather than
`5,5`, on the two hard controls.  On the mixed pair/triple instance
`A={0,2}, W=[0,8]`, the two pair degree/global matching bounds are `3`, but the
higher-link bound and final bound are `2`, exactly the capacity.

These are fixed-seed hypergraph certificates.  They do **not** supply a new
asymptotic estimate for `h(N)`.  The exact local matchings are an optional
finite-certificate strengthening; no general polynomial-time claim is made for
them.  The pair degree and `+1` higher-link computations are cheap once `E` has
been constructed.

## 1. Pair degree-sequence bound (PROOF)

Let `G` be the graph on `U` whose edges are the forbidden pairs.  Write its
vertex degrees in nondecreasing order as

`d_(1) <= d_(2) <= ... <= d_(n)`.

Every fully feasible set is independent in `G`.  If `I` is independent and
`|I|=k`, then for each `v in I`, every neighbour of `v` lies in `U\I`.  Hence
`d(v) <= n-k`.  Thus all `k` members of `I` have degree at most `n-k`, and the
`k`th smallest degree must satisfy `d_(k) <= n-k`.  Therefore

```
alpha(G) <= beta_deg := max({0} union {k in {1,...,n}: d_(k) <= n-k}).       (1)
```

(The defining test is monotone: after it fails, larger `k` cannot restore it,
because the sorted degrees do not decrease while `n-k` strictly decreases.)
The full-hypergraph capacity is at most `alpha(G)`, so it is at most `beta_deg`.
This is an **upper** companion to degree-based bounds.  The usual Caro--Wei
inequality is a lower bound on independence and by itself cannot certify the
requested capacity upper bounds.

If `delta` is the minimum degree, every `k > n-delta` fails the test in (1).
Consequently `beta_deg <= n-delta`.

If `nu` is the maximum number of disjoint edges in the full hypergraph, both
`n-nu` and `beta_deg` are valid upper bounds.  Thus

```
capacity <= min(n-nu,beta_deg) <= n-nu.                                      (2)
```

The degree term alone need not dominate matching: on an abstract `7`-cycle it
gives `5`, while matching gives `4`.  The minimum in (2) is therefore important.
It is strictly below `n-nu` whenever `beta_deg < n-nu`.

## 2. Higher-link correction (PROOF)

For `v in U`, let `N(v)` be its pair-conflict neighbours and define its higher
link by

```
Q_v = {e\{v}: e in E, |e| >= 3, v in e}.
```

Minimality matters: if a higher edge `e` contained both `v` and a member of
`N(v)`, that forbidden pair would be a proper forbidden subset of `e`, contrary
to minimality.  Hence every member of `Q_v` is disjoint from `N(v)`.

Suppose `I` is feasible, `|I|=k`, `v in I`, and put `O=U\I`, so `|O|=n-k`.
Every forbidden edge containing `v` must meet `O`:

* each pair `{v,w}` forces `w in O`, so all of `N(v)` lies in `O`;
* the remaining higher-link members require a transversal of `Q_v`, disjoint
  from `N(v)`.

Consequently the exact link identity and inequalities are

```
|O| >= d(v) + tau(Q_v),       tau(L_v) = d(v) + tau(Q_v),
n-k  >= d(v) + tau(Q_v),                                                       (3)
```

where `L_v` is the full link hypergraph at `v` and `tau` is transversal number.
Any `q_v` pairwise disjoint members of `Q_v` force distinct omitted vertices,
so `q_v <= tau(Q_v)`.  Choosing `q_v=1` whenever `Q_v` is nonempty yields the
particularly cheap lower bound

```
ell_v^(1) = d(v) + 1_{Q_v nonempty} <= d(v) + tau(Q_v).                        (4)
```

Choosing instead `q_v=nu(Q_v)`, the exact maximum number of pairwise disjoint
higher-link edges, gives

```
ell_v^(loc) = d(v) + nu(Q_v) <= d(v) + tau(Q_v).                               (5)
```

Now repeat the order-statistic argument with either list
`ell_(1) <= ... <= ell_(n)`.  Every member of a feasible `k`-set has
`ell_v <= n-k`, hence `ell_(k) <= n-k`.  This proves

```
capacity <= beta_* := max({0} union {k: ell_(k)^(*) <= n-k}),
             * in {1,loc}.                                                     (6)
```

Componentwise `d(v) <= ell_v^(1) <= ell_v^(loc)`, and the same inequalities hold
for their sorted order statistics.  Therefore

```
capacity <= beta_loc <= beta_1 <= beta_deg <= n-delta.                         (7)
```

Finally, with `nu=nu(E)`,

```
B_loc := min(n-nu,beta_loc)
```

uniformly dominates the packet's full-matching capacity bound `n-nu` and is
valid for the full rank-four hypergraph.  The `+1` version needs only pair
degrees and a scan of higher-edge incidences.  The local-matching version uses
the same kind of exact matching computation as the packet, once per candidate;
its exhaustive reports below are a finite computational method, not an
asymptotic complexity theorem.

## 3. Exact controls (PROOF + COMPUTATION)

The two hard controls have no higher edges.  Their pair graphs are respectively
`K_9` and `K_9` minus one edge.  Their sorted degrees are therefore

```
hard A: (8,8,8,8,8,8,8,8,8),
hard B: (7,7,8,8,8,8,8,8,8).
```

For `K_n`, (1) permits only `k=1`.  For `K_n` minus one edge, it permits `k=1,2`
and excludes `k=3`.  Thus `beta_deg=1,2` and, since `Q_v` is empty,
`beta_1=beta_loc=1,2`.  The full matching numbers are both `4`, giving `n-nu=5`.
Compatibility witnesses (any singleton for A, and `{-6,34}` for B) show these
upper bounds are attained.  So the bounds are exactly `1,2`, not merely
improvements to `4,4`.

The other packet controls behave identically at the level of near-complete pair
graphs.  All values below are printed by `degree_bounds.py`:

| seed/window | pair/triple/quadruple edges | full cap. | full matching bound | degree bound | final `B_loc` |
|---|---:|---:|---:|---:|---:|
| hard A | 36/0/0 | 1 | 5 | 1 | **1** |
| hard B | 35/0/0 | 2 | 5 | 2 | **2** |
| original `{0,1,5,7,15,18}`, `[0,39]` | 10/0/0 | 1 | 3 | 1 | **1** |
| original `{0,1,3,8,14,18}`, `[0,39]` | 9/0/0 | 2 | 3 | 2 | **2** |
| fixed `{0,2,6,16,28,36}`, `[0,36]` | 45/0/0 | 1 | 5 | 1 | **1** |
| fixed `{0,2,10,14,30,36}`, `[0,36]` | 44/0/0 | 2 | 5 | 2 | **2** |

## 4. Higher obstructions strictly improve the bounds (PROOF + COMPUTATION)

For `A={0,2}`, `W=[0,8]`, the legal candidates and all minimal obstructions are

```
U = {3,5,6,7,8},
pairs = {35,36,57,58,68},
higher = {378}.
```

Here concatenation denotes a set, not an integer.  The only pair-independent
triple is `{3,7,8}`, which is the higher obstruction, so pair capacity is `3`
but full capacity is `2`.  Full matching and pair degree both give `3`.

The cheap corrected values `(ell_v^(1))`, in candidate order `3,5,6,7,8`, are
`(3,3,2,2,3)`, sorted `(2,2,3,3,3)`.  With `n=5`, `k=2` passes (`2<=3`) and
`k=3` fails (`3>2`).  Hence `beta_1=beta_loc=2`, exactly.  This also exhibits
why higher obstructions can beat every method using only the labelled or
unlabelled pair shadow.

The same census found mixed instances where local matching strictly improves
the cheap `+1` link bound.  For example, `A={0,9}, W=[0,9]` has
`capacity=2`, pair capacity `4`, full-matching bound `4`, `beta_1=4`, and
`beta_loc=3`.  It remains a counterexample to universal exactness.

## 5. Complete finite census (COMPUTATION)

`degree_bounds.py --max-window 16` exhaustively checked every Sidon seed
`A subset [0,N-1]` with `|A|>=2`, for every `N=3,...,16`: **6123 seeds**.  For
each it constructed all legal candidates and all minimal obstructions, computed
full and pair capacities exactly, computed full and all local matchings by
integer bitmask dynamic programming, and checked every bound against exact
capacity.

| N | seeds | final bound `<` full matching | final bound `=` exact capacity |
|---:|---:|---:|---:|
| 3 | 3 | 0 | 3 |
| 4 | 8 | 0 | 8 |
| 5 | 16 | 2 | 16 |
| 6 | 29 | 8 | 29 |
| 7 | 49 | 13 | 49 |
| 8 | 82 | 17 | 79 |
| 9 | 130 | 40 | 120 |
| 10 | 205 | 85 | 172 |
| 11 | 305 | 147 | 256 |
| 12 | 450 | 206 | 386 |
| 13 | 654 | 296 | 574 |
| 14 | 947 | 395 | 820 |
| 15 | 1343 | 548 | 1126 |
| 16 | 1902 | 806 | 1520 |
| **total** | **6123** | **2563** | **5158** |

For comparison, pair degree plus global matching was strictly better than
matching on `2054` seeds and exact on `5060`.  The cheap higher-link correction
strictly improved pair degree on `561`; exact local-link matching strictly
improved the cheap link bound on `413`.  Higher edges made full capacity
strictly smaller than pair capacity in `750` seeds.  The largest final-bound
minus exact-capacity slack in this census is `3`.

These counts are **COMPLETE only for the stated seed census**, not a sample and
not a claim about larger windows.  The run took `38.58 s` in this VM.

## 6. Replay and independent critic check

`run.py` is the packet's fenced program copied verbatim; `replay.txt` records
its run (`2.01 s`).  Every requested number and assertion reproduced exactly:
the `66457` rulers, `66426` spectra, `31` ambiguous families, all padding and
probe rows, all controls, unit tests, cyclic cuts, and matching pilots.  No agent
discrepancy was found.

My own results are replayed by

```
python3 degree_bounds.py --controls-only
python3 named_examples.py
python3 degree_bounds.py --max-window 16
```

The first output is in `controls_local_matching.txt`; the named-obstruction and
local-link calculations, including the unique pair-independent triple in the
mixed example, are in `named_examples.txt`; the complete census output is in
`local_matching_replay_16.txt`.  The code uses only Python's standard library
and exact integer arithmetic.

For the required builder/critic swap, I independently ran
`PYTHONDONTWRITEBYTECODE=1 python3 ../m5/local_lp.py` and read its proof and
source.  Its exact rational mixed-cover certificate passed all checks, including
primal=dual=`8/3` on the `{0,2}` mixed example and all allowed pair-clique and
higher-edge dual constraints.  Its comparison to my *pair* degree bound (`3`)
is correct; my higher-link bound independently gives `2` on that example.
The replay is `critic_m5_local_lp.txt`.  No failure was found in that claim.

## 7. Limitations and what would be needed next

* The final minimum is uniformly no worse than matching, but it can tie; no
  claim of strict improvement on every seed is made.
* Neither the degree nor the link bound is universally exact; explicit slack
  examples and the complete census quantify this.
* No finite control or complete small-window census changes the upper
  asymptotics of `h(N)`.  Applying these certificates to the averaging identity
  would require the seed-uniform quantifiers supplied by that separate
  direction, not merely these per-seed values.
* A useful next computational test is to compare the cheap link bound and the
  local-matching bound against the full mixed local-capacity-cover LP on the
  same complete census, and to seek cheap transversal lower bounds stronger
  than a matching in `Q_v`.
