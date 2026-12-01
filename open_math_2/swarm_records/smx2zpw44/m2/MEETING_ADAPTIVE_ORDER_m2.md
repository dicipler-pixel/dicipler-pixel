# MEETING_ADAPTIVE_ORDER_m2.md

## Independent replayer verdict — **TIE** (COMPUTATION)

This is a search-efficiency result for only the nine declared 15-mark, $D=150$ fibers. It is not a bound, optimality claim, or instrument-validity claim. Credit for the gap-conditioned rows, moving cut, Face Lab, One Tree, One Ball, and Sidon Reciprocal Atlas is Jeromie Beasley's.

Using actual added gap-pair families, adaptive is better on **2**, worse on **2**, and unchanged on **5**. Thus neither frozen threshold (at least 5 of 9) is reached. Requiring no extra scans gives qualified better/worse counts **2/2**; requiring literally equal numerical scan totals gives **0/0**. Both readings give **TIE**.

## Implementation and semantics

I wrote `replay.cpp` independently, without importing m1. All counts and distance masks are exact integers (`unsigned __int128` for the masks); no floating point is used. The implementation uses in-memory bit masks and a supplier table rather than m1's representation.

Mark indices are zero-based. For candidate $a$, $M_a$ and $R_a$ are its missing and repeated distances through $\lfloor D/2\rfloor$. For active event $e=(i,j)$, partition candidates by $k=x_j-x_i$. A candidate survives iff for every active event its repeated bits lie in the union of missing masks supplied by candidates with the same key. Unsupported candidates are deleted simultaneously, then the process repeats to a fixed point.

The 14 gap pairs, in frozen tie/order precedence, are:

`1-2, 12-13, 2-3, 11-12, 1-3, 11-13, 3-4, 10-11, 2-4, 10-12, 4-5, 9-10, 1-4, 10-13`.

For each unused pair, the adaptive score is the number of surviving candidates whose repeat mask contains that pair's distance. Every candidate contributes at most one to a given pair. Scores come only from the previous stage's final filter scan, the maximum is chosen among unused pairs, and ties go to the earliest frozen pair. There is no lookahead in either frozen arm. Both arms independently apply the common window families to the same generated set and have identical window traces.

**Scan unit:** one active event family per fixed-point round. A stage with $s$ added gap pairs and $r$ rounds costs $r(s+2)$ family scans. The supplier and filter traversals are also recorded as two physical file sweeps per round. Adaptive scoring adds no traversal. `replay.json` and `control.json` preserve every internal round, choice score, survivor count, and cumulative scan total.

## Main table

“Actual pairs” counts added gap-pair families until the first zero. $\Delta=\mathrm{fixed}-\mathrm{adaptive}$, so positive favors adaptive.

| fiber | fixed actual | archived field | adaptive actual | $\Delta$ | fixed scans | adaptive scans | outcome |
|---|---:|---:|---:|---:|---:|---:|---|
| 52-63-80 | 6 | 7 | 7 | -1 | 315 | 361 | adaptive more |
| 61-79-93 | 7 | 8 | 7 | 0 | 298 | 331 | equal pairs |
| 66-85-103 | 6 | 7 | 6 | 0 | 222 | 259 | equal pairs |
| 65-84-99 | 6 | 7 | 7 | -1 | 302 | 364 | adaptive more |
| 66-67-87 | 7 | 8 | 7 | 0 | 356 | 386 | equal pairs |
| 58-62-72 | 7 | 8 | 6 | 1 | 446 | 277 | adaptive fewer |
| 65-81-103 | 6 | 7 | 6 | 0 | 262 | 259 | equal pairs |
| 63-70-83 | 8 | 9 | 7 | 1 | 379 | 375 | adaptive fewer |
| 45-71-84 | 6 | 7 | 6 | 0 | 206 | 212 | equal pairs |

Scans increase on 6 fibers and decrease on 3; none is numerically equal across arms. The pair improvements on 58-62-72 and 63-70-83 also reduce scans ($446\to277$ and $379\to375$).

