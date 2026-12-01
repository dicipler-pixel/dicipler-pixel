# Exact inertia certificates for compatible capacity

**Status.** The results below are **PROOFS** for every fixed seed and window, together with **COMPLETE COMPUTATIONS** in explicitly bounded populations. They give fixed-seed capacity bounds only. They do **not** give an asymptotic improvement for Erdős problem 30.

## 1. The exact hypergraph and its pair shadow

All Sidon tests mean that the sums of distinct *unordered* mark pairs, including doubles, are distinct. Let `U` be all individually legal candidates. For every candidate subset `S`, `A ∪ S` fails Sidonicity exactly when `S` contains a minimal forbidden edge.

Indeed, a failed instance has two different unordered mark pairs with equal sums. Their total support has at most four marks. Discarding seed marks from this support leaves a forbidden candidate set of size at most four; it is nonempty because `A` is Sidon. Minimality gives the other direction. Thus all minimal edges have size 2, 3, or 4 (singletons are absent by definition of `U`), and the feasible sets are exactly the independent sets of this hypergraph. The supplied quadruple test proves that arity four is necessary.

Let `G2` be the graph whose vertices are `U` and whose edges are the incompatible pairs, and let `alpha2` be its independence number. Then

```
full capacity <= alpha2.
```

Higher obstructions are needed exactly because this inequality can be strict.

## 2. PROOF: weighted-inertia bound

Let `X` be any real symmetric matrix indexed by `U` such that

* its diagonal is zero; and
* `X[u,v]=0` whenever `u,v` are distinct and **not** adjacent in `G2`.

Off-diagonal entries on conflict edges are arbitrary—not necessarily positive or equal. Let `n+`, `n0`, `n-` count its positive, zero, and negative eigenvalues. Define

```
b(X) = n0 + min(n+, n-).
```

**Theorem.** The full compatible capacity is at most `b(X)`. More generally, `c_j=0` for every `j>b(X)`.

**Proof.** Every fully feasible `S` is independent in `G2`, so the principal block `X[S,S]` is zero. Put `r=|S|`. Cauchy interlacing of this `r`-by-`r` zero principal block, with eigenvalues in descending order, shows that the top `r` eigenvalues of `X` are nonnegative and the bottom `r` are nonpositive. Consequently `r <= n+ + n0` and `r <= n- + n0`. This proves the theorem. The case `X=M`, the ordinary adjacency matrix, is the unweighted inertia bound.

In particular, every admissible weighted matrix gives the implication

```
capacity <= alpha2 <= b(X).
```

Therefore several matrices, degree bounds, clique-cover bounds, and matching bounds may always be combined by taking their minimum. No optimization over weights is required for validity: every single exact-arithmetic matrix is itself a certificate.

### Exact, not floating-point, inertia

`spectral_capacity.py` computes inertia with exact rational arithmetic. A nonzero diagonal pivot contributes its sign and is eliminated by a Schur-complement congruence. If all diagonal entries vanish but some off-diagonal entry `a` is nonzero, the pivot `[[0,a],[a,0]]` contributes one positive and one negative eigenvalue and is eliminated by the analogous two-column Schur complement. If neither pivot exists, the remaining matrix is zero. Sylvester's law of inertia justifies each step. All matrix operations use `fractions.Fraction`; floating-point eigenvalues make no appearance in the certifying code.

## 3. COMPUTATION: both required controls are exact

The standalone run gives the following results in the window `[-10,41]`:

| seed | pair graph | inertia `(n+,n0,n-)` | inertia bound | full capacity | full-hypergraph matching bound |
|---|---|---:|---:|---:|---:|
| `{0,2,7,18,22,31}` | `K9` | `(1,0,8)` | **1** | **1** | 5 |
| `{0,2,15,20,24,31}` | `K9` minus the edge `{-6,34}` | `(1,1,7)` | **2** | **2** | 5 |

The seeds have respectively 36 and 35 minimal obstructions, all of size two. The first obstruction set also proves that no compatible pair exists. In the second, `{-6,34}` is a compatible pair and certifies the lower bound two. Hence these bounds are sharp, not merely improvements on matching.

For `K9`, the eigenvalues are `8` and `-1` with multiplicity eight. For `K9-e`, the difference of the two nonadjacent endpoint vectors is a null vector, sum-zero vectors on the other seven vertices give eigenvalue `-1` with multiplicity six, and the remaining two-dimensional symmetric block has one positive and one negative eigenvalue. This independently explains both inertia rows.

## 4. PROOF/COMPUTATION: weighting can strictly improve ordinary inertia

Take the complete window instance

```
A = {0,6}, W = [0,6], U = {1,2,4,5}.
```

Its conflict graph is the four-cycle with edges `{1,2},{2,4},{4,5},{5,1}`. Ordinary adjacency has inertia `(1,2,1)`, hence bound three, whereas degree and matching bounds already give two. In the displayed vertex order, choose

```
X = [[ 0,10, 0, 9],
     [10, 0,14, 0],
     [ 0,14, 0,10],
     [ 9, 0,10, 0]].
```

