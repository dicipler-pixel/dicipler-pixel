# m9 notes: transference criterion, band bounds, kernels, and what is actually settled

Notation of the swarm problem: `B(v) = max{k : k(k-1) <= v-1}`, `C(v)` = largest `k` with a `k`-mark
Sidon set in `Z_v` (all `k(k-1)` **directed** differences `a-b` distinct), `delta(v) = B(v) - C(v)`.
Band `307 <= v <= 342`: `B(v) = 18`. `delta(v) <= 2` there iff `C(v) >= 16`.

Everything below is proved by hand unless marked COMPUTATION; all computations are exact integers.

## 1. Theorem 1 (transference / "slot" criterion).
Let `A = {0 = a_0 < a_1 < ... < a_{k-1}}` be integers with span `s = a_{k-1}`, let `D` be the set of
the `C(k,2)` positive distances `a_j - a_i`, and let `v > s`. If
 (i) `|D| = C(k,2)` (i.e. `A` is an integer Golomb ruler),
 (ii) no two elements of `D` sum to `v`,
 (iii) `v` even `=>  v/2 ∉ D`,
then `A mod v` is a Sidon set of size `k` in `Z_v`. In particular `C(v) >= k`.

Proof. The `k(k-1)` directed differences are `+-d (d in D)`. As integers their absolute values are
`<= s < v`, so two of them are congruent mod `v` only if either they are equal as integers (excluded
by (i), or `d = -d'` with `d = d' in D`, i.e. `2d = v`, excluded by (iii)), or `d = -d'` with
`d != d'`, i.e. `d + d' = v`, excluded by (ii). QED

Corollary 1a (span criterion). If `2s < v`, then (ii) and (iii) hold automatically: **any `k`-mark
integer Golomb ruler of span `< v/2` is a `k`-mark cyclic Sidon set in `Z_v`.**
Corollary 1b. With `s` fixed, (ii) can only bind for `d in [v-s, s]`; the pairs `{d, v-d}` inside
`[1,s]` form `floor((s - (v-s))/2)+1` disjoint slots and `D` must take at most one element of each,
plus avoid `v/2`. So `C(k,2) <= s - #{slots}` — a span-refined counting bound.

## 2. Corollary: delta(v) >= 1 on the whole band (no perfect set).
If `k = 18` marks in `Z_v` had all `306` directed differences distinct, then `v-1 >= 306` and the
`306 = v-1` residues would be exactly `Z_v \ {0}`, i.e. a perfect difference set; a perfect difference
set of size `k` needs `v = k(k-1)+1 = 307`. So for `308 <= v <= 342`, `C(v) <= 17` and `delta(v) >= 1`.
Hence on the band `delta(v) ∈ {1,2}` **iff** `C(v) >= 16`; `delta(v) = 1` iff a 17-mark set exists.
(Equivalently: `delta(v) <= 2` on the band is exactly `MGR(16) <= v` for each of the moduli.)

## 3. Parity lemma (even v), re-derived.
Let `A ⊂ Z_v`, `v` even, `k` marks, `e` even and `o` odd marks (`e+o=k`). Same-parity pairs give
`e(e-1)+o(o-1)` *distinct* even residues in the subgroup `2Z_v ≅ Z_{v/2}`, all non-zero; mixed pairs
give `2eo` distinct odd residues; odd residues satisfy `d != -d`, so all `v/2` of them are usable.
Therefore `e(e-1) + o(o-1) <= v/2 - 1` and `2eo <= v/2`.
Instance `v = 134, k = 12`: `eo <= 33` and `132 - 2eo <= 66` force `eo = 33` with `e+o = 12`, whose
discriminant is `144-132 = 12`, not a square — **no 12-mark Sidon set in Z_134 exists**. Hence
`C(134) <= 11` and `delta(134) >= 1`. PROOF. (Also: `k = 13` is excluded by counting, `156 > 133`.)
Consequence: the swarm's stated fact `delta(134) = 2` (i.e. `C(134) = 10`) is *not* supported by the
parity bound, which only gives `C(134) <= 11`; settling it needs either an 11-mark witness or an
exhaustive negative. I did not settle it (see gap).

