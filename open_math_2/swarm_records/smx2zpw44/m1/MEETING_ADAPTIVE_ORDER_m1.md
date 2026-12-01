# MEETING_ADAPTIVE_ORDER_m1 — implementer report

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab, One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

**Outcome: TIE on the frozen decision line.** Adaptive uses fewer applied gap pairs on 2/9 fibers, more on 2/9, and the same number on 5/9; neither majority threshold is met. This is a finite search-order result on the nine declared fibers, not a bound and not an instrument-validity claim.

**Grade: COMPUTATION.** Counts use exact integer arithmetic and 128-bit distance masks. Scope is the nine named D=150 fibers plus the required D=151 OPT15 control. No PROOF or GUESS label is assigned to extrapolation because none is made.

## Frozen rule implemented

- Mark indices below are zero-based, exactly as in `gap_disk_audit.cpp`. The fixed gap order is `(1,2),(12,13),(2,3),(11,12),(1,3),(11,13),(3,4),(10,11),(2,4),(10,12),(4,5),(9,10),(1,4),(10,13)`. The two preceding window events are `(0,5),(0,9)`.
- Both arms close cumulatively over both windows and every gap family already selected. In each fixed-point round, suppliers aggregate missing-distance masks by event key; a candidate is deleted if one of its repeated distances has no supplier in any active event. The supplier/filter rounds repeat to a fixed point. The original engine is included unmodified, SHA-256 `18f85b3ceedc959558eb7b8218dc2c7e7a0febfa591f458bc44608651e0ac7b6`.
- For a surviving candidate set $S$ and eligible gap pair $g=(i,j)$, the previous-stage score is $S_g=\sum_{c\in S}\mathbf{1}[x_j(c)-x_i(c)\in R(c)]$, where $R(c)$ is that candidate's repeated-distance mask. Each surviving candidate contributes at most one to each mark pair. Only unused gap pairs are eligible; maximum score wins and a tie retains the earliest remaining frozen-order pair.
- Scores are reset and computed in the already-required survivor/filter scan of each round, so the final round gives exactly the final survivors of the previous stage. There is no scoring-only scan, no simulation of an alternative future, no new event family, clock, or partition.
- m1 runs the common window closure once, clones its surviving atoms byte-for-byte into the two arms, and charges the identical window closure cost to each arm. Thus both gap arms begin with the same ordered survivor set. Generation, cloning, and control-validation I/O are not event-family closure scans.

### Scan units

The frozen `scan_passes` unit here is one active event family per fixed-point round, summed over the two initial window families and all active cumulative gap families. `physical_file_passes` counts the original engine's supplier and filter sweeps separately and therefore equals twice the number of fixed-point rounds. `physical_family_passes` is twice `scan_passes`. The full round-by-round accounting is in `adaptive_scan_stages.csv` and `adaptive_results.json`.

## Main table

`pairs` is the actual index of the first all-zero after-pair stage in this run; `F−A` is positive when adaptive is fewer-pair. Scans include the identically charged window closure. File sweeps are given as F/A.

| fiber (D=150) | fixed pairs | adaptive pairs | F−A | fixed scans | adaptive scans | file sweeps F/A | pair outcome |
|---|---:|---:|---:|---:|---:|---:|---|
| 52-63-80 | 6 | 7 | -1 | 315 | 361 | 108/120 | adaptive more |
| 61-79-93 | 7 | 7 | 0 | 298 | 331 | 96/104 | equal |
| 66-85-103 | 6 | 6 | 0 | 222 | 259 | 82/98 | equal |
| 65-84-99 | 6 | 7 | -1 | 302 | 364 | 106/116 | adaptive more |
| 66-67-87 | 7 | 7 | 0 | 356 | 386 | 110/116 | equal |
| 58-62-72 | 7 | 6 | 1 | 446 | 277 | 140/96 | adaptive fewer |
| 65-81-103 | 6 | 6 | 0 | 262 | 259 | 92/90 | equal |
| 63-70-83 | 8 | 7 | 1 | 379 | 375 | 118/116 | adaptive fewer |
| 45-71-84 | 6 | 6 | 0 | 206 | 212 | 76/78 | equal |

Both fewer-pair cases (58-62-72 and 63-70-83) also use fewer scans. Both more-pair cases (52-63-80 and 65-84-99) use more scans. Adaptive has more total scans on 6/9 fibers and fewer on 3/9; no two full-arm totals are exactly equal. These are measured cost results, not a replacement decision rule.

### Archived `pairs_to_empty` discrepancy

Every raw count, window count, and `after_1_pairs` through `after_14_pairs` cell in the published skipped-fiber CSV matches the instrumented fixed arm: 144/144 cells. Nevertheless, the CSV's last field is uniformly **first-zero stage + 1**. For example, 52-63-80 has `after_6_pairs=0` but `pairs_to_empty=7`. A fresh run of the unmodified original engine and driver reproduced the nine fixed traces and first-zero indices 6,7,6,6,7,7,6,8,6; see `original_fixed_crosscheck.csv`.

