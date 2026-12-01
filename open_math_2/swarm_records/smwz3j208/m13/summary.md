# m13 / smwz3j208 — summary of established results

Question: does a 16-mark Sidon set exist in Z_308 (all 240 ordered differences distinct, nonzero)?

## 1. PROOF — divisibility rigidity (kills an entire construction space)

See `rigidity.md` (proof) and `rigidity_check.txt` (numbers). In a CRT frame
Z_308 = Z_m × Z_p, (m,p) = (44,7), (28,11), (77,4), let S = {(x,f(x)) : x ∈ A} be a
graph with f *p-congruence-compatible*: p | (x−x′) ⟹ p | (f(x)−f(x′)). Every integer
polynomial qualifies, so every parabola family f(x)=ax²+bx mod p qualifies.
Then all pairs with x ≡ x′ (mod p) have difference (t,0) with p | t, so their class is
fixed by the Z_m-class alone; there are only N_p(m) = 6, 2, 19 such classes, while k
marks in the p fibres force at least min Σ_r C(m_r,2) = 11, 5, 24 such pairs at k = 16.

Consequence: at most **13, 13, 14** marks respectively in these frames — never 16.
No algebraic graph construction reaches 16 marks in Z_308. (d6's parabola family is a
special case; m12 found that case independently.)

## 2. COMPUTATION + literature — the question is a genuine frontier value

`literature.md`. MGR(k) is published only for k ≤ 15
(MGR(15) = {255} ∪ {v ≥ 267}); **k = 16 is undetermined**. The Buratti–Stinson
necessary conditions (Thm 3.6, 3.11) do **not** exclude (308,16): with ℓ = 34,
k−2ℓ = −52 and −52+4i is a square for i = 13,14,17,22,29; the sum-of-two-squares
refinement is met at i = 13, j = 6. Same for (308,17) and (308,18). An audit of every
v ∈ [300,345] at k = 16 excludes nothing. The transfer lemma cannot reach 308 either:
G(16) = 177 gives 16-mark MGRs only for v ≥ 355.

## 3. DEAD ENDS closed by explicit computation

* Classical constructions give 16 marks only at **255** (Bose q=16), **272** (Ruzsa p=17),
  **288** (Bose q=17 minus a mark). 308 is none of q²−1, p²−p, q²+q+1.
  Constructed and verified a (288,17)-MGR: `work/bose288.txt`
  = 22,29,48,49,51,61,92,96,107,113,147,207,230,235,244,260,268 (272/272 differences).
* **All 497 664 affine images** u·(D+t) mod 288 (u a unit, t a translate) of that set and
  all their 16-point deletions are **not** Sidon in Z_308 (`work/lot`). The classical
  neighbourhood of 308 is empty.
* Modulus continuation (my registered direction) stalls at the first step: the (288,17)
  set could not be repaired to a (289,17)-MGR (`work/asc`).
* Randomized-restart DFS (`work/bench`), 4 seeds, 400 restarts × 400 000 nodes each =
  **6.4·10⁸ nodes at (308,16): no solution**. Calibration at 308: k=10 wins 6/6,
  k=12 wins 4/6, k=14 wins 0/6 with 200k-node restarts — a steep ramp, so 308 sits at or
  below the 16-mark threshold. Random greedy caps at 12 marks at both 308 and 342.

## 4. Honest status

The question is **not settled**. No witness exists in the swarm; a certified negative is
out of reach (exhaustive enumeration in the literature stops at k ≤ 11, v ≤ 145). The
MGR(k) data (max v outside MGR(k) = 134, 160, 192, 224, 266 for k = 11..15, growing)
suggests the k=16 threshold is near 300–320, so a negative at 308 is plausible, but
nothing here proves it.
