# What exact residue gluing can enforce

Fix m and ε>0. For large k put G=ceil(k−(2/√3−ε)√k), D=(k−1)G. There exist mark residues ρ_i in Z/m and a joint law of distinct labels X_ij in {1,…,D} such that

- X_ij ≡ ρ_j−ρ_i mod m in every realization.
- E X_ij = (j−i)G for every labelled interval.

Thus all cycles glue mod m at once and every triangle is additive in expectation, even conditional on the common residue data. Multiple fixed moduli may be combined using their lcm. Signed integer carry discrepancies can remain. Nonnegative carry discrepancies would force all triangle equalities since their expected value is zero.

## Discrepancy of residue counts

Set ρ_1=0, ρ_k=D mod m, and choose the interior residues independently uniformly. Fix a residue c. Its edge indicators have mean 1/m except for the pinned endpoint edge. Indicators on two distinct edges are pairwise independent except possibly the matching of edge pairs (1,i),(i,k). This follows by conditioning on their common random endpoint, or by using two independent uniform coordinates for a path of length two. The only case where conditioning removes the last random input on both edges is the fixed-endpoint pair just named. The variance of the sum over any block of n ordered edges is therefore ≤ 2n.

Order edges by increasing rank, breaking ties arbitrarily. For the first 2^h edges (pad with zero centered terms if needed), each centered partial sum is a sum of at most h+1 dyadic blocks. Cauchy gives a bound for its squared maximum by (h+1) times the sum of the squares of all dyadic block sums. The expected bound is ≤2(h+1)^2 2^h. Markov and a union bound over O(log k) shells, m residues, and both rank orders give a choice with discrepancy at most O_m(√n log³k) for every prefix of n edges. The pinned edge contributes at most 1 to the discrepancy from n/m.

## Conditional allocation

In class c the allowed labels are c' + m h, where c' is the smallest positive representative, and h≥0 while the label is ≤D. A mean vector is in the convex hull of distinct assignments from these labels iff the sums of the lowest q and highest q entries satisfy the corresponding bounds from sorting q distinct labels. This follows by scaling to consecutive integers and decomposing an arbitrary supporting linear functional into increasing-subset lower and upper inequalities. For repeated means it suffices to test each whole block: within a block the constraint slack as a function of q is concave. At the last block the two bounds also imply enough available labels for all class members.

For the first r ranks write M=Σ_{j≤r}(k−j), R=Σ_{j≤r}j(k−j). In one class their count is C=M/m+O_m(√M log³ k); their rank sum is R/m+O_m(r√M log³ k) by summation by parts. The lower bound on the sum of labels is m C(C−1)/2+c'C. Since M≍kr, R≍kr² and G=O(k), its required spacing differs from F_r=M(M+1)/(2R) by O_m(√(k/r)log³ k), uniformly in r. Here the error ratio in the denominator is O_m(log³k/√(kr)), which tends uniformly to zero. The constant-rank-slice computation in the handoff gives max F_r=k−(2/√3)√k+O(1), and k−F_r≥k/(4r) for k≥12. For r≥log⁸ k the perturbation is o(√k). Below this threshold the k/(4r) margin dominates both the perturbation and the proposed O(√k) reduction in G.

For the top ranks use complementary values D+1−X. The complementary mean at reversed index j is 1+Gj, with j+1 edges for j=0,…,k−2. The sole j=0 edge has complementary residue 1 and its mean is the permitted minimum. When 1≤j≤k/(2m), the number of all edges up through that block is ≤(j+1)(j+2)/2. The largest of that many smallest available labels in any class is ≤m(j+1)(j+2)/2≤1+Gj for sufficiently large k (the ratio of the quadratic to j is maximal at an end of this range). Thus each sorted entry satisfies its own lower bound there. For j≥k/(2m), counts and summed ranks up through block j have respective orders k² and k³, with discrepancies O_m(k log³k) and O_m(k² log³k). The required slope differs from the class-free reverse threshold 3(j+3)/8 by O_m(log³k), below G. Upper constraints follow. Finally take the product of classwise laws. Labels are distinct across different residue classes by construction.

Source of the class-free estimates: the constant-gap calculation in Open_Math_Interval_Team_Handoff.md. This proof treats m fixed before k tends to infinity. The finite checker modglue.py works solely with exact integer inequalities.
