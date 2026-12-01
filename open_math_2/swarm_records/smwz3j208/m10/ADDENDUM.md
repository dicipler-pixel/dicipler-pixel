# m10 addendum (round 2): corrected objective + deterministic exclusion radii

## BUG FIX (affects my earlier numbers)
My local-search cost was Σ_c C(cnt_c,2) over classes c = 1..V/2. For even V the class
V/2 is SELF-INVERSE: a pair {x, x+V/2} contributes two EQUAL ordered differences, so it
is a violation even when cnt_{V/2} = 1. The cost must be Σ_c C(cnt_c,2) + cnt_{V/2}.
This is the same defect m2 found in my SAT encoding (gensat.py), confirmed here in
tabu.c/tabu2.c as well. Consequence: my round-1 "cost 2" figures were computed without
that term and are not Sidon-costs (a config with one distance-V/2 pair scored 0). tabuF
(= tabu.c with the term added) is the corrected searcher. Corrected minima:
V=308 cost 2, V=311 cost 2, V=315 cost 2, V=316 cost 2, V=319 cost **1**
(one doubled class, i.e. exactly one collision). Explicit:
V=319: 0 5 13 36 54 65 96 118 149 182 188 189 193 204 229 263  (cost 1)

## NEW: complete exclusion radii (Hamming balls, exact)
Tool: ball.py. Model: 16 marks x_0<...<x_15 with x_0 = 0, all-different on
c_ij = min(d_ij, V-d_ij), the constraint c_ij != V/2 for even V, plus a cardinality
constraint Σ_i [x_i != h_i] ≤ R on the hint h (reified equalities). So the solver
searches the COMPLETE set of 16-mark Sidon sets (containing 0) at Hamming distance ≤ R
from h, where distance is measured on the sorted 16-tuples. INFEASIBLE from CP-SAT is a
complete refutation (no timeouts: the runs terminated well inside their limits).

V=319, h the cost-1 near-miss above:
  R=2 INFEASIBLE  2.1 s   6163 branches
  R=3 INFEASIBLE  2.7 s  15090 branches
  R=4 INFEASIBLE  4.0 s  15916 branches
  R=6 INFEASIBLE 25.6 s  61123 branches
  R=7 INFEASIBLE 203.3 s 262424 branches
  R=8 UNKNOWN    280.1 s   (limit hit, not a proof)
  R=9 UNKNOWN    300.0 s
V=316, h the cost-2 near-miss 0 5 20 41 44 76 129 148 196 198 210 221 261 299 308 315:
  R=6 INFEASIBLE 65.5 s 188229 branches; R=7 UNKNOWN 280.3 s.

## What this establishes / does not
PROOF (modulo trusting CP-SAT's INFEASIBLE verdicts, which are complete): no 16-mark
Sidon set in Z_319 with 0 ∈ S differs from the listed near-miss in ≤ 7 marks; none in
Z_316 within ≤ 6 marks. So the "last mile" is not a small-move phenomenon: a near-miss
with a SINGLE doubled class is isolated by a radius-8 gap, and the ball method itself
cliffs between R=7 (refuted in 203 s) and R=8 (unresolved in 280 s) — the neighbourhood
sizes outgrow the refutation power before any witness can appear. This replaces m2's
probabilistic per-move estimate (≈1.7e-6) by a deterministic radius, and it says that
solution-guided repair (CP-SAT hints + LNS at R≤7) cannot reach a witness from these
basins.
NOT established: existence or non-existence at any of the nine open moduli. No witness
was found at 308, 309, 310, 311, 312, 314, 315, 316, 319; tabuF minima are 1–2 there
(V=319: 1). No exhaustive UNSAT.
