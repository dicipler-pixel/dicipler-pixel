# Exact scope of the seed-uniform capacity step

All statements here concern the ordinary interval problem in
`W_N={0,...,N-1}` and unordered sums with doubles included.  For a Sidon seed
`A`, write `cap(A,W_N)=max{j:c_j(A,W_N)>0}`, and let `R_s(N)` be the set of all
`s`-mark Sidon rulers in `W_N`, `M_s(N)=|R_s(N)|`.  Thus `h(N)=max{s:M_s(N)>0}`.

## 1. Double counting and exact vanishing criteria (PROOF)

Fix `0<=s<k` and put `t=k-s`.  Then

```
    sum_{A in R_s(N)} c_t(A,W_N) = binom(k,s) M_k(N).          (1)
```

Indeed, the left side counts pairs `(A,S)` for which `A` is an `s`-mark Sidon
set, `S` has `t` marks, and `A union S` is Sidon.  Writing `R=A union S`, these
are exactly pairs consisting of a `k`-mark ruler `R` and an `s`-subset `A` of
`R`; `S` is then uniquely `R\A`.  Each `R` occurs `binom(k,s)` times.

The following consequences have no omitted seed quantifiers.

1. **Uniform capacity criterion.** If
   `cap(A,W_N) <= k-s-1` for every `A in R_s(N)`, then every term on the left
   of (1) is zero, so `M_k(N)=0`.  There can be no exceptional seed.

2. **Strict-total criterion.** Suppose integer or real upper bounds
   `c_t(A,W_N)<=b_A` are proved for every `A in R_s(N)`.  If
   `sum_A b_A < binom(k,s)`, then `M_k(N)=0`: otherwise (1) would be at least
   `binom(k,s)`.  More generally,

   ```
       M_k(N) <= floor( (sum_A b_A) / binom(k,s) ).                 (2)
   ```

   In particular, an average bound strictly below
   `binom(k,s)/M_s(N)` on `c_t`, averaged over all `s`-mark Sidon seeds, rules
   out every `k`-mark ruler.  The true sum is never a small positive residue:
   it is either zero or a positive multiple of `binom(k,s)`.

3. **Support criterion.** Let
   `E_{k,s}={A in R_s(N):c_{k-s}(A,W_N)>0}`.  Equivalently, these are the seeds
   with `cap(A,W_N)>=k-s`.  If
   `|E_{k,s}|<binom(k,s)`, then `M_k(N)=0`, because any one `k`-mark ruler has
   `binom(k,s)` distinct `s`-subsets and every one belongs to `E_{k,s}`.
   This is the precise allowance for exceptional seeds: trapping one seed, or
   any unstated proportion of them, is not enough by itself.

A capacity bound `cap(A)<=q` by itself only gives the vanishing information
`c_t(A)=0` for `t>q`; it does not by itself give a useful numerical bound on
`c_t` for `t<=q`, since many alternative feasible extensions can exist.

### The hard controls illustrate the quantifier (COMPUTATION)

In `W=[-10,41]`, take `s=6,k=8,t=2`.  The replay gives
`cap({0,2,7,18,22,31})=1`, hence `c_2=0`, while
`B={0,2,15,20,24,31}` has `c_2(B)=1`, witnessed by `S={-6,34}`.  Thus A is
trapped for this `(k,s)` but B is not.  In fact `B union S` is an 8-mark ruler,
so the full sum in (1) is at least `binom(8,6)=28`; trapping A alone gives no
upper information on all 8-mark rulers.  This is a finite illustration only,
not a computation of `h(52)`.

### Why the forbidden hypergraph has edges of size at most four (PROOF)

Suppose A is Sidon and A union S is not.  Choose two different unordered mark
pairs, doubles allowed, having the same sum.  Their union contains at most
four marks.  Let T be the marks of S occurring in that union.  Then A union T
already has the collision, so T is a forbidden subset of S and `|T|<=4`.  If S
is inclusion-minimal forbidden, necessarily T=S, proving the edge-size bound.
The replay's unit test `A={0,2}`, `S={8,9,12,13}` has every proper subset
feasible but `8+13=9+12`; thus size four is necessary in general.

## 2. What a uniform capacity estimate says about h (PROOF)

For every integer `0<=s<=h(N)`, there is the exact identity

```
    max_{A in R_s(N)} cap(A,W_N) = h(N)-s.                       (3)
```

For the upper direction, any extension of A is a ruler in `W_N`, so
`|A|+cap(A)<=h(N)`.  For the lower direction, take an optimal ruler R of size
`h(N)` and any `s`-subset A of R.  The remaining `h(N)-s` marks form a
feasible extension of A.

Consequently, if a proved estimate `cap(A,W_N)<=Q(N,s)` holds for **every**
`A in R_s(N)`, with `Q(N,s)>=0`, then

