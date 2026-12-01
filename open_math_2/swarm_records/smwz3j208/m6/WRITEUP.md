# 308 / 16 marks: literature determination, obstruction screen, and a verified 15-mark bound

Direction d9 (member m6). Question: does a 16-mark Sidon set exist in Z_308 (all 240 directed
differences distinct and nonzero)? This file records what is **established**, what is
**computed**, and what is a **guess**, in the brief's PROOF / COMPUTATION / GUESS terms.

---

## 0. Normalisation and the exact criterion (PROOF)

For `S ⊆ Z_n` with `|S| = k`, choose the representatives `0 ≤ s < n`. The `k(k-1)` directed
differences are equal mod `n` exactly when two of them are equal or differ by `±n`. Writing
`D = {b-a : a<b}` for the `C(k,2)` positive differences, this gives

> **Criterion.** `S` is a `(n,k)`-MGR (a `k`-mark modular Golomb ruler, i.e. a Sidon set in `Z_n`)
> iff
> (i) the elements of `D` are pairwise distinct (an integer Golomb ruler), and
> (ii) no two elements of `D` sum to `n` (this also excludes `n/2 ∈ D` when `n` is even).

Proof: the directed differences are `±D`. `d ≡ ±d' (mod n)` with `{d,d'} ⊂ [1,n-1]` happens iff
`d = d'` or `d + d' = n`. ∎

Consequences used below: the counting bound `k(k-1) ≤ n-1` gives `B(308) = 18` (18·17 = 306 ≤ 307,
19·18 = 342 > 307), and the "Lemma 2.1" transfer: an integer Golomb ruler of order `k` and length
`L` is an `(n,k)`-MGR for every `n ≥ 2L+1` (then (ii) is vacuous).

## 1. What the literature determines — `(308,16)` is OPEN (PROOF, from published theorems)

* **Buratti & Stinson**, *New results on modular Golomb rulers, optical orthogonal codes and related
  structures*, Ars Math. Contemp. **20** (2021) 1–27 (arXiv:2007.01908): they **completely
  determine** `MGR(k) = {v : a (v,k)-MGR exists}` for all `k ≤ 11` (their Thm 2.3), and prove the
  general existence theorem `(v,k)`-MGR for all `v ≥ 3k²-1` (Thm 2.6) — for `k = 16` that is
  `v ≥ 767`.
* **Gordon**, *Modular Golomb rulers and almost difference sets*, arXiv:2408.16721v3: exhaustive
  canonicity-pruned searches extend the determination to `k ≤ 15`:

  ```
  MGR(12) = {133} ∪ {156} ∪ {158,159} ∪ {v : v ≥ 161}
  MGR(13) = {168} ∪ {183} ∪ {v : v ≥ 193}
  MGR(14) = {183} ∪ {v : v ≥ 225}
  MGR(15) = {255} ∪ {v : v ≥ 267}
  ```

  This is exactly the source of the brief's "δ(v) ≤ 2 for every v ≤ 306": for `v ≤ 306` one band
  down needs 15 (resp. 14, 13, 12) marks, and `MGR(15) ⊇ {v ≥ 267}` etc. cover every band.
* **Nothing is known for `k = 16` below `v = 431`.** The only published lower-bound mechanisms are
  Lemma 2.1 (Gordon's Lemma 11) and Thm 2.6. OEIS A004136 (`a(n)` = least modulus admitting an
  `n`-mark MGR) gives `a(16) = 255` with the explicit lex-first set
  `{0,1,3,7,15,26,31,53,63,98,107,127,140,176,197,215}` (length 215 → Lemma 2.1 gives `v ≥ 431`);
  `a(15) = 255`, `a(17) = 273`, `a(18) = 307`.

  ⇒ **`MGR(16)` is undetermined on the whole window `[256, 430]`, which contains 308.** Both
  alternatives (16 marks at 308, or none) are consistent with everything published.

## 2. Obstruction screen: no published necessary condition excludes 16 marks at 308 (COMPUTATION)

