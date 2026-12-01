# The deficit delta(v) = B(v) - C(v): an infinite family with delta >= 1, and exact values

Member m13, swarm smwyod3eg.  Direction d3: obstruction side (lower bounds on
delta), no construction-first work.

Throughout: `S ⊆ Z_v` is **Sidon** iff all `k(k-1)` ordered differences `a-b`
(`a ≠ b`) are distinct mod `v` (equivalently, all differences are distinct and
nonzero).  `C(v)` = max `k`;  `B(v) = max{k : k(k-1) ≤ v-1}` =
`floor(sqrt(v-3/4)+1/2)`;  `delta(v) = B(v) - C(v)`.  `B(v)` is the counting
(difference) bound, so `delta ≥ 0` always.

---

## Lemma 1 (subgroup reduction).  `C(v) = max_{d | v} C(d)`.

*Proof.*  (≤)  Let `S ⊆ Z_v` be Sidon, `|S| = k`, and let `H = ⟨S⟩`.  Then
`H = gZ_v` for some `g | v`, `H ≅ Z_d` with `d = v/g`, and `S ⊆ H`.  If two
differences of `S/g ⊆ Z_d` coincide mod `d`, they coincide mod `v`, so
`S/g` is Sidon in `Z_d`; hence `k ≤ C(d)`.
(≥)  If `T ⊆ Z_d` is Sidon and `g = v/d`, then `gT ⊆ Z_v` is Sidon, because the
map `Z_d → gZ_v`, `x ↦ gx` is injective and differences distinct mod `d` stay
distinct mod `v` (`d | v`).  ∎

Call `S` **primitive** in `Z_v` if `⟨S⟩ = Z_v`.  Every Sidon set is, after an
affine map `x ↦ ux + c` (`u` a unit mod the relevant subgroup), a translate of
a primitive one, and conversely: if `S` is primitive then translating gives
`0 ∈ S` and, since `gcd(S ∪ {v}) = 1`, some element is a unit; multiplying by
its inverse gives `1 ∈ S`.  Affine maps preserve Sidon-ness.  Hence

**Corollary 1a.** `C(v) ≥ k` iff there is a divisor `d | v` and a Sidon `k`-set
in `Z_d`; and the exhaustive search over Sidon `k`-sets containing `{0,1}` in
`Z_v` decides `C(v) ≥ k` completely once every proper divisor `d | v` has been
handled (those are killed by `k(k-1) > d-1` whenever `d ≤ k(k-1)`).

*This is exactly the completeness argument used for the UNSAT claims below.*

---

## Lemma 2 (index-2 / parity obstruction).

Let `v = 2m` be even and let `S ⊆ Z_v` be a Sidon set with `|S| = k`.  Put
`e = |S ∩ 2Z_v|`, `o = k - e`.  Then

1. `E := e(e-1) + o(o-1) ≤ m-1-[m even]`,
2. `2eo ≤ m-1+[m even]`,
3. `k(k-1) = E + 2eo`.

*Proof.*  Differences of two even elements and of two odd elements are even;
there are `E` of them, all distinct and nonzero.  A difference `d` never equals
`-d`, because `a-b = b-a` forces `a = b`; the only self-negative residues are
`0` and the unique element of order 2, `m = v/2`, and `m` is even iff `m` is
even.  The even residues form a group of order `m` with `m-1` nonzero elements,
so (1).  Cross differences (an even minus an odd element) are odd, `2eo` of
them, all distinct; the odd residues form a coset of size `m`, whose only
self-negative element is `m` (when `m` is odd), so (2).  Even and odd residues
are disjoint, so the counts add up: (3).  ∎

---

## Theorem (slack-1 moduli).  `delta(k^2-k+2) ≥ 1` except possibly when
`k` is a perfect square (if `k ≡ 0,1 mod 4`) or `k-2` is a perfect square
(if `k ≡ 2,3 mod 4`).

