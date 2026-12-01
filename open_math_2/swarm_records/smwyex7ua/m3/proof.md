# Erdős Problem 30 (Sidon sets): the cyclic analogue, solved to within 1/2, and what it says about the interval problem

**Status, stated first.** This document does **not** prove or disprove Erdős 30
(`h(N) = N^{1/2} + O_ε(N^ε)`). What it does establish, with full proofs and
machine-checked finite data:

* **Theorem 1 + 2** — the *cyclic* analogue of Erdős 30 is **solved to within 1/2**:
  for every `v`, the maximum size `C(v)` of a Sidon set in `Z_v` satisfies
  `C(v) ≤ ⌊√(v-3/4)+1/2⌋`, and the extremal case `k(k-1) = v-1` (i.e. `v = q²+q+1`) is
  attained exactly when `Z_v` carries a planar (Singer) difference set, which happens for
  every prime power `q` (Singer 1938); that case is verified here for 18 prime powers.
  So `C(v) - √v ≤ 1/2` **always**, against `h(N) - √N ≤ 0.98183 N^{1/4}+O(1)` for the
  interval version, where even boundedness of `h(N)-√N` is open.
* **Theorem 3 (data)** — exhaustive, certified exact values of `C(v)` for **all `v ≤ 91`**.
  The counting bound is *not* always attained (24 values fail), and **`C` is not monotone**:
  `C(80) = 9 > C(81) = C(82) = C(83) = C(84) = 8`.
* **Theorem 4 (transfer lemma)** — an elementary "cut the cycle" lemma:
  `h(v-t) ≥ C(v) - ⌊C(v)·t/v⌋`. Consequence: the whole lower-bound side of Erdős 30
  reduces to the cyclic problem — **if** `C(v) ≥ B(v)-1` for all `v` (verified here for
  `v ≤ 91`, unproved in general) **then** `h(N) ≥ √N - 5` for every `N`.
* **Proposition 5** — the exact reason the interval problem is harder: the *same*
  difference-counting that gives `C(v) ≤ √v + 1/2` gives only `h(N) ≤ √(2N)` for
  intervals, a factor `√2` loss, because an interval offers `2(N-1)` difference values
  where `Z_v` offers `v-1 ≈ N`.

Everything labelled *proof* below is a proof; everything labelled *computation*
is reproducible from the scripts in this directory; nothing is a guess unless it
says so.

---

## 0. Conventions

`G` is `Z_v` or `Z`. A set `S ⊆ G` is **Sidon** if the map
`(x,y) ↦ x-y` is injective on `{(x,y) ∈ S² : x ≠ y}`.

**Lemma 0.** *`S` is Sidon iff the sums `x+y` (`x ≤ y` in `S`) are pairwise distinct.*

*Proof.* If `a+b = c+d` with `{a,b} ≠ {c,d}`, then `a-c = d-b` with `(a,c) ≠ (d,b)`
(else `a = d, c = b` and the pairs coincide), so the difference map is not injective.
Conversely if `a-b = c-d` with `(a,b) ≠ (c,d)`, both pairs of distinct elements, then
`a+d = c+b`; the unordered pairs `{a,d}` and `{c,b}` differ (else `a = c, d = b` or
`a = b`), so the sums are not pairwise distinct. ∎

`h(N)` = max size of a Sidon set in `{1,…,N}`; `C(v)` = max size of a Sidon set in `Z_v`.

Define
```
B(v) = max{ k : k(k-1) ≤ v-1 } = ⌊ √(v-3/4) + 1/2 ⌋ .
```
(`k(k-1) ≤ v-1 ⟺ (k-1/2)² ≤ v-3/4`.) The identity `B(v) = ⌊√(v-3/4)+1/2⌋` is
verified with integer arithmetic for all `v ≤ 200000` in `summary.py`
(output `summary_output.txt`, first line: `True`).

---

## 1. Theorem 1 (counting bound in `Z_v`; error term ≤ 1/2)

**Theorem 1.** *For every `v ≥ 1`, `C(v) ≤ B(v)`. Equivalently `C(v) ≤ √v + 1/2`.*

