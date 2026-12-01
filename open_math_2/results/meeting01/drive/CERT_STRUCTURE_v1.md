# Structure of the mark-conditioned certificates (tree worker, v1, 28 Nov 2026)

**Inputs.** The ball worker's certificates cert_k*_D*_cond.json and their model (slot_lp.py, reused unchanged by import):
- **Configurations:** mixtures over every integer ruler 0 < x1 < … < D.
- **Row (i, a, d):** E[1{x_i = a}(R_d − 1)] ≤ 0, where R_d counts the pairs at length d.
- Row (0, 0, d) is the unconditioned budget.

**Kill condition (written before the run):** no rule, defined for general k, reproduces infeasibility at both (7, 24) and (8, 33).

## 2. Which row family is needed (COMPUTATION, exact column generation, integer-checked certificates)

| family (unconditioned rows always kept) | (6, 16) | (7, 24) | (8, 33) |
|---|---|---|---|
| marks next to the ends, i ∈ {1, k−2} | — | feasible | feasible |
| i ∈ {2, k−3} only | — | feasible | feasible |
| middle mark(s) only | — | feasible | feasible |
| all interior marks, d ≤ k | — | feasible | feasible |
| all interior marks, d ≤ ⌊D/2⌋ | — | **infeasible** (187 rows) | **infeasible** (506 rows) |
| i ∈ [2, k−3] (every mark except the two next to the ends) | — | **infeasible** (191 rows) | **infeasible** (606 rows) |
| **rule R: i ∈ [2, k−3] and d ≤ ⌊D/2⌋** | **infeasible**, s* = 0.0354 | **infeasible**, s* = 0.0039 | **infeasible**, s* = 0.0007 |

- "Infeasible" means certified: the integer certificate scores at least 1 on every configuration (33,649 at k = 7, 906,192 at k = 8).
- Every infeasible cell is at D = optimum − 1, so rule R alone reproduces the true optimum at k = 6, 7 and 8.

**Rule R, stated for general k:** condition the length budgets on the position of every mark except the first two and last two, and only for lengths up to half the diameter.

**Warning.** The margin s* collapses fast: 0.035, 0.0039, 0.0007 at k = 6, 7, 8, a factor of 5 to 9 per step. Rule R may stop closing the gap at k = 9 or 10.

**Not done.** k = 9 at D = 43: exact pricing needs all C(42,7) = 26,978,328 configurations per round (about 3 GB), did not fit that session. This is the test that decides whether rule R survives the collapsing margin; it needs chunked pricing.
