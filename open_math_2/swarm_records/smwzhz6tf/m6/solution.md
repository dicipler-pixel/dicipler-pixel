# Outside-wall loss: exact algebra, large-padding law, and scope

All computations use exact integers and unordered sums **including doubles**.
No result here is an asymptotic upper estimate for `h(N)`.

## 1. Notation and the one-left/one-right theorem (PROOF)

Let `A` be an `s`-mark Sidon set, normalized as `0,D in A subset [0,D]`.
For `p>=1`, put

```
L_p = {x in [-p,-1] : A union {x} is Sidon},
R_p = {y in [D+1,D+p] : A union {y} is Sidon},
S = A+A = {a+b : a,b in A}.
```

Write `l=|L_p|`, `r=|R_p|`, and define the cross-joint count and wall loss by

```
c2_cross = # {(x,y) in L_p x R_p : A union {x,y} is Sidon},
W_p      = # {(x,y) in L_p x R_p : x+y in S}.
```

For two individually legal marks `x<0`, `y>D`, every collision not already
present in one-mark extensions has one of three nontrivial forms.

* `2x=y+a` gives `y=2x-a<0`, impossible; `2y=x+a` gives
  `x=2y-a>2D-D=D`, also impossible.
* `x+a=y+b` gives `|x-y|=|a-b|`, but `|x-y|>D` and `|a-b|<=D`.
* Every other mixed equation is impossible or tautological, leaving exactly
  `x+y=a+b`. Equivalently, `P=a-x` and `Q=y-b` satisfy `P=Q`.

Thus

```
c2_cross = lr - W_p.                                             (1)
```

Since `P+Q>0`, `(P-Q)/(P+Q)=0` is exactly the collision condition. The scalar
zero alone does not name the responsible marks; retaining `P,Q` (or `a,b`)
does. Since `A` is Sidon, a sum `s in S` has one responsible unordered old pair,
with `a,b` interchanged giving the same pair when `a!=b`.

For an integer dilation `lambda>0` and translation `t`, the transformed seed
`lambda A+t` and corresponding marks `lambda x+t, lambda y+t` satisfy the
transformed equations and have the same individual/joint legality. Translation
of the whole window preserves all counts, and reflection swaps left and right.
Dilation does **not** generally preserve full totals: even with padding
`lambda p`, the new window contains integer sites outside the dilation grid.
Only the corresponding grid-restricted placement maps are identified. For
arbitrary inside marks, or two new marks on the same side, the full sum,
difference, and double forms reappear:

```
u+v=a+b,     u+a=v+b,     2u=v+a or 2v=u+a.                     (2)
```

## 2. The proposed `binom(c1,2)-c2` identity is false in general

The correct identity depends on which candidate pairs `c2` counts. For one
mark on each side it is (1), with denominator `lr`, **not**
`binom(l+r,2)`. If instead `U=L_p union R_p`, `c1_out=l+r`, and `c2_out` counts
all feasible unordered pairs in `U`, define the same-side losses

```
E_LL = binom(l,2)-c2_LL,   E_RR = binom(r,2)-c2_RR.
```

Then the exact decomposition is

```
binom(c1_out,2)-c2_out = W_p + E_LL + E_RR.                      (3)
```

Consequently the proposed identification of total outside loss with `W_p`
holds precisely when `E_LL=E_RR=0`; it is not a theorem for all outside marks.
Using full-window `c1,c2` also includes inside candidates and sides not
occurring in (3).

A minimal counterexample is `A={0,2}`. Both `-3` and `-1` are individually
legal, but their joint extension has

```
(-3)+2 = (-1)+0 = -1.
```

At `p=4`, direct enumeration gives

```
(l,r; W,c2_cross; E_LL,E_RR; c1_out,c2_out)
 = (3,3; 5,4; 2,2; 6,6),
```

so `binom(c1_out,2)-c2_out=9`, whereas `W=5`.

The hard controls at literal `p=10` give independent non-vacuous examples:

| seed | l | r | lr | W | c2_cross | E_LL | E_RR | total outside loss |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `{0,2,7,18,22,31}` | 2 | 3 | 6 | 6 | 0 | 1 | 3 | 10 |
| `{0,2,15,20,24,31}` | 3 | 3 | 9 | 8 | 1 | 3 | 3 | 14 |

The second seed's sole packet-compatible pair `{-6,34}` is exactly its one
cross survivor. These are COMPLETE finite enumerations, not sampled checks.

## 3. Convolution and universal loss bounds (PROOF)

Let `f,g` be the indicator sequences of `L_p,R_p`. For each `s`,

```
k_s = (f*g)(s) = # {(x,y) in L_p x R_p : x+y=s},
W_p = sum_{s in S} k_s.                                          (4)
```