*Proof.*  Let `v = k^2-k+2 = 2m`, `m = k(k-1)/2 + 1`, so `k(k-1) = v-2 = 2m-2`.
By Lemma 2, `2m-2 = k(k-1) = E + 2eo` with `E ≤ m-1-[m even]` and
`2eo ≤ m-1+[m even]`.  If `m` is odd both bounds sum to `2m-2`, so both are
attained: `E = m-1`, `2eo = m-1`.  Writing `e+o = k` we get
`E = k^2 - 2eo - k = k^2-k-(m-1) = m-1`, consistent, and
`e, o` are the integer roots of `t^2 - kt + (m-1)/2`, whose discriminant is
`k^2 - 2(m-1) = k^2-(k^2-k) = k`.  So `k` must be a perfect square.
If `m` is even both bounds sum to `2m-2` as well, so `E = m-2`, `2eo = m`, and
`e,o` are the integer roots of `t^2-kt+m/2`: discriminant
`k^2-2m = k^2-(k^2-k+2) = k-2`, so `k-2` must be a perfect square.
Finally `m = k(k-1)/2+1` is odd iff `k(k-1) ≡ 0 (mod 4)` iff `k ≡ 0,1 (mod 4)`.
Hence if neither alternative square condition holds, no Sidon `k`-set exists in
`Z_{k^2-k+2}`, i.e. `C(v) ≤ k-1 < B(v)` since `B(k^2-k+2) = k`
(`k(k-1) = v-2 ≤ v-1` and `(k+1)k > v-1`).  ∎

**Corollary (delta = 1 exactly).**  If in addition a Sidon `(k-1)`-set exists
in `Z_{k^2-k+2}`, then `C = k-1` and `delta(k^2-k+2) = 1` exactly.  Explicit
witnesses (verified in `verify.py`) give:

| k | v = k^2-k+2 | theorem forbids k-set? | witness of size k-1 | delta |
|---|------|------|------|------|
| 5 | 22 | yes (5 not a square) | 0,1,10,17 | **1** |
| 7 | 44 | yes (5 not a square) | 0,1,12,19,35,39 | **1** |
| 8 | 58 | yes (8 not a square) | 0,1,22,39,45,47,54 | **1** |
| 10 | 92 | yes (8 not a square) | 0,1,40,49,51,55,63,73,76 | **1** |
| 13 | 158 | yes (13 not a square) | 0,1,19,21,28,51,59,63,73,76,112,153 | **1** |

`v = 158` is the first modulus in the previously open range (`v ≥ 157`);
`delta(158) = 1` is thus *proved*, not merely computed: the theorem gives
`C(158) ≤ 12` and the displayed 12-element set gives `C(158) ≥ 12`.

For `k = 12` (`v = 134`) the theorem gives `C(134) ≤ 11`; the true value is
`C(134) = 10` (delta = 2) — reproduced here by exhaustive search (see below),
independently of the literature.

The theorem applies to all `k ≥ 3` except `k ∈ {t^2 (t^2 ≡ 0,1 mod 4)} ∪
{t^2+2 (t^2+2 ≡ 2,3 mod 4)}`.  For `k = 3` (`v = 8`) and `k = 4` (`v = 14`)
the exceptions are real: `delta(8) = delta(14) = 0`.  So `delta(v) ≥ 1` for
infinitely many `v`, indeed for a positive proportion of the "left edge"
moduli `v = k^2-k+2`.

---

## Computations (all in this directory)

Solver: `sidon4.c` — exhaustive DFS over `k`-subsets of `Z_v` containing
`{0,1}` (complete for primitive sets by Corollary 1a), bitset differences/sums,
counting prune.  `gcc -O2 -o sidon4 sidon4.c`;  run as `./sidon4 v k LIMIT seed`.
Selftest of the cyclic-shift primitive: `./sidon4 --selftest` → `SELFTEST OK`.
`python3 verify.py` re-checks every witness with plain Python sets and the
index-2 bounds.

Exhaustive UNSAT runs (complete searches, node counts):