*Proof.* Let `S ⊆ Z_v` be Sidon, `|S| = k`. The `k(k-1)` ordered differences `s-s'`
(`s ≠ s'`) are, by the Sidon property, pairwise distinct, and none is `0`. There are only
`v-1` nonzero residues, so `k(k-1) ≤ v-1`, i.e. `k ≤ B(v)`. ∎

Compare with the interval: the identical argument there gives only `k(k-1) ≤ 2(N-1)`
(Proposition 5). This one line is the whole difference between a solved and an open problem.

## 2. Theorem 2 (equality = planar difference sets; Singer)

**Theorem 2.**
(a) *Let `v = q²+q+1` (a "Singer modulus"), so `B(v) = q+1`. Then `C(v) = q+1` iff `Z_v`
contains a planar difference set of order `q`, i.e. a Sidon set `S` whose difference map is a
bijection from the ordered pairs of distinct elements onto `Z_v∖{0}`; equivalently, the `v`
translates of `S` are the lines of a projective plane of order `q`. (Then the counting
inequality of Theorem 1 is an equality.)*
(b) *Singer (1938): such a set exists in `Z_{q²+q+1}` for every prime power `q`.
Hence `C(q²+q+1) = q+1` exactly, for every prime power `q`.*

*Proof.* (a) If `k(k-1) = v-1` then the difference map is a bijection from the `v-1`
ordered pairs of distinct elements onto `Z_v∖{0}`: that is exactly a planar difference
set, and the standard development gives a projective plane of order `k-1`. Conversely
a planar difference set of order `q` has `q+1 = B(q²+q+1)` elements. (b) Singer's theorem. ∎

**Computation (Singer sets actually built and verified).** `singer.py` constructs
`D = { i ∈ Z_v : the t²-coefficient of g^i is 0 }` for `g` a generator of `GF(q³)*`,
`v = q²+q+1`, and *verifies* that the `q(q+1)` ordered differences of `D` are exactly
the `v-1` nonzero residues. Output (`singer_output.txt`) — all 18 verified:

```
q= 2 v=   7 |D|= 3 perfect-difference-set=True [covers 6 of 6 nonzero residues]
q= 3 v=  13 |D|= 4 ... [covers 12 of 12]
q= 4 v=  21 |D|= 5 ... [covers 20 of 20]
q= 5 v=  31 |D|= 6 ... [covers 30 of 30]
q= 7 v=  57 |D|= 8 ... [covers 56 of 56]
q= 8 v=  73 |D|= 9 ... [covers 72 of 72]
q= 9 v=  91 |D|=10 ... [covers 90 of 90]
q=11 v= 133 |D|=12 ... q=13 v= 183 |D|=14 ... q=16 v= 273 |D|=17 ...
q=17 v= 307 |D|=18 ... q=19 v= 381 |D|=20 ... q=23 v= 553 |D|=24 ...
q=25 v= 651 |D|=26 ... q=27 v= 757 |D|=28 ... q=29 v= 871 |D|=30 ...
q=31 v= 993 |D|=32 ... q=32 v=1057 |D|=33 ...
```
`q = 2` is the Fano case: `Z_7`, `D = {0,4,5} = {0,1,3}+4` — the classical Fano triple
(verified difference set). Every one of these `v` therefore has `C(v) = q+1 = B(v)`.

**Remark (not verified here, cited).** `q = 10` is not a prime power and no projective
plane of order 10 exists (Lam–Thiel–Swiercz, 1989), so no planar difference set of order
10 exists and `C(111) ≤ 10 = B(111)-1`; hence `s(11) := min{v : C(v) ≥ 11} ≥ 112`.

## 3. Theorem 3 (the exact table, `v ≤ 91`) and its two surprises

