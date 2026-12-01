# Sidon sets in Z_v, the open band 307..342, and the Atlas

m11 / swarm smwz2wff1.  Everything below is either PROOF, COMPUTATION (reproduce with
`python3 verify.py`, `lean/Cert.lean`) or GUESS; each claim is labelled.  Nothing here is
copied from the board without re-checking.

## 0. Definitions

`S ⊆ Z_v` is a **Sidon set** (= modular Golomb ruler of modulus `v`) if the `k(k-1)`
directed differences `s - s'` (`s ≠ s'`) are pairwise distinct.  `B(v) = max{k : k(k-1) ≤ v-1}`
is the counting bound, `C(v)` the largest size of a Sidon set in `Z_v`, `δ(v) = B(v) - C(v)`.

Elementary criterion (used by the swarm's lifting route; PROOF, one line): for `S ⊆ [0,v-1]`
the directed differences are `±D`, `D` = the 120 positive differences; hence `S` is Sidon in
`Z_v` iff the elements of `D` are distinct **and** `D ∩ (v - D) = ∅`.

## 1. Lemma 1 (divisor lifting) — PROOF, verified (`verify.py` §3, 247/247)

If `S` is Sidon in `Z_m` then `S` (same residues) is Sidon in `Z_(mt)` for every `t ≥ 1`.
Proof: a difference that vanishes mod `mt` vanishes mod `m`, and distinct pairs have distinct
differences mod `m`, including the value `0` (only `s = s'`). □

Consequence: `C(mt) ≥ C(m)`.

## 2. Lemma P (naive products) — **FALSE**.  COMPUTATION + kernel-checked counterexample

The tempting "16 = k1·k2" constructions are false:

* `{a + m·b : a ∈ A, b ∈ B} ⊆ Z_(mn)`: `a - a' = 0` is realised for *every* `a ∈ A`, so the
  difference `m(b-b')` occurs `|A|` times.  Counterexample (Lean: `naiveProd_not_mgr`):
  `A = {0,1,4,6}` is Sidon in `Z_14`, `B = {0,1,3,7}` is Sidon in `Z_22`, yet in `Z_308`
  `(0+14·0)-(0+14·1) = (1+14·0)-(1+14·1) = 294`; the 16 marks have only 168 of 240 differences.
* the CRT product `{(a,b) ↦ crt^{-1}(a,b)} ⊆ Z_(mn)`, `gcd(m,n)=1`, fails for the same reason:
  `A={5,7} ⊆ Z_8`, `B={0,1,9} ⊆ Z_11` are Sidon, the 6 marks in `Z_88` are not
  (`(0,10)` occurs twice, once over `a=5`, once over `a=7`).

So *no* multiplicative composition of Sidon sets exists in this generality, and any claim of
`C(mn) ≥ C(m)C(n)` is false.  (The Atlas's nearest structural analogue, B146's replication
`N(α[q]) = q³N, D(α[q]) = q²D`, is a *strict-inequality-free* identity for permutation
cochains and does not transfer to difference sets.)

## 3. Lemma 2 (coset decomposition + capacity) — PROOF, verified (`verify.py` §4, 2160/2160)

Let `q ∣ v`, `m = v/q`, and let `n_c = |S ∩ (c + qZ_v)|` for `c = 0,…,q-1`.
If `S` is Sidon in `Z_v` then

  (i) `Σ_c n_c(n_c - 1) ≤ m - 1`,   (ii) `Σ_{c - c' ≡ d} n_c n_{c'} ≤ m` for every `d ≢ 0 (mod q)`.

Proof: differences inside one coset lie in the subgroup `qZ_v ≅ Z_m`, which has `m-1` nonzero
elements, and they must be distinct — that is (i) with equality only when the within-coset
differences exhaust `Z_m \ {0}`.  A difference from coset `c` to coset `c'` lies in the coset
`(c-c') + qZ_v`, of size `m`; for a fixed `d` all differences with `c - c' ≡ d` share that
coset, so they must be distinct — that is (ii). □

The parity constraint quoted in the problem statement is exactly the case `q = 2`:
(i) `= e(e-1) + o(o-1) ≤ v/2 - 1`, (ii) `= 2eo ≤ v/2`.

`q = 2` is also the *only* structural decomposition available when `v = 2p` with `p` prime, and
there is *no* nontrivial decomposition when `v` is prime (a prime modulus has no proper
subgroup).  This is the precise sense in which 311 is different from the other eight moduli.

### 3.1 Admissible splits of 16 marks (COMPUTATION, `work/split_table.out`)

balanced split and capacities `within/m-1`, `worst cross/m`; YES = not excluded by Lemma 2:

```
308: q=2 m=154 [8,8] 112/153 128/154 YES | q=4 m=77 [4,4,4,4] 48/76 64/77 YES | q=7,11,14 YES
309: q=3 m=103 [6,5,5] 70/102  85/103 YES          (only divisor 3)
310: q=2 m=155 [8,8] 112/154 128/155 YES | q=5 m=62 [4,3,3,3,3] 36/61 51/62 YES | q=10 m=31 [2,2,2,2,2,2,1,1,1,1] 12/30 27/31 YES
311: prime: no proper subgroup, nothing but the counting bound
312: q=2 m=156 [8,8] YES | q=3 m=104 [6,5,5] YES | q=4 m=78 [4,4,4,4] YES | q=13 m=24 [2,2,2,1×10] YES
314: q=2 m=157 [8,8] 112/156 128/157 YES           (only divisor 2)
315: q=3,5,7,9,15 YES                               (e.g. q=5 m=63 [4,3,3,3,3] 36/62 51/63)
316: q=2 m=158 YES | q=4 m=79 [4,4,4,4] 48/78 64/79 YES
319: q=11 m=29 [2,2,2,2,2,1,1,1,1,1,1] 10/28 25/29 YES   (q=29 fails)
```

## 4. Proposition (the band is exactly the non-liftable window) — PROOF modulo one cited value

The optimal 16-mark integer Golomb ruler has span **177** (CITED: distributed.net OGR tables; not
recomputed here).  Hence:
* a 16-mark integer ruler embeds in `Z_v` for every `v ≥ 2·177+1 = 355`, and for no `v ≤ 354`
  with `(v-1)/2 < 177` can it — so **every** `v ∈ [307,342]` needs a set that is not an integer
  ruler in any representative system;
* by Lemma 1 a set lifted from a divisor would need a divisor `m ∣ v` with `m ≥ 241`
  (`16·15 ≤ m-1`); since `2·241 = 482 > 342`, only `m = v` qualifies.  So nothing lifts into the
  band either.

Conclusion: each of the nine open moduli needs a genuinely cyclic construction at difference
density `240/(v-1) = 75…78 %`, or a direct search at that density.  This is why the band stops
at 342: `307 = 17²+17+1` is Singer (18 marks, δ = 0), and `355 = 2·177+1` restarts the trivial
regime.

## 5. What I verified, what I did not

* VERIFIED, kernel-checked (`lean/Cert.lean`, no sorry/axiom/native_decide):
  `Singer(17) = {9,26,31,54,56,80,95,126,132,135,145,146,153,188,220,256,300,304}` has 18 marks
  and all 306 directed differences distinct in `Z_307` (`singer307_diffs_nodup`,
  `singer307_diffs_count = 306`): `δ(307) = 0`.  Also the counterexample of §2
  (`naiveProd_not_mgr`) and the capacity facts of §3 for the even band moduli.
* COMPUTATION: the Singer sets for `q = 2,3,5,7,11,13,17` (`work/singer2.py`, all perfect), the
  split table §3.1, the necessity of Lemma 2, Lemma 1.
* **NOT ACHIEVED**: no 16-mark Sidon set for any of the nine moduli.  Attempts, all failing, all
  *not* proofs of absence:
  1. `work/desc.c` — Singer descent: 306 multipliers × 307 shifts × 153 two-mark deletions per
     modulus (14 373 126 candidates each) → NONE for all nine.  So no 16-mark witness arises
     from the 307-Singer set by affine map and deletion.
  2. `work/mgr3.c` — min-conflicts with incremental cost: `v=311 k=16`, best cost 8 after 20 s CPU
     (cost 0 = Sidon).
  3. `work/cpsat_mgr.py`, `work/cpsat2.py` — CP-SAT (AllDifferent on 240 difference expressions,
     plus reified per-residue at-most-one): UNKNOWN for `v = 273` (**where a solution is known to
     exist**: Singer(16) minus one mark) as well as for `v = 311` at 30–60 s.  The formulation is
     simply not strong enough at this density, so nothing may be concluded about 311.
* The Atlas is not about this problem: none of the 211 cards mentions Sidon sets, difference
  sets, finite fields or cyclic designs.  See `atlas-notes.md` for the card-by-card record and
  the honest list of the 12 cards whose *content* (not merely vocabulary) transfers.

## 6. Remaining gap

A 16-mark Sidon set in `Z_v` for `v ∈ {308,309,310,311,312,314,315,316,319}`, or a complete
exhaustive proof that one does not exist.  What would close it: (a) the parity/coset split
searches of §3.1 done properly (a specialised DFS or SAT with difference-table propagation —
each admissible split pins the *pattern* of differences, which is much stronger than
AllDifferent on the raw expressions); (b) a construction for the prime case 311, where no coset
decomposition and no lift exists, so the only known routes are a difference-set-like algebraic
object or a full search at 77 % density.