The background convention 7,8,7,7,8,8,7,9,7 is therefore obtained by adding 1 to the fixed first-zero indices. Adding that same convention offset to adaptive gives 8,8,7,8,8,7,7,8,7. Every within-arm delta and the verdict are unchanged. The offsets must not be mixed. This local finding does not purport to settle the separate five-tries reconciliation.

## Decision-line arithmetic

- Fewer-pair: **2/9**, below the required 5. More-pair: **2/9**, below the required 5. Equal-pair: **5/9**. Hence **TIE**.
- Under a no-more-total-scans qualification, exactly 2/9 fewer-pair cases qualify and 2/9 more-pair cases qualify, so the verdict remains TIE.
- Under the most literal reading requiring exactly equal full-arm total scans, 0/9 improvements qualify (none is exactly equal-scan), still below the WIN threshold; fewer than 5 fibers are pair-worse, so the fallback is again TIE.
- **Post-hoc clarification only:** treating any larger raw scan total alone as "worse" would be a different, scan-dominant decision rule and was not used to change the frozen verdict.

## Full per-stage survivor sequences

Each entry is `[window_only, after_1_pairs, ..., after_14_pairs]`; zeroes after termination are padding, not additional applied stages. F=fixed and A=adaptive. These sequences are also machine-readable in `adaptive_per_fiber.csv`.

