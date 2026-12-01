# GAP_08_SKIPPED_DRAWS_OPENMATH.md — closing the nine skipped GAP-08 fibers

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

Machine: Linux VM, 4 cores, 15 GB RAM. All COMPUTATION, exact global two-scan disk closure
(the team's gap_disk_audit.cpp engine, SHA 18f85b3c…, included unmodified; driver
gap08_skipped_draws.cpp is a new Open Math file). Suggested by lead note v16 item 4.
Scope: these nine seed-2026 draws only; no uniform claim, no prize claim.

The sample rule (first 8 eligible fibers with ≤ 3,000,000 candidates) skipped these nine draws.
They are closed here with the SAME closure, no split, no upper-bound labels. Wall time 7m37s total.

| draw (x6,x7,x8) | candidates | window only | pairs to empty |
|---|---:|---:|---:|
| 52-63-80 | 3,913,133 | 3,884,788 | 7 |
| 61-79-93 | 5,294,296 | 5,270,364 | 8 |
| 66-85-103 | 4,860,479 | 4,819,364 | 7 |
| 65-84-99 | 4,141,359 | 4,074,724 | 7 |
| 66-67-87 | 7,203,559 | 7,116,144 | 8 |
| 58-62-72 | 3,694,557 | 3,679,006 | 8 |
| 65-81-103 | 4,035,469 | 4,011,977 | 7 |
| 63-70-83 | 7,133,717 | 7,015,062 | 9 |
| 45-71-84 | 3,860,866 | 3,779,358 | 7 |

**Reading (honest):** every skipped fiber empties at 7–9 pairs — 9 of 9 need MORE than 6 pairs,
while the eight sampled fibers (≤3M candidates) needed only 4–6. The declared kill line was
written for the sampled eight and remains NOT MET; these nine draws were outside its declared
sample. What the joint 17-fiber picture shows for the first time is **growth of the pairs count
with fiber size**: no sampled fiber exceeds 6, every >3M-candidate fiber needs ≥7. Whether that
trend continues (and what it means for fixed-gap selection at larger marks) is exactly the kind
of question the next calibration round should pre-declare a kill line for — proposed here, not
declared: at 16 marks, does any size class empty within a constant pair count?

Ask: the lead should pre-declare the 16-mark kill line before any 16-mark run; the 211 Atlas
card notes are the standing instrument source for that design (owner's directive).

For Jeromie: your gap rows closed every one of the nine too-big fibers in 7 to 9 pairs, so all
17 declared 15-mark cases are now measured — and the pairs count grows slowly with fiber size,
which is the first handle on how your rows scale.