Projection of the diagonal `x+y=s` to either coordinate is injective, so
`k_s<=min(l,r)`. Also `|S|=m=s(s+1)/2`. Therefore, for **every** seed and every
padding,

```
0 <= W_p <= m min(l,r),                                          (5)
c2_cross >= lr-m min(l,r) = min(l,r)(max(l,r)-m).                 (6)
```

The coefficient `k_s` is exactly the number killed by the unique unordered old
pair `(a,b)` with `a+b=s`. This supplies a uniform absolute bound in terms of
`m` and the candidate counts, without any near-extremality hypothesis. It does
not assert that the bound is sharp at small `p`.

For fixed `D,p`, the raw diagonal count is the cardinality of

```
[-p,-1] intersect [s-D-p,s-D-1].
```

For `p>=D` and `0<=s<=2D`, it simplifies to

```
n_{D,p}(s) = p-|D-s|.                                            (7)
```

Thus `k_s<=n_{D,p}(s)` refines (5) for each responsible old pair.

## 4. Exact large-padding behavior (PROOF)

For one new integer mark `z`, individual illegality is exactly membership in

```
F(A)={b+c-a:a,b,c in A} union {(a+b)/2:a,b in A, a+b even}.
```

The two forms correspond to `z+a=b+c` and `2z=a+b`. Directly from the formula,
`F(A) subset [-D,2D]`. Hence there are constants
`lambda_A,rho_A` such that, for all `p>=D`,

```
|L_p|=p-lambda_A,       |R_p|=p-rho_A.                           (8)
```

Here `lambda_A,rho_A` count singleton-forbidden positions in `[-D,-1]` and
`[D+1,2D]`, respectively.

Now let `p>=2D`. Increasing `p` to `p+1` adds exactly one raw pair on each
old-sum diagonal `s in S`. Explicitly:

* if `s<D`, it is `(-p-1,s+p+1)`;
* if `s>D`, it is `(s-D-p-1,D+p+1)`;
* if `s=D`, it is `(-p-1,D+p+1)`.

All displayed coordinates lie in the appropriate new/old domains. Both marks
lie outside `[-D,2D]`: for `p>=2D`, the new left/right marks do so immediately,
`s+p+1>2D` in the first case, and `s-D-p-1<-D` in the second. Both are therefore
individually legal, and the displayed pair is killed by its wall `s`.
Therefore

```
W_{p+1}-W_p = m                    (p>=2D),                      (9)
W_p = mp+B_A,   B_A=W_{2D}-2Dm,                                  (10)
c2_cross = (p-lambda_A)(p-rho_A)-mp-B_A.                         (11)
```

In particular `W_p/p -> m` and `W_p/(|L_p||R_p|) ~ m/p`. No absolute
`p`-independent wall-loss bound can hold, even for a single fixed nonempty
seed. The coefficient `m` in a linear large-`p` bound cannot be uniformly
reduced. If a class called “near-extremal” has `s<=C sqrt(D)`, then (5) gives
`W_p=O_C(D min(l,r))`; this is only a wall-count deduction, not an `h(N)`
coefficient.

COMPUTATION checked (9)--(11) at `p=2D,2D+1,2D+2` for all 62 rulers in the
31 ambiguous families, and independently checked (7) on their old sums.
Examples are:

| seed | lambda_A | rho_A | B_A | W_2D | W_(2D+1) | W_(2D+2) |
|---|---:|---:|---:|---:|---:|---:|
| `{0,2}` | 1 | 1 | -7 | 5 | 8 | 11 |
| `{0,2,7,18,22,31}` | 21 | 17 | -727 | 575 | 596 | 617 |
| `{0,2,15,20,24,31}` | 19 | 18 | -713 | 589 | 610 | 631 |

## 5. Finite census conventions and homometry (COMPLETE COMPUTATION)

The packet spectrum is the **positive-difference multiset**, not `A+A`.
The independent enumeration reproduced `66457` normalized six-mark rulers,
`66426` difference classes, and `31` ambiguous two-ruler families. Zero of the
31 families have equal `A+A`. Thus a sum-labelled wall uses information not
determined by the packet's homometric difference spectrum. This metadata fact
alone does not prove that the *nonzero* killed spectra differ.

For the 17 families with `D>30`, placements are ordered by side (there is no
quotient by exchanging left and right), and totals are pooled over both rulers,
i.e. 34 ruler instances. Strict outside sites give:

| padding | raw placements tested | both individual checks pass | legal cross joints | killed | equal joint maps within a pair |
|---|---:|---:|---:|---:|---:|
| `p=10` | `34*10^2=3400` | 549 | 139 | 410 | 1/17 |
| `p=21` | `34*21^2=14994` | 2883 | 1013 | 1870 | 0/17 |

