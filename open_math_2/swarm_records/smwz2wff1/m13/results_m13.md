# m13 / swarm smwz2wff1 — the top side of the open band, plus what the Atlas does and does not give

Everything below is labelled **PROOF**, **COMPUTATION** (exact, reproducible by the command shown) or **GUESS**.
All arithmetic is exact integer arithmetic; no floating point enters any verdict.

## 0. Targets and notation

`Z_v` cyclic of order `v`; `A ⊆ Z_v` with `|A| = k` is a *modular Golomb ruler* (MGR, directed-difference Sidon)
iff the `k(k−1)` ordered differences `a − b` (`a ≠ b`) are pairwise distinct. `B(v) = max{k : k(k−1) ≤ v−1}`,
`C(v) = max{k : a k-mark MGR exists in Z_v}`, `δ(v) = B(v) − C(v)`.
**COMPUTATION** `B(v) = 17` for `v ≤ 306`, `B(v) = 18` for `307 ≤ v ≤ 342`, `B(v) = 19` from `v = 343`
(30-line check, `python3 -c` in `sidon.py:B`). So on the open band `δ(v) ≤ 2` ⇔ `C(v) ≥ 16`.

## 1. Atlas (211/211 cards read) — see notes_atlas.md

Independent extraction of the `const D=` blob: 211 nodes, 638 links, stats identical to `results/atlas_web.json`;
my JSON is *equal* to the reference on all four keys. **Verdict: 0 of 211 bridges are about Sidon sets, MGRs,
difference sets or finite-field combinatorics**; keyword screen: sidon/code/golomb/cyclic/subgroup/singer/F2/
combinatoric/copositive/laminar/Delsarte/association all zero. 18 cards are method-adjacent (B77, B138 closest:
threshold count vs exact extremal maximum; counting inequality as an impossibility certificate; B106: a collision
refutes, no collision proves nothing). No construction or obstruction below rests on a bridge; I say so explicitly.

## 2. PROOF — the existence spectrum is not monotone (new, and it changes the strategy)

**Lemma 1 (slack-one square obstruction).** Let `k ≥ 2`, `v` even, and let `A ⊆ Z_v` be a `k`-mark MGR with
`v = k(k−1) + 2`. Then the unique non-difference is `v/2` (the difference set is closed under negation), and with
`ω = e^{2πi/v}`, `Â(t) = Σ_{a∈A} ω^{ta}`, the identity `|Â(t)|² = (k−1) − Σ_{n∈N} ω^{tn}` (N = the non-used
residues, here `{v/2}`) at `t = v/2` gives `|Â(v/2)|² = (k−1) − (−1)^{v/2}`. But `Â(v/2) = (k−2m)` with
`m = #{a ∈ A : a odd}` is an integer, so `(k−1) − (−1)^{v/2}` must be a perfect square. ∎
**Corollary.** `C(22) ≤ 4` (`k=5`: `4 − (−1)^{11} = 5`, not a square), so `δ(22) = 5 − 4 = 1` while `C(21) = 5`.
**COMPUTATION** (exhaustive, complete): `C(2..61) = 1 2 2 2 2 3 3 3 3 3 3 4 4 4 4 4 4 4 4 5 4 5 5 5 5 5 5 5 5 6
5 5 5 6 6 6 6 6 6 6 6 6 6 6 6 7 7 7 7 7 7 7 7 7 8 7 7 7 7` (`python3 census.py`; DFS over sets with `min = 0`
and increasing marks, `2d = v` rejected — every Sidon set is a translate of one of these, so the search is complete).
**Consequence: `{v : C(v) ≥ k}` is not an up-set**: `C(21)=5 > C(22)=4`, and `C(31)=6 > C(32)=C(33)=C(34)=5`.
So `MGR(16) ≤ 273` (Singer q=16, §3) does **not** give 16 marks at 308…342; each band modulus must be decided on
its own, and a refusal is a live possibility. This contradicts the implicit monotonicity in the task text.

## 3. COMPUTATION — verified anchors