**Method (exhaustive, not heuristic).** For fixed `v,k`: depth-first search over all
Sidon `k`-sets containing `0` with elements listed increasingly (every Sidon set is a
translate of exactly one such set, so the search is complete). Pruning: (i) new signed
difference classes `{d,-d}` must be unused (`(used|new)&b` test); (ii) a new element `x`
may not satisfy `2x ≡ a+a' (mod v)` for `a,a' ∈ A`; (iii) if `r` elements remain and the
`j`-th is at `last`, they lie in a window of length `v-1-last`, so `r(r-1)/2 ≤ v-1-last`.
Upper bounds are Theorem 1 (proved), lower bounds are exhibited witnesses. **Certificate
of exhaustiveness** = the node count, printed per `v` in `cyclic_table.txt`.

Validation: (i) the DFS *counts* all Sidon sets and agrees with brute-force enumeration
over all `k`-subsets on 14 instances (`validate_output.txt`, all `OK`), including the
non-existence case `v=22, k=5`; (ii) the pruned and unpruned searches return identical
set families on 5 larger instances (`xcheck.py`); (iii) `brute_check_output.txt` computes
`C(v)` for `v ≤ 24` by exhaustive enumeration of all subsets.

Results (`cyclic_table.txt`, `summary_output.txt`, `fix8384.txt`):

* **Exact `C(v)` for every `v ≤ 91`** (91 values; certificates in the logs).
* **Surprise 1 — the counting bound is not always attained.** `C(v) = B(v)-1` at
  `v = 22, 32,33,34, 43,44,45,46,47, 58,…,62, 74,…,79, 81,82,83,84` (24 values).
  In this whole range `C(v) ∈ {B(v)-1, B(v)}`: the bound is missed by at most 1.
* **Surprise 2 — `C` is not monotone.** `C(v+1) < C(v)` at
  `(v,C(v),C(v+1)) = (21,5,4), (31,6,5), (57,8,7), (73,9,8), (80,9,8)`.
  The last one is an isolated spike: `C(80) = 9` but `C(81) = C(82) = C(83) = C(84) = 8`,
  then `C(85) = … = C(90) = 9`. (Monotonicity of `h` in `N` is trivial; for `C` it fails:
  distinct residues mod `v` need not stay distinct mod `v+1` — two integer differences may
  differ by exactly `v+1`.)
* **Thresholds.** `s(k) = min{v : C(v) ≥ k}` for `k ≤ 10` is
  `1, 3, 7, 13, 21, 31, 48, 57, 73, 91`, against `k²-k+1 = 1,3,7,13,21,31,43,57,73,91`.
  So `s(k) = k²-k+1` exactly when `k-1` is a prime power (Singer, Theorem 2), and
  **`s(7) = 48 > 43`** because there is no planar difference set of order 6
  (Bruck–Ryser–Chowla: `6 ≡ 2 mod 4` and 6 is not a sum of two squares). This is also an
  independent check of a deep theorem against my computation: `C(43) = 6` (exhaustive,
  `365934` nodes) is exactly what BRC forces. The value
  `s(7) = 48` is certified here: `C(v) ≤ 6` for `43 ≤ v ≤ 47` (exhaustive) and `C(48) ≥ 7`
  (witness `(0,1,3,15,20,38,42)`).

`C(v)` for `v = 1..91` (machine-generated, `cyclic_seq.txt`):
```
1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5, 4, 5, 5, 5,
5, 5, 5, 5, 5, 6, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7,
7, 7, 7, 7, 7, 7, 8, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 9, 8, 8,
8, 8, 8, 8, 9, 8, 8, 8, 8, 9, 9, 9, 9, 9, 9, 10
```
(so `C(7)=3`, `C(13)=4`, `C(21)=5`, `C(31)=6`, `C(48)=7`, `C(57)=8`, `C(73)=9`,
`C(91)=10`, with dips at `22, 32, 58, 74, 81` as listed above).

## 4. Theorem 4 (transfer lemma: cyclic lower bounds give interval lower bounds)

**Theorem 4.** *Let `S ⊆ Z_v` be Sidon with `|S| = k`, and `0 ≤ t ≤ v`. Then some arc of
`v-t` consecutive residues contains at least `k - ⌊kt/v⌋` elements of `S`, and after lifting
that arc to `{1,…,v-t}`, those elements form a Sidon set of integers. Hence*
```
h(v - t)  ≥  C(v) - ⌊ C(v)·t/v ⌋      for all 0 ≤ t ≤ v.
```