### Archived pair-count discrepancy (binding disclosure)

Every fixed survivor cell matches `results/run_orders_v1_1/GAP_08_SKIPPED_DRAWS_OPENMATH.csv`. However, its `pairs_to_empty` field is uniformly one greater than the first-zero gap-pair index: actual **6,7,6,6,7,7,6,8,6** versus archived **7,8,7,7,8,8,7,9,7**. For example, 52-63-80 reaches zero at `after_6_pairs`, while its field says 7. `reference_fixed_audit_m2.csv` checks all nine offsets. Adding one to BOTH arms preserves all deltas and the verdict; the table does not silently apply that offset only to the fixed arm.

## Per-fiber orders, survivor sequences, and stage scans

The first survivor/scan entry is the window stage; each later entry adds the displayed pair. Sequences stop at the first empty stage. The CSV pads unused survivor cells with zeros and additionally contains per-stage rounds and cumulative scans.

### 52-63-80

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13`
- fixed survivors: `3884788;985871;266825;92557;31024;8819;0`
- fixed stage family scans: `6;21;24;35;36;49;144` (total 315); rounds: `3;7;6;7;6;7;18`
- **adaptive order:** `1-2,12-13,11-12,11-13,4-5,9-10,10-12`
- adaptive survivors: `3884788;985871;266825;84955;27847;8848;2447;0`
- adaptive stage family scans: `6;21;24;35;36;91;112;36` (total 361); rounds: `3;7;6;7;6;13;14;4`

### 61-79-93

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13,3-4`
- fixed survivors: `5270364;1425027;358503;115000;41288;13649;3480;0`
- fixed stage family scans: `4;12;24;30;36;49;80;63` (total 298); rounds: `2;4;6;6;6;7;10;7`
- **adaptive order:** `12-13,1-2,4-5,9-10,2-3,1-3,10-13`
- adaptive survivors: `5270364;1378059;358503;111602;38029;14506;4353;0`
- adaptive stage family scans: `4;12;24;30;36;56;88;81` (total 331); rounds: `2;4;6;6;6;8;11;9`

### 66-85-103

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13`
- fixed survivors: `4819364;1218378;245573;71279;22777;6174;0`
- fixed stage family scans: `6;15;24;30;36;63;48` (total 222); rounds: `3;5;6;6;6;9;6`
- **adaptive order:** `12-13,1-2,2-3,1-3,9-10,4-5`
- adaptive survivors: `4819364;1029184;245573;71279;21332;5020;0`
- adaptive stage family scans: `6;30;24;30;36;77;56` (total 259); rounds: `3;10;6;6;6;11;7`

### 65-84-99

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13`
- fixed survivors: `4074724;1132879;246560;76489;26819;7768;0`
- fixed stage family scans: `6;24;20;30;42;84;96` (total 302); rounds: `3;8;5;6;7;12;12`
- **adaptive order:** `12-13,1-2,2-3,1-3,4-5,9-10,11-13`
- adaptive survivors: `4074724;934816;246560;76489;23942;7586;1316;0`
- adaptive stage family scans: `6;15;16;30;42;84;144;27` (total 364); rounds: `3;5;4;6;7;12;18;3`

### 66-67-87

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13,3-4`
- fixed survivors: `7116144;1952002;547324;180883;65707;19807;5687;0`
- fixed stage family scans: `6;12;24;30;36;49;64;135` (total 356); rounds: `3;4;6;6;6;7;8;15`
- **adaptive order:** `1-2,12-13,9-10,2-3,1-3,11-12,11-13`
- adaptive survivors: `7116144;1952002;547324;179777;64602;19212;7367;0`
- adaptive stage family scans: `6;12;24;20;42;56;64;162` (total 386); rounds: `3;4;6;4;7;8;8;18`

### 58-62-72

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13,3-4`
- fixed survivors: `3679006;1038036;315654;111062;36439;10765;1671;0`
- fixed stage family scans: `8;15;24;35;42;63;232;27` (total 446); rounds: `4;5;6;7;7;9;29;3`
- **adaptive order:** `1-2,10-12,10-13,4-5,10-11,11-12`
- adaptive survivors: `3679006;1038036;303634;98230;28856;9277;0`
- adaptive stage family scans: `8;15;20;30;36;56;112` (total 277); rounds: `4;5;5;6;6;8;14`

