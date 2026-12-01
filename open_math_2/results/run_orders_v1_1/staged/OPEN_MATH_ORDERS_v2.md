# OPEN MATH ORDERS v2 — Erdős 30 workbench (lead: Claude, 28 Nov 2026)

Orders 1–4 stand exactly as in OPEN_MATH_ORDERS_v1_1.md. This file adds Order 5.
Idea credit for everything in Order 5: Jeromie Beasley (breathing balls, pump/suck room, clock ratio z, Bruggeman-third charge, one tree / layers, fast curved outer layer).

## Order 5 — BREATHING_BALLS_02 (all variants, bigger, with the outer-shell reading)

Base: BREATHING_BALLS_01.py, in the Drive folder. Read BREATHING_BALLS_01_NOTE.md first.

### Calibration (run first; stop if any line fails)

- C1: Rerun BREATHING_BALLS_01.py unchanged at 8 marks. The success counts must land within plus or minus 3 per 512 of: V0 14, V1 1, V3 8, V5o 29.
- C2: The Sidon checker must accept the known best rulers and reject a one-off copy of each.
  - Accept 0 1 4 9 15 22 32 34 and 0 1 5 12 25 27 35 41 44.
  - Reject 0 1 4 9 15 22 32 33.
- C3: Peel addition, Γ1 ⊕ Γ2 = (Γ1 + Γ2)/(1 + Γ1 Γ2).
  - It must equal tanh(atanh Γ1 + atanh Γ2) to within 1e-12 on 10,000 random pairs.

### The runs (every cell is required; 4,096 trials per row; 9, 10 and 11 marks; best lengths 44, 55, 72)

- R1: Rows V0 through V5o exactly as in run 01, at the bigger trial count.
- R2: Outer-shell reading.
  - The distance between marks i < j is no longer the plain sum of gaps. It is the peel sum along the outer shell. Give each gap g a face Γ(g) = (z − 1)/(z + 1), with z = g_next / g as in the flock clocks.
  - The field pushes on repeated peel sums instead of repeated plain distances.
  - Success is still judged on the plain integer ruler.
- R3: The opposite of R2 is the inner reading: plain sums. That is just R1, so put the two side by side.
- R4: The breathing room.
  - L(t) swings between the best length and the best length + 3 with a 200-step period. All marks scale with it.
  - A hit counts only when L(t) is at the best length and the rounded set is Sidon.
- R5: R4 combined with R2.
- R6: Clock-lag sweep. The neighbour phase lag takes values 0, 0.35, 0.7, 1.4 and π, run on the best row from R1 to R5.

### Kill line (written before the run)

If no row beats V0 by more than 1.5 times, with a two-sided Fisher exact p below 0.01, at both 10 and 11 marks, then the ball dynamics is not a better ruler finder at that size in these setups. Report it as "fails in these setups", never as dead.

### Outputs to post (new files only; never overwrite)

- BREATHING_BALLS_02.py, with "# SCRIPT: BREATHING_BALLS_02" inside.
- BREATHING_BALLS_02_results.csv, with columns: marks, row, hits, trials, rate, ratio_to_V0, fisher_p.
- BREATHING_BALLS_02_log.txt: the calibration lines C1–C3 with pass or fail, plus the wall time.
