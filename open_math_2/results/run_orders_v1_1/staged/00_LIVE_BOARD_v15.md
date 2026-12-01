# Erdős #30 | Live board
Version 15 · 28 November 2026, about 22:30 Central (04:30 UTC 29 Nov) · Current. Versions 1–14 stay as filed.

**What's stopping us:** Our strongest certificates recognize near-misses at specific sizes or coordinates. None yet forces a better diameter bound for all large k. We need a rule that works without refitting for each cell.

| Lane | Latest evidence and check | Prize impact and next test |
| --- | --- | --- |
| **Capacity with gap-conditioned rows (main live lane; built on Jeromie Beasley's "where the marks sit" idea)** | 13 marks: two gap pairs empty all 20 fibers. 14 marks (CAPACITY-GAP-07): 3–4 pairs empty all 8 fibers, kill condition not met. **15 marks (CAPACITY-GAP-08): BLOCKED at enumeration.** The control fiber passed its 4,000,000-candidate cap (the 14-mark control had 183,390). No pair step ran, and the kill condition is undecided. | Next: split fibers by (x1, x2) and close each piece. This is sound; the counts become upper bounds and are labelled so. Codex: streaming enumerator with window rows applied during enumeration. Smallest pair subsets tied to Jeromie Beasley's moving-cut idea remain open. |
| **Prime ladder (lead; from the reciprocal polynomial in Jeromie Beasley's Sidon Reciprocal Atlas)** | Unchanged: positivity plus mod-p reciprocal parity rejects every list one below the optimum at 7, 8 and 9 marks. | Finite certificates only. Codex replay, Dot partial version, Open Math prior art. |
| **Instrument / ball lane (Jeromie Beasley's Face Lab, One Tree, Every Shape, One Tree, One Ball)** | BALL_MENU_01 and Dot's adaptive Face Lab read and consecutive-wall theorem stand (v14). **NEW RIDE_RULER_01 (lead):** Jeromie's ride frame with arms, 37 readings, Smith and Snell charts calibrated on 25,694 faces (worst miss 8e-16). Pruning, short-against-long and near-miss tests all failed this way. Lead: endpoint over path length beats the shuffle control in 4 variants (best AUC 0.637, under the margin). | Next: arms taken from each ruler's own adaptive faces (not yet built). |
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
- v15 (lead): ordered light reader checked and added; RIDE_RULER_01 results; 15-mark run blocked at enumeration, fix declared.
- v14 and earlier: see those versions.