Its characteristic polynomial is exactly

```
lambda^4 - 477 lambda^2 + 676.
```

The quadratic in `t=lambda^2` has positive discriminant `224825`, sum `477`, and product `676`, so both its roots are positive. Thus `X` has two positive and two negative eigenvalues and no zero eigenvalue. Its inertia bound is exactly two. The set `{1,4}` is feasible: the ten sums of `{0,1,4,6}` are

```
0, 1, 2, 4, 5, 6, 7, 8, 10, 12.
```

The weighted certificate is therefore tight.

As an exploratory—not exhaustive—weight search, 32 deterministic integer-weight schemes were tested on each initially loose unweighted instance in the population below. They improved 73 of 98 instances and reached `alpha2` in 33. No optimality or impossibility claim is made for the other instances. The normalized-adjacency weights `1/(degree(u)*degree(v))` improved none of the 1,324 instances; this particular normalization was abandoned as unhelpful in the tested scope, not proved useless generally.

## 5. COMPLETE finite comparison

The exhaustive population consists of every Sidon seed

```
A=(0,...,D), 1<=D<=18, 2<=|A|<=5,
```

with full candidate set in `W=[0,D]`. Both orientations are present when asymmetric; no early stopping or sampling occurs. There are **1,324** such seeds. Exact full capacity and pair independence were enumerated, exact matching was computed by dynamic programming, and inertia was computed as above.

The three quantities split exhaustively as follows:

| strictness pattern | number of seeds |
|---|---:|
| `capacity < alpha2 < inertia bound` | 54 |
| `capacity < alpha2 = inertia bound` | 11 |
| `capacity = alpha2 < inertia bound` | 44 |
| `capacity = alpha2 = inertia bound` | 1,215 |

Hence inertia equals `alpha2` on 1,226 seeds and is strictly loose on 98. Higher obstructions make `capacity<alpha2` on 65 seeds; in all 65, the full hypergraph strictly beats **every** pair-only weighted-inertia certificate, because such a certificate is always at least `alpha2`.

Against the packet's full-hypergraph matching bound:

| comparison | number of seeds |
|---|---:|
| inertia strictly sharper | 438 |
| equal | 880 |
| matching strictly sharper | 6 |

Thus inertia is not uniformly stronger than matching in this finite population, although it is much sharper on the two required controls. Combining by a minimum is valid.

Two concrete higher-obstruction witnesses are:

* `A={0,8}`, `W=[0,8]`: capacity two, `alpha2=3`, inertia three. The pair-independent triple `{1,5,6}` is forbidden by `0+6=1+5`; the triple `{2,3,7}` is forbidden by `8+2=3+7`.
* `A={0,9}`, `W=[0,9]`: capacity two, `alpha2=4`, unweighted inertia six. This is a witnessed slack example, not evidence of a general estimate.

The supplied sharp-arity tests also replay: with `A={0,3}` and candidate universe `{1,7,8}`, every pair fits but `0+8=1+7` forces capacity two instead of three; with `A={0,2}` and `{8,9,12,13}`, every proper subset fits but `8+13=9+12` forces capacity three instead of four.

## 6. Critic check: degree and inertia do not dominate each other

On the same complete 1,324-seed population, inertia and the board's degree-order bound tie 1,271 times, inertia is sharper 31 times, and degree is sharper 22 times.

* Degree sharper: `A={0,6}`, the four-cycle above, gives degree two and unweighted inertia three.
* Inertia sharper: `A={0,8}` gives inertia three and degree four, with full capacity two.

These are counterexamples to any claim of pairwise dominance inferred from the hard controls alone. The valid uniform bound is their minimum (and may include other proved certificates).

## 7. Exact scope for any global conclusion

These matrices depend only on the seed's cheaply constructed legal-candidate and pair-conflict data. Exact inertia is a finite rational computation; no exact independence number is needed to obtain the upper bound. Exact independence and matching are computed here solely to test sharpness.

For an interval `W`, a putative `k`-mark ruler and an `s`-mark subseed leave a feasible extension of size `k-s`. Consequently, if one proves `b(A,W)<k-s` for **every** `s`-mark Sidon seed `A⊂W`, no such `k`-mark ruler exists. A single trapped seed proves nothing about unrestricted `h(N)`. The present experiments supply no such all-seed asymptotic estimate and no `N^epsilon` conclusion.

## 8. Replay

From `.ultramath/smwzekmh7/m8/`:

```bash
python3 run.py                                  # full required packet replay
python3 spectral_capacity.py                   # exact controls and unit tests
python3 spectral_capacity.py --scan 18 --examples 12
python3 weighted_scan.py                       # deterministic weight experiment
python3 normalized_scan.py                     # recorded no-gain normalization
python3 compare_degree.py                      # degree/inertia critic check
```

All certifying scripts use only the Python standard library and exact integer/rational arithmetic. Outputs are in `replay.txt`, `spectral_controls.txt`, `spectral_scan18.txt`, `weighted_scan18.txt`, `normalized_scan18.txt`, and `compare_degree18.txt`. On this VM the full sequence takes well under a minute after the packet replay.
