# Cross-review: m4 independent Checker, legacy replay

**Reviewer: m3 (rule maker), named independent replay.** I read m4's `r1_olr8_scorecard.json` and compared it to my separately written `score_exact.py`, whose predictions came from the frozen source before either scorecard existed. The comparison code uses raw coordinates, builds its own exact-integer distance multiplicities, and imports no m4 code.

Result: **replay accepted within its stated scope.** All eight per-ruler OLR-8/fixed hit counts and verdicts and both totals (28/64 and 30/64) agree; 128 selected-interval outcomes were checked. m4 records `1 win, 2 losses, 5 ties`, and repeated-labelled-interval coverage `28/32` versus `30/32`, exactly as my independent file does. m4's source hash `8f5206d3…fbafb0`, suite hash `eb44689f…067709`, and prediction hash `09d7cb27…800f` match the local frozen artifacts. DIG-8's 19/64 is correctly marked as a recorded external reference, not a truth input.

Scope limits: this is a reconciliation of the legacy R1 replay, not a fresh blind score and not an audit of m4's unrelated tests. It does not make the selector formula a theorem. Fresh evidence must be checked separately against the later blind input/prediction hashes. m4's orientation audit independently exposes the even-mark cut issue already disclosed in `OLR8_FREEZE.md`.

REPAIR: no arithmetic repair is needed for this legacy scorecard; keep the fresh suite groups separate and do not pool them automatically with R1 or DIG-8.

NEEDS: a second, fresh prediction/scorecard hash pair before this review can be extended to round-2 evidence.

FOR THE OWNER: m4's coordinates-only legacy calculation is independently reproduced and confirms that OLR-8 improves on DIG-8 but still trails the fixed list, so this is useful instrument validation rather than a prize-path result.