```
    h(N) <= s+Q(N,s).                                             (4)
```

If `s>h(N)` this is trivial; otherwise it is (3).  For a proposed integer k,
the sum in (1) vanishes whenever `k-s>Q(N,s)`.  In particular, to exclude
all k above `sqrt(N)+c N^(1/4)`, it suffices to choose `s=s(N)` and prove,
**uniformly over all s(N)-mark seeds**,

```
    cap(A,W_N) <= sqrt(N)-s(N)+c N^(1/4)+O(1).                    (5)
```

Then `h(N)<=sqrt(N)+c N^(1/4)+O(1)`.  This is only a consequence of such a
capacity theorem; this report does not prove (5).

For the full prize upper estimate, one convenient exact formulation is the
following family.  Let `s_N=floor(sqrt(N))`.  If for every `epsilon>0` there
are `C_epsilon,N_epsilon` such that, for all `N>=N_epsilon` and **every**
`A in R_{s_N}(N)`,

```
    cap(A,W_N) <= C_epsilon N^epsilon,                            (6)
```

then `h(N)<=sqrt(N)+C_epsilon N^epsilon+1`.  Conversely, an upper estimate
for `h(N)` of this form immediately bounds every such capacity via (3).
Thus (6) is essentially a reformulation of the desired upper estimate, not a
weaker average consequence.  Equation (3) also prevents a small fixed seed
size from making the problem easier: for every fixed `s<=h(N)`, some seed has
capacity exactly `h(N)-s`.

## 3. The fixed-seed-size asymptotic threshold (PROOF)

The averaging threshold in criterion 2 is especially severe when s is fixed.
For fixed s, all but `O_s(N^(s-1))` of the `binom(N,s)` integer s-subsets are
Sidon: non-Sidonicity imposes one of finitely many nontrivial linear sum
equalities, each lowering the dimension of labelled choices by at least one.
Therefore

```
    M_s(N) = binom(N,s) (1-O_s(1/N)).                             (7)
```

If `k/sqrt(N)->1` with s fixed, then

```
    binom(k,s)/M_s(N) ~ (k/N)^s ~ N^(-s/2).                       (8)
```

So a pointwise uniform bound `c_{k-s}(A)<=b_N` can make `sum_A b_N` smaller
than `binom(k,s)` only in a degenerate way.  If `b_N>=1`, then by (7)-(8)
`M_s(N)b_N` is asymptotically much larger than `binom(k,s)`.  If
`b_N<binom(k,s)/M_s(N)`, then eventually `b_N<1`; since c is an integer, the
pointwise bound already forces every `c_{k-s}(A)` to be zero.  Hence no
nontrivial constant nonzero per-seed bound, summed uniformly over all seeds,
can exploit the strict-total criterion for fixed s.  A nonuniform version
must instead bound seed-dependent contributions, or prove that the number of
extendable seeds is less than `binom(k,s)`.  By (8), the support criterion
requires the extendable seeds to have relative density below approximately
`N^(-s/2)` among all s-mark Sidon seeds.  Merely trapping a constant fraction
does not meet this support test.

This is a witnessed limitation of the averaging shortcut, not a claim that
the capacity instrument itself cannot work.  For s growing with N, (7)-(8)
need not hold and the exact formulas (1)-(4) must be used with the actual
`M_s(N)`.

## 4. Exhaustive finite verification (COMPLETE COMPUTATION)

`uniform_check.py` uses only the standard library and exact integers.  It
enumerates every interval Sidon ruler for `N=1,...,16`, independently computes
all extension polynomials `c_j` from every seed by backtracking, and checks:

* every instance of (1) with `0<=s<k<=h(N)`;
* equation (3) for every `0<=s<=h(N)`;
* the equivalence of positive extension count and capacity support;
* the support lower bound `|E_{k,s}|>=binom(k,s)` whenever a k-ruler exists;
* absence of extensions to every size greater than h(N).

Every enumerated ruler is also tested with unordered sums including doubles.
The run completed in 0.63 s.  Two output excerpts:

```
N=12: h=5; M_0,...,M_5 = [1,12,66,190,190,4]
    max capacities for s=0,...,5: [5,4,3,2,1,0]
N=16: h=5; M_0,...,M_5 = [1,16,120,504,958,320]
    max capacities for s=0,...,5: [5,4,3,2,1,0]
```

The search is COMPLETE for N<=16.  No claim is made for larger N from this
computation.

## Reproduction

Run `python3 run.py > replay.txt` for the packet replay and
`python3 uniform_check.py > uniform_check.out` for the independent exhaustive
checks.  The packet replay completed in 2.02 s and reproduced every expected
number and assertion without discrepancy.