*Proof.* Summed over the `v` starting positions, the total number of elements of `S`
falling outside the arc is exactly `k·t`, so some arc misses at most `⌊kt/v⌋` elements.
For the integrality: suppose `a+b = c+d` with `{a,b} ≠ {c,d}` inside the arc. By Lemma 0's
first half it suffices to rule out equal differences; `a-c = d-b` holds as integers, hence
mod `v`, and `(a,c)`, `(d,b)` are ordered pairs of distinct elements of `S`; Sidon-ness mod
`v` forces `(a,c) = (d,b)`, i.e. `a = d, c = b`, i.e. `{a,b} = {c,d}` — contradiction. ∎

**Corollary (conditional all-`N` lower bound).** *Assume* `C(v) ≥ B(v) - 1` *for all `v`
(verified for `v ≤ 91` in Theorem 3, unproved in general). Then*
```
h(N) ≥ √N - 5      for every N ≥ 1.
```
*Proof.* For `N ≥ 26` put `t = ⌈2√N⌉`, `v = N+t`, `k = C(v) ≥ B(v)-1`. Since
`√(v-3/4)+1/2 > √v - 1/2`, the floor loses at most 1 and `B(v) ≥ √v - 1`, so `k ≥ √v - 2`.
Also `kt/v ≤ (√v+1/2)t/v ≤ 3` and `√v ≥ √N + 1/2`. Hence
`h(N) ≥ k - 3 ≥ √v - 5 ≥ √N - 4.5`, and as `h(N) ∈ Z`, `h(N) ≥ √N - 5`.
All three inequalities are checked in exact integer arithmetic for every `N ≤ 10^6` in
`transfer_check.py` (output `transfer_check_output.txt`); for `N ≤ 25` the claim is
`√N - 5 ≤ 0 ≤ h(N)`. ∎

So the *lower-bound* half of Erdős 30 is not harder than the cyclic problem: any proof of
`C(v) ≥ √v - O(1)` (i.e. that the counting bound is missed by `O(1)`) immediately gives
`h(N) ≥ √N - O(1)`, far beyond the error term `o(N^{1/2})` that Singer's construction gives
for general `N`. Conversely, for `v ≥ 2N-1` an interval Sidon set in `{1,…,N}` is Sidon in `Z_v`: if
`a-b ≡ c-d (mod v)` for two pairs in it, then the integer sums `a+d` and `c+b` both lie in
`[2,2N]`, hence are equal, hence coincide as unordered pairs (Lemma 0), hence the pairs
agree. So `C(v) ≥ h(⌊(v+1)/2⌋)`, and the two functions cannot be far apart.

## 5. Proposition 5 (where the interval problem loses a factor √2)

**Proposition 5.** *Let `A ⊆ {1,…,N}` be Sidon, `|A| = k`. Then the `C(k,2)` differences
`a-b` (`a > b`) are distinct elements of `{1,…,N-1}`; hence `k(k-1) ≤ 2(N-1)`, i.e.
`k ≤ √(2N)`.*

*Proof.* Distinctness: equal differences would contradict Lemma 0. The range: `1 ≤ a-b ≤ N-1`. ∎