| fiber | arm | survivor sequence |
|---|---|---|
| 52-63-80 | F | [3884788, 985871, 266825, 92557, 31024, 8819, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 52-63-80 | A | [3884788, 985871, 266825, 84955, 27847, 8848, 2447, 0, 0, 0, 0, 0, 0, 0, 0] |
| 61-79-93 | F | [5270364, 1425027, 358503, 115000, 41288, 13649, 3480, 0, 0, 0, 0, 0, 0, 0, 0] |
| 61-79-93 | A | [5270364, 1378059, 358503, 111602, 38029, 14506, 4353, 0, 0, 0, 0, 0, 0, 0, 0] |
| 66-85-103 | F | [4819364, 1218378, 245573, 71279, 22777, 6174, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 66-85-103 | A | [4819364, 1029184, 245573, 71279, 21332, 5020, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 65-84-99 | F | [4074724, 1132879, 246560, 76489, 26819, 7768, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 65-84-99 | A | [4074724, 934816, 246560, 76489, 23942, 7586, 1316, 0, 0, 0, 0, 0, 0, 0, 0] |
| 66-67-87 | F | [7116144, 1952002, 547324, 180883, 65707, 19807, 5687, 0, 0, 0, 0, 0, 0, 0, 0] |
| 66-67-87 | A | [7116144, 1952002, 547324, 179777, 64602, 19212, 7367, 0, 0, 0, 0, 0, 0, 0, 0] |
| 58-62-72 | F | [3679006, 1038036, 315654, 111062, 36439, 10765, 1671, 0, 0, 0, 0, 0, 0, 0, 0] |
| 58-62-72 | A | [3679006, 1038036, 303634, 98230, 28856, 9277, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 65-81-103 | F | [4011977, 1069471, 233366, 68602, 22760, 5816, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 65-81-103 | A | [4011977, 917131, 233366, 68602, 20286, 5647, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 63-70-83 | F | [7015062, 1971862, 587293, 202941, 71943, 23032, 6795, 1994, 0, 0, 0, 0, 0, 0, 0] |
| 63-70-83 | A | [7015062, 1971862, 587293, 193985, 69868, 21655, 6963, 0, 0, 0, 0, 0, 0, 0, 0] |
| 45-71-84 | F | [3779358, 860662, 212810, 65776, 19967, 5433, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| 45-71-84 | A | [3779358, 860662, 212810, 60560, 17686, 4126, 0, 0, 0, 0, 0, 0, 0, 0, 0] |

## Adaptive orders actually selected

The fixed order is the single frozen sequence listed above. Adaptive uses each selected family once and stops at the first empty stage; no selected order contains a family outside the same 14.

| fiber | adaptive gap-pair order |
|---|---|
| 52-63-80 | (1,2) → (12,13) → (11,12) → (11,13) → (4,5) → (9,10) → (10,12) |
| 61-79-93 | (12,13) → (1,2) → (4,5) → (9,10) → (2,3) → (1,3) → (10,13) |
| 66-85-103 | (12,13) → (1,2) → (2,3) → (1,3) → (9,10) → (4,5) |
| 65-84-99 | (12,13) → (1,2) → (2,3) → (1,3) → (4,5) → (9,10) → (11,13) |
| 66-67-87 | (1,2) → (12,13) → (9,10) → (2,3) → (1,3) → (11,12) → (11,13) |
| 58-62-72 | (1,2) → (10,12) → (10,13) → (4,5) → (10,11) → (11,12) |
| 65-81-103 | (12,13) → (1,2) → (2,3) → (1,3) → (9,10) → (4,5) |
| 63-70-83 | (1,2) → (12,13) → (9,10) → (2,4) → (1,4) → (3,4) → (11,12) |
| 45-71-84 | (1,2) → (12,13) → (11,12) → (11,13) → (4,5) → (9,10) |

Every score vector, eligible remaining set, maximum, tie set, and selected pair is in `adaptive_choice_scores.csv`; `verify_results.py` checks all maxima and tie-breaks. On the valid control, after only OPT15 remains, all remaining scores are zero and the tie rule degenerates to the frozen order; this is a scoped diagnostic, not a new result on the nine-fiber decision.

## Positive and intentionally false control certificates

- **Valid OPT15:** D=151, central triple 62-76-100, ruler `(0,4,20,30,57,59,62,76,100,111,123,136,144,145,151)`. It occurs exactly once among 7,904,486 generated candidates. `close_instrumented` asserts its presence after every filter round in both arms; absence throws and stops with nonzero status. Both arms completed all 14 pairs and ended with OPT15 as the sole survivor. Fixed survivors match the archived control sequence exactly. Control totals: fixed/adaptive family scans 390/464, file sweeps 110/130.
- **Required intentional false certificate:** `false-control` changes only mark index 7 from 76 to 77. The altered ruler occurs 0 times among the 7,904,486 generated candidates. The run rejected it before closure, issued no certificate, and returned exit 66. Exact output is in `false_control.log`; `false_control.exitcode` contains 66. This is a rejection test, not evidence for the main table.
- The separately executed valid control and the control object in the full run have exactly equal parsed JSON traces, an additional determinism check.

## Independent m2 replay and m1 cross-review

The final comparator `crosscheck_m2.py` reads m2's independently written implementation and results but does not modify them. It requires every fixed/adaptive internal survivor round, family scan, physical file sweep, eligible adaptive score, selected score, and control-present trace to agree. `M2_CROSSCHECK.txt` records the passing comparison and the exact m2 source/result SHA-256 values.

The first m2 replay was **not** accepted: m1 found that it accumulated incidence over all rounds of a stage, producing 8,666,209 incidences for one pair among only 3,884,788 survivors. The correction resets incidence before each filter pass so that only the final survivor pass remains. Closure counts had been correct and selected orders happened to agree, but those preliminary results were not counted as score-level independent confirmation. The final pass recorded above is the one counted. m2 also independently observed the archived +1 field discrepancy and the same TIE arithmetic.

## Checks run, failures, and reproduction

- `python3 verify_results.py`: PASS; checks all archived cells, first-empty indices, 14-family membership and uniqueness, stage/round continuity, scan arithmetic, adaptive remaining sets, maxima, and frozen tie-breaking.
- Fresh unmodified original engine/driver on all nine: PASS, all 16 numeric cells per fiber equal the instrumented fixed result; wall 128.13 s.
- Instrumented full run: exit 0; wall 237.61 s; peak RSS reported by `/usr/bin/time` 4,112 KiB (disk-backed atoms; this excludes ordinary page cache).
- m1 first C++ build failed on two `void` JSON-stream chains; exact compiler output is `build.log`. The first verifier assertion omitted the initial window entry in its expected vector; exact traceback and cause are `verify_results_first_failure.log`. Neither failure changed a survivor result. See `DEVELOPMENT_FAILURES.md`.
- `REPRODUCE.sh` records the full rebuild/run/false-control/diff procedure and passes `bash -n`. Its substantive commands were executed separately as logged above; the wrapper itself was not rerun end-to-end merely to duplicate the same full computation.
- Final integrity: `sha256sum -c SHA256SUMS` covers the source, results, tables, report, controls, failure logs, and cross-review record. m2 artifacts are hash-identified in `M2_CROSSCHECK.txt`, not copied or rewritten by m1.

### Artifact guide

- `adaptive_results.json`: complete raw trace, both arms, control, per-round survivors, all scores.
- `adaptive_per_fiber.csv`: required compact fixed-vs-adaptive table with both full survivor vectors.
- `adaptive_scan_stages.csv`: per-stage and per-round cost accounting.
- `adaptive_choice_scores.csv`: adaptive selection/tie audit.
- `reference_fixed_audit.csv`, `original_fixed_crosscheck.csv`: archived-cell and unmodified-engine checks.
- `adaptive_order.cpp`, `verify_results.py`, `crosscheck_m2.py`, `make_report.py`, `REPRODUCE.sh`: executable sources.
- `VERIFICATION.txt`, `verification_summary.json`, `M2_CROSSCHECK.txt`: executable audit summaries.

NEEDS: The coordinator should independently re-verify the final m1 and corrected m2 artifacts, keeping the frozen TIE unless the owner clarifies a different pre-run decision convention.
FOR THE OWNER: Adaptive ordering ties on these nine fibers—two fewer-pair, two more-pair, five equal-pair—with all control and negative-certificate checks passing.
