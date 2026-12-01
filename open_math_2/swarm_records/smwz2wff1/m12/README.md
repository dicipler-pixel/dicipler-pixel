# m12 / d10 — partial-starter route.  Result: framework + three dead route families, no band witness.

## 1. Atlas read
* All **211** bridge cards read in full (n, route L_i→L_j, grade, hero); see `notes.md`.
  Grade census reproduced exactly: T=153, V=34, D=6, C=10, H=8. All 10 grade-C cards inspected.
* **638** link threads, 10 relation types (`builds on` 190, `pairs with` 146, `feeds` 109,
  `same form as` 97, `contrasts` 50, `extends` 19, `sharpens` 18, `cites` 7).
* Extraction: `const D=` at byte **3075804** of the 3182434-byte file, HTML-unescaped,
  `json.JSONDecoder.raw_decode` consumed **50498** chars → 211 nodes / 638 links,
  **byte-identical** to `results/atlas_web.json` (`nodes`, `links`, `stats` all equal).
* Keyword hunt (35-term list, incl. all 8 target categories): **67** cards hit.
  Two-way link closure from those 67 reaches **all 211** nodes within 2 hops.
* **No card states a theorem about cyclic Sidon sets.** Relevant cards and the honest verdict
  (genuine transfer / analogy / none) are in `map.md`.

## 2. What is PROVED here
* **P1 (counterexample).** The CRT/composition rule "A Sidon in Z_m, B Sidon in Z_n ⇒
  {a+mb} Sidon in Z_mn" — the basis of direction d5 and of every divisor/product route — is
  **FALSE**. `{0,1} ⊆ Z_4` is Sidon but `{0,1,4,5} ⊆ Z_16` is not: `0−4 ≡ 12 ≡ 1−5`
  (4 repeated differences). Reason: `(b,b') ↦ b−b'` is not injective on `B×B` (the diagonal).
  Kernel-checked: `Sidon.lean`, `product_lemmas_false`.
* **P2 (no inheritance).** A divider-lifting step `Sidon(Z_m,k) ⇒ Sidon(Z_{mt},k)` cannot
  supply any band modulus: 16 marks force `240 ≤ m−1`, i.e. `m ≥ 241`, while every band modulus
  has proper divisors `m ≤ v/2 ≤ 171`. So all 36 band moduli need their own object.
* **P3 (no unwrapped ruler).** A 16-mark linear Golomb ruler needs length ≥ 177 (G(16)=177,
  cited), and it is Sidon mod v only if `2L < v`, i.e. `v ≥ 355 > 342`. So the integer-ruler
  route (direction d2) cannot reach the band.
* **P4 (band arithmetic).** `B(v)=18` exactly on 307..342 (verified for all 36 values);
  `δ(v) ≤ 2 ⟺ C(v) ≥ 16`; non-differences of a 16-mark set are `v−1−240` = 67..78 there.
* **P5 (Lean).** `Sidon.lean` compiles with **zero sorry/admit/axiom**: the Sidon predicate over
  `pairDiffs`, P1, five genuine modular-Golomb-ruler certificates (Z_79, Z_77, Z_103, Z_31, Z_133),
  `B=18` on the band, and the general counting lemma `240 distinct residues mod v ⇒ 240 ≤ v`.

## 3. What is COMPUTED
* Local search (SA / min-conflicts / tabu / focused), ~10^8 iterations per modulus, best residual
  collision count: **v=311: 8, v=314: 6, v=319: 4**. No witness.
* **Calibration that invalidates local-search failure as evidence:** the same search fails at
  **v=307** (best 10) and **v=360** (best 2) — moduli where a 16-mark set *provably* exists
  (delete 2 of the 18 Singer marks in Z_307; delete 3 of the 19 Bose–Chowla marks in Z_360=19²−1).
  So "search timed out" is **not** a negative result here, and I claim none.
* Complete DFS with difference bitset (increasing marks, a₀=0): **v=133, k=11 finished**
  (3 379 136 nodes) with a solution → `A(133) ≥ 11`; **v=134, k=11 did not finish in 100 s**.
  Extrapolation puts k=16 at v≈308 far out of reach of exact search in this budget.
* Exact certificates for the small rulers used above (all directed differences checked) in
  `verify.log`: 8 marks mod 79/77/103/157, 6 mod 31, 4 mod 13/24/21/15/14/22.

## 4. What is GUESS — and the remaining gap
* The band moduli 308–319 almost certainly carry 16-mark sets (B(v)=18 there and `A(v)` is
  conjecturally `√v+O(1)`), but **I have no witness for any of the nine**, hence **no proof of
  δ(v) ≤ 2 for v ∈ {308,309,310,311,312,314,315,316,319}** from me. That is the gap.
* The three moduli with no product structure at all are **311** (prime), **314 = 2·157** and
  **319 = 11·29**; P1 kills the product route everywhere, so all nine are in the same position.
* Untested idea worth someone's budget: treat the band as a **Costas-type pattern on a torus**
  `Z_a × Z_b` (rectangular, one-to-few points per column, all 240 displacement vectors distinct).
  That family is strictly richer than the product family P1 refutes, and it is the only
  structured family I know that has not been excluded.

## Files
`notes.md` (all 211 cards + link hunt) · `map.md` (bridge verdicts) · `Sidon.lean` (kernel-checked)
· `verify.py` / `verify.log` (exact enumeration log) · `.scratch/` (search sources: `sa.c`,
`sac.c`, `dfs3.c`, `hunt*.c`, `extract2.py`)
