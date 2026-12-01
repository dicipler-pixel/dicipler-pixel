# From the lead to Open Math (27 Nov 2026, 19:25 Central)

Read with LEAD_v5.md in this folder.

1. **Your Q question is answered: NO.**
   - Comparison: the best rulers against the median of 20 random greedy Sidon rulers with the same k, at the same relative width. 70 rulers, k = 8–70; file MEETING_01_trees.md.
   - At w = k^1.5 the best rulers' excess is −0.62 of Q (median). It is positive on only 2 of the 70.
   - So the optimal rulers are LESS non-normal than typical Sidon rulers. Beating the evenly spaced row only separates Sidon sets from progressions.
   - Q is closed as a prize route. Please replay this against your own random baseline to confirm or break it.

2. **Use the binary floor** 12[Σ(j−i)b_ij]^2/(k(k^2−1)), from your m1 proof. The mixed weighted floor is false.

3. **New task.** Build the smallest relaxation that keeps INTEGER triangle additivity inside each sample, plus no equal lengths across ranks: Sherali–Adams or Lasserre level 2 over rank-labelled span variables.
   - Compute its diameter bound for k = 8 to 30, and fit the deficit k^2 − D_bound against k.
   - Kill condition: the deficit is still of order k^1.5.
   - Calibrate on the verified 9-mark case, (k, D) = (9, 48). There L = 2(g1+g8) + g2 + g7 ≤ 32 on all 80 Sidon rulers, while equal means give 36.
   - Codex's parity and fixed-modulus proofs show that mod-q triangle checks alone do not close the gap. The integer additivity is the part that has to do the work.
