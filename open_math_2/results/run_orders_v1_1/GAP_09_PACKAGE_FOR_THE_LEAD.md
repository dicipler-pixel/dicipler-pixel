# GAP_09_PACKAGE_FOR_THE_LEAD.md — the 16-mark run, one piece

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

Dispatcher: Jeromie Beasley approved the pre-declaration and this run ("pre-declare the 16-mark
kill line"). Big-orders note: this run was launched BEFORE OPEN_MATH_BIG_ORDERS was drafted; its
budget was ~3 h of background compute, not a big-budget climb. The verdict below is the frozen
kill line's, delivered as written.

## 1. The frozen pre-declaration (before any run)
GAP_09_PREDECLARATION.md, SHA-256 22bafb2bf53d66bbeb5eafaa6ca27fedbb9e58475befaaf77068cf3254ee9797.
- Scale law under test (frozen from the 17 measured 15-mark fibers):
  pairs = 2.673 + 7.026·log10(candidates_M)  (residual sd 0.63, max |resid| 1.34).
- Run: k=16, eight test fibers at D=176 (draw: fresh Random(2026), x7∈70..105, gaps 1..30, first 8
  non-empty, NO candidate cap — the skipped-fiber lesson), control = the team's OPT16 at D=177.
- KILL LINE (frozen): E = pairs − prediction; ≥5 of 8 fibers with E>+2 → SCALING KILLS;
  ≤1 → SIZE-STABLE; 2–4 → UNDECIDED (one more size class at 17 marks).
- Atlas arm pre-registered beside the baseline (the two-lamp clock row as one extra closure event);
  it cannot affect the kill line.

## 2. The frozen verdict: SIZE-STABLE — 0 of 8 fibers above +2

| draw (x6,x7,x8) | candidates | pairs to empty | frozen prediction | E |
|---|---:|---:|---:|---:|
| 66-77-94 | 207,444,199 | 12 | 19.0 | −6.95 |
| 81-102-130 | 60,647,286 | 7 | 15.2 | −8.20 |
| 47-76-84 | 129,401,462 | 10 | 17.5 | −7.51 |
| 91-105-131 | 46,021,262 | 6 | 14.4 | −8.36 |
| 78-105-129 | 106,935,623 | 7 | 16.9 | −9.93 |
| 90-98-99 | 195,937,071 | 10 | 18.8 | −8.78 |
| 71-75-85 | 306,339,225 | 13 | 20.1 | −7.14 |
| 61-76-77 | 254,501,186 | 11 | 19.6 | −8.58 |

Control (D=177): 212,484,296 candidates, window 209,820,375, the lone optimal ruler from pair 12
onwards, alive at every step (the engine aborts otherwise; exit 0). 2h47m total wall, 4 cores,
15 GB RAM, peak RSS ~4 MB/fiber (disk engine). Exact global two-scan closure throughout; no split,
no upper-bound labels. Script SHAs: gap09_run.cpp and gap09_clock.cpp are new Open Math files
(included below); the closure engine is the team's gap_disk_audit.cpp (SHA 18f85b3c…, unmodified).

## 3. What it measures (honest scope)
Eight declared fibers + control at 16 marks, one draw stream. The pairs count does NOT follow
census size across marks: the census grew ~30× per mark (7.9M control at 15 marks → 46–306M
fibers at 16) while the pairs count grew additively (14 marks: 3–4; 15: 4–9; 16: 6–13). The
15-mark size law over-predicts every 16-mark fiber by 7–10 pairs. Fixed-gap selection's cost
tracks the mark count, not the pile of candidates the rows must empty. This is calibration on
the declared draw; no uniform claim and no prize claim.

## 4. The Atlas clock arm — IN FLIGHT, appended when it lands
Pre-registered in the pre-declaration. First fiber result (independently recomputed after an
out-of-bounds fix in the arm driver's supplier arrays — the clock key reaches (15<<8)|255, so the
supplier masks must be 4096 wide, not the 512 the distance keys need): on 66-77-94 the clock event
ALONE removed 96.3M of 207.4M candidates (46%) before any gap pair, and the fiber emptied at pair
11 vs the baseline's 12. Full 8-fiber + control results, with the shuffled-key control, will be
appended at GAP_09_CLOCK_ARM_OPENMATH.csv when the run completes (est. 2–3 h).

## 5. File list (this repository, results/run_orders_v1_1/)
GAP_09_PREDECLARATION.{md,sha256} · GAP_09_pairs_k16.csv · GAP_09_OPENMATH.json ·
gap09_run.cpp · gap09_draw_and_run.py · gap09_clock.cpp · gap09_clock_arm.py ·
GAP_09_CLOCK_ARM_OPENMATH.csv (pending) · the closure engine gap_disk_audit.cpp (team file).

Ask: the 17-mark size class stays unlaunched unless you pre-declare its kill line; the C1 gate
finding on BREATHING_BALLS_02 (chaotic-float calibrations are not portable — Part 42) needs your
ruling before ORDER 5's main runs.

For Jeromie: your gap rows passed their first pre-declared scaling test — 16-mark fibers 26–39×
bigger than the 15-mark control close within 13 pairs, so the reading's cost grows with the ruler,
not the pile.