```
./sidon4 22 5    -> v=22 k=5 UNSAT nodes=69
./sidon4 32 6    -> v=32 k=6 UNSAT nodes=490
./sidon4 44 7    -> v=44 k=7 UNSAT nodes=3425
./sidon4 58 8    -> v=58 k=8 UNSAT nodes=25809
./sidon4 74 9    -> v=74 k=9 UNSAT nodes=198894
./sidon4 92 10   -> v=92 k=10 UNSAT nodes=1725117
./sidon4 112 11  -> v=112 k=11 UNSAT nodes=14041029
./sidon4 134 11  -> v=134 k=11 UNSAT nodes=146195580
./sidon4 14 4  4000000000 1 -> v=14 k=4 SAT S=0,1,4,6            (so delta(14)=0)
./sidon4 134 10 4000000000 1 -> v=134 k=10 SAT S=0,1,26,69,86,90,105,121,127,132
./sidon4 158 12 4000000000 13 -> v=158 k=12 SAT S=0,1,19,21,28,51,59,63,73,76,112,153
./sidon4 92 10 4000000000 10 -> v=92 k=10 SAT S=0,1,40,49,51,55,63,73,76   (seed = k)
(with k(k-1)+2 as modulus and seed k, ./sidon4 (k^2-k+2) (k-1) 4000000000 k
 reproduces the size-(k-1) witnesses for k = 5,6,7,8,9,10,11,13 listed above;
 node counts 3,4,6,17,55,535,72927,3331373.)
```

Completeness of these UNSAT runs: the DFS enumerates *all* Sidon `k`-sets
containing `{0,1}`, which by the normalization above covers every primitive
`k`-set; a non-primitive `k`-set lives in `Z_d` for a proper divisor `d | v`,
and `k(k-1) > d-1` for every proper divisor of the `v` appearing above
(for `k = 11, v = 134`: proper divisors are `≤ 67 < 110`; for `k = 10`,
`d ≤ 67 < 90`; etc.), so none exists.  Hence `C(v) ≤ k-1` in each case, and the
displayed `(k-1)`-sets give `C(v) = k-1`, `delta(v) = 1`
(except `v = 134`: `C = 10`, `delta = 2`).

**Exact values established here.**  `delta(14)=0`, `delta(22)=delta(32)=
delta(44)=delta(58)=delta(74)=delta(92)=delta(112)=1`, `delta(134)=2`,
`delta(158)=1`.  (All `v < 134` are covered by the swarm's settled range; the
new values are `delta(134) = 2` re-derived independently and `delta(158) = 1`.)

---

## Why `v = 157` is not attackable by search (caution)

`B(157) = 13` and `13·12 = 156 = 157-1`, so a 13-element Sidon set in `Z_157`
is *exactly* a `(157,13,1)` cyclic difference set, i.e. a projective plane of
order 12 admitting a Singer (regular cyclic) group.  Existence of projective
planes of order 12 is a famous open problem: planes are known only for prime
powers, the Bruck–Ryser theorem excludes `q ≡ 1,2 mod 4` that are not sums of
two squares (so not `q = 12`, which is `≡ 0 mod 4`), order 10 was excluded by
Lam's computer search, and that is the state of the art.  Hence
`delta(157) = 0` would imply a projective plane of order 12 exists, and
`delta(157) ≥ 1` is a cyclic-difference-set nonexistence problem far beyond
exhaustive search (normalized search space `C(155,11) ≈ 4·10^15` and no
known multiplier/BRC obstruction).  **Any claim about `delta(157)` — in either
direction — is a research-level claim; the block `[157,182]` cannot be decided
by brute force at its left end.**

---

## Limit of counting/parity obstructions

Lemma 2 is the strongest statement obtainable from "the `k(k-1)` differences are
distinct and none is `0` (nor `v/2` when `v` is even)".  The total capacity is
`v-1` for odd `v` and `v-2` for even `v`, so such arguments can force
`k(k-1) ≤ v-2`, i.e. they can prove at most `delta(v) ≥ 1`, and only at moduli
where `v-1-k(k-1) = 1`, i.e. at `v = k^2-k+2`.  This is the reason the theorem
above is confined to that single family: no refinement of this counting family
can ever prove `delta ≥ 2`, let alone exhibit `delta ≥ 3`.  Independently, the
generalized fiber bounds for a CRT splitting `v = ab` (`E ≤ b-1`, `N_d ≤ b`,
`E + Σ_d N_d = k(k-1)`) sum to the same trivial capacity `v-1` for every odd
`a`, and to `v-2` for even `a`, confirming the same ceiling.

## Remaining gap

Nothing here says anything about the central question `delta ≤ 2`.  What is new:
(i) `delta(v) ≥ 1` for infinitely many `v` (positive proportion of
`v = k^2-k+2`), by a purely combinatorial parity argument;
(ii) `delta(158) = 1` exactly, a new exact value in the previously open range;
(iii) the obstruction `v = 157` is the open projective-plane-of-order-12 problem;
(iv) counting arguments are provably capped at `delta ≥ 1`.
