# Literature audit at v = 308, k = 16 (and 17, 18)

STATUS: COMPUTATION + reading of primary sources held in the project
(`.scratch/bgs.txt` = Buratti & Stinson, arXiv:2007.01908v2;
 `.scratch/gordon.txt` = D. M. Gordon, arXiv:2408.16721v3).

## What is determined

Buratti–Stinson (Theorem 2.3) determine MGR(k) = {v : a (v,k)-MGR exists} for all k ≤ 11;
Gordon extends to k ≤ 15:

* MGR(12) = {133} ∪ {156} ∪ {158,159} ∪ {v ≥ 161}
* MGR(13) = {168} ∪ {183} ∪ {v ≥ 193}
* MGR(14) = {183} ∪ {v ≥ 225}
* MGR(15) = {255} ∪ {v ≥ 267}

**k = 16 is NOT determined in either source.** So the status of (308,16) is open in
the literature, and the swarm's question is a genuine frontier value.

## Transfer lemma cannot reach 308

Lemma 2.1 (B&S) / Lemma 11 (Gordon): a Golomb ruler of order k and length L yields a
(v,k)-MGR for every v ≥ 2L+1. Since the optimal 16-mark Golomb ruler has G(16) = 177,
this gives 16-mark MGRs only for v ≥ 355. Reaching 308 needs a *special* ruler
(no two of its 120 differences may sum to 308, and 154 must not be a difference),
which is exactly the original problem. No transfer shortcut exists.

## Published necessary conditions do not exclude 308

Theorem 3.6 (B&S): if v = k²−k+2ℓ (ℓ ≥ 1) and a (v,k)-MGR exists, then
 k−2ℓ+2+4i is a perfect square for some 0 ≤ i ≤ ℓ−1 (v ≡ 2 mod 4), resp.
 k−2ℓ+4i is a perfect square (v ≡ 0 mod 4).
Theorem 3.11 (B&S): if v ≡ 0 mod 8 then additionally k−2ℓ+2i+4j must be a sum of two
squares; if v ≡ 4 mod 8 then k−2ℓ+2i+4j+2 must be.

At (308,16): ℓ = (308−240)/2 = 34, k−2ℓ = −52. Theorem 3.6 needs
−52+4i ∈ {0,4,16,36,64} — achieved at i = 13,14,17,22,29. Theorem 3.11 (308 ≡ 4 mod 8)
needs −50+2i+4j to be a sum of two squares — e.g. i = 13, j = 6 gives 0. **No exclusion.**
The same audit was run for every v in [300,345] with k = 16: the theorems exclude nothing
in that band (consistent with all 26 claimed witnesses). Theorem 3.9 (interval result)
does not apply to k = 16, 17 or 18. Likewise (308,17) with ℓ = 18, k−2ℓ = −19 (i = 17
gives 49) and (308,18) with ℓ = 1, k−2ℓ = 16 (already a square) both pass every published
condition.

## What the classical constructions do give (all verified or standard)

* Bose–Chowla, q = 16: (255,16)-MGR;
* Ruzsa, p = 17: (272,16)-MGR;
* Bose–Chowla / Singer, q = 17: (288,17)-MGR — explicitly constructed here and verified
  (work/bose288.txt): {22,29,48,49,51,61,92,96,107,113,147,207,230,235,244,260,268},
  all 272 ordered differences distinct mod 288;
* Singer, q = 17: (307,18)-MGR (delta(307) = 0).

**None of these is at 308**: 308 is not q²−1, p²−p or q²+q+1 for any admissible parameter.
All 497 664 affine images u·(D+t) mod 288 (u a unit, t a translate) of the (288,17)-MGR,
together with all their 16-point deletions, were tested as subsets of Z_308: **no hit**
(work/lot). So no affine image of the q=17 Bose set settles 308 either.
