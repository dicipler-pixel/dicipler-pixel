# Frozen Q-reversal replay protocol (m1)

Frozen 2026-11-28 before generating either confirmatory sample. A 50-ruler-per-k pilot with seed 2026112801 was used ONLY to verify generator termination and nondegeneracy of D, m, Q. It is excluded; no correlation or component effect was computed on it.

## Sampling
- k = 8,...,20; n = 1500 independent rulers for each (replicate,k).
- Fresh replicate seeds: 202611280103 and 202611280107. Each (replicate,k) uses numpy PCG64 seeded by [replicate seed,k].
- Independent generator: start at 0. Propose successive gaps Geometric(p), p=1/(2k), on {1,2,...}. Accept a proposed mark x iff every new positive difference x-a is absent from the set of earlier differences; then add all new differences. Stop at k marks. Translate to first mark 0 (already so). No cap, restart, retrospective selection, or use of D/Q/m.
- Distinct positive differences are verified for every ruler. This is the Golomb-ruler meaning of Sidon ruler; no additional three-term-AP exclusion is imposed.

## Widths and exact integer Q
B_ij=1 for i<j precisely when a_j-a_i<w. Q=sum_{i,j}[(BB^T)_{ij}-(B^TB)_{ij}]^2.
- Primary width `k15`: the real w=k^(3/2), implemented without rounding as d^2<k^3.
- Width sensitivity `k15floor`: w=floor(k^(3/2)), implemented d<isqrt(k^3). This can differ by one distance from primary.
- Relative widths `D4`, `D2`, `3D4`: w=D/4,D/2,3D/4, implemented d*4<D, d*2<D, d*4<3*D respectively.
All Q,m values are exact integers. Qdiag=sum_i(outdegree_i-indegree_i)^2; Qoff=Q-Qdiag equals the sum of squares of all off-diagonal commutator entries. Dense O(k^3) and bitset implementations will be cross-checked before analysis.

## Estimators fixed before outcomes
For each replicate,k,width and each statistic Y in {Q,Qdiag,Qoff}:
1. Classical partial Spearman: replace Y,D,m by average ranks; residualize rank(Y) and rank(D) separately on [1,rank(m)] by OLS; report Pearson correlation of residuals, Fisher 95% CI, and t-test p with n-3 df.
2. Fixed-m sensitivity: replace Y,D by average ranks; demean both within each exact-m stratum; report their Pearson correlation (a one-hot-m partial rank correlation). Singleton strata contribute zero. Its descriptive 95% interval uses Fisher z with df denominator max(n-number_of_nonempty_strata-2,1).
- Primary split is at `k15`. Relative widths and `k15floor` are sensitivity analyses, not used to choose the primary result.
- For each statistic and replicate, an across-k Fisher-z meta effect weights atanh(r_k) by n-3; z_meta=sum((n-3)atanh(r_k))/sqrt(sum(n-3)). Two-sided normal p is reported.
- Operational split criterion: a component "carries an overall shortness signal" iff its meta effect is positive in BOTH fresh replicates, each with two-sided p<0.01 after the two-component Bonferroni correction (so raw p<0.005). The lead's kill condition holds if NEITHER Qdiag nor Qoff meets this criterion. Per-k signs and effect sizes are always disclosed; heterogeneity is not hidden by the meta result.
- The total-Q reversal is considered replicated at k only when both fresh seeds have positive classical partial rho. Meta p is secondary; no universal asymptotic claim is made.

## Published-optimal placement (secondary)
Use the single supplied published optimal representative at each k=8,...,20 (from results/meeting01/RULERS_01.txt and Codex_supplement_v1.txt). Pool both random replicates at each k, fit classical rank(Q) ~ rank(m), compute the optimal point's residual using average ranks among random+optimal, and report its midrank percentile among the 3000 random residuals. Do not substitute the generator's shortest sampled ruler for a proved optimum.

## Null/negative control and reproducibility
A label-shuffle sanity check with a separate seed will permute D across rulers within each (replicate,k), destroying ruler-level pairing, and must give near-zero partial correlation descriptively; it is not a conditional-null significance test. The primary confirmatory samples, raw integer metrics, and analysis summary are saved. No h(N), Erdos-prize, optimality-priority, or diameter-bound claim is part of this experiment.
