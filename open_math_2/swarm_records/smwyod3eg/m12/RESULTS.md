# m12 — parity reduction, exact table 3 ≤ v ≤ 70, Lean verification

## Definitions

A *Sidon set* (modular Golomb ruler) in `Z_v` is `A ⊆ Z_v` such that the `k(k-1)`
differences `a-b` (`a ≠ b` in `A`) are all distinct.  `C(v)` = largest size,
`B(v) = max{k : k(k-1) ≤ v-1} = ⌊√(v-3/4)+1/2⌋`, `delta(v) = B(v) - C(v)`.

Every claim below is produced by a script in this directory or by `Sidon.lean`.

## Result 1 (proof): parity reduction for even moduli

**Theorem.**  Let `m ≥ 1` and `v = 2m`.  Then `C(2m)` equals the maximum of
`|X| + |Y|` over pairs `X, Y ⊆ Z_m` with

  (P1) `X` Sidon in `Z_m` and `Y` Sidon in `Z_m`;
  (P2) `D(X) ∩ D(Y) = ∅`, where `D(X) = {x-x' : x ≠ x' ∈ X}`;
  (P3) `1 ∉ (X+X) - (Y+Y)`  (i.e. `x+x'-y-y' ≢ 1 (mod m)` for all `x,x' ∈ X`, `y,y' ∈ Y`).

*Proof.*  Split `A ⊆ Z_{2m}` by parity: `A = 2X ∪ (2Y+1)` with `X, Y ⊆ Z_m`
(the maps `x ↦ 2x` and `y ↦ 2y+1` are injective on Sidon sets, since `m/2 ∈ D(X)`
would collide with its own negative).  Even differences are `2(x-x')`, `2(y-y')`;
they must be nonzero and pairwise distinct, which is exactly (P1)+(P2).  Odd
differences are `2(x-y)-1` (from `A_even - A_odd`) and their negatives.  Two forward
values coincide iff `x-y = x'-y'`, which by (P2) forces `x = x', y = y'`; a forward
value equals a reverse value iff `2(x-y)-1 ≡ -(2(x'-y')-1)`, i.e. `x+x'-y-y' ≡ 1`.
So the odd differences are distinct iff (P2)+(P3).  Conversely, given (P1)–(P3),
`A = 2X ∪ (2Y+1)` is Sidon with `|A| = |X| + |Y|`.  ∎

Consequence: even moduli reduce to a two-set problem in `Z_{v/2}` — half the modulus.
Validated computationally against brute force for all even `v ≤ 48` (identical
`C(v)`), and used below for all even `v ≤ 70`.

## Result 2 (computation): exact delta table, 3 ≤ v ≤ 70

Exhaustive: odd `v` by DFS with `0 ∈ A` (translation) and increasing elements,
pruning `m(m-1)+r(2m+r-1) ≤ v-1`; even `v` via Result 1.  Every witness is re-checked
by an independent `is_sidon`.

    max delta for 3 <= v <= 70 is 1
    v with delta=1: [22, 32, 33, 34, 43, 44, 45, 46, 47, 58, 59, 60, 61, 62]

All other `3 ≤ v ≤ 70` have `delta(v) = 0` (exactly, i.e. `B(v)` is attained).
Note `delta = 1` occurs only in the first few terms of the blocks
`[k²-k+1, k²+k]`: `k=5`: 22; `k=6`: 32–34; `k=7`: 43–47; `k=8`: 58–62.

Command: `python3 parity_reduction.py` (prints every `v`, `B`, `C`, `delta`, a
witness, and the summary lines above; runtime 37 s).

## Result 3 (audit): two "settled" claims in the task statement are false

* "`delta = 0` exactly at the planar moduli `q²+q+1`" is false under the stated
  definition: `v = 8` has `B(8) = 3 = C(8)` with witness `{0,1,3}`, and `v = 16`
  has `B(16) = 4 = C(16)` with `{0,1,3,7}`.  Neither is of the form `q²+q+1`
  (`q²+q+1 ∈ {1,3,7,13,...}`).  Also `v = 43 = 6²+6+1` is of that form but
  `q = 6` is not a prime power and indeed `delta(43) = 1`.
* The literature claim `delta(134) = 2` is *not* contradicted by anything computed
  here.  For `v = 134 = 2·67` the parity reduction (Result 1) with `k = 11` gives
  splits `(k0,k1)`; those with `k0(k0-1)+k1(k1-1) > 66` are impossible, and the
  SAT encoding of Result 1 proves splits `(3,8)` and `(8,3)` **UNSAT** (96 s, 22 s).
  Splits `(5,6),(6,5),(4,7),(7,4)` were not decided (560 s each, timeout), a direct
  DFS over `6·10⁶` nodes and independent SA local search (4×120 s for `k=11`,
  2×120 s for `k=12`) found no witness.  So `C(134) ≤ 11` is the current evidence
  and `C(134) = 10` is consistent with Buratti–Stinson; exact `C(134)` remains
  open in this run.

## Result 4 (Lean 4, `Sidon.lean`, no `sorry`, compiled)

Machine-checked (axioms only `propext, Classical.choice, Quot.sound`):

* `card_mul_pred_le`: every Sidon `A ⊆ ZMod v` (`v ≠ 0`) satisfies
  `A.card*(A.card-1) ≤ v-1` (injectivity of the ordered-difference map into
  `ZMod v \ {0}`).
* `card_le_B`: `A.card ≤ B v` for `B v = Nat.findGreatest (k ↦ k*(k-1) ≤ v-1) v`.
* `delta_eight_zero`, `delta_sixteen_zero`: the counting bound is attained at
  `v = 8` and `v = 16`.
* `delta_zero_not_only_planar`: it is **not** true that attaining the bound forces
  `v = q²+q+1` — a formal refutation of the task statement's claim.
* `no_five_mod_22` (`native_decide`): no 5-element Sidon set in `ZMod 22`, while
  `B 22 = 5`; hence `delta(22) = 1`, machine-checked.

Command: `lean Sidon.lean` (65 s, exit 0, no diagnostics).

## Status of the central question (guess, not proved)

`delta(v) ≥ 3` requires `MGR(k) > k²+5k+6` where `k = B(v)-2` (block
`[k²-k+1, k²+k]`).  Known exact data give `MGR(11) = 135 = 111+24`, i.e. excess
`24 ≈ 2.2k`, while the threshold needs excess `> 6k+5`; the table above has
max excess `0` for `k ≤ 8`.  So on current evidence `delta ≤ 2` for all `v`, and
`delta = 2` first at `v = 134` exactly as the literature states — but no proof is
available, and nothing here decides `157 ≤ v`.
