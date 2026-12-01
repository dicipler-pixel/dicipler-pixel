# Frozen acceptance protocol for the direct (11,70) pair-slot computation

Frozen after small-cell scorer/orbit validation and before any accepted (11,70) full-domain minimum. Status at freeze: restricted floating LP values and heuristic negative local separators were visible; no full exhaustive (11,70) scan had run.

1. **Object.** Ordered integer configurations `0=x_0<...<x_10=70`. The full count is C(69,9)=56,672,074,888. C(70,9)=65,033,528,560 is the full count at (11,71), not (11,70).
2. **Rows and scores.** With integer nonnegative prices, independently recompute each of the 55 differences and evaluate
   `sum_d u_d(R_d-1) + sum_{d<e} q_de(R_d+R_e-R_d R_e-1)`.
   Any optimized category or lookup identity must agree with this definition on the small-cell controls.
3. **Rounding.** Floating LP prices are search aids only. Fix scale Q=10^12 and Decimal ROUND_HALF_UP; all final replay scores are integers. A rounded price file is a candidate until replay succeeds.
4. **Reflection reduction.** R(A)=R(reflect A), hence every ordinary/pair score is identical on both orientations. At (11,70) there are F=C(34,4)=46,376 palindromic atoms and (N+F)/2=28,336,060,632 reflection classes. The outside-in DFS must return exactly this many representatives. Small-cell full and reflected scans must agree, including fixed-count boundaries at odd D.
5. **Kill and success conditions.** One exhaustive score <=0 rejects the candidate and its marks must be independently rescored. Success requires the expected complete class count and minimum integer score >=1. Heuristic local separation, a restricted LP optimum, and an early killed scan are not success.
6. **No fitted family.** No diameter-scaled, endpoint-offset, closed-form, or other k<=10 transport rule is used. Direct LP column generation at (11,70) followed by exact enumeration is a cell-specific finite computation; it is not offered as a frozen held-out pattern or as a feasible-law proof.
7. **Diameter scope.** A certificate at D=70 concerns that cell. By itself it does not establish the pair-slot minimum diameter 72; D=71 and the lower-cell dilation argument must be considered separately. The known 11-mark ruler at D=72 is only an upper witness unless the remaining cells are proved infeasible.
