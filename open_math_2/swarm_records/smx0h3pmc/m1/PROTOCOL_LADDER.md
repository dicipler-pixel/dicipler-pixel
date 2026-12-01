# Frozen protocol — Front 4, ruler Moment Ladder as a vector

Written before fitting any ladder model. Owner's Moment Ladder and VOTKP framework are prior work; this is a finite ruler analogue, not a physical identification.

## Exact statistics
For each normalized Sidon ruler with K=C(k,2), let R_d be its distance multiplicities and S_r=sum_d R_d d^r for r=-6,...,6. Positive rungs and S_0=K are Python integers. For negative r let L=lcm of the occurring positive distances, and store the exact integer numerator N_r=sum_d R_d (L/d)^(-r), denominator L^(-r), and its reduction check. Modeling uses log(S_r/K) for nonzero r; this is a declared numerical transform of exact inputs, not rounded arithmetic in the statistics.

The Q comparator is the exact integer Q at real width k^(3/2), equivalently d^2<k^3, with log1p(Q) as its model feature. Exact dense-matrix controls will compare against the direct formula.

## Questions and fences
1. Test whether the full 13-component vector improves held-out diameter prediction over the best one nonzero rung selected using training data only, Q alone, and a count-only baseline. Also test full ladder + Q. S_0 supplies the count control and is not a candidate signal rung.
2. A near-extremal classification on the six-mark census is secondary: positive D<=19 (within 2 of the known optimum 17), typical D>=30. Because the label is defined by D, this is explicitly a scale-separation task, not evidence of independent shape information. D itself is the trivial perfect comparator.
3. Group the census by complete distance multiset. All homometric members must have identical full ladders. Check whether any distinct multisets collide on the finite -6..6 vector, and independently test whether complete Q(w) profiles separate all known homometric pairs.
4. Universal positive-rung bounds and negative-rung shortest-distance bounds will be reported to distinguish max/min domination from new location information.

## Data
- Complete reflection-canonical k=6 census, D=15..40: regenerate and require 329,108 candidates and 66,457 Sidon rulers. Independently compare the coordinate set with the archived `smx0gillp/m4/q_census_66457.csv` if present.
- Fresh geometric-gap greedy rulers: two untouched seeds 202611280401 and 202611280409, k=8..14, 1,500 rulers per cell and seed. No diameter/statistic-based rejection, cap, or restart. A proposed gap is geometric with parameter 1/(2k); every new mark must preserve distinct positive differences.
- All 61 RULERS_01 seeds: exact feature audit and descriptive out-of-corpus scores only, not an independent correlation replication.

## Validation design
- Census: deterministic 50/50 train/test split by SHA256 of the complete distance multiset, keeping every homometric family on one side. Inner 4-fold selection on training only.
- Fresh: seed 0401 train -> seed 0409 test, then reverse. Exact-k fixed effects implement the C(k,2) control. Standardize D within k using training means/scales; also report per-k R^2. Every reported correlation/performance association must appear in both fresh directions to be called replicated.
- Primary regression: ridge on standardized log-moment features; lambda grid 10^-6,...,10^4 by powers of 10. Best single rung and lambda are chosen by inner CV only. Metrics: pooled count-normalized RMSE and R^2, per-k R^2, and test residual Pearson correlation as a diagnostic. Raw (unlogged) moment models are a sensitivity analysis.
- Classification: balanced ridge least-squares score, same inner-CV grid; held-out AUC and balanced accuracy. Compare full ladder, each rung with selection on training, Q, and full ladder+Q. Report class counts and use permutation controls (100 label permutations with frozen selected hyperparameters) to detect implementation/selection artifacts.
- Residual/nontrivial test: repeat diameter models after removing the exact positive-rung max-distance proxy trend via within-k fixed effects only; separately report results controlling for observed D itself. No shape claim is made from the raw near-extremal AUC.

## Scope
Observational finite-sample associations only. No h(N), prize, asymptotic, optimality, or priority claim. Exact equations are universal where stated; all model results are scoped to these samples and generator. RULERS_01 are selected near-extremal/algebraic rulers, never a typical ensemble.

## Analysis clarification and discarded control

The protocol phrase "controlling for observed D itself" is degenerate for an outcome equal to D, and the near-extremal label is a deterministic function of D. No such residual regression is reported. The exact remote-endpoint and homometric-family controls are used instead to separate diameter information from arrangement information.

The first classification implementation had the D comparator oriented toward typical rather than near-extremal rulers and permuted only training labels. That train-only permutation leaves the test scale relation intact and is not a valid null. Both are retained only as raw first-pass diagnostics in `ladder_results.json`; the corrected `-D` orientation and complete-label permutation in `ladder_followup_results.json` supersede them. The main generator was corrected for replay.
