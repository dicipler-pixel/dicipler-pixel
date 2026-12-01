# Map: Atlas bridges vs. the open band (δ(v) ≤ 2, i.e. C(v) ≥ 16 for v = 308..319)

**Headline finding about the Atlas.** All 211 hero lines are operator-theory/physics
one-liners. The strings `Sidon`, `Golomb`, `cyclic`, `modular`, `subgroup`, `Singer`,
`projective`, `code`, `F2`, `matrix`, `vertex`, `combinatoric`, `constant-weight`,
`Delsarte`, `association scheme`, `copositive`, `laminar` occur in **zero** cards.
There is therefore **no bridge whose mathematical content is a theorem about cyclic
Sidon sets**. Any claim of the form "construction X is justified by bridge N" would be
false. What follows separates the three honest categories.

## A. Genuine transfers (the card's content is a *theorem-shaped statement I can use*)

| bridge | grade | route | content | transfer to the band | verdict |
|---|---|---|---|---|---|
| **#37** "A finite count makes it finite" | T | L4→L7 | a finite count certifies | a 16-mark set is a finite object: 240 residues; a refusal is finite too | **applicable** (this is the certificate form) |
| **#77** "The dictionary's extremal limit is a packing number" | **C** | L4→L6 | an extremal limit equals a packing number | δ(v) = B(v) − C(v) *is* the gap between a counting bound and the attained packing number; the band is exactly where that gap is 2 | **applicable** (identifies the object; gives no construction) |
| **#209** "The bound is tight exactly when the velocity lies along the projected gradient" | T | L4→L4 | tightness has a characterisation | B(v)=k is attained exactly at v=q²+q+1 (Singer); the band is 1–11 above attainment, so every band witness is non-tight | **applicable** (explains why no algebraic extremal object covers the band) |
| **#7** "Unit-circle roots are where the integer may step" | T | L5→L5 | cyclic/root-of-unity carrier | Z_v *is* μ_v; "Sidon in Z_v" = distinctness of the 240 v-th-root differences | **applicable** (language only) |
| **#8** "A spectral question becomes a lattice question" | V | L5→L2 | spectral ↔ lattice | the Parseval constraint Σ_t r(t)χ(t) on the difference profile (d7's route) | **applicable to obstructions, not to construction** |
| **#138** "Join edges force thickness three: C₇[K₄] is not biplanar" | T | L4→L4 | the only genuine finite **non-existence** result in the Atlas | obstruction-by-structure is the correct shape for a refusal (cf. the mod-9 second-moment obstruction) | **applicable in form** |
| **#148** "Under a tensor product the misses multiply" | T | L5→L5 | multiplicativity of misses | the tempting product rule for Sidon sets; **I refute it below** | **applicable as a warning** |
| **#97** "A threshold ratio is a Smith coordinate" | T | L7→L6 | Smith/CRT decomposition | the CRT splitting Z_v ≅ Π Z_{p^e}; the tempting multiplicativity again | **applicable as a warning** |
| **#128** "The defect and the branch guard share one budget: δ+g²≤4" | T | L5→L5 | a budget inequality with a defect δ | closest structural analogue of B(v) = C(v) + δ(v) | analogy only |
| **#208** "A record moves no faster than twice the square root of the weight" | T | L4→L5 | a √-bound | the shape of B(v) ≈ √v | analogy only |
| **#15** "More does not buy proportionally more" | V | L1→L7 | sublinear growth | \|S\| ≲ √v | analogy only |

## Grade-C cards, each inspected (they are open questions)
#4 "One metric, or five coincidences" — no transfer. #21 "The census is the third face" — census only.
#49 "One locus, three names" — no. #53 "Two curves, one source" — no. #58 "A collective cone exceeds its parts" — no.
#62 "The station travels twice" — no. #76 "A degenerate point is a count in hiding" — count only.
**#77** — see A. #93 "A branch condition is not a positivity condition" — no. #125 trace-log/Einstein — no.

## B. Bridges the previous pass might have leaned on, and what they actually say

* **#116** "A permutation count is a projector distance" (L4→L1, T): a counting identity between
  permutations and a distance. The band has nothing permutation-shaped: S ⊂ Z_v is not a
  permutation, and the 240 differences are not a permutation count. **No transfer.**
* **#146** "The permutation coboundary constant of the complete complex is k/3" (L4→L5, T):
  a coboundary constant for the *complete complex*. K₁₆ is the carrier of our 120 pairs, so this is
  tempting, but the card's constant is k/3 for a coboundary, not a Sidon condition. **No transfer.**
* **#106** "One more color resolves this blind census" (L4→L4, V): "one more distinguishing datum
  separates a census". The Sidon condition *is* a complete-distinctness condition, so this is the
  nearest analogue in the Atlas, but it is a measured statement about colourings. **Analogy only.**
* **#60** "Saturation flags a hidden rank-one structure" (T), **#3** "Rigidity diverges as the
  fourth power" (V), **#211** "Off the orthogonal locus the census has no quarter bound" (T),
  **#118** "Every spin gives a larger saturated band" (D): all band/saturation/rigidity language,
  none of it a statement about subset sumsets. **Analogy only.**
* The 11 "wall" cards (#17,#19,#55,#66,#94,#99,#121,#124,#177,#179,#199) and the 4 "census" cards:
  the band's name suggests "wall", but no wall card states a counting threshold in Z_v. **No transfer.**

## C. What I derived, and what it is tied to

1. **Refutation of the product rule** (tied to #148 "under a tensor product the misses multiply"
   and #97 "a threshold ratio is a Smith coordinate" — the two cards that encourage a CRT product).
   `{0,1} ⊆ Z_4` is Sidon, but the CRT product `{0,1,4,5} ⊆ Z_16` is **not**:
   `0−4 ≡ 12 ≡ 1−5`. Kernel-checked in `Sidon.lean` (`product_lemmas_false`).
2. **No-inheritance theorem** (tied to #209: the bound is attained only at Singer moduli). A
   divisor-lifting argument `Sidon in Z_m ⇒ Sidon in Z_{mt}` needs `m ≥ 241` for 16 marks, but
   every band modulus has `m ≤ v/2 ≤ 171`. Hence every band modulus needs its own object.
3. **No unwrapped ruler** (tied to #208's √-bound shape): a 16-mark linear Golomb ruler needs
   length ≥ 177 (known), and it is Sidon mod v only for `v ≥ 2·177+1 = 355 > 342`.
4. **Reduction** (tied to #37 and #77): δ(v) ≤ 2 on the band ⟺ C(v) ≥ 16 at each of the 36 band
   moduli; `B(v)=18` on 307..342 (verified); 16 marks need `240 ≤ v−1`, i.e. `v ≥ 241`.

## D. Where I could not tie anything
I have **no** Atlas-attributed construction of a 16-mark Sidon set for any of the nine open
moduli, and I say so rather than dressing a search up as a bridge. See `README.md` for the
search evidence and the remaining gap.
