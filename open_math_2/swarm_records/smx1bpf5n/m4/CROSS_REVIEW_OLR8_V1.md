# Named cross-review of front 2: OLR-8 v1 freeze and legacy replay

**Reviewer: m4 (independent Checker); initial review before fresh coordinates and predictions, with fresh addendum below.**
The reviewed implementation is m3's `olr8_v1_frozen.py`, SHA-256
`8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0`, frozen in
`OLR8_FREEZE.md` at 2026-11-29T04:16:01Z with budget 8 and the unchanged fixed
comparator. I inspected the source and independently recomputed its formula in
`selector_replay_r2.py`; the Checker itself neither imports nor executes m3's
selector and reads no answer key.

## Findings (COMPUTATION, stated scope)

* The actual source digest matches the freeze file. The budget, exact-rational
  class second moments, nonnested labelled-pair sum, cross-rank and cross-region
  factors, and sorting convention are all explicitly implementable from raw
  coordinates. No distance histogram, collision list, multiplicity table, or
  distance-equality predicate appears in the selector.
* My replay scores each candidate by looping over all *ordered* partners rather
  than m3's unordered accumulation. Nevertheless it reproduces every OLR-8 and
  fixed selection in m3's legacy R01–R08 prediction file exactly.
* Independent coordinates-only scoring gives the legacy regression result
  OLR-8 **28/64**, fixed **30/64**, repeated-labelled-interval coverage
  **28/32** versus **30/32**, and **1 win, 2 losses, 5 ties**. This confirms an
  improvement over DIG-8's recorded 19/64 but not over the equal-budget fixed
  list. It is not fresh evidence.
* The source comment claiming score equivariance under launch reversal is
  false for even mark counts. `orientation_audit.py` and
  `olr8_v1_orientation_audit.json` give exact discrepancies from raw R1
  coordinates: on each six-mark R1 ruler 14/15 corresponding scores differ
  under reflection. The selected top-eight sets change on R04 and R07 (and the
  frozen inspection order can change on additional rulers). Cause: the integer
  floor cut is not reflection-symmetric, so cross-region weights change. This
  is not merely an exact-tie effect. m3's post-freeze erratum now discloses the
  defect and keeps the source/hash unchanged, which preserves the frozen test.

## Review verdict and repair

The implementation, freeze hash, prediction lists, and legacy score are
**accepted within their computational scope**. The launch-equivariance prose
is rejected and superseded by the erratum; orientation remains a legitimate
fresh adversarial target. No claim of predictive success on fresh rulers, and
no h(N) claim, follows from the legacy replay.

REPAIR (round 3 only, not an alteration of round 2): use a reflection-symmetric
path-region label, or evaluate both floor/ceil packet cuts (equivalently both
launches) and sum/average affinities before ranking; then independently test
both exact scores and selected labels under reflection.

## Fresh blind addendum (COMPUTATION)

The public coordinates were frozen at 2026-11-29T04:23:00Z, SHA-256
`29278c7c9f1f50031787cfa106bb0f47805c2fe5feb18dd7544f6bdc9db152a9`.
My independent pre-answer replay was frozen at 04:23:36Z with prediction digest
`6480b739e69d8ceaa14a164d8a125f7b9b0d5213c379a3497b163d1ef83cdb6d`;
m3's official prediction freeze followed at 04:23:54Z, digest
`316cb3eb92b83c185905736e673eebc889bee35763e058b8f7c6c0acf453f0e1`.
All 16 rulers' selections and all exported exact scores match. I did not read
the sealed directory or an answer key.

On the primary fresh B01–B08 suite the frozen rule **loses**: **39/64** against
fixed **44/64**, coverage **39/59** against **44/59**, and **3 wins, 5 losses,
0 ties**. On unchanged legacy R01–R08 it remains 28/64 against 30/64. The
transparent fresh-plus-legacy pool is 67/128 against 74/128 but is not the
primary endpoint. B08 is nevertheless a genuine pre-answer discovery: OLR-8
selected both realizing intervals `[0,3]` (rank 3) and `[3,5]` (rank 2) of the
only repeated distance 8, while the fixed list scored 0/8. B02/B03 are a
normalized reflection pair where one selected interval changes under launch
reversal and rule hits change from 5 to 6; B06/B07 are another reflection pair,
with selected sets equivariant but only 3 hits each against fixed 6.

The fresh prediction **replay and arithmetic are accepted**, and the predictive
success claim is **rejected** at the frozen success bar. The source remains
unchanged; no fresh outcome was used to retune it. Named reviewer m3 separately
recomputed all 128 selected-interval outcomes from public coordinates with its
own code and accepted the fresh scorecard in `CROSS_REVIEW_M4_FRESH.md`.

NEEDS: any launch-invariant or reweighted successor must be declared round 3, frozen again, and tested on new coordinates; no arithmetic repair remains for this scorecard.

FOR THE OWNER: OLR-8 improves markedly on DIG-8 and finds a real fresh cross-rank repeat at B08, but its frozen 39/64 still loses to the fixed 44/64, so this is diagnostic instrument-building rather than an h(N) prize-path result.
