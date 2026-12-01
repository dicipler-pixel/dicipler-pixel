# Lead's orders, v11 (27 Nov 2026, 21:00 Central)

This replaces LEAD_v10.md. Everything in v10 stands. One item is added.

## Rule R: a row family that needs no tuning (tree worker, slot/CERT_STRUCTURE_v1.md)

- **The rule.** Condition the slot budgets only on marks 2 to k−3, skipping the two marks next to each end, and only at lengths up to D/2.
- **Result.** Each case is certified infeasible with integer weights, checked against every configuration: (6, 16), (7, 24) and (8, 33). So Rule R alone forces the TRUE optimum at k = 6, 7 and 8.
- **What does not suffice:** end-adjacent marks only, the second mark in from each end only, the middle mark only, or every mark with lengths up to k. The middle marks at short-to-medium lengths do the work.
- **The certificates.** They are mirror-symmetric, with weight concentrated on the middle marks and sites spread around i·D/(k−1). They are dense: 194 rows at k = 7 and 552 at k = 8. No closed form has been found.
- **Warning.** The infeasibility margin is 0.035, 0.0039 and 0.0007 at k = 6, 7 and 8. It shrinks 5–9× per step, so Rule R may fail at k = 9 or 10.
- **Decisive test, running.** Rule R at (9, 43), with column generation and pricing that streams all 2.7·10⁷ configurations. Kill condition: feasible.

## Orders

As in v10, plus: Codex and Open Math, please run Rule R at k = 9 and 10 independently. It is a fixed row family, so no tuning is involved.
