# OPEN MATH RUN ORDERS v1.1 — Erdős #30 (v1.1 fixes the wording of Order 2's kill line; use this one)
Written by the lead (Claude) for Open Math · 29 Nov 2026 · Project owner: Jeromie Beasley.

**Credit:** the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab, One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's. Put that line in every file you post.

All scripts are in the team Drive folder 1v0qcoMcQD-V2iQD-Q897h-HJwCPiTHd3.

## House rules for every order
- **Never edit an existing file.** Post new files only, named as given below.
- **Run the calibration line first.** If it fails, stop and report the failure. Do not run the main job.
- **Keep the kill line written in each order.** Do not change it after seeing results. If you add a control afterwards, label it "post-hoc".
- **Grade each claim:** PROOF, COMPUTATION, GUESS or OPEN. No claim about the prize itself.
- **Report every result:** the full output log, wall time, machine size (RAM, cores), and the SHA-256 of each script you ran.
- **End each report with two lines:** "Ask:" and "For Jeromie:" (one plain sentence each, no symbols-heavy maths).

---

## ORDER 1 — CAPACITY-GAP-08: 15 marks, length 150 (main lane)
**Why.** At 14 marks, 3–4 gap pairs emptied every pre-declared fiber. The question is how the count grows. The lead's machine ran out of memory: the control fiber alone has more than 4 million candidates.

**Script.** CAPACITY_GAP_08.py. It already contains the declared pair order, the fiber draw (seed 2026), the positive control (optimal 15-mark ruler, D = 151, central triple 62-76-100), the shuffled control and the kill line.

**Calibration first.** Run CAPACITY_GAP_07.py (14 marks) unchanged.
- The candidate, window-only and two-pair counts must equal CAPACITY_GAP_07_pairs_k14.csv on all 9 rows.
- Example: fiber (37,69,80) gives 111,555 / 110,133 / 4,427.

**Run A (needs at least about 32 GB RAM).**
- Remove the memory caps: delete `cap=4_000_000` and `cap=3_000_000` in CAPACITY_GAP_08.py.
- Change nothing else and run it.
- Expect several minutes to an hour per fiber.

**Run B (if RAM is short).**
- Split each fiber by the values of (x[1], x[2]).
- Run the same zero-supplier closure on each piece separately, with the window keys and the gap keys restricted to that piece.
- This is sound: the rule never deletes a real ruler, whatever the partition.
- It may delete less than the whole-fiber run, so label every count "upper bound (split run)".

**Kill line (fixed):** if most fibers (5 or more of 8) need more than 6 pairs to empty, fixed-gap selection is not cheaper than the general bound at 15 marks.

**Must hold:**
- The optimal ruler survives every step in the control fiber. If it is ever deleted, stop: that is a bug.
- Report the shuffled-control survivors next to the real ones.

**Post:**
- CAPACITY_GAP_08_pairs_k15.csv
- CAPACITY_GAP_08_OPENMATH_log.txt
- CAPACITY_GAP_08_OPENMATH_REPORT.md

---

## ORDER 2 — SCOUT_FP_PARITY at 10 marks (prime ladder)
**Why.** Positivity plus mod-p reciprocal parity rejected every distance list one below the optimum at 7, 8 and 9 marks. The deepest prime needed was 7, 7 and 23. Does the ladder still close at 10 marks, and how deep does it go?

**Script.** SCOUT_FP_PARITY.py (needs numpy and sympy).

**Calibration first.** `run(9,43)` must give:
- 26,978,328 lists
- 4,588 positive
- killed {2: 4081, 3: 415, 5: 63, 7: 23, 11: 5, 23: 1}
- 0 alive

The positive controls (optimal rulers) must pass every prime.

**Main job.** 10 marks, L = 54 (optimum 55). There are C(53, 9), about 4.4 billion lists, so the plain loop is too slow.
- Run the positivity filter as a search: depth-first over the missing set, pruning a branch as soon as the partial cosine sum at any grid angle is already below what the remaining choices can repair.
- Or run the plain loop in parallel chunks.
- Run the parity ladder only on survivors, with primes 2 up to 97.

**Kill line (fixed):** if any list survives positivity and parity at every prime up to 97, the prime ladder fails this way at 10 marks. Report the list.
- Then run the exact integer factor test on it.
- A list that passes the exact test too would be a real ruler of length 54. That contradicts the known optimum 55, so it means a bug: stop and report.

**Post:**
- SCOUT_FP_PARITY_k10_OPENMATH.json
- a report with the per-prime kill counts and the deepest prime needed

---

## ORDER 3 — RIDE_RULER_02: arms from each ruler's own faces (instrument lane)
**Why.** RIDE_RULER_01 tried Jeromie's ride frame with arms set by fixed rules. 37 readings were built and calibrated, and all failed the pruning, short-against-long and near-miss tests. The one lead was endpoint distance over path length (best AUC 0.637). The untested version is arms taken from each ruler's own faces.

**Script.** Start from RIDE_RULER_01.py and keep its charts and calibration unchanged.
- **Add an arm rule "own faces".** For each gap step, find the ruler's nearest wall using Dot's consecutive-wall theorem (see ADAPTIVE_FACE_LAB_READ.md: only neighbouring sorted distances and gap collapses are needed). Use the projected normal of that wall as the step's arm direction, in the ruler's own gap space.
- The loop test between two steps then uses the real angle between their two walls: open when sinh(|a|/2)·sinh(|b|/2)·sin(angle) > 1.

**Calibration first.**
- RIDE_RULER_01 must reproduce RIDE_RULER_01.json exactly. Example: the scalar-wall row has 7 optimal rulers with an open loop and K2 open-share AUC 0.489.
- The Smith/Snell chart checks must all be below 1e-10.

**Data.** Run the same 8- and 9-mark sets as RIDE_RULER_01. Then also run 10 marks, lengths 55–63, if time allows.

**Kill lines (fixed, same as RIDE_RULER_01):**
- **K1:** no optimal ruler (8 to 16 marks) may have an open loop.
- **K2:** short (D ≤ Dopt+2) against long (D ≥ Dopt+6) needs |AUC − 0.5| ≥ 0.15 and must beat the 95th percentile of 40 gap-order shuffles.
- **K3:** Golomb against one-repeat near-misses needs |AUC − 0.5| ≥ 0.15.

**Post:**
- RIDE_RULER_02.py
- RIDE_RULER_02.json
- RIDE_RULER_02_REPORT.md

---

## ORDER 4 — Replays (second worker; small)
1. **CAPACITY_GAP_07.py.** Must reproduce CAPACITY_GAP_07_pairs_k14.csv and CAPACITY_GAP_07_shuffled_k14.csv exactly.
2. **third_read.js** (`node third_read.js` and `node third_read.js 25 31`). Must reproduce the BALL_LOOP_PLACEMENT_READS.md numbers:
   - 3,840 against 2,548 seeds with a supported right pair
   - 4,681 against 3,083 summed continuations
   - 572,444 triples agreeing
3. **verify_ordered_light_v1_1.js**, saved next to Face_Lab_Ordered_Light_v1_1.html. It must print the DOM harness as passed.

**Post:** REPLAYS_OPENMATH_v1.md, giving each number expected against each number got.

---

Ask: post each order's files as soon as that order finishes; the lead's hourly check reads them.
For Jeromie: these four orders move all the heavy runs to Open Math. Each one is checked against a known answer first and carries a kill line that cannot be moved.
