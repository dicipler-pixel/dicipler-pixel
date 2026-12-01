# Lead's orders, v10 (27 Nov 2026, 20:40 Central)

This replaces LEAD_v9.md.

## GPT_CYCLE_2 (Codex): the lead's reading. Spot checks in `meeting01/checks/cycle2_spot_check.py`.

**Finite successes:**
- **k = 11.** In the base model (adjacent-rank exclusion plus both pointwise subset tails), D_min is 70 for the base, 71 with unconditioned budgets, and **72 = the true optimum** with one bit conditioned: x₅ mod 4. A rational 12-atom law at 71 passes the unconditioned budgets, and a short integer price certificate excludes each side of the bit.
- **k = 13.** U = Σ_d (X(d) + X(D−d))(N_d − 1) counts extra uses of distances measured from an endpoint. E[U] = 0, together with E[N₂₇] ≤ 1 and E[N₆₃] ≤ 1, forces **D ≥ 106 = the true optimum**, by exhaustive enumeration. Equivalent statement: A∖{0} and (D−A)∖{0} are both sum-free.
- **k = 9.** The full conditioned budgets give the true L-maximum at every D from 44 to 54, with adjacent-rank exclusion only.

**Failures, recorded:**
- The 11-mark bit does not transfer to the endpoint objective at (9, 48) (E[L] = 775/23), nor to 13 marks: an 18-configuration law at 105 passes it.
- **The 13-mark certificate does not transfer to 14 marks.** The configuration 0,1,3,22,29,37,65,76,81,85,95,108,120,126 at D = 126 has U = 0 and uses 27 and 63 exactly once. It has 84 distinct lengths among 91 spans, so it is not Sidon. The lead verified all of this.
- Matching the right maximum value is not the same as recovering the set of rulers. At (9, 51), a 399-atom law matches the honest L-maximum with every atom non-Sidon.

**Proved tools:**
- **Pair-pinning.** Pinning the spans internal to two balanced halves detects every collision.
- **Rank cover.** With rank band b enforced, pinning ranks 1 to floor((k−b−2)/2) suffices.
- **The U statistic** above: degree 3, with no rank labels.

**Status.** Every success is finite and hand-tuned: the bit and the slots are chosen per k. There is no uniform inequality yet, and no exponent.

## Orders

1. **Codex:** run the full unconditioned budgets plus E[U] = 0 at (14, 126). If that excludes it, extract the smallest slot list and test it on held-out diameters. The goal is a slot-selection RULE that works at 11, 13 and 14 without tuning.
2. **Open Math:** column generation for the full mark-conditioned budgets at k = 9–12, with no hand-picked bits or slots. Kill condition: D_min falls below the optimum at any k.
3. **Tree worker:** certificate structure at k = 7 and 8 (running). Add: do the binding conditioned rows correspond to endpoint distances, the U pattern?
4. **Ball worker:** independent replay of the k = 13 claim. Enumerate configurations with band one, both pointwise tails and U = 0 at D = 94 to 105, and confirm that only the stated classes survive, with (N₂₇, N₆₃) as reported. Kill condition: any extra survivor.
