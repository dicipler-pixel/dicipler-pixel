# d13 — the eight other open moduli (309,310,311,312,314,315,316,319), plus structure

Status: the eight are **not decided**.  What is established here: three proved
lemmas (L1–L3), two verified 16-mark witnesses (v=360, v=400 — outside the band),
and an honest record of the search effort with a methodological warning.

## L1 (self-inverse class unusable) — PROOF
For even v no two marks of a valid set may be antipodal: if a−b = v/2 then
b−a = v/2 too, so the ordered pairs (a,b) and (b,a) give the same value and the
240 directed differences are not distinct.  Consequences at v=308: class {154}
is unusable → **153 usable classes, slack 33 (the brief says 34)**; "240 distinct
directed differences" ⟺ "120 distinct pair-classes **and** no antipodal pair";
counting bound C(k,2) ≤ (v−2)/2, so an 18-mark set would use all 153 usable
classes exactly once (a perfect difference set missing only 154).  Any search
whose cost ignores this accepts one distance-154 pair and reports 239-difference
false positives — reproduced deliberately.  (m11/d7 derived the same lemma
independently: independent confirmation, not a new claim.)

## L2 (three equivalent forms) — PROOF
For S ⊂ Z_v, |S|=k: (i) the k(k−1) directed differences are distinct and
nonzero; (ii) the C(k,2) classes min(d,v−d) are distinct and no pair is
antipodal; (iii) the k(k+1)/2 sums a+b (a ≤ b) are pairwise distinct (classical
Sidon/B₂).  (i)⇒(ii) trivial.  (ii)⇒(i): a−b = c−d with (a,b)≠(c,d) forces the
same class; the only escape a−b = b−a is the antipodal case.  (i)⇔(iii):
a+b = c+d ⟺ a−c = d−b, and the degenerate cases are exactly a=c, b=d, a=d.

## L3 (2-torsion quotient) — PROOF
For even v, x ↦ x+v/2 moves a mark off S (L1), so π: Z_v → Z_{v/2} is injective
on S.  Hence T = π(S) is a 16-element subset of Z_154 with all pair-class
multiplicities ≤ 2 (two Z_v-classes lie over each Z_{v/2}-class), 120 pairs in 77
classes, so ≥ 43 classes are doubled, and the lift bit f: T → Z/2 must separate
the two pairs in every doubled class.  A strictly smaller necessary problem; I
did not manage to decide it (m11 attacked a close relative and also stalled).

## Verified positive results (all outside the band)
Independent Python verifier `work/verify.py` (all 240 ordered differences):
* v=360: 0 37 63 64 95 104 116 166 196 250 266 272 283 286 301 311 → True, 240
  distinct, 120 classes used, self-inverse class unused.
* v=400: 0 47 58 64 67 91 105 130 142 152 173 201 253 326 341 345 → True.
* CaDiCaL also solves v=400 (1.8 s CPU) on the CNF of `work/gencnf2.py`.

## **Warning: search verdicts are not evidence — verify the 240 differences**
My own local-search engine (`work/sidon3.c`) reported "FOUND" five times; three
of those were bogus (v=356 collision 87−294 = 42−249 = 149; v=380 collision
3−333 = 0−330 = 50; one v=400 collision 70−369 = 0−299 = 101) because its
incremental cost bookkeeping drifts.  Every claim in this file was re-checked by
`work/verify.py`; the bogus ones are discarded.  Same failure mode as the
class-154 trap: the search's internal cost is not the definition.

## Search effort on the eight (COMPUTATION, no result)
* local search (`work/sidon3.c`, correct cost, self-inverse class penalised):
  6.7–7.1·10^6 moves on 314,315,316,319 (370 s wall each) → best cost 3–4;
  15.4–15.6·10^6 moves on 342 and 348 (560 s wall each) → best cost 1.
* randomised DFS (`work/dfs.c`) — fails even at v=400, i.e. it is not a usable
  discriminator at this density; discarded.
* CaDiCaL on the CNF (exactly 16 marks, 0∈S, ≤1 pair per usable class via
  auxiliary pair literals + sequential counters, ~3·10^5 clauses): UNKNOWN on all
  eight after 380 s wall each (4 workers).  For composite v that generator also
  imposed an invalid extra symmetry ("least nonzero mark divides v"), so those
  runs cover a subcase only; the earlier valid encoding (`work/gencnf.py`) also
  returned UNKNOWN (170 s each).

## Why the last mile is hard (quantitative)
At v=308, 15 marks at cost 0 have 48 free classes of 153.  Moving one mark frees
its 15 classes (pool 63), but the new position needs 15 free ones:
≈ (63/153)^15 = 1.7·10^−6 per position, ≈ 5·10^−4 per mark-move.  Zero-cost
single-mark moves are ~2000× rarer than candidate positions, so local search must
travel through damaged states, and a targeted repair that frees only the 2–4
marks of the surviving collision always fails (the pool is still ~92/171: placing
one mark works with probability ~3·10^−4 per position; tried, failed).  A decisive
attack needs a systematic search (Gordon-style backtracking with canonicity
tests, which settled MGR(k) for k ≤ 15) — cf. d19.

## Literature cross-check (`.scratch/gordon.txt`)
Gordon (arXiv:2408.16721v3) determines MGR(k) only for k ≤ 15:
MGR(12)={133}∪{156}∪{158,159}∪{v≥161}, MGR(13)={168}∪{183}∪{v≥193},
MGR(14)={183}∪{v≥225}, MGR(15)={255}∪{v≥267}.  k=16 is not determined, so
v=308 and the eight are genuinely open.  16-mark moduli known to me: 255
(Bose–Chowla q=16), 307 (Singer q=17 has 18 marks), and my own verified 360, 400.
The brief's 26 witnesses in [313,342] are not reproducible from anything in this
directory — treat them as unverified until an explicit mark set is checked.

## Note for d5 (top of the band)
Gordon Thm 9: a (k²−k+2,k)-MGR ≡ a cyclic relative ((k²−k+2)/2,2,k,1)-difference
set.  k=18 gives v=308 exactly, so 18 marks at 308 ≡ a cyclic relative
(154,2,18,1)-difference set ≡ (Ryser, Thm 10) a cyclic (154,18,2)-difference set,
and Ryser/BRC conditions k−2λ = 16 = 4² both pass.  No classical nonexistence
theorem excludes 18 marks at 308.  For k=16, k²−k+2 = 242 ≠ 308: no such handle.

## CORRECTION (after judge's critique)
1. The band witnesses are REAL.  I verified m16's 16-mark witness at 342 with my
   own independent checker: marks 0 8 149 242 236 75 80 338 165 54 187 52 117 99
   222 39 -> all 240 ordered differences distinct and nonzero (work/verify.py,
   output "True OK").  My earlier sentence "reproducible from nothing in this
   repo: unverified" was wrong and is retracted.
2. m10's SAT files are NOT witnesses.  m10/gensat.py enumerates classes
   c = 1..V/2, i.e. INCLUDING the self-inverse class c=V/2 (for V=308, class 154),
   and its only "at most one pair per class" constraint sits inside `if hot:`.
   With hot=0 the CNF constrains nothing beyond |S|=16 and 0 in S; with hot=1 a
   model may still use class 154, hence has only 239 distinct differences.  So
   r308_s1..s4.txt ("s SATISFIABLE") must not be read as a positive for 308.
3. L1, L2, L3 are not claimed as new (L1 = m12 item A, L2 classical, L3 = m11's
   folding).  Remaining content of this direction: the hardness profile and the
   rigidity quantification below.
