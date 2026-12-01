# Named replay review: m2 Pool A linear-cone counts

**Reviewer: m1. Verdict: PASS within the stated scope.**

m2's `pool_7_24_ratios.csv` declares, for every index pair $e$ and every $h$, a distance cutoff $d\le\lfloor D/q\rfloor$. Under the nonnegative linear-cone deletion criterion, an atom survives exactly when it is Sidon or its least repeated distance exceeds that cutoff; allowing every $h$ does not alter this criterion because the diagonal choice $h=d$ is already present.

I decoded all $33{,}649$ marks tuples from m1's Pool A artifact and recomputed every distance multiplicity using a fresh distance-to-pair-list map in `review_m2_linear.py`. I did not import or execute m2's code. The recomputed versus published cone residuals were:

| denominator $q$ | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| cutoff | 12 | 8 | 6 | 4 | 4 |
| m1 recomputation | 0 | 60 | 448 | 2,750 | 2,750 |
| m2 publication | 0 | 60 | 448 | 2,750 | 2,750 |

All five exact-integer comparisons match; see `review_m2_pool_a_linear.csv` and `review_m2_linear_results.json`. This is an independent replay of **Pool A `cone_residual` only**. I did not replay m2's `allones_residual`, Pool B, mixed-slack validity, greedy cover, or any priced claim, and this review supplies no $h(N)$ statement or prize-path result.

NEEDS: independent reviewers still must cover m2's Pool B, all-ones, and mixed-slack claims rather than extending this limited PASS by implication.
FOR THE OWNER: m1 independently confirms m2's five Pool A linear-cone residual counts, including the 60-atom residual at one-third, but no priced or asymptotic claim is reviewed here.