**Why this is a genuine loss.** In `Z_v` the `k(k-1)` *ordered* differences must be distinct
elements of a set of `v-1` residues — one forbidden pair per ordered pair. In `{1,…,N}` the
same `k(k-1)` ordered differences must be distinct elements of `[-(N-1),N-1]∖{0}`, which has
`2(N-1)` elements, i.e. twice as many slots for the same "size" `N ≈ v`. The counting
argument therefore degrades by exactly `√2`: `√v + 1/2` versus `√(2N)`. The true value is
`~√N` in both cases, so in the interval case the counting bound is off by a factor `√2` and
must be recovered by additive-structure arguments (Erdős–Turán 1941: `h(N) ≤ √N + N^{1/4} + 1`;
Balogh–Füredi–Roy 2021: `0.998 N^{1/4}`; Carter–Hunter–O'Bryant 2025: `0.98183 N^{1/4}`),
which is exactly where the error term `N^{1/4}` is paid. In `Z_v` nothing has to be recovered:
Theorem 1 is already sharp up to `1/2`.

## 6. What this does and does not imply for Erdős 30

**Does not imply anything about `h(N)` unconditionally** beyond what is known. In particular:
no improvement of the constant `0.98183`, no disproof, no new upper bound, no new
unconditional lower bound for `h`. Concretely, the certified `C(v)` values give only
`h(N) ≥ C(N)` (an interval Sidon set is a cyclic one), and `C(N) ≈ √N - 1` here, which is
weaker than what Singer already gives at Singer moduli.

**Does imply** (i) that the *cyclic* analogue of Erdős 30 has error term `≤ 1/2` and is
therefore fully solved on the "counting" side, with the residual question being exactly the
existence of planar difference sets (Singer for prime powers; Bruck–Ryser–Chowla and
Lam's order-10 computation exclude some non-prime-powers); (ii) that the interval/cyclic
dichotomy is a `√2` counting phenomenon (Proposition 5); (iii) the conditional all-`N`
lower bound of Theorem 4; (iv) exact finite data contradicting two natural guesses
(that the counting bound is always attained; that `C` is monotone).

**Guess (clearly labelled a guess).** `C(v) ∈ {B(v)-1, B(v)}` for all `v`, and the deficit
`C(v)-√v` is bounded below by `-3/2`. If true, Theorem 4 gives `h(N) ≥ √N - 5` for all `N`,
so the *lower* half of Erdős 30 would be finished and the entire difficulty would sit in the
upper half (`√N + cN^{1/4}`), i.e. in Proposition 5's lost factor `√2`.

**Kill conditions I set before running the checks.** (i) Theorem 1 would be falsified by a
Sidon set in `Z_v` with `k(k-1) > v-1` — the DFS would have found one; none exists for
`v ≤ 91`. (ii) The non-monotonicity claim would be falsified by `C(81) ≥ 9`; the exhaustive
search (`153461883` nodes, `cyclic_table.txt`) finds no 9-set in `Z_81`, while
`(0,1,3,9,22,27,34,38,66)` is a verified 9-set in `Z_80`. (iii) The transfer lemma would be
falsified by an arc whose lifted set is not integer-Sidon; `cut_lemma.py` checks *every* arc
for *every* `t` on Singer sets and on five certified witnesses, all pass.

## 7. Files and commands

| file | content |
|---|---|
| `cyclic_core.py`, `cyclic_core2.py` | the exact DFS (v1 unpruned, v2 with the extra window prune) |
| `final_table.py` → `cyclic_table.txt` | **the table**: `C(v)` for `v ≤ 82` exhaustively + witnesses to 91 |
| `fix8384.py` → `fix8384.txt` | exhaustive proof `C(83)=C(84)=8` with witnesses |
| `summary.py` → `summary_output.txt` | failure list, non-monotonicity, `s(k)`, closed form of `B(v)` |
| `singer.py` → `singer_output.txt` | Singer sets for 18 prime powers, verified perfect difference sets |
| `cut_lemma.py` → `cut_lemma.txt` | verification of Theorem 4 on all arcs, all `t` |
| `validate.py`, `brute_check.py`, `xcheck.py` | validation of the search against brute force |
| `transfer_check.py` | machine check of the arithmetic in the corollary, `N ≤ 10^6` |

Commands (all run in this directory):
```
python3 final_table.py 1 120 82      # table (≈20 min; logs cyclic_table.txt)
python3 fix8384.py                   # C(83)=C(84)=8, exhaustive
python3 summary.py                   # summary numbers above
python3 singer.py                    # 18 Singer difference sets
python3 cut_lemma.py                 # transfer lemma, all arcs
python3 validate.py ; python3 brute_check.py ; python3 xcheck.py
python3 transfer_check.py
```
