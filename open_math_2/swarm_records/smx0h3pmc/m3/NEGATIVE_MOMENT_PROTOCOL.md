# Negative ruler moments: frozen protocol

Owner: m3, Front 3, swarm smx0h3pmc. Frozen before computing any distance-moment correlations. The Moment Ladder and VOTKP framework are the owner's prior work. No h(N), prize, asymptotic constant, or new optimality claim is in scope.

## Objects and exact arithmetic

For a Sidon ruler A with k marks, diameter D, and positive-distance multiplicities R_d, define S_r = sum_d R_d d^(-r), r=1,...,6, and K=S_0=k(k-1)/2. At full width every nonzero R_d is one. The fixed-width incidence convention is B_ij=1 iff i<j and a_j-a_i<w; Q=||BB^T-B^TB||_F^2. The census uses w=14=isqrt(6^3), matching the independently supplied Q census. The unweighted count is K=15 throughout that census, so no association can be explained by variation in K.

For D<=60 and each r, compute Z_r=L_r*S_r as a Python integer, where L_r=lcm(d^r:1<=d<=60). Convert to binary64 only after all exact integers are formed, solely for correlation/regression routines. Recompute Q,Q_diag,Q_off from raw marks with integer bitsets and compare every supplied census column. Also check selected rows by literal dense matrices and Fraction sums. Seed-ruler moments are exact Fractions.

## Frozen discoveries and controls

1. On all 66,457 reflection-normalized six-mark Sidon rulers, 15<=D<=40, compute Spearman rho(D,S_r) and Pearson corr(D,S_r), r=1,...,6. Report both signs and magnitudes; a negative association is not relabelled as a shortness proof.
2. Compute rank-partial correlations rho(D,S_r | m), rho(D,S_r | m,Q), and rho(D,S_r | m,Q_diag,Q_off), where m=sum B. For reference compute rho(D,Q | m). Rank all variables with average ties, then residualize by ordinary least squares including an intercept. These are descriptive ensemble statistics, not population probability claims.
3. To test whether an association is merely the explicit D^(-r) summand, repeat test 2 for S_r^*=S_r-D^(-r), the leave-diameter-out moment. This is a sensitivity control, not a variable usable in a diameter predictor.
4. Measure unique (D,m,Q) cells and whether S_1 or S_2 varies within them. Report the number of rulers and cells with within-cell variation. This directly tests information not present in the triple, without claiming independence from every other statistic.
5. Evaluate the exact universal counting certificate implied solely by K distinct distances in [1,D]: S_r >= L_r(D)=sum_{j=0}^{K-1}(D-j)^(-r). For each row define B_r=min{b>=K: L_r(b)<=S_r}; then D>=B_r. Compare B_r with the unweighted bound D>=K and with actual D. This is a one-rung counting bound, not a Q-based or asymptotic bound.
6. Compute exact S_1,S_2 for all supplied RULERS_01.txt seeds, verify their Sidon property and Q from scratch at each ruler's floor-natural width, and tabulate the planted/optimal/construction rows separately. Their small, heterogeneous ensemble is not used to select a correlation rule.

## Fresh replication

Enumerate from scratch every reflection-normalized six-mark Sidon ruler with 41<=D<=50. This range was absent from the discovery census. Use a separate raw-combination loop, verify all 15 positive differences, and repeat frozen tests 1--5 at the same w=14. Replication means same sign and a reported effect size for every rung and every control; it does not mean retuning widths, rungs, or formulas.

## Exact mechanism check

For a fixed prefix a_0<...<a_{k-2} and an endpoint t, once all endpoint distances are >=w, B(w),m,Q,Q_diag,Q_off are constant in t. On the cofinite set of t giving a Sidon ruler, D=t-a_0 and S_r(t)=C_r+sum_i(t-a_i)^(-r) is strictly decreasing in real t. Emit explicit verified integer examples and exact S_1,S_2 values. This tests only what these fixed-width statistics encode along that family, not a universal diameter formula or a near-extremal classifier.