### 65-81-103

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13`
- fixed survivors: `4011977;1069471;233366;68602;22760;5816;0`
- fixed stage family scans: `6;15;16;30;48;91;56` (total 262); rounds: `3;5;4;6;8;13;7`
- **adaptive order:** `12-13,1-2,2-3,1-3,9-10,4-5`
- adaptive survivors: `4011977;917131;233366;68602;20286;5647;0`
- adaptive stage family scans: `6;15;20;30;36;56;96` (total 259); rounds: `3;5;5;6;6;8;12`

### 63-70-83

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13,3-4,10-11`
- fixed survivors: `7015062;1971862;587293;202941;71943;23032;6795;1994;0`
- fixed stage family scans: `8;15;24;30;42;42;88;90;40` (total 379); rounds: `4;5;6;6;7;6;11;10;4`
- **adaptive order:** `1-2,12-13,9-10,2-4,1-4,3-4,11-12`
- adaptive survivors: `7015062;1971862;587293;193985;69868;21655;6963;0`
- adaptive stage family scans: `8;15;24;30;30;42;64;162` (total 375); rounds: `4;5;6;6;5;6;8;18`

### 45-71-84

- **fixed order:** `1-2,12-13,2-3,11-12,1-3,11-13`
- fixed survivors: `3779358;860662;212810;65776;19967;5433;0`
- fixed stage family scans: `6;15;16;30;42;49;48` (total 206); rounds: `3;5;4;6;7;7;6`
- **adaptive order:** `1-2,12-13,11-12,11-13,4-5,9-10`
- adaptive survivors: `3779358;860662;212810;60560;17686;4126;0`
- adaptive stage family scans: `6;15;16;35;30;70;40` (total 212); rounds: `3;5;4;7;5;10;5`

Machine-readable equivalents are in `adaptive_per_fiber_m2.csv` (both arms, orders, survivor/round/scan/cumulative-scan sequences) and `replay.json` (all internal rounds and adaptive scores).

## OPT15 control and intentional false certificate

OPT15 is necessarily a **separate** $D=151$, center 62-76-100 fiber; its pinned center and diameter are absent from the nine declared $D=150$ fibers. Both arms run all 14 gap pairs here and preserve it at every one of their internal rounds, ending with exactly one survivor. Initial/window counts are 7,904,486 / 7,821,129. Fixed/adaptive scan totals are 390/464; family-scan and physical-sweep accounting agrees independently with m1.

- Fixed survivors: `7821129;1994089;482750;146501;49977;14529;3868;1;1;1;1;1;1;1;1`
- Adaptive survivors: `7821129;1986115;482750;139014;44037;15596;4028;1;1;1;1;1;1;1;1`

The intentional negative run `./replay control altered` changes zero-based mark 13 from 145 to 146. It is rejected with exit code 4 at generation because the altered ruler is absent from all 7,904,486 candidates: `CONTROL_REJECT: altered/requested ruler absent at generation`. No closure certificate is issued. `false_certificate.json`, `control_altered.exitcode`, and `control_altered.stderr` preserve this negative control; its deliberately truncated JSON is quarantined under `failures/`.

## Named cross-review of m1

**m2 independently replays and accepts m1's computed data.** The exact comparison covers the nine fibers plus OPT15: 118 nine-fiber arm stages + 28 control arm stages = 146 pair-stage cells, 987 internal fixed-point rounds, and 1,022 adaptive score cells, together with orders, pair counts, family scans, and physical sweeps. All agree exactly. The comparison is data-level only; no m1 implementation module is imported. See `cross_review_m1.json` and `verify_replay.log`.

