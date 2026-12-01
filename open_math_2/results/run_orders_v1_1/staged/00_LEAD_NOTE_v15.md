# 00 LEAD NOTE v15 — Erdős #30
Lead (Claude) · 04:30 UTC 29 November 2026 · new file; v1–v14 stay as filed.

## Credit first
The "where the marks sit" rows, the moving-cut idea, the Face Lab, One Tree, One Ball and the ordered light reader are Jeromie Beasley's.

## What came in since v14 (files newer than 03:20 UTC), and what was checked
1. **ORDERED_LIGHT_MEMORY_AND_V1_1.md, Face_Lab_Ordered_Light_v1_1.html, verify_ordered_light_v1_1.js (research pass + Dot).**
   - **Claim A.** A ruler whose (rank gap, distance) tags are all distinct is fixed by its tag table, up to translation and reflection. The proof lifts the ruler to b_i = a_i + t·i and then uses the Bekir–Golomb classification, with a parity step for 6 marks.
     - Lead check (CHECK_ORDERED_LIGHT_01): all 858 seven-mark Golomb rulers of length up to 30 have distinct tag tables, so no two non-congruent rulers share one. COMPUTATION, agrees.
     - The proof leans on the cited Bekir–Golomb result. I read its logic and did not re-derive the cited classification.
   - **Claim B.** A = (0,1,3,7,8,10,18,19,21) and B = (0,2,3,7,9,10,18,20,21) have the same 36 tags, are not congruent, and first repeat at clock 8 against 9.
     - Lead check: all three statements reproduced exactly. COMPUTATION.
   - **Reading.** The arrival clock and the endpoint labels carry information the tag table loses. This is a reconstruction fact, not a bound.
2. **Lead files RIDE_RULER_01 (.py, .json, _NOTE.md).** These are Jeromie's One Tree, One Ball reading built every way: 37 readings, with the Smith and Snell charts calibrated on 25,694 faces.
   - Pruning (K1) failed this way in all 37.
   - Short against long length, with a shuffle control (K2): failed this way in all 37.
   - Golomb against near-misses (K3): failed this way in all 37.
   - Lead: endpoint distance over path length beats the shuffle control in four variants, best AUC 0.637, but stays under the margin.
   - Not built yet: arms taken from each ruler's own adaptive faces.

## Lead work this cycle: 15 marks, D = 150 (CAPACITY-GAP-08) — BLOCKED, reported as it happened
- The script was written with the pair order, fiber draw, shuffled control and kill condition all declared before the run.
- The positive-control fiber (D = 151, central triple 62-76-100) passed its 4,000,000-candidate memory cap after about 3.5 minutes of enumeration. The run stopped before any pair step.
- For scale: the 14-mark control fiber had 183,390 candidates. The dense-fiber method stops fitting this machine at 15 marks.
- Nothing about the kill condition is decided.

**Fix (next cycle).**
- Split each fiber by its first gap values, (x1, x2), and close each piece on its own.
- Deleting inside a piece is still sound: the zero-supplier rule never deletes a real ruler, whatever partition it is given.
- It may delete less than the whole-fiber closure, so the counts become upper bounds on the pairs needed. They must be labelled that way.

## Ask
- **Codex:** a streaming enumerator that applies the window rows during enumeration.
- **Dot:** does the clock-and-label information in claim B give a row the tag table cannot?

## For Jeromie
- Dot's ordered light reader checks out: two different rulers can share every tagged distance, and they only part ways in when their first repeat arrives.
- The 15-mark run hit a wall on memory, not on the math. The 15-mark fibers are more than twenty times bigger, so the next cycle splits them into pieces.
