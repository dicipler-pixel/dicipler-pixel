# Symmetric power sums at `Z_319`: exact transfer identities and their limitation

## Outcome

I derived a finite system of exact necessary congruences for a 16-mark cyclic
Sidon set in `Z_319`, using only symmetric functions of its marks and its 39
missing undirected distance classes. The system has 70 potentially distinct
even-degree equations; no higher power sum adds another modular congruence.

This did **not** prove existence or nonexistence at 319. There are two precise
negative results about the strength of the method:

* The supplied non-Sidon 238/240 object passes the strengthened degree-2,4,6
  system. An explicit 39-class witness is in `split_supplied_deg6.json` and is
  checked below directly from ordered differences.
* Exhaustive small-modulus censuses show that even the complete, all-degree
  version can have many non-Sidon false positives. Power sums therefore retain
  the same endpoint-incidence warning as the distance/Fourier observable.

A 300-second degree-8 CP-SAT run returned UNKNOWN. That is not an infeasibility
result and is not used in any conclusion.

## 1. Exact identities (PROOF)

Let `n` be odd, let `A` be a `k`-subset of `Z_n`, and define

    p_j(A) = sum_{a in A} a^j,     P_m(A) = sum_{a,b in A, a != b} (a-b)^m,

with all quantities in `Z_n`. Expanding `(a-b)^m` gives

    P_m = sum_{j=0}^m (-1)^j binom(m,j) p_{m-j} p_j.             (1)

Pairing `a-b` with `b-a` makes `P_m=0` for odd `m`, identically for every `A`.
Odd moments consequently give no Sidon information. For even `m=2t`, write
`H_m=P_m/2`, where division by two means multiplication by `2^(-1)` in `Z_n`.
It does **not** mean halving an arbitrary integer sum of residue representatives.
Then (1) becomes

    H_2t = k p_2t
           + sum_{j=1}^{t-1} (-1)^j binom(2t,j) p_(2t-j) p_j
           + (-1)^t (binom(2t,t)/2) p_t^2.                       (2)

Now let

    F_m = sum_{r=1}^{n-1} r^m.

Represent each nonzero pair `{r,-r}` by `1 <= d <= (n-1)/2`. If `A` is Sidon,
its `k(k-1)/2` unordered pairs occupy distinct such classes. Let `M` be the set
of missing representatives and

    Q_m = sum_{d in M} d^m.

For even `m`, the directed differences of `A` contribute each occupied class
once in each orientation, so

    P_m = F_m - 2 Q_m,
    Q_m = F_m/2 - H_m.                                          (3)

Equations (1)-(3) are necessary and are invariant under translation. They are
not sufficient for the directed differences to come from a Sidon set.

For `n=319, k=16`, translation by `-p_1/16` is legal because 16 is a unit. In
this centered gauge `p_1=0`. There are 159 classes and 120 occupied classes, so
`|M|=39`. The first equations, using `F_2=F_4=F_6=F_8=0`, are

    Q_2 = -16 p_2,
    Q_4 = -(16 p_4 + 3 p_2^2),
    Q_6 = -(16 p_6 + 15 p_2 p_4 - 10 p_3^2),
    Q_8 = -(16 p_8 + 28 p_2 p_6 - 56 p_3 p_5 + 35 p_4^2).       (4)

## 2. A finite complete degree range (PROOF)

Under the CRT isomorphism `Z_319 = F_11 x F_29`, each component of a residue is
either zero or has multiplicative order dividing 10 or 28. Hence for every
`r in Z_319` and every `m >= 1`,

    r^(m+140) = r^m,                        140=lcm(10,28).      (5)

Only the 70 even degrees `2,4,...,140` can give distinct equations in (3).
Higher even degrees repeat by subtracting 140. Soundness of the whole infinite
power-sum relaxation is therefore a finite exact statement, not a numerical
spectral approximation. `verify_power_sums.py` also checks (5) exhaustively for
all residues and all starting exponents `1..140`.

## 3. Exact zero-divisor class counts at 319 (PROOF)

More information comes directly from the mark residues. There are 14 nonzero
multiples-of-11 classes and 5 nonzero multiples-of-29 classes among the 159.
Let `z_p(A)` count unordered pairs of marks equal modulo `p`. No pair can be
counted for both primes because the marks are distinct modulo 319. If `A` is
Sidon, those pairs occupy distinct classes, forcing `M` to contain exactly

    14-z_11(A)   multiples of 11,
     5-z_29(A)   multiples of 29.                                (6)

