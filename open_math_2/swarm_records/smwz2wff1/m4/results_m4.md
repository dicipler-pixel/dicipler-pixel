# m4 / swarm smwz2wff1 — modular Sidon sets of size 16 in Z_v, 307 ≤ v ≤ 342

Status: 25 of the 36 band moduli are CERTIFIED with explicit 16-mark witnesses (two of them,
v = 318 and v = 321, are new: every other member's transport missed them). The remaining eleven
(308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 319) have neither a witness nor a refutation:
`delta(v) ≤ 2` is proved for 307, 318, 320…342 and open on those eleven.

Everything below is either PROOF (lemma with proof), COMPUTATION (exact, command shown) or GUESS.

---

## 1. Lemmas (PROOF)

**L1 (reflection lemma).** Let S ⊂ [0, v−1] be a set of 16 integers and let
D = {a − b : a, b ∈ S, a ≠ b} ⊂ ℤ (integer differences) and P = D ∩ ℤ_{>0} (120 values).
Then S is a Sidon set in ℤ/v (all 240 directed differences a − b mod v distinct) **iff**
(i) |D| = 240 (S is a 16-mark Golomb ruler), (ii) no two elements of P sum to v, and
(iii) v/2 ∉ P.

*Proof.* δ, δ′ ∈ D collide mod v iff δ − δ′ ≡ 0, and |δ − δ′| ≤ 2(v−1), so iff δ = δ′ or
|δ − δ′| = v. Since D is negation-closed, write the case δ ≠ δ′ as δ = d > 0 > δ′ = −d′.
Then d + d′ = v, i.e. d, d′ ∈ P with d + d′ = v — that is (ii) — while d = d′ is excluded
because positive differences are distinct (part of (i)). The remaining self-collision case is
δ = v/2 = −v/2, which is (iii). ∎

*Consequences.* (a) A witness in the band is necessarily a 16-mark Golomb ruler of diameter
L = max S − min S with **177 ≤ L ≤ 307** (G(16) = 177), so the interval-sum/gap and the ruler
pictures are the same object and no transport from a set of diameter < 154 is possible.
(b) If L < v/2 then (ii) and (iii) are automatic — this is exactly Gordon's Lemma 11
(a k-mark ruler of length L is a (v,k)-MGR for all v ≥ 2L+1), and it explains why the band
307…354 is the un-coverable gap: 2·177+1 = 355.

**L2 (B(v) on the band).** k(k−1) ≤ v−1 gives B(v) = 18 for 307 ≤ v ≤ 342, since 18·17 = 306
and 19·18 = 342. Hence `delta(v) ≤ 2` on the band follows from 16 marks at each v.

**L3 (deficiency parity).** D = {a−b mod v} is negation-closed, |D| = 240, and
N = Z_v \ ({0} ∪ D) is negation-closed with |N| = v − 241. For even v necessarily v/2 ∉ D
(L1(iii)), so |N| is odd there; for v = 308…319 this is automatic, not an obstruction
(the stated parity conditions e(e−1)+o(o−1) ≤ v/2−1, 2eo ≤ v/2 are satisfied at e = o = 8:
112 ≤ 153 and 128 ≤ 154).

**L4 (products are never Sidon).** If A ⊆ Z_m, B ⊆ Z_n are Sidon with |A|, |B| ≥ 2 and
gcd(m,n) = 1, the CRT image of A × B is **not** Sidon in Z_{mn}. Take b₁ ≠ b₂ ∈ B and any
a ∈ A: the differences (a,b₁) − (a,b₂) = (0, b₁−b₂) and (a′,b₁) − (a′,b₂) = (0, b₁−b₂) agree
for two distinct ordered pairs. Explicit: A = {0,1} ⊂ Z₃ and B = {0,1,3} ⊂ Z₇ are Sidon, but
the image {0,1,3,4,9,10} ⊂ Z₂₁ has 0−3 = 18 = 1−4. COMPUTATION: `python3 comp_check.py` →
`product sidon: (False, ('collision', (0, 3), (1, 4), 18))`, and 5/5 random genuine Sidon pairs
fail. So the composition lemma behind direction d5 is FALSE and its seven claimed moduli collapse.

**L5 (Bose–Chowla trace-1 set is Sidon).** In GF(q²) with q a prime power the set
T = {x : x + x^q = 1} has q elements and its discrete logarithms mod q²−1 form a Sidon set of
q marks. *Proof:* if x/y = u/v = r with x,y,u,v ∈ T then x + x^q = 1 and y + y^q = 1 give
(y)(r−1) = (1−y)(1−r^q); the same computation for v with u = rv gives v = y, hence x = u, and
r = 1 gives x = y, u = v. So all ordered differences of logs are distinct. ∎
COMPUTATION (`python3 fields.py`, `seeds2.py`): q = 16 gives 16 marks in Z₂₅₅
`[9,18,31,33,36,62,66,72,124,132,143,144,199,227,241,248]`, q = 17 gives 17 marks in Z₂₈₈.
q = 15 is not a prime power, so 241 = 15²+15+1 has no Singer set and **Bose–Chowla at 255 is the
smallest classical 16-mark object**.

**L6 (Singer).** D = {i mod q²+q+1 : Tr_{GF(q³)/GF(q)}(ω^i) = 0} is a (q²+q+1, q+1, 1) perfect
difference set. COMPUTATION (`python3 seeds2.py`): q = 16 → 17 marks in Z₂₇₃ and q = 17 →
18 marks in Z₃₀₇, both with all v−1 nonzero residues attained exactly once (`perfect? True`).

**L7 (no bridge bears on Sidon theory).** See notes_atlas.md: all 211 cards read, 0 speak to
Sidon sets / difference sets / rank kernels / tree metrics; the two `Singer` hits (B93, B163) are
Atiyah–Patodi–Singer; `finite field` hits are `finite energy` and `Frobenius edge`.

---

## 2. Certified witnesses (COMPUTATION)

Verification is two independent exact tests per witness: (a) the 240 directed differences
(x−y) mod v are pairwise distinct and nonzero; (b) the difference polynomial
P(x)P(x⁻¹) mod (x^v − 1) equals 16 + Σ_{d∈D} x^d with every non-constant coefficient ≤ 1.

| v | 16 marks | source |
|---|---|---|
| 307 | 18 marks (delta = 0): `[1,13,17,41,73,83,106,177,183,191,192,194,221,228,241,246,267,289]` | Singer q=17 |
| **318** | `[37,41,73,74,82,87,93,117,146,148,164,171,174,186,213,234]` | Bose q=16, unit of Z₂₅₅ |
| 320 | `[16,19,27,29,44,60,92,99,128,129,134,148,152,174,186,195]` | Singer q=17 |
| **321** | `[61,79,87,93,117,122,158,167,171,174,186,211,213,233,234,244]` | Bose q=16, unit of Z₂₅₅ |
| 322–342 | see witnesses_band.json (all cost 0, both tests pass) | Singer q=16/q=17, Bose q=16 |

`python3 verif.py` (below) prints `marks-ok True poly-ok True` for all 25.
Kernel certificate for the two new ones: `lean band2.lean` → exit 0, no sorry/admit/axiom.

Remaining, listed honestly: 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 319.

---

## 3. The obstruction that survives every construction I could build (COMPUTATION)

Transport sweep: all affine images (every unit × every deletion down to 16 marks) of the four
classical objects Singer(273,17,1), Singer(307,18,1), Bose(16)@255, Bose(17)@288 — 16642 distinct
16-mark configurations — tested exactly at every band modulus (`sweep.py`, 66 s):

* cost 0 (i.e. genuine Sidon) at **307, 318, 320, 321, 322…342** (25 of 36).
* **minimum cost exactly 2 at 308,309,310,311,312,314,315,316,317,319 and minimum 4 at 313**
  (cost = 240 − #distinct differences, so cost 2 = exactly one complementary pair d + d′ = v).

A second, disjoint pool — all 4900 unit images of the 25 transported witnesses, viewed in the
other moduli (`window` sweep) — again reaches only cost 2 (4 at 308, 309, 313).

Repair attempts on every cost-2 seed, all failing (`rep2.c`, `stretch.c`, `gap.c`, `hunt2`, `lns`):

1. exhaustive 1-mark replacement (16 × (v−16) candidates);
2. exhaustive 2-mark replacement, all C(16,2)·C(v−16,2) ≈ 5.2·10⁶ replacements per seed, with
   incremental cost — run for the cost-2 seeds at 308, 309, 310, 311, 312, 314, 315, 316, 317, 319;
3. all single-gap and double-gap integer stretches (suffix shifts, δ up to 80) on every
   cost-2 seed;
4. gap-profile simulated annealing (20000-step random unit transfers between the 16 cyclic gaps)
   from the 300 best scaled seeds per modulus;
5. min-conflicts / large-neighbourhood search in C (~10⁷ moves per modulus, 10⁹-scale individuals).

So the eleven open moduli are local minima of depth ≥ 3 in the classical neighbourhood and for
1–2 exchanges everywhere. That is a statement about my searches, not a theorem: it is why I do
**not** claim a negative.

---

## 4. Commands and outputs

```
$ python3 singer.py
primitive cubic f = x^3 + 0 x^2 + 1 x + 3 ; |D| = 18 v = 307
differences: distinct = 306 of v-1 = 306 max mult 1
$ python3 fields.py      -> q 16 v 255 |S| 16 ... sidon mod 255 : True
$ python3 seeds2.py      -> S273 |D| 17 perfect? True ; S307 |D| 18 perfect? True ; B255 sidon True ; B288 sidon True
$ python3 sweep.py       -> ZERO HITS: [307, 318, 320..342] ; mincost 2 at the nine, 4 at 313
$ ./rep2 308 12 < near_308.txt   -> no hit v=308   (likewise 309,310,311,312,314,315,316,317,319)
$ ./stretch 308 < near_308.txt   -> no hit v=308
$ lean band2.lean        -> exit 0 (no sorry/admit/axiom)
$ python3 comp_check.py  -> product sidon: (False, ('collision', (0, 3), (1, 4), 18))
```

## 5. Remaining gap

* 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 319: no 16-mark witness and no refutation.
  Every construction available to me is stuck one complementary pair away. Note `{v : C(v) ≥ k}`
  is not an up-set (m13: C(21)=5 > C(22)=4), so these must each be decided separately; a
  non-exhaustive failure is not a negative result.
* For a complete answer one needs either a witness at the target modulus built by a genuinely
  non-transported construction, or an exhaustive search with the affine normal form
  (0 ∈ S, then 1 ∈ S via a unit difference) and a completeness proof.

---

## 6. One more construction that fails (COMPUTATION)

Two-block with a **scaled** copy, S = A ∪ (c + λA), A an 8-mark Golomb ruler, λ ∈ {2,3,4,5},
all admissible c: the scaling avoids the translate collision that kills A ∪ (A+c) (d14) and the
product collision that kills A × B (L4). 300 rulers of diameter ≤ 46, every λ, every c with
max S < 320, tested exactly at 308…319 (`python3 twoblock.py`): `hits: {}` — no 16-mark set.
Reason visible in the ranges: the cross block c + (λA − A) has 64 values whose pairwise sums
sweep the window containing v, so one complementary pair survives — the same single-pair
residue as every other family (Section 3).
