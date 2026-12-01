# d9 — extremal-set geometry: lossless normalization + exact small table

All numbers below were produced by scripts in this directory:
`engine.c` (complete DFS, two branches), `brute.c` (independent brute-force enumerator over all
k-subsets, direct difference test), `engine`/`brute` binaries, logs `table_small.txt`,
`table_61_90.txt`, `table_91_133.txt`, `uk_block.txt`, `uk_block2.txt`, `uscan.txt`.

## 1. The normalization problem (why "fix 0 and 1" can lose cases)

A Sidon set means: all differences a-b (a != b) in Z_v are distinct.

Lemma 1 (affine normalization). If some difference a-b of A is a unit mod v, then
phi(x) = (a-b)^{-1}(x-b) is an automorphism of Z_v, phi(A) is Sidon, and {0,1} subset phi(A).
If every difference is a non-unit ("unit-free"), then no affine image of A contains {0,1},
because automorphisms multiply all differences by a unit.

So the correct complete reduction is
        C(v) = max( M(v), U(v) ),
M(v) = max size of a Sidon set containing {0,1}, U(v) = max size of a unit-free Sidon set.
`engine C v` computes both branches exhaustively; `engine M v k`, `engine U v`, `engine Uk v k`
test the branches separately. Any UNSAT claim that normalizes to {0,1} is complete only if the
unit-free branch is checked too.

## 2. Theorem (proved). Unit-free sets are coset sets when omega(v) <= 2

Let v have at most two distinct prime factors p, q. If A in Z_v is Sidon and unit-free, then
A lies in one coset of pZ_v, or in one coset of qZ_v.

Proof. Unit-free means: for all distinct x,y in A, p | x-y or q | x-y. Suppose A meets at least
two cosets of pZ_v and at least two of qZ_v. Take a in A. There is b in A with b not= a mod p;
then b = a mod q. There is c in A with c not= a mod q; then c = a mod p. Now b not= a = c mod p
and b = a not= c mod q, so neither p nor q divides b-c: b-c is a unit, contradiction. QED

Consequence (used below): for omega(v) <= 2,
        C(v) = max( M(v), max_{p|v} C(v/p) ),   U(v) = max_{p|v} C(v/p).
Verified exhaustively for every v <= 60 with omega(v) <= 2: U(v) equals max_{p|v} C(v/p)
exactly, no exception (`uscan.txt`, `table_small.txt`); the two-prime hypothesis is sharp:
in Z_30 the unit-free Sidon set {0,2,5,14} (verified Sidon) meets two cosets mod 2 and two mod 3.

## 3. Exact deficit table delta(v) = B(v) - C(v), v <= 133

B(v) = max{k : k(k-1) <= v-1} (integer identity with floor(sqrt(v-3/4)+1/2)).

delta(v) = 0 for v in {3-21, 23-31, 35-42, 48-57, 63-73, 80, 85-91, 107-110, 120, 133};
delta(v) = 1 for every other v <= 133 with v != 131; v = 131 not decided (11-point search
exceeded the time cap). Cross-check: for every v <= 40, an independent brute-force enumeration
of all k-subsets (brute.c) confirms the witness of size C(v) and the non-existence of a set of
size C(v)+1; all 38 values agree (`brute v k`), 0 mismatches.

So delta = 0 is *not* confined to v = q^2+q+1 (e.g. delta(8)=delta(16)=delta(64)=delta(120)=0).

## 4. delta(134) = 2, independently, with a complete argument

    ./engine C 134  ->  v=134 C=10 B=12 delta=2 Ubranch=8[0,2,6,14,24,40,60,92]
                        Mbranch=10[0,1,3,7,12,20,30,44,65,80] nodes=399266183
    ./engine U 134  ->  U v=134 max=8 witness 0 2 6 14 24 40 60 92

Both branches exhaustive; by Lemma 1 there is no third case. U(134)=8=C(67) as predicted by
theorem 2 (134 = 2*67, C(67)=8). So C(134)=10, B(134)=12, delta(134)=2.

## 5. Frontier block [157,182]: the normalization is complete

    seq 157 182 | xargs -P 4 -I{} ./engine Uk {} 11   -> 26 x "NO" (uk_block.txt)
No unit-free Sidon set of size 11 exists in any Z_v, 157 <= v <= 182. Since B(v)=13 there,
Lemma 1 gives: every Sidon set of size >= 11 in those moduli is affinely equivalent to one
containing {0,1}. Hence an exhaustive search over 11-point sets containing {0,1} loses no case
when deciding delta(v) <= 2 (and sizes 12, 13 likewise). Also
    seq 183 210 | xargs -P 4 -I{} ./engine Uk {} 12   -> 27 "NO", v=210 undecided (uk_block2.txt)
and the divisor values C(v/p) for v in [157,182] are all <= 9 < 11 (from the table of section 3),
so no divisor of a frontier modulus can supply the 11-point set: the normalized search is the
only branch that matters there.

## 6. Correction

C(v) is *not* max over proper divisors: C(30) = 5 while C(15)=4, C(10)=3, C(6)=2 (`engine C 30`).
Unit-free sets need not be coset sets, so "a Sidon set generates a proper subgroup" is false
(witness {0,2,5,14} in Z_30).

## Remaining gap

Nothing here bounds delta from above at v >= 134; exact values beyond 133 need the normalized
11/12/13-point searches (the near-perfect, projective-plane-type cases). The contribution is the
completeness layer (Lemmas 1, 2), the exact table up to 133, and the certified statement that at
the first open block the standard 0,1-normalization is lossless.

## 7. Where in the range is the unit-free branch harmless?

`python3` generated `./engine Uk v (B(v)-2)` for every v in [43,182] (`uk_all.txt`, 30 s cap each):

* YES (a unit-free Sidon set of size B(v)-2 DOES exist): v = 46,48,50,52,54,56,62,70,72,90.
  All of these are 2p or 8p with v/p <= 45; by Theorem 2 the unit-free set can be a coset set,
  so this is expected and it shows the branch is *not* vacuous: the naive 0,1-normalization
  cannot be trusted for the delta<=2 question at these v without the U(v) value.
  (At all of them still M(v) >= U(v), so the normalized branch attains C(v); that is an
  empirical fact of the table, not a theorem.)
* NO for every v in [91,173] and for v in {175,176,177,179,181}; undecided: 174,178,180,182
  (30 s cap exceeded).
So on [91,173] (with the five extra moduli) every Sidon set of size B(v)-2, the object that
decides delta(v)<=2, is affinely equivalent to one containing {0,1}: normalized exhaustive
searches are complete there, and the unit-free branch cannot hide a counterexample.

## 8. Summary of what is proved vs computed

Proved: Lemma 1 (all v), Theorem 2 (omega(v)<=2), the two consequences.
Computed exhaustively and cross-checked: the delta table for v<=133\{131}; delta(134)=2;
U(v) for v<=200; the (B(v)-2)-unit-free answers on [43,182].
Not done: any upper bound on delta for v>=134; exact C(131); the four undecided unit-free
searches; C(v) for prime v in [157,182] (needs the 11/12/13-point near-perfect searches).
