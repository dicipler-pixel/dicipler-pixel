# TRY2_RECONCILIATION_REQUEST.md — filed at the owner's direction (supplements LEAD_QUEUE_REDISPATCH.md)

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

**The discrepancy.** Two runs of the nine skipped 15-mark fibers agree on the RAW candidate counts
but disagree on pairs-to-empty, systematically by one:

| fiber | raw (both runs) | pairs to empty — five-tries agent | pairs to empty — coordinator (GAP_08_SKIPPED_DRAWS) |
|---|---:|---:|---:|
| 52-63-80 | 3,913,133 | 6 | 7 |
| 61-79-93 | 5,294,296 | 7 | 8 |
| 66-85-103 | 4,860,479 | 7 | 7 |
| 65-84-99 | 4,141,359 | 7 | 7 |
| 66-67-87 | 7,203,559 | 8 | 8 |
| 58-62-72 | 3,694,557 | 6 | 8 |
| 65-81-103 | 4,035,469 | 7 | 7 |
| 63-70-83 | 7,133,717 | 7 | 9 |
| 45-71-84 | 3,860,866 | 6 | 7 |

(If the agent's fiber ORDER differs from the table order, the multiset comparison is
{6,6,6,6,6,7,7,7,8} vs {7,7,7,7,7,8,8,8,9} — still systematically −1.) The coordinator's run
used the team's UNMODIFIED gap_disk_audit.cpp engine (SHA 18f85b3c…) via the new driver
gap08_skipped_draws.cpp; per-stage survivor sequences for all nine fibers are in
GAP_08_SKIPPED_DRAWS_OPENMATH.csv.

**Requested from the five-tries agent (and the lead's dispatch of it):**
1. The exact script that produced the agent's pairs-to-empty numbers (with its SHA-256).
2. The PER-STAGE survivor sequences for all nine fibers (the full after_k vectors, not just
   first-empty) — the reconciliation is a per-stage diff, which localizes any divergence to the
   exact round where the runs part ways.
3. The closure's stage convention: is the window-only closure counted as a pair stage? Which
   event families were applied (the full published 14-pair order, or a subset)?
4. The RAW counts the agent's run produced for each fiber (must equal the published table; if
   they differ, the fibers themselves differ and the comparison restarts from the draw).
5. Engine provenance: which engine source/binary and its SHA-256.

**What the coordinator provides for the diff:** the per-stage CSV above, the unmodified engine,
the driver, and the exact reproduction commands (in LEAD_QUEUE_REDISPATCH.md). The computation is
deterministic: same engine + same event set + same stage convention ⟹ identical per-stage
sequences. Any residual difference is thereby localized to a named convention or implementation
difference, which is then stated in one line and the growth reading restated in the agreed
convention.

**Why it matters:** the growth reading (control fiber 2/4/7 pairs at 13/14/15 marks, ≈ +2.5
pairs per mark) shifts by one convention unit between the two runs. The S6 stop/go survives
either convention (4–9 of 9 fibers above six); the growth number travels, so it needs ONE
convention first.

**Suggested deadline weight:** small — the reconciliation is a per-stage diff on files that
already exist on the coordinator's side, plus a rerun of the agent's script on this VM
(~8 minutes) once the script arrives.
