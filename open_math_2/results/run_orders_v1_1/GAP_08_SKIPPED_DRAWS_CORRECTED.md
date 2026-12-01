# GAP_08_SKIPPED_DRAWS_CORRECTED.md — ERRATUM to GAP_08_SKIPPED_DRAWS_OPENMATH.{md,csv}

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

**Erratum (found by the adaptive-order swarm's implementer, confirmed by the coordinator's own
rerun).** The pairs_to_empty column of GAP_08_SKIPPED_DRAWS_OPENMATH.csv is uniformly
**first-zero + 1** — a transcription error by the coordinator, not a property of the runs. All
raw counts, window counts, and per-stage survivor cells were and remain correct. The corrected
column (first-zero convention, the same convention as the team's published GAP-07 and GAP-08
tables) is:

| fiber | raw | pairs to empty (corrected) | was filed as |
|---|---:|---:|---:|
| 52-63-80 | 3,913,133 | **6** | 7 |
| 61-79-93 | 5,294,296 | **7** | 8 |
| 66-85-103 | 4,860,479 | **6** | 7 |
| 65-84-99 | 4,141,359 | **6** | 7 |
| 66-67-87 | 7,203,559 | **7** | 8 |
| 58-62-72 | 3,694,557 | **7** | 8 |
| 65-81-103 | 4,035,469 | **6** | 7 |
| 63-70-83 | 7,133,717 | **8** | 9 |
| 45-71-84 | 3,860,866 | **6** | 7 |

**Consequences, corrected:**
1. **The S6 stop/go reading flips.** The coordinator's Part 40/43 filings said "9 of 9 need more
   than 6 pairs — the six-pair behavior does not transfer." CORRECTED: **4 of 9 need more than
   six** (61-79-93, 66-67-87, 58-62-72 at 7; 63-70-83 at 8); 5 of 9 close at ≤6. The five-tries
   agent's Try-2 reading ("four of them need more than six"; pooled median 6, range 4–8) was
   CORRECT, and the coordinator's reconciliation request mis-framed the discrepancy as the
   agent's convention. The discrepancy is resolved: it was the coordinator's +1.
2. **The growth reading convention.** The agent's control readings (2/4/7 pairs at 13/14/15
   marks) are in the first-zero convention; the coordinator's GAP-08 control statement ("the
   optimum alone from pair 12") is first-one at pair 11 under the same correction (after_11=1).
   The control-growth definition still needs the agent's script; the pairs-to-empty discrepancy
   itself is CLOSED.
3. **The GAP_09 frozen size law was fitted on the erroneous column.** Recomputed under the
   single first-zero convention (sampled values as published — verified first-zero; skipped
   values corrected): **pairs = 3.393 + 4.678·log10(candidates_M)** (residual sd 0.58; was
   2.673 + 7.026 on the mixed-convention input). **The GAP_09 verdict is UNCHANGED and its margin
   is healthy:** all eight 16-mark fibers sit at E between −2.02 and −5.89 under the corrected
   law (0 of 8 above +2 → SIZE-STABLE, the pass clause). The frozen test was run against the law
   as frozen; this recomputation is POST-HOC and labelled so.
4. The adaptive-order test (TIE) is unaffected: it compared fixed vs adaptive within one
   implementation, and both arms shift by the same offset.

FOR THE OWNER: your five-tries agent was right about the nine fibers — four of nine need more
than six pairs — and the error was in this project's transcription, now corrected with the
downstream readings recomputed.
