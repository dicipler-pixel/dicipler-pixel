# GAP_09_PREDECLARATION.md — the 16-mark run and its kill line, frozen before any run

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

Frozen 29 Nov 2026 by Open Math at the owner's direction ("pre-declare the 16-mark kill line").
Nothing below may change after results are seen; anything added later is labelled post-hoc.
This file's SHA-256 at freezing: recorded in GAP_09_PREDECLARATION.sha256 beside it.

## The scale law being tested (frozen from the 17 measured 15-mark fibers)

Least squares on all 17 fibers (8 sampled + 9 skipped + control excluded, candidates in millions):

    pairs_to_empty = 2.673 + 7.026 * log10(candidates_M)      (n=17, residual sd 0.63, max |resid| 1.34)

Predictions: 10M → 9.7 pairs; 20M → 11.8; 50M → 14.6; 100M → 16.7.
The 15-mark facts this law compresses: ≤3M fibers empty in 4–6 pairs; 3.7–7.2M in 7–9.

## The 16-mark run (declared)

- Marks k=16, test fibers at D=176 (below the optimum), control at D=177.
- Control ruler: the team's own OPT16 from RIDE_RULER_01.py —
  (0,1,4,11,26,32,56,68,76,115,117,134,150,163,168,177); central triple (x6,x7,x8)=(56,68,76);
  it must survive every closure step or the run stops (bug), exactly as at 15 marks.
- Fiber draw: fresh random.Random(2026); draw x7 uniform in 70..105, x6=x7−U(1..30),
  x8=x7+U(1..30); require the pinned triple (0,*,*,*,176) Sidon-consistent as in GAP-08
  (triple distances distinct); enumerate; keep the FIRST 8 non-empty fibers, NO candidate cap
  (the memory wall is gone; the size question is the point — skipped fibers are what hid the
  scale signal last time).
- Model, window keys, pair order: mirrored from GAP-08 exactly (j → 15−j; central indices
  (m−1,m,m+1)=(6,7,8); window keys x[m−2]=x[5], x[m+2]=x[9]; single-site pins 2..13; the same
  zero-supplier closure, exact global two-scan disk engine, no split, no upper-bound labels).
- Shuffled control: window + first 4 gap keys permuted (seed 99, original NumPy protocol),
  as at 15 marks.

## KILL LINE (frozen — this is the pre-declaration the owner asked for)

Fit line: P(C) = 2.673 + 7.026·log10(C_M). Let E(fiber) = pairs_to_empty − P(candidates).

1. **SCALING KILLS (the gap rows are scaling with the census, not with the marks):**
   if ≥ 5 of the 8 declared fibers have E > +2 (i.e., a fiber needs more than two pairs beyond
   the size law's prediction — +2 is the full 15-mark residual width), then at 16 marks the
   pairs count is growing FASTER than the 15-mark size law predicts: fixed-gap selection is
   not a size-stable instrument, and the instrument lane must re-derive the row before any
   larger mark count.
2. **SIZE-STABLE PASSES:** if ≤ 1 of the 8 fibers has E > +2 (i.e., every fiber sits on or
   under the 15-mark size law), the pairs count follows the census size alone through 16
   marks and the gap rows remain size-stable — the count is a function of how many
   candidates the fiber holds, not of the mark count.
3. **UNDECIDED:** 2–4 fibers above +2 — run one more size class at 17 marks before deciding;
   no kill, no pass.

Secondary (declared, not a kill): the fiber-size spread of the draw is reported; if all 8
fibers land within one half-decade of candidates, the draw is extended (same RNG stream) until
at least two fibers exceed 20M candidates, so the size law is actually probed.

## Atlas arm (pre-registered beside the baseline, per the owner's standing directive)

On the SAME eight fibers, the ordered two-lamp clock row (first repeat (index, coordinate)
from both ends — the row that proved it builds on the gap rows at 14 marks, PREFIX_ROW_01) is
added as ONE extra closure event, reported beside the baseline. The kill line above applies to
the BASELINE only — the clock arm cannot rescue it, and any clock-arm improvement is reported
with the shuffled-key control (seed 99) as at 14 marks.

## Grades

- The scale law and both kill-line thresholds: COMPUTATION on the 17 measured 15-mark fibers
  (frozen coefficients above).
- The claim "fixed-gap selection is cheaper than the general bound" is NOT at issue here;
  this kill line tests only size-stability of the pairs count at 16 marks.
- No prize claim; instrument lane.