`python3 -c "from sidon import singer,is_mgr; ..."` builds Singer `(q²+q+1, q+1, 1)` sets from `Tr_{GF(q³)/GF(q)}`
and checks all directed differences: q = 3,4,5,8,11,13,16,17 all PASS. In particular
`q=17`: 18 marks mod 307, 306 differences, all distinct → **δ(307) = 0 re-verified** by a second, independent program
(`./mgr check 307 18 …` → `directed=306 distinct=306 collisions=0 MGR=YES`), and `q=16`: 17 marks mod 273, and
deleting any mark gives 16 marks mod 273 (so `MGR(16) ≤ 273` is immediate from Singer — the premise "MGR(16) is not
published" does not block a *bound*, only the band itself).

## 4. Dead routes, each with an exact witness (so nobody needs to retry them)

**4.1 Singer transport alone cannot reach the nine open moduli.** A 16-mark subset of the q=17 set (all 153
deletions × all 306 units mod 307 = 46 818 candidates) reduced mod `v` is Sidon for **no** `v ∈ 308…319, 321`
(`./transport 16 308 342 src16.txt`, output in `transport_out.txt`: `hits=0` for those, and hits for 320, 322…342).
Reason (why it had to fail): the 120 positive differences are spread over `[1,306]`, so the expected number of
pairs with `p + p' = v` is `120·120/307 ≈ 47` per candidate; only ~10^4 candidates exist.

**4.2 The CRT/product construction is FALSE** (held by another member as direction d5, and my own first idea):
`A={0,1} ⊆ Z_3`, `C={0,1} ⊆ Z_5` are both MGRs, `gcd(3,5)=1`, but the CRT image `{0,1,6,10} ⊆ Z_15` has
`6−1 = 5 = 0−10`; the affine form `{a+3b} = {0,1,3,4}` has `3−0 = 3 = 4−1`. So "Sidon × Sidon, coprime ⟹ product
Sidon" is false for directed differences (and also for the sums/B₂ notion: `{0,1}² ⊆ Z_3²` has
`(0,0)+(1,1) = (0,1)+(1,0) = (1,1)`). Independent of the Atlas card B146, whose replication is a different mechanism.

**4.3 No cheap Fourier obstruction kills 16, 17 or 18 marks on the band.** With `ℓ = v−1−k(k−1)` non-used
residues, `|Â(t)|² = (k−1) − Σ_{n∈N} χ_t(n) ≥ 0`; for `k=16` (`ℓ = 67…101`) and `k=17` (`ℓ = 35…69`) the bound
`|Σ_{n∈N} χ_t(n)| ≤ k−1` is satisfied by a random `N` (`≈√ℓ ≤ 10 < 15`), and for `k=18` (`ℓ = 1…35`) Lemma 1's
condition `(k−1) − (−1)^{v/2}` resp. its `ℓ`-generalisation is satisfiable at every band `v` (`16` is always a
square in range). So no band modulus is excluded by spectral arguments; a refusal would need exhaustion.

**4.4 Seeded repair near-misses.** Best transported candidates (`bestcand_out.txt`) have 1–4 colliding pairs at
`v = 308…319, 321`. Exhaustive `D`-exchange repair for `D ≤ 3` from them finds nothing (`seed.py`, all removals of
size ≤ 3, bitmask DFS) — these are genuine 1–3-exchange local minima, not sloppiness.

## 5. COMPUTATION — 16-mark witnesses, verified twice, for 23 of the 36 band moduli

`verified_witnesses.json` / `witness_table.txt`: **v = 307 (18 marks), 320, 322…342 (16 marks)** — every one
re-checked by two independent programs (`python3 band.ok_set` and `./mgr check v k …`, both print
`directed=240 distinct=240 collisions=0`). Command:
`./mgr check 341 16 5 10 39 40 47 78 80 91 94 103 139 156 160 182 188 206` →
`directed=240 distinct=240 collisions=0 MGR=YES`.
Hence **δ(v) ≤ 2 for every v ∈ {307} ∪ {320} ∪ [322,342]**, with δ(307) = 0.
**Remaining gap: v = 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 321 — no witness and no
refutation.** These are exactly the hard core (all ℓ ≥ 67, the loosest end of the band, so no counting obstruction
can exist); a 16-mark set there needs ~e^{93} bad luck to be found by blind search, and my transport + repair
tooling does not reach it. A complete negative would need a full exhaustion of a 240-difference packing in 307+
slots, which I did not achieve. **GUESS**: at least some of these admit 16 marks (the census of §2 shows refusals
are rare but real), and the missing ingredient is a structured construction at the target modulus itself.

## 6. Files
`sidon.py` (Singer sets, checks) · `census.py` (exhaustive C(v)) · `band.py` (transport, verify) · `mgr.c`,
`mgr2.c`, `bestcand.c`, `repair.c`, `seedext.c`, `transport.c`, `seed.py` (searches; `seedext.c` is buggy, kept for
the record — its output was discarded) · `atlas_D.json`, `atlas_cards.json`, `notes_atlas.md` · `witness_table.txt`,
`verified_witnesses.json` · outputs: `census_out.txt`, `transport_out.txt`, `transport_out2.txt`, `bestcand_out.txt`,
`seed_out.txt`, `verify_out.txt`.
