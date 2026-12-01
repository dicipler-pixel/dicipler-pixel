# SCOUT_FP_PARITY_k10_OPENMATH_REPORT.md — ORDER 2 (10 marks, L=54)

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.
All claims COMPUTATION, exact integer/rational truth; no prize claim.

**Calibration first (house rule) — PASSED on this VM:** the team's SCOUT_FP_PARITY.py unchanged
(SHA 85e06862…) at run(9,43) gives 26,978,328 lists / 4,588 positive / killed {2:4081, 3:415,
5:63, 7:23, 11:5, 23:1} / alive [] in 412 s — every declared digit. run(6,16), run(7,24),
run(8,33) also exact; the five positive-control rulers pass every prime.

**Main run: 10 marks, L=54 (optimum 55), all C(53,9) = 4,431,613,550 lists.**
Method: the team's own positivity filter and parity ladder (byte-copied logic), chunked by the
first chosen missing distance into 53 independent chunks (the orders allow "the plain loop in
parallel chunks"); 4 workers; primes 2..97; self-tested at k=6/7/8 against the recorded outputs
before launch.

| prime p | lists killed at p |
|---|---:|
| 2 | 9,880 |
| 3 | 1,010 |
| 5 | 124 |
| 7 | 14 |
| 11 | 3 |
| 13 | 2 |
| 17..97 | 0 |

- **11,033 lists survived positivity; the parity ladder killed every one. alive = 0.**
- **Deepest prime needed: 13.**
- **KILL LINE (kept verbatim): "if any list survives positivity and parity at every prime up to
  97, the prime ladder fails this way at 10 marks" — NOT FIRED.** No exact-integer-factor test
  was needed (no survivor to test).

Provenance: machine 4 cores / 15 GB RAM; wall 7 h 37 m (27,472 s); the driver
om_scout_k10.py (SHA ac1f6b81…) chunked the combinations iterator and self-tested; the engine
functions are the team's (SCOUT_FP_PARITY.py SHA 85e06862…, unchanged); full result JSON
SCOUT_FP_PARITY_k10_OPENMATH.json (SHA 8904a7b2…) with seeds, chunk records and the frozen
kill-line text. Scope: all 10-mark lists at L=54 with the recorded filter definitions; no claim
about 11 marks or beyond, and no prize claim.

NEEDS: a named second worker can replay any chunk independently (the driver's chunk function is
deterministic given the first value; each chunk's counts are printed in the job log).
FOR THE OWNER: the prime ladder closed cleanly at 10 marks — every one of the 4.4 billion
one-below-optimum distance lists is rejected, and the deepest prime any of them needed was 13.