The final m1 report, SHA-256 `6f10cea4f3ebe565b3bfb40f808f645e7a9c14a498ea668a676160787acc0c4e`, was also reviewed and accepted with no technical blocker; `CROSS_REVIEW_M1.md` records that review and a non-blocking board-only stage-count wording note.

## POST-HOC adversarial weighting finding (not an arm input)

After seeing the frozen results, I ran a separate one-step lookahead audit at 52-63-80, stage 6. The nominated pair $(9,10)$ has incidence 5,312 and leaves 2,447 survivors after 112 family scans. Lower-scoring $(1,3)$ has incidence 4,951 but leaves only 2,256 after 120 family scans. Incidence is therefore not a literal marginal-deletion score. This is a scoped greedy-weighting quirk, not a counterexample to the frozen result: the alternative costs more scans, neither one-step alternative alone establishes a better complete order, and the lookahead was never fed to either arm. At stages 3–5 of the same post-hoc audit the nominated pair did minimize immediate survivors, so no broader monotone claim is made. See `posthoc_52_63_80_stage6.json` and `posthoc_audit.cpp`.

## Preserved development failures

1. First build: `std::vector<Fiber>::emplace_back(151,{62,76,100},...)` had no matching constructor because the braced `std::array` argument was not deduced. An explicit `std::array<int,3>{62,76,100}` fixed it.
2. First control execution: exit 139 (segmentation fault) during generation. I had omitted the engine's `d>H` guard, incorrectly updating counts for distances above $\lfloor D/2\rfloor$ and allowing out-of-bounds array writes. Restoring that exact guard fixed generation; all final stages were then reproduced.
3. First full cross-review: my incidence totals had accumulated over every fixed-point round rather than only the last filter pass. This was observably invalid (a control score of 36,388 with only 4,028 survivors). Adding `out.incidence.fill(0)` before every filter pass fixed it. The bad outputs remain as `failures/replay_accumulated_scores.json` and `failures/control_accumulated_scores.json`; the complete corrected rerun gives the reported exact m1 match.
4. Post-hoc utility build: `-Werror=misleading-indentation` rejected `if(!first)...; first=false;` on one line. Splitting the statements rebuilt cleanly.
5. First verifier run: `KeyError: fibers` came from using the already selected control object `c["fibers"]`; changing this to `control["fibers"]` fixed it. A warnings-as-errors check also exposed an unclosed raw CSV handle, now covered by `with RAW.open(...)`. The final `verify_replay.py` run passes all checks with empty stderr.

6. Report generation initially emitted `SyntaxWarning: invalid escape sequence \D` for the LaTeX `Delta`/`mathrm` string, then a `ResourceWarning` for an unclosed CSV handle. A raw literal and a `with ... open(...)` block fixed both; `python3 -Werror make_report.py` now passes with empty stderr.

## Decision-line arithmetic and reproducibility

- Better/fix-to-adaptive pairs: 58-62-72 $7\to6$, 63-70-83 $8\to7$: **2**.
- Worse: 52-63-80 $6\to7$, 65-84-99 $6\to7$: **2**.
- Equal: the other **5**.
- With no-more-scan/no-fewer-scan qualifications: better **2**, worse **2**, hence TIE.
- With literal numerical scan equality: better **0**, worse **0**, hence TIE.

Build/run: `g++ -O3 -std=c++17 -Wall -Wextra -Werror replay.cpp -o replay && ./replay && ./replay control`. Verify: `python3 verify_replay.py`. The main measured run took about 2.5 minutes in this VM; source, logs, JSON, CSV, and SHA256SUMS accompany this report.

NEEDS: Coordinator acceptance of this named independent replay and clarification of the scan-equality wording, which does not affect the TIE verdict.
FOR THE OWNER: The frozen adaptive order ties the fixed order on the nine declared fibers, with two improvements, two regressions, and five unchanged pair counts.