`work/screen.py` codes every published necessary condition and applies it to `v ∈ [307,342]`,
`k = 16,17,18`:

* Buratti–Stinson Thm 3.6 (`v = k²-k+2ℓ` ⇒ `k-2ℓ+4i`/`k-2ℓ+2+4i` is a square for some `i < ℓ`),
* Lemma 3.8 (all such values are `≡ 0,1 mod 4`), Thm 3.9 (excluded intervals), Thm 3.11
  (`k-2ℓ+4i` square **and** `k-2ℓ+2i+4j(+2)` a sum of two squares), Cor 3.12,
* Cor 3.4 (Bose–Connor for `v = k²-k+2`), which applies at `v = 308 = 18²-18+2` for `k = 18`,
* the Ramsey/Ryser-type condition of Gordon's §III (Thm 9–10).

Output: **not one `(v,k)` in the band is excluded**, at `k = 16`, `17` or `18`. For instance at
`k = 16`, `v = 308`: `ℓ = 34`, `v ≡ 4 (mod 8)`; the values `k-2ℓ+4i = 4i-52` are squares exactly for
`i ∈ {13,14,17,22,29}` — and these five indices are precisely the five feasible parity splits
`ab = 77-i` with `a+b = 16`, i.e. `(a-b)² = 256-4ab`. Every one of them admits
`k-2ℓ+2i+4j+2` a sum of two squares. So the 2-square machinery is exhausted, exactly as the
brief's parity count suggested.

Together with d8's theorem (the Delsarte/PSD relaxation attains the counting bound, so no
positive-definite `f` can force `k ≤ 15`) the conclusion is: **the negative side has no tool.**

## 3. A verified bound: `β(308) ≥ 15`, i.e. `δ(308) ≤ 3` (COMPUTATION, self-contained)

`work/lift15.py` constructs 15-mark MGRs at 308 by dilating/translating the published `a(15) = 255`
set and testing the criterion of §0. 696 of the `255·128 = 32640` affine images lift. Example:

```
S = {0, 18, 58, 59, 61, 65, 73, 84, 89, 111, 121, 156, 165, 185, 198}
```