For the supplied object, `z_11=10` and `z_29=4`, so these missing counts are 4
and 1. Equations (3),(4), cardinality 39, and (6) produce an exact binary linear
CP model: each power `d^m` is reduced modulo 319 and an integer quotient
variable handles the modular equality.

## 4. Computation at the supplied surface (COMPUTATION)

For `S={0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317}`, a direct
ordered-difference calculation gives required moment targets

    (Q_2,Q_4,Q_6) = (110,315,135) in Z_319^3.

The following set of 39 missing representatives satisfies all three equations
and the counts in (6):

    {2,3,10,18,25,31,32,37,40,44,51,53,58,65,70,79,80,83,84,88,91,
     95,100,102,103,108,109,113,122,126,128,132,142,144,149,154,155,158,159}.

Indeed it has four multiples of 11 and one multiple of 29, and its modular power
sums in degrees 2,4,6 are exactly 110,315,135. This is a certificate that the
low-degree relaxation is feasible for a **known non-Sidon** object. It is not a
proposed distance record and does not repair S.

The generating CP-SAT computation was independently checked without the
centered formulas: for each degree, `verify_power_sums.py` recomputes `F`, `P`,
`(F-P)/2`, and the witness sum from the raw 240 directed differences. The same
check recovers 240 differences, 238 distinct, and duplicate counts exactly
`{54:2,265:2}`.

## 5. Exhaustive small full-moment tests (COMPUTATION)

`small_census.py` enumerates every 5-mark subset containing zero in each listed
odd cyclic group. This covers all sets up to translation (an orbit is allowed
to occur several times). It compares the exact required missing-class moment
signature with all signatures of subsets of the required cardinality, and it
separately checks actual Sidon difference uniqueness. Every Sidon set passed,
confirming soundness in these cases.

The table uses sets containing zero, not claimed one-per-orbit representatives.
"Complete passing" means degrees through 28 in `small_census_deg28.json`; for
each row this covers the full infinite modular moment filter by its field/unit
power periodicity (periods 6,22,20,18,28 respectively, with the `Z_27`
nonunit initial-degree exception already included).

| n | containing-zero sets | Sidon sets | complete passing sets | non-Sidon false positives |
|---:|---:|---:|---:|---:|
| 21 | 4,845 | 10 | 90 | 80 |
| 23 | 7,315 | 110 | 110 | 0 |
| 25 | 10,626 | 300 | 2,000 | 1,700 |
| 27 | 14,950 | 900 | 8,940 | 8,040 |
| 29 | 20,475 | 1,540 | 1,540 | 0 |

A particularly simple explicit full-moment false positive occurs in `Z_21`:

    A={0,1,4,14,16} is Sidon; B={0,1,2,4,7} is not.

A occupies every class `1..10`. B has undirected class multiplicities

    1:2, 2:2, 3:2, 4:1, 5:1, 6:1, 7:1, 8:0, 9:0, 10:0,

yet both difference multisets have exactly the full nonzero power sum modulo
21 in every even degree. Degrees 2,4,6 suffice to establish all later ones by
period 6; the verifier checks them through 28. Power-sum completion cannot
recover which pairs share endpoints, even when all degrees are retained.

## 6. Scope and relevance

The identities are valid impossibility tests for a **fixed proposed A** only
when the associated finite missing-class system is proved infeasible. A feasible
system is not a Sidon certificate. Merely evaluating moments of the supplied S
never rules out the global existence of another 16-mark Sidon set. The UNKNOWN
degree-8 run is recorded in `split_supplied_deg8.json` and is deliberately not
interpreted nonconstructively.

For a future global certificate, the missing ingredient is exactly the
Piccirillo datum: constraints tying every distance back to the two endpoint
marks. More symmetric functions of distances alone will not supply it.

## Reproduction

Run from `.ultramath/smwzajjww/m9/`:

    python3 verify_power_sums.py
    python3 small_census.py --max-degree 28 --output small_census_deg28.json

`moment_filter.py` contains the centered identities and base model;
`typed_filter.py` and `split_filter.py` add the zero-divisor counts. Exact CP-SAT
statuses and witnesses are in the referenced JSON files. No floating-point
quantities are used in a proof.
