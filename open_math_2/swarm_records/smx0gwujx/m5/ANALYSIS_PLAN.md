# Front 2 analysis plan (written before measurements)

## Scope and decision rule

Question: does forward/backward asymmetry add diameter information to the full distance profile `R_d` and collision count `C_2`?

The literal question has an exact baseline, checked before any correlation:

* normalized rulers have `0` and `D` as marks, so `max {d : R_d > 0} = D`;
* every tested ruler is strong Sidon, hence `C_2 = 0`;
* either complete endpoint book reconstructs the ruler and hence `D`.

Therefore no statistical association can establish *additional* diameter information beyond the stated full baseline. I will report that exact conclusion independently of any numerical outcome. A surviving empirical association can only be relevant to a deliberately weaker/coarsened baseline or to describing near-extremal configurations.

## Exact predeclared statistics

For `A={0=x_0<...<x_(k-1)=D}`, set `S_q=sum a^q`, `U=k^2 S_3-3k S_1 S_2+2 S_1^3`, and `V_2=k S_2-S_1^2=sum_(a<b)(b-a)^2=sum_d R_d d^2`.

* signed `T_3=-6U`: orientation diagnostic only (reflection changes its sign);
* `eta=6|U|/D^3`: scale- and reflection-invariant cubic magnitude;
* `gamma2=U^2/V_2^3`: exact squared standardized skewness, scale/reflection invariant; its denominator is determined by `R_d`;
* `a=1-|A intersect (D-A)|/k`: scale/reflection-invariant endpoint-book mismatch;
* comparison `v=V_2/D^2`: scale/reflection-invariant second-moment feature determined by `R_d`.

The signed statistic will not be used as a near-extremality score on reflection-canonical data. Fractions and integer arithmetic are authoritative; decimal output is display only.

## Tests fixed before running

1. Regenerate the complete six-mark reflection-canonical strong-Sidon census for `D=15..40`; require exactly 329,108 tested configurations, 66,457 rulers, 66,426 distance multisets, and 31 ambiguous pairs. Verify the baseline and reflection laws on every row.
2. On that census compute exact Spearman correlations with `D`, and exact AUC for the predeclared near-extremal cells `D=17,18,19` versus `D>=20`, for `eta`, `gamma2`, `a`, and comparison `v`. Report the direction, not an absolute AUC dressed up as success. Also count structural separation of the 31 homometric pairs separately from diameter prediction.
3. Read all archived complete `b_census` cells at `k=6..14`; independently verify normalization, strong Sidon, file counts, and status completeness. For each `k`, correlate features with excess `D-D_opt(k)` and compute AUC for `D<=D_opt(k)+2` against later cells. Small/empty cells remain descriptive and are not pooled to manufacture significance.
4. Compute a full exact table for all 61 `RULERS_01` seeds plus the 11 verified optimal rulers `k=17..27`. Report per-family exact Spearman correlations with normalized diameter `D/k^2`, with no pooled cross-family correlation and no asymptotic claim. `R_d` recovery of `D` and `C_2=0` are checked row by row.
5. Split deterministic artifacts from interpretation. No threshold is optimized, no feature is selected after looking at outcomes, and no p-value is used to turn a finite descriptive census into a population claim.

## Interpretation rule

A positive result for the *literal* front is impossible once the baseline checks pass. A useful descriptive result would require a scale/reflection-invariant feature to show a consistent direction on both the six-mark and `b_census` near-extremal tests and not be explained by the `R_d`-derived comparison `v`. Otherwise record a null/mixed result. No `h(N)`, prize, priority, or asymptotic claim.

## Data-scope addendum forced by source metadata

The first run found that not every archived `k=13..14` `b_census` cell is complete: most are labelled `CATALOG`, with explicit visited-count cutoffs (`120000001` or `2000001`), rather than `COMPLETE`. The complete-cell comparison is therefore restricted to `k=6..12`; all `k=13,14` catalog cells are excluded as whole orders to avoid mixing complete near cells with capped later cells. This exclusion is driven only by provenance/completeness, before their feature outcomes were calculated. The supplied optimal seeds still cover `k=13,14`.

A second exact fact visible in the first census output is now checked as an assertion on every input: strong Sidon forces `|A intersect (D-A)|=2` for `k>=3`. Consequently the predeclared mismatch statistic `a=1-2/k` has zero within-k variance. Its null result is structural, not a failed fit.