Verification (two independent programs, `work/lift15.py` and `work/verify16.py`):
all 210 directed differences distinct and nonzero; 105 difference classes used, each exactly once;
class 154 unused. Hence `β(308) ≥ 15` and `δ(308) = B(308) - β(308) ≤ 18 - 15 = 3`; the literature
route (Gordon's `MGR(15) ⊇ {v ≥ 267}`) gives the same bound.

`β(308) ∈ {15,16,17,18}`. (`β ≥ 15` is the trivial part; the whole question is whether 16 is
attainable. Note the 15-mark set above is *not* extendable — all 293 candidate 16th marks fail —
so extending a 15-set is hopeless in general: a 16th mark needs 30 fresh differences out of the
~67 free residues, probability ≈ 1e-15 per candidate.)

## 4. Why nobody will certify a negative today (estimate, GUESS-adjacent but arithmetic)

The complete search tree for 16 marks at 308 is the set of *partial* Sidon configurations
(`0 ∈ S`, marks increasing). Their number at `j` marks is
`≈ C(307, j-1) · exp(-C(C(j,2),2)·2/308)`, which peaks near `j = 11` at `≈ 10^13` nodes
(8 marks: `5·10^11`, 12 marks: `4·10^12`). Translation-fixing (308) and reflection (2) give a
factor ≈ 600, leaving `≈ 10^10` nodes. So a **certified** negative (complete enumeration) is out of
reach on this hardware; the AK-style "complete DFS with node counts" cannot be delivered, and any
claimed exhaustive negative at `k = 16` should be treated with suspicion unless the node counts
are shown to be in the thousands.

Heuristic placement of 308 (GUESS): the thresholds `V_k = min MGR(k)` for the four published bands
are `V_13 = 193`, `V_14 = 225`, `V_15 = 267` against counting bounds `157, 183, 211`, i.e. ratios
`1.229, 1.230, 1.266`. Extrapolating the ratio gives `V_16 ≈ 1.27·241 ≈ 306`, extrapolating the
increments (`36, 42, 56`) gives `241 + 70 = 311`. **308 sits on the knife edge**, slightly below
the extrapolated threshold — which is consistent both with the brief's difficulty at 308–312 and
with the successes at 313, 317, 318, 320–342. Priors: 16 marks at 308 exist with probability
around 1/2, and if they exist they are rare (the naive Poisson count `C(308,16)·exp(-7140/154)`
gives `~10^6`, but the same heuristic at `(255,16)` gives ~5 solutions where the true number is
small, and the density `240/307 = 78%` makes it possibly far smaller).

## 5. Verification protocol for a positive answer (ready to run)

`work/verify16.py "<marks>"` runs three independent checks (ordered-difference set; class
multiset with `c(d)=min(d,308-d)` and `154` absent; a direct pair-of-pairs collision scan with no
class map). A positive claim is accepted here only if it passes all three, prints
`PASS n=308 k=16 240 directed differences distinct and nonzero`. For a kernel-checked certificate
note that `decide` over `ZMod 308` is unusable in this Mathlib (kernel recursion-depth failure on
trivial goals, minutes per goal) and `native_decide` introduces an axiom
(`s15._native.native_decide.ax_1_1`), so a Lean certificate must go through `Fin 308`/`Nat`
arithmetic with a reflection lemma, not through `ZMod` evaluation.

## 6. Status

* `δ(307) = 0` (Singer; also OEIS A004136 `a(18) = 307`).
* `δ(308) ≤ 3` PROOF+COMPUTATION (§3). `δ(308) ≥ 1` is not needed: `β(308) ≥ 15` already.
* Whether `β(308) ≥ 16`: **open**; not settled by the literature (§1) and not excluded by any
  published necessary condition (§2). A witness settles `δ(308) ≤ 2`; a proof of non-existence
  would need a new obstruction, since exhaustive certification is infeasible (§4).

## 7. Addendum: the whole first band is at worst `δ ≤ 3` (COMPUTATION, complete)

`work/band15_sets.txt`, `work/band15.py`, `work/band15_verify.py`.
For **every** `v ∈ [307,342]` an explicit 15-mark Sidon set is produced and independently verified
(two passes: class scan, and an ordered-difference pass that does not use the class map). Output:
`checked 36 moduli; failures: NONE`. Construction: the published 15-mark MGR at 255, all
`255·128` affine images, marks lifted to integers; the lift is a `(v,15)`-MGR iff no two of its
105 positive differences sum to `v` (and `v/2` is not a difference). Hence

> `β(v) ≥ 15` for every `v ∈ [307,342]`, i.e. `δ(v) ≤ 3` across the whole first band,

independently of the brief's unverified 16-mark claims at 313, 317, 318, 320–342. For 308 itself:
`{0,18,58,59,61,65,73,84,89,111,121,156,165,185,198}`.

The same instrument for 16 marks gives nothing: a 240-difference set that also lives inside 254
residues (as the `a(16)=255` set does) has ≈89 pairs summing to any given band modulus, so the
`255 → [307,342]` lift cannot work; equivalently, downward modulus continuation (d14) is not a free
lift, it needs genuine repairs at each step.

## 8. What would settle the problem

* Positive: a 16-mark set, verified three ways (§5) — `δ(308) ≤ 2`; the corrected conjecture
  survives at its first band.
* Negative: `β(308) = 15`, i.e. `δ(308) = 3`. Not reachable by enumeration (§4) and not reachable
  by any published necessary condition (§2) or by the Delsarte/PSD relaxation (d8). It needs a new
  obstruction; the parity residue-profile machinery (Buratti–Stinson Thm 3.6/3.11) is provably
  exhausted at 308 because the five feasible parity splits `(a-b)² = 256-4ab` supply exactly the
  five admissible `i`, and each passes the two-squares test.
