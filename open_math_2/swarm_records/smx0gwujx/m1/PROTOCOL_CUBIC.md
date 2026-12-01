# Frozen protocol: the missed cubic record

Written before calculating any value of `tr(C^3)` or its triangle part.

## Lyric and mathematical object

The unassigned Verse-6 device is “one cubic record … / A triangle carries that third order; its cycle brings another view. / The phase can change the individual roots while the quadratic balance still holds true.” For the width-w short-edge incidence matrix B, set C=BB^T-B^TB, Q=tr(C^2), H=tr(C^3), and H_triangle=6*sum_{i<j<l} C_ij*C_jl*C_li. The last term includes only distinct matrix indices; these are short-edge graph triangles, not three-term arithmetic progressions of marks.

Reflection reverses B to J B^T J, hence sends C to -J C J. Therefore Q is reflection-invariant and H,H_triangle reverse sign. The signed traces will be used only to verify this identity and to diagnose orientation. Association tests use |H| and |H_triangle|.

## Data and exact width

* Primary: every one of the 66,457 reflection-canonical six-mark Sidon rulers, regenerated independently from all 329,108 canonical candidates with D=15..40 and checked against `smx0gillp/m4/q_census_66457.csv` for row membership only. The primary real width w=k^(3/2) is evaluated by d^2<k^3, with no floating threshold. At k=6 this includes distance 14 and differs from the archived floor-width Q columns; all m,Q,H values will therefore be recomputed from marks.
* Sensitivity: floor width d<isqrt(k^3), reproducing the archived census Q convention.
* Certified/near-extremal panel: all 61 rows of `results/meeting01/RULERS_01.txt`, each rechecked as a distinct-positive-difference ruler. Family-specific correlations (optimal, Singer, Bose, Ruzsa) are descriptive and secondary; the three separate cyclic cuts are tabulated but not presented as a family correlation.

All matrix entries, traces and group accumulators use integers or Fraction. Average ranks are stored as twice-rank integers. Decimal correlations are renderings of exact rational correlation squares/covariances, not floating fitted models.

## Frozen checks

1. Verify C=C^T, tr(C)=0, Q=sum(C_ij^2), and the exact decomposition H=H_triangle+sum_i C_ii^3+3*sum_{i!=j}C_ii*C_ij^2 on every row.
2. On every census row and seed, verify reflection leaves D,m,Q,|H|,|H_triangle| fixed and negates H,H_triangle.
3. Census primary: the within-exact-(m,Q)-stratum correlation of global average ranks of D and |H|. Center both ranks inside each stratum; singleton strata contribute zero. Secondary: the same statistic for |H_triangle|, and exact linear partial rank correlations controlling rank(m),rank(Q).
4. Homometric fence: group census rows by the complete sorted positive-distance multiset. Report groups with more than one configuration; exhibit any same-multiset, same-Q pair with unequal |H| or |H_triangle|. Such a witness establishes non-redundancy with R_d and Q, not a diameter inequality. C_2=0 throughout the honest Sidon census and is not a useful control variable.
5. Certified seeds: print exact D,m,Q,H,H_triangle. Separately within optimal, Singer, Bose and Ruzsa rows, compute descriptive partial rank correlations of D with |H| and |H_triangle|, controlling rank(k),rank(m),rank(Q). No pooled iid claim, optimal percentile, exponent fit, or multiple-testing significance claim.
6. Independent verifier: use literal matrix multiplication and a separate rank/stratum implementation; regenerate the complete census, check every primary output, and independently check the reported homometric witness coordinates.

Kill condition for “new diameter signal”: no same-Q homometric variation AND no nonzero census within-(m,Q) association. A nonzero result is still observational only. No diameter bound, h(N), asymptotic, prize, or priority claim is in scope.
