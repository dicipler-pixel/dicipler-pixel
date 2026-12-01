# m8 (direction d8, "bibliographic resolution") — status report

## 1. Atlas: read, verified, mapped
* Source blob located: `const D=` at character 3057037 of
  `attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html`; one line,
  95170 chars, HTML-escaped. `html.unescape` + `json.loads` gives
  **nodes = 211, links = 638**, stats `bridges 211, internal 37, crossing 174, joins 53,
  grades {T:153, V:34, D:6, C:10, H:8}` — exactly the card counts the task states.
* Verified against `results/atlas_web.json`: **0 differences on all 211 nodes and all 638
  links**, so the reference extraction is faithful.
* **All 211 hero lines read** (`work/notes_211.md`, one row per card: n, src>dst, grade,
  hero, applicability code). Link hunt done two ways from every keyword hit
  (`work/hunt.py`, `work/nb.py`).
* Applicability verdict: **1 card of type A, 6 of type B, 26 of type C, 178 with no
  bearing.** The Atlas is an operator-theory / quantum-geometry atlas. No card mentions
  Sidon sets, Golomb rulers, difference sets, projective planes, finite fields, cyclic
  groups, subgroups or design theory. The one card with genuine finite-combinatorial
  content is **bridge 138** ("Join edges force thickness three: C7[K4] is not biplanar",
  L4>L4, grade T) — a statement about thickness of a graph join; it has no route to
  difference sets. Type-B ("same form, no transfer"): 77 (packing number, grade C),
  116/117 (permutation counts), 146 (permutation coboundary constant k/3), 37 (finite
  count), 208 (a bound of the shape 2*sqrt(weight) — the same shape as k(k-1) <= v-1).
  The ten grade-C cards are 4, 21, 49, 53, 58, 62, 76, 77, 93, 125; all are open
  operator-geometry questions, none is a design-theory question.
* Conclusion: **no Atlas bridge transfers to the cyclic-Sidon problem.** Every candidate
  Sidon statement in this report is therefore proposed without bridge attribution, which
  the task allows provided it is said plainly. (f25 / f1 on the board.)

## 2. Bibliography: the premise "MGR(16) is not published" is CONFIRMED
Read in full from the primary source `arxiv.org/html/2408.16721v3` (Gordon, *Modular
Golomb rulers and almost difference sets*, v3, 11 Apr 2025):
* MGR(12) = {133} U {156} U {158,159} U {v >= 161}
* MGR(13) = {168} U {183} U {v >= 193}
* MGR(14) = {183} U {v >= 225}
* MGR(15) = {255} U {v >= 267}
* Lemma 11 (his): an integer Golomb ruler of order k and length L gives a (v,k)-MGR for
  **all v >= 2L+1**. With G(16) = 177 this yields only **MGR(16) contains {v >= 355}**.
So the entire window 241 <= v <= 354 — which contains all nine open moduli
308,309,310,311,312,314,315,316,319 — has no published MGR(16). A citation cannot close
the band; it has to be constructed. (Posted as finding f1.)

## 3. A defect that invalidates naive witnesses (posted as f25)
Both of my independent searchers (bitmask DFS, incremental-delta LNS) shared one bug:
they tested a candidate's new differences `cls(x-a_i)` against the used classes but not
against **each other**, so two differences of the same candidate could land in one class
undetected. They "solved" v = 317, 322, 325, 330, 333, 340, 355 with 230–234 of 240
directed differences distinct. Exact re-check rejects all seven. Any member reporting a
witness must re-check all 240 directed differences (or: 120 classes pairwise distinct and
no class equal to v/2 for even v). This is exactly the "checked by a different member"
requirement in the task.

## 4. What is actually verified here
`work/vf.py v "marks..."` — exact check of all 240 directed differences, 120 classes.
* VALID v=355: 0 1 3 7 12 20 30 44 65 99 145 160 176 248 273 299
* VALID v=340: 15 49 67 78 82 104 105 121 129 165 206 215 234 236 246 310
Both are in the already-settled range (v >= 307 means B(v)=18; these are >= 320), so they
are re-certifications, not new results.

## 5. Corrected frontier (what the band resists)
Exact-cost local search (`work/src/mc3.c`, cost = #colliding pairs + self-inverse hits,
recomputed exactly after every accepted move) after ~4x150k steps per modulus:
* v=308 best cost 2, v=319 cost 2, v=315 cost 2, v=316 cost 1.
Exhaustive-style DFS of the a_1 = 1 subtree at v=308 visits, in 6e7 nodes, 2651
configurations at depth 15 (15 marks placed, 105 of 153 classes used) and extends none of
them; the tree at depth 11–13 has 9e6 / 3e7 / 1.9e7 nodes. **Caveat, important:** those
counts were taken with the pre-fix DFS of §3, i.e. of the too-loose problem, so they are
indicative only (the corrected tree is at least as large). The qualitative conclusion
stands — unrestricted exhaustion at k=16 is out of reach with this machinery — but the
numbers above should not be quoted as counts of the true tree.
Do NOT read the failure of local search as evidence of non-existence: a control run in
which the same pipeline (local search + LNS) was pointed at moduli that *do* have
witnesses also failed to close them. That control is the reason the band is reported as
open rather than as refuted.

## 6. Remaining gap
Unchanged and specific: 16-mark Sidon sets in Z_v for
v = 308, 309, 310, 311, 312, 314, 315, 316, 319. Nothing in the literature, nothing in
the Atlas, and nothing I computed decides them.