## 4. Normal form / completeness for negatives.
`AGL(1,Z_v) = {x -> ux + b : u ∈ Z_v^*, b ∈ Z_v}` acts on `k`-subsets and preserves the Sidon
property: differences of `uA+b` are `u(a-b)`, and `u` is invertible. Every affine class contains a set
with `0 in A` (translate by `-a_0`); if moreover some difference of `A` is a unit, the class contains
a set with `{0,1} ⊆ A` (multiply by the inverse of that difference). So a *complete* search may run
over `0 ∈ A` only, keeping the lexicographically least member of each `Z_v^*`-orbit: no class is
missed and exactly one representative per class survives. This is the completeness argument any
negative needs; a timeout is not a negative and no negative is claimed here.

## 5. What is settled by this run (all checked exactly; Lean file `SidonCerts.lean`, no sorry).
COMPUTATION, independently reproducible with `python3 verify_certs.py`:
 * `v = 307`, 18 marks `[53,96,97,114,123,154,160,162,174,190,195,242,245,249,264,274,287,298]`:
   306 directed differences, all distinct -> `C(307) = 18`, `delta(307) = 0` (re-derives Singer q=17
   from `D = {i : Tr_{GF(17^3)/GF(17)}(alpha^i) = 0}`; see `singer.py`).
 * `v = 317`, 16 marks `[0,6,14,15,17,44,51,64,69,90,112,131,143,147,171,213]`: 240 directed
   differences distinct -> `C(317) >= 16`, **`delta(317) <= 2`**.
 * `v = 330`, 16 marks `[97,114,123,154,160,162,174,190,195,242,245,249,264,274,287,298]`: 240
   differences distinct -> `C(330) >= 16`, **`delta(330) <= 2`**.
Both 16-mark sets are 16-subsets of a dilation+translate of the Singer set of `Z_307`; the search over
all `306` dilations x `307` translations x `{C(18,2)+18+1}` deletions is `singerband.c`; Theorem 1
turns each such subset into a `Z_v` certificate.

## 6. Gap (open in this run).
The remaining 34 band moduli (308,309,310,311,312,313,314,315,316,318,319,320,...,342) are **not**
settled: I have neither a 16-mark witness nor a negative. Searches run and their outcome, all exact:
tabu search (`tabu2.py`, `sidon.c`, `repair.c`), CP-SAT with `AddAllDifferent` on the 240 modulo
expressions (`cpsat_sidon.py`), CP-SAT on the at-most-one-per-distance encoding (`cpsat2.py`), ILP via
HiGHS (`ilp_sidon.py`), bitset DFS (`dfs.c`), and exhaustive dilate/translate/delete of the Singer
set (`singerband.c`, `nearmiss.c`). The best a *single-mark-move* local search reached at `v = 308`,
`k = 16` was 13 colliding pairs; from the best Singer near-miss (2 surviving bad pairs at `v = 308`
and at `v = 309`, `nearmiss.c`) the tabu repair reached cost 8 in 1.5M moves without closing. These
are not negative results. The natural next step is a targeted search over two-block sets
`B ∪ (C+T)` with `|B| = |C| = 8` (this makes conditions (ii),(iii) of Theorem 1 automatic while
`T + span` stays below `v/2` for the *within*-block distances), see `twoblock.py` for the reduction.

