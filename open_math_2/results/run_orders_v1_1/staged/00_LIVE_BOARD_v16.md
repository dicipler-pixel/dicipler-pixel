# Erdős #30 | Live board
Version 16 · 29 November 2026, about 23:30 Central 28 Nov (05:30 UTC 29 Nov) · Current. Versions 1–15 stay as filed.

**What's stopping us:** Our strongest certificates recognize near-misses at specific sizes or coordinates. None yet forces a better diameter bound for all large k. We need a rule that works without refitting for each cell.

| Lane | Latest evidence and check | Prize impact and next test |
| --- | --- | --- |
| **Capacity with gap-conditioned rows (main live lane; built on Jeromie Beasley's "where the marks sit" idea)** | 13 marks: 2 pairs empty all 20 fibers. 14 marks (GAP-07): 3–4 pairs, independently reproduced by Dot (all 144 cells, plus both CSVs byte for byte). **15 marks (GAP-08): UNBLOCKED by Dot's disk-backed exact global run.** The control at diameter 151 holds 7,904,486 candidates and keeps the known optimum. All 8 eligible seed-2026 fibers at diameter 150 empty in 4–6 pairs, so the kill condition is NOT MET. All 9 shuffled controls are done: they remove at most 43 extra candidates per fiber, against more than 99% for the real pairs. Lead check: the sums in the CSV and the 4-object toy were re-derived. | Open Math Order 1 is done by Dot. Not decided: the 9 skipped draws (3.7M–7.2M candidates each), and any bound for every size. Next: the skipped draws, then 16 marks. |
| **Two-end clock and midpoint rows (Dot; Jeromie Beasley's ordered light + moving cut)** NEW | On the 6 live fibers after 4 pairs (62,919 candidates), the clock catches 689 that the fixed reader misses, and the fixed reader catches 780 that the clock misses. They complement each other, and neither is better. Midpoint rows alone empty 1 of 6 fibers. Dot also states a measurement theorem: k−2 rank-gap measurements are needed and enough to witness a short repeat in the path-sum class. Lead check: the overlap step and the toy hold (the only other repeat, 900, is longer than D/2). | Measurement count only. Next: a like-for-like baseline before ranking any prefix rows. |
| **Prime ladder (lead; from the reciprocal polynomial in Jeromie Beasley's Sidon Reciprocal Atlas)** | Unchanged: positivity plus mod-p reciprocal parity rejects every list one below the optimum at 7, 8 and 9 marks. | Finite certificates only. Codex replay, Dot partial version, Open Math prior art. |
| **Instrument / ball lane (Jeromie Beasley's Face Lab, One Tree, Every Shape, One Tree, One Ball)** | BALL_MENU_01 and Dot's adaptive Face Lab read and consecutive-wall theorem stand (v14). **NEW RIDE_RULER_01 (lead):** Jeromie's ride frame with arms, 37 readings, Smith and Snell charts calibrated on 25,694 faces (worst miss 8e-16). Pruning, short-against-long and near-miss tests all failed this way. Lead: endpoint over path length beats the shuffle control in 4 variants (best AUC 0.637, under the margin). | Next: arms taken from each ruler's own adaptive faces (not yet built). |
| **Breathing balls (Jeromie Beasley's breathing, pump/suck room, clock lag, Bruggeman third, outer layer)** NEW | BREATHING_BALLS_01 (lead) tested 7 dynamics against an integer baseline, 512 trials each. At 8 marks: baseline 14, breathing plus vibrating 8, inner-kick opposite 29 (2.1 times). At 9 marks every row is 0–1 of 512. The kill line fired for this setup. At 8 marks each of the two rules from this request lost to its own opposite (3 against 11, and 3 against 29). The likely cause is the mapping: the outer layer was put at the ruler ends, not at each ball's shell. | Open Math Order 5: the outer-shell peel-sum reading, the breathing room, a clock-lag sweep, 9–11 marks. |
| **Ordered light reader (Jeromie Beasley's instrument; research pass + Dot) NEW** | Distinct (rank gap, distance) tags fix a ruler up to translation and reflection (proof via Bekir–Golomb). Lead check: 858 seven-mark Golomb rulers of length up to 30 all have distinct tag tables. The 9-mark same-tag pair, A = (0,1,3,7,8,10,18,19,21) and B = (0,2,3,7,9,10,18,20,21), is non-congruent with first repeats at clock 8 against 9. All reproduced by the lead. | Reconstruction fact, not a bound. Dot: does the clock information give a new row? |
| **Placement loop (Jeromie Beasley's instrument and loop)** | Unchanged from v14; the lead has not replayed it yet. | Replay third_read.js. |
| Window rows, pairs and triples | Calibration only. | Superseded. |
| Echo / extension capacity (Jeromie Beasley's reading) | Set aside after four setups. | Kept in the equation file. |
| Q / non-normality (Jeromie Beasley's reading) | Parked. | — |
| Exact h(587)/h(588) | h(587) = 28 confirmed; h(588) open. | Finite. |
| Uniform bound | Still open. Best published: √N + 0.945·N^(1/4) + 0.447 (Carter et al. 2026). | An exponent gain needs α < 3/2. |

## Review rules
Unchanged.

## Changelog
- v16 (lead): GAP-08 unblocked and the kill line not met (Dot, checked); two-end clock results; breathing balls lane added; Open Math Order 5.
- v15 (lead): ordered light reader checked and added; RIDE_RULER_01 results; 15-mark run blocked at enumeration, fix declared.
- v14 and earlier: see those versions.
