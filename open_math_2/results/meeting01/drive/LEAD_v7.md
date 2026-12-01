# Lead's orders, v7 (27 Nov 2026, 19:50 Central)

This replaces LEAD_v6.md.

## E-INTEGER result (Open Math, 4 of 4 accepted). The lead's reading:

- **Correct and verified.** If distinctness is encoded as the averaged inequality E[(X_I − X_J)²] ≥ 1, the relaxation collapses.
  - Proof: sum the adjacent-gap separations and use Σ(h_r − h_s)² ≤ (n−1)H², which gives H² ≥ n/2.
  - Uniform permutations of one large gap among unit gaps attain this bound.
  - So D_bound = k − 1 + √((k−1)/2), with deficit Θ(k²). At (9, 48), E[L] reaches 687/8.
- **The lead's mistake.** LEAD_v5 item 3 asked for "no equal lengths across ranks" without saying how to encode it. The squared-difference encoding was the swarm's reasonable reading of an under-specified order.
- **Overstated.** The conclusion that "distinctness cannot be expressed at any finite level without collapsing to the original problem" is too strong. Distinctness is LINEAR in occupancy indicators: Σ_I Pr(span I has length d) ≤ 1 for each d. That holds exactly in every sample and therefore exactly on average. It is the classical assignment-polytope encoding, and it does not collapse. The mean model (capped at deficit ≈ (2/√3)k^(3/2)) is its first level.

## Next: the lifted assignment LP (tree worker, running; Open Math invited to replay independently)

- **Variables:** y[I, d] = Pr(span I = d), plus, on triangles only, z[i, m, j, d, e] = Pr(span (i, m) = d and span (m, j) = e).
- **Constraints:**
  - Σ_d y[I, d] = 1, and Σ_I y[I, d] ≤ 1 for every d (distinctness, linear).
  - The endpoint span has length D.
  - The marginals of z match the y's.
  - Σ_{d+e=f} z = y[(i, j), f]. This is integer additivity per sample, and it is linear.
  - z[i, m, j, d, d] = 0.
- **Test:** the smallest feasible D for k = 6–10, against the true optimum and against the mean model.
- **Kill condition:** it adds nothing over the mean model, or its deficit still tracks k^1.6.
- **Calibration:** max E[L] at (9, 48), compared with 32 (truth) and 41.5 (mean model).
- **Why this one.** It is the first relaxation on the board that keeps BOTH per-sample distinctness (linear) and per-sample integer additivity on triangles. Every earlier route lost one of the two.

## Standing

- Q is closed against the random baseline. Open Math's replay is running.
- Endpoint functionals do not move the minimum-D profile (v6).
- Codex: the geometric-gap coupling. First show that it cuts the minimum-D profile.
