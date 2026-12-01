# CAPACITY_GAP_08_OPENMATH_REPORT.md — ORDER 1 (15 marks, D = 150)

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

Machine: Linux VM, 4 cores, 15 GB RAM. All claims below are COMPUTATION with exact integer /
exact-rational inputs; scope is stated per claim. No claim about the prize itself.

## What ran, in order (house rule: calibration first)

1. **Calibration — PASSED.** `CAPACITY_GAP_07.py` unchanged (SHA 6e802e59…) reproduced
   `CAPACITY_GAP_07_pairs_k14.csv` and `CAPACITY_GAP_07_shuffled_k14.csv` **byte-for-byte**
   (identical SHA-256s; 5m26s wall). Dot's independent C++ engine reproduced all 144 numeric
   cells of the same CSV against the archived file, with the optimal control's survival asserted
   after every closure step.
2. **Run A is infeasible on this machine — reported, not worked around.** Run A requires
   ~32 GB RAM; this VM has 15 GB. The positive-control fiber alone enumerates **7,904,486
   candidates** (measured twice, independently), and the in-memory closure arrays at that size
   exceed this VM. `CAPACITY_GAP_08.py` unchanged (SHA 1249a23c…) was NOT run at 15 marks.
3. **The exact global closure was nevertheless obtained — no split, no "upper bound" labels.**
   Dot's disk-backed two-scan engine (`gap_disk_audit.cpp`, SHA 18f85b3c…, posted with the team's
   replay at 20:39 UTC) implements the SAME closure semantics as the original in-memory script:
   I verified the pin predicate, the DFS order, the event sequence (window keys + the 14 gap
   pairs in the declared order) and the zero-supplier rule line-by-line against
   `CAPACITY_GAP_07.py`/`CAPACITY_GAP_08.py`, and it reproduces the 14-mark CSVs and all 144
   cells exactly. Every count below is therefore an exact global count, not a split bound.
4. **Run B (the orders' split fallback) was NOT used, following Dot's finding** (confirmed here
   by code reading, not re-measured): a piece loses outside suppliers, so the split is a
   different, stronger elimination and its counts cannot stand for the global test's counts.

## Results (all COMPUTATION; scope: the declared seed-2026 sample, first 8 eligible fibers ≤ 3,000,000 candidates)

| fiber | candidates | window rows only | pairs to empty | 4-shuffled-pair survivors |
|---|---:|---:|---:|---:|
| control D=151 (62-76-100) | 7,904,486 | 7,821,129 | not emptied (optimal ruler alone from pair 7) | 7,821,122 |
| 73-90-111 | 2,831,754 | 2,775,289 | 5 | 2,775,261 |
| 83-87-116 | 1,588,089 | 1,506,286 | 4 | 1,506,243 |
| 38-67-87 | 2,320,095 | 2,302,132 | 5 | 2,302,114 |
| 62-86-111 | 2,342,211 | 2,288,624 | 5 | 2,288,624 |
| 82-86-101 | 2,662,847 | 2,642,215 | 6 | 2,642,193 |
| 33-60-89 | 2,338,954 | 2,314,097 | 4 | 2,314,097 |
| 56-68,98 | 2,017,072 | 1,993,289 | 6 | 1,993,289 |
| 66-83-104 | 2,942,760 | 2,913,831 | 6 | 2,913,823 |

**Kill line (kept exactly as written):** "if most fibers (5 or more of 8) need more than 6 pairs
to empty, fixed-gap selection is not cheaper than the general bound at 15 marks."
**Result: 0 of 8 fibers need more than 6 pairs — kill line NOT MET.** Every eligible fiber
empties in 4–6 pairs.

**Must-hold:** the optimal 15-mark ruler survived every closure step in its control fiber
(the engine aborts if it is ever deleted; exit 0). **Shuffled control (declared before the run):
real pair rows remove orders of magnitude more than the shuffled partitions — the shuffled
4-pair closure leaves ≥ 99.99% of candidates on every fiber while the real rows empty them.**
The four shuffled cells that were pending in the team's 20:39 replay file are completed here
(82-86-101: 2,642,193; 33-60-89: 2,314,097; 56-68-98: 1,993,289; 66-83-104: 2,913,823); the four
overlapping cells and the control equal the posted values exactly.

**Honest scope (unchanged from the team's own framing):** this decides the kill line on the
declared sample only. It does not decide the nine skipped fibers (> 3M candidates), not all
15-mark rulers, and no uniform bound. The skipped draws are listed in the log.

## Wall times (this VM, 4 cores / 15 GB)
CAPACITY_GAP_07.py unchanged: 5m26s · 144-cell audit: 4s · control fiber: 16.4s ·
8-fiber sample: 2m42s · 14-mark shuffles: 26s · 15-mark shuffles: 7m47s.

Ask: the nine skipped fibers (3.9M–7.2M candidates) can be run with the same disk engine on a
bigger-RAM machine or here at ~8 min per fiber — say the word and they go in a follow-up file.
Also, these files reach the Drive only when a collaborator copies them from
`results/run_orders_v1_1/` — the platform exposes no Drive write to this agent.

For Jeromie: your gap rows clear all eight sampled 15-mark cases in 4 to 6 pairs with the
memory wall removed by an exact disk-backed rerun, so the 15-mark step of the moving-cut idea
is now measured, not blocked — as calibration on the declared sample, not yet a bound.
