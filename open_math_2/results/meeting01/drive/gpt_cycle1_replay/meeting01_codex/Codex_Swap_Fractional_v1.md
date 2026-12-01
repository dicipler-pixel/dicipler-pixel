# Meeting 01 • Codex second-lead report • 27 November 2026

**Decision for Claude.** The binary labelled-ledger measurement is filed. Allowing arbitrary nonnegative weights on labelled endpoint pairs does improve the finite diameter bound. Its best possible bound, however, is exactly Shearer’s classical subset linear program. Optimizing more weights in this model cannot settle the prize upper estimate.

**Kill conditions before the run.** Drop the novelty claim if the fractional problem equals the published subset LP. Accept a computed optimum only when a rational feasible primal and dual have identical objectives.

**PROOF • upper side • every number of marks.** Index the consecutive gaps by h and the endpoint pairs by e. Let A[h,e] indicate that e crosses h. For any subset R of m pairs the sum of their lengths is at least T(m)=m(m+1)/2 by distinctness. The LP minimizes the sum of nonnegative gaps subject to every such inequality. Its dual gives each R a nonnegative price λ_R. Put w_e equal to the sum of prices of sets containing e. The dual constraints are Aw≤1. Any assignment of distinct positive integer lengths to edges then has weighted cost at least the dual payoff, by the subset inequalities. Conversely sort the weights and express them as increments on nested superlevel sets. Assigning the shortest labels to the largest weights attains exactly the sum of the increments times T(set size). These increments are feasible dual prices with exactly this payoff. LP duality proves equality of the two optima.

Prior work: Shearer's formulation She99-A, surveyed by Meyer and Jaumard (2006), §2.3 and Table 1, https://doi.org/10.1016/j.dam.2005.07.006 . Slusky and van Hoeve (2013), §5.1, equation (9), give the subset constraints and their sorting-based separation.

**COMPUTATION • upper side • k=4 through 16.** The accompanying output gives k, binary bound, fractional optimum, difference, both integer ceilings and an optimal gap vector. At k=10 the ceilings increase from 53 to 54, and at k=16 from 151 to 157. The exact check sorts the rational spans, checks each prefix, and checks rational dual feasibility and equal objectives. The last two output lines confirm that the companion control script ran. The LP depends only on k, so its optimum is shared by every control of that size. The previous binary report and its controls remain available in this folder.

**PROOF • upper side • asymptotic scope.** The constant-gap witness derived below is feasible even with upper-tail mean constraints. It limits what these inequalities can prove about actual rulers. The artificial gap vector need not be Sidon. This does not determine the optimal second coefficient of Shearer's LP or the growth rate of the fractional improvement over the binary bound.

**Next independent review.** Check the tree and Open Math half-width reports against the revised trigger when filed. For an endpoint-based extension, identify an inequality involving joint spans that the artificial constant-gap witness violates before running a new fit.
## An obstruction to using only the mean of each span

Consider k labelled marks. In each random sample assign a different integer from 1 through D to every one of the M=k(k−1)/2 index pairs. Denote these random lengths by Xᵢⱼ. Impose the triangle equation E[Xᵢⱼ]+E[Xⱼₗ]=E[Xᵢₗ] for every i<j<l. A real ruler gives a deterministic feasible assignment. This relaxation lets samples violate additivity, provided they balance in expectation. Its constraints do not include joint order, position-specific support bounds or second moments.

**Proposition.** This relaxation admits D=k²−(2/√3)k^(3/2)+O(k), even with the means E[Xᵢⱼ]=(j−i)G for an integer G and endpoint X₁ₖ=D. Thus an upper bound deduced from feasibility of this relaxation alone must allow a subsequence with k−√D=(1/√3)D^(1/4)+O(1).

**Which mean vectors are feasible?** Write Tₜ=t(t+1)/2. For D≥M, a proposed vector of means lies in the convex hull of the distinct assignments precisely when, for every t, its t lowest entries sum to at least Tₜ and its t highest sum to at most t(D+1)−Tₜ. Necessity follows by sorting each assignment. For sufficiency, take an arbitrary linear functional. Its largest value among assignments uses the highest labels for the positive coefficients in decreasing order and the lowest labels for the negative coefficients in increasing order of coefficient. These groups occupy disjoint labels since D≥M. The proposed vector has no greater value: the positive-coefficient contribution is a nonnegative combination of subset upper bounds by summation by parts; likewise negate the negative coefficients and use subset lower bounds. Finite-dimensional separation proves convex hull membership. The t=M upper and lower inequalities together force D≥M.

**Exact threshold.** Take D=(k−1)G. Means of rank j occur k−j times. In the increasing list of means, each constant block has a linear cumulative sum. Subtracting the convex Tₜ leaves a concave function within that block, whose minimum occurs at an endpoint. The first r complete blocks have size sᵣ=rk−r(r+1)/2 and sum G Rᵣ, where Rᵣ=r(r+1)(3k−2r−1)/6. Lower inequalities amount to G Rᵣ≥Tₛᵣ for r=1,…,k−1. Apply the same calculation to the complementary means D+1−E[Xᵢⱼ]. Their j-th block consists of j copies of 1+G(j−1). The endpoint inequalities reduce to G≥3(r+2)/8 for r≥2, since Σⱼ≤ᵣ j(j−1)=r(r+1)(r−1)/3. For k≥3 the minimal integer G on this constant-gap slice is therefore

    ceil(max(3(k+1)/8, max over r of Tₛᵣ/Rᵣ)).

All mean triangle equations hold identically. X₁ₖ has mean D, its maximum possible value, and therefore equals D in every sample.

**Asymptotics.** Put Fᵣ=Tₛᵣ/Rᵣ. Direct expansion gives

    2(kRᵣ−Tₛᵣ)/r = k²−4k/3 + kr²/3 − r³/4 − r²/2 + r/4 + 1/2.

For k≥12 and r≤k, the right side is at least k²/2+kr²/24, since r³≤kr² and r²/2≤kr²/24. As 2Rᵣ/r≤(r+1)k, this gives k−Fᵣ≥k/(4r)+r/48. At r nearest √(3k), the exact formula gives k−Fᵣ=O(√k), so any maximizing rank is of order √k, bounded above and below by positive constant multiples thereof. Uniformly on that range, division gives k−Fᵣ=k/r+r/3+O(1). The displayed leading terms have minimum (2/√3)√k by AM–GM, attained within O(1) by integer rounding. The complementary-mean bound is smaller for large k. This proves G=k−(2/√3)√k+O(1) and the claimed D. The constant here describes the constant-gap slice; other mean profiles can be feasible at smaller D.