## 7. Atlas bridges actually used (all 211 cards read; full census in `atlas_census_m9.md`).
The Atlas is a quantum-geometry corpus: **no card states a Sidon / difference-set theorem**, and no
card is used as a hypothesis anywhere above. The bridges below are the ones whose *mathematical
content* has a precise counterpart in this work; the others (roughly 180 cards) have no bearing.
 * **115** (L7->L3, T) "Three distances lose the triangle's orientation." — the exact content of
   Theorem 1: the certificate is about *distances*, the Sidon condition is about *directed*
   differences, and the passage distance -> directed difference is where the sign (orientation) is
   lost; conditions (ii),(iii) are precisely the lost orientation showing up.
 * **202** (L1->L7, T) "Both books are blind to which way an edge runs; the resolvent is not." —
   same point one level up: undirected data cannot certify; the verification must be directed.
 * **174** (L5->L7, V) "A mirror-fixed object keeps only its even readings." — the mirror `d -> -d`
   on `Z_v` has a fixed point exactly when `v` is even (`d = v/2`); condition (iii) of Theorem 1.
 * **157** (L5->L7, T) "A knot complement carries an integer record; a mirror-symmetric knot records
   zero." — a difference equal to its own negative contributes nothing distinguishable, hence is
   forbidden: the `v/2` exclusion.
 * **187** (L5->L3, T) "Odd loops frustrate the opposite." — parity of `v` controls the anti-symmetric
   part; the parity lemma (S3) is exactly this split into same-parity and mixed-parity differences.
 * **92** (L2->L5, T) "The determinant discards exactly one wrap." — the single mod-`v` wrap that
   Theorem 1 has to control (`d + d' = v` is the one wrap that can collide).
 * **208** (L4->L5, T) "A record moves no faster than twice the square root of the weight." —
   the `k(k-1) <= v-1` law, `k ~ sqrt(v)`, is the counting bound `B(v)`.
 * **209** (L4->L4, T) "The bound is tight exactly when the velocity lies along the projected
   gradient." — the equality case `C(v) = B(v)` is exactly the perfect difference set, i.e. `v = 307`
   in the band; this is the content of S2 (delta >= 1 off 307).
 * **60** (L1->L1, T) "Saturation flags a hidden rank-one structure." — at saturation the set is a
   projective line (Singer); this is what makes `v = 307` work.
 * **118** (L1->L1, D) "Every spin gives a larger saturated band." — the band `307..342` where `B` is
   constant at 18 is exactly such a saturated band; `delta` is the defect across it.
 * **128** (L5->L5, T) "The defect and the branch guard share one budget: d + g^2 <= 4." — two
   competing budgets sharing one resource; the even/odd difference budgets of S3 are exactly that.
 * **169** (L0->L0, V) "No counting precision separates the evolving-state parameters." — counting
   alone does not force attainment: `B(v)` attainable only at Singer parameters; `delta > 0` otherwise.
 * **77** (L4->L6, C, open) "The dictionary's extremal limit is a packing number." — `C(v)` is a
   packing number of the family of difference-distinct `k`-sets; the grade-C status matches the open
   status of `MGR(16)`.
 * **37** (L4->L7, T) "A finite count makes it finite." and **104** (L5->L0, T) "Silence is certified
   by finitely many moments." and **132** (L0->L1, T) "A probe set either certifies the target or
   leaves an invisible perturbation." — the finite-certificate principle: 240 exact differences
   certify the whole Sidon property; `SidonCerts.lean` is that certificate, kernel-checked.
 * **7** (L5->L5, T) "Unit-circle roots are where the integer may step." — the units `Z_v^*` are the
   only admissible rescaling of a certificate; this is the normal form of S4.
 * **161** (L5->L0, T) "A hidden preservation shows as a finite return." — the affine symmetry of a
   Sidon set is its hidden preservation; the orbit canonicalisation of S4 is the finite return.
 * **66** (L3->L1, T) "The wall is branched, and squareness is why." — the class of non-existence
   obstructions; the parity discriminant argument of S3 (disc `12` not a square) is a "squareness" wall.
 * **138** (L4->L4, T) "Join edges force thickness three: C7[K4] is not biplanar." — a rigorous finite
   nonexistence certificate; the template for the exhaustive-negative requirement of the problem.
 * **15** (L1->L7, V) "More does not buy proportionally more", **100** (L7->L3, T) "The echo crosses a
   circle, not a radius cutoff" (the modulus is a circle, not a real cutoff), **5** (L3->L4, H)
   "Without a boundary there is no list to count", **21** (L1->L4, C, open) "The census is the third
   face", **76** (L3->L4, C, open) "A degenerate point is a count in hiding", **4** (L1->L3, C, open)
   "One metric, or five coincidences" (a Sidon failure is a coincidence of two differences), **146**
   (L4->L5, T) exact constant `k/3` for the complete complex (exact constants for complete structures),
   **211** (L3->L4, T) "Off the orthogonal locus the census has no quarter bound" (the parity split is
   the orthogonal locus where the half-budget holds), **141** (L4->L6, V) census area law, **116**/**117**
   (L4->L1 T, L1->L4 T) permutation/shuffle counting — supporting or adjacent only.
No construction above is *derived* from a bridge; each is tied to the bridge whose content it mirrors,
and S1-S4 stand on their own proofs.