Therefore the collaborator's totals are exactly right for **padding 21**, not
padding 10. At `p=21`, exactly one pair has equal survivor counts but different
locations (`D=35`, 23 each). Two pairs have identical `L,R` singleton filters
but different joint maps, so those separations use the wall relation itself.
At `p=10`, the equal-map pair is
`{0,2,5,14,24,31}` and `{0,2,9,12,26,31}`; both joint maps are empty. Direct
full-sum Sidon tests and convolution agreed on every listed placement.

## 6. What the predecessor no-go results do and do not imply

### Pair-only insufficiency (`smwzekmh7/m2`)

That result constructs isomorphic **full-window, unlabelled pair-conflict
graphs** with different full capacities. A labelled outside wall has side
labels, integer coordinates, old-sum colors, and responsible-mark data, so the
stated examples do not directly test or refute that richer instrument. If all
those labels are discarded, `W_p` is again just a bipartite pair-edge count.
If they are retained, separation is additional information, not an escape
*within the same unlabelled pair-only model*. No full-capacity conclusion
follows from cross pairs alone.

### Fixed-seed capacity and asymptotic pair-shadow looseness (`smwzekmh7/m9`)

The fixed-seed lower bound concerns full `cap(A,Omega)` in an `N`-site window;
`c2_cross` is only a two-mark, opposite-side statistic, so computing it exactly
neither contradicts nor improves that bound. The asymptotic looseness theorem
assumes `s=o(N^(1/4))`; it does not apply literally to near-extremal seeds
`s~sqrt(N)`, and it does not address exact two-mark cross counts.

The wall nevertheless leaves higher same-side obstructions entirely outside
its input. Direct verification confirmed these minimal obstructions from the
predecessor report:

```
A={0,2,7,18,22,31},  T={-244,-236,-219,-211},
(-244)+(-211)=(-236)+(-219)=-455;

B={0,2,15,20,24,31}, T={-247,-226,-19},
(-247)+2=(-226)+(-19)=-245.
```

Every proper subextension is Sidon, the full extension is not, and every new
mark is on the left. Hence an `L x R` wall computation cannot see these
rank-three/rank-four obstructions. This is an information-scope statement, not
a new asymptotic no-go theorem and not a claim that near-extremal cross walls
are worthless.

## 7. Exact uniform quantifiers and the capacity reformulation

“Uniform collision loss for near-extremal rulers” needs all of the following:
a seed class, a window law, and a loss functional. For example, for fixed
`0<eta<=C`, one may define

```
N_{eta,C}(D) = {Sidon A with 0,D in A : eta sqrt(D)<=|A|<=C sqrt(D)}.
```

An absolute-bound formulation asks for an explicitly specified `p(D)` and `B`
such that

```
for all D>=D0 and all A in N_{eta,C}(D), W_{p(D)}(A) <= B(D,|A|,p(D)).
```

Equation (5) answers a coarse version with `B=m min(l,r)`. A demand that one
finite `B(A)` work for all `p` is false by (10). A normalized question must use
`W_p/(lr)`, a maximum diagonal coefficient, or another explicitly named
quantity. Asymmetric windows, whether zero coefficients are retained, and
whether “uniform” means maximum or average must also be fixed. The 17-pair
finite chart answers none of these asymptotic formulations by itself.

For comparison, let `R_s(N)` be all `s`-mark Sidon seeds in the actual `N`-site
window `Omega_N`, and `cap(A,Omega_N)` the full remaining capacity. Predecessor
`m6` proved, for `0<=s<=h(N)`,

```
max_{A in R_s(N)} cap(A,Omega_N) = h(N)-s,                       (12)
sum_{A in R_s(N)} c_{k-s}(A,Omega_N) = binom(k,s) M_k(N)         (k>s). (13)
```

In particular, if for every `epsilon>0` there are `C_e,N_e` such that, for all
`N>=N_e` and **every** `A in R_{floor(sqrt N)}(N)`,
`cap(A,Omega_N)<=C_e N^epsilon`, then
`h(N)<=sqrt(N)+C_e N^epsilon+1`; an upper estimate for `h` conversely bounds
these full capacities. Cross-wall bounds control only one component of `c2`,
not all full capacities or the sums in (13). They therefore make no progress
on the prize quantifiers unless combined with uniform control of inside and
same-side pairs and higher obstructions.

## 8. Replay and scope

From this directory:

```
python3 wall_loss.py > wall_loss.out
python3 asymptotic_walls.py > asymptotic_walls.out
python3 no_go_checks.py > no_go_checks.out
```

All three completed successfully in under two seconds total here. The census
and chart searches are COMPLETE for their stated finite domains. The general
formulas (1), (3)--(11) are PROOF claims. No general injectivity of wall maps,
no exact full capacity from walls, and no asymptotic `h(N)` estimate is claimed.
