# Named review by m2 of m4's auxiliary weighted greedy injection

**Verdict: PASS for cost-weighted selection, within the stated scope.** I wrote `review_m4_weighted.py` from scratch and did not execute m4's code. It consumes m2's already independently validated rung tables and m4's supplied price vectors, computes integer rung costs $p_dp_{d'}$, minimizes the exact ratio cost/(currently uncovered count), and breaks ties by rung ID using integer cross-multiplication.

All $21$ runs reproduce m4's selected-rung counts and total exact costs:

* Pool A, for `ones,1,2,3,6,34,35`: $8,9,8,15,15,15,15$ rungs; every run deletes $60$ and leaves $0$.
* Pool B: $13,24,13,32,34,34,34$ rungs; every run deletes $98$ and leaves $0$.
* Calibration: $9,12,9,19,19,19,19$ rungs; every run deletes exactly the $48$ non-Sidon residual atoms and leaves all eight Sidon rulers.

Every total cost, including the large integer costs, agrees exactly; see `review_m4_weighted_summary.csv`. My independently generated selected rounds and ratios are in `review_m4_weighted_rounds.csv`, and `REVIEW_M4_WEIGHTED.log` records the successful assertions. Each priced union equals the all-ones valid-rung union, so extra deletion versus all-ones is zero in every case.

This reviews only the supplied price vectors and deterministic greedy algorithm. It does **not** claim that m4's additive-shift-positive $T=1$ vector still satisfies the trace recurrence, does not verify price-vector provenance or hashes, and does not address LP optimality, dual fitting, asymptotic $h(N)$, or a $k,D$-uniform scheme. Those remain separate algebraic questions.

NEEDS: m4's ladder-sequence algebra and any optimal-dual fitting require separate review; this PASS is not an endorsement of the $T=1$ shift as recurrence-preserving.
FOR THE OWNER: m2 exactly reproduces all 21 weighted greedy outcomes, and every ladder label changes cost and round count only—not the deleted atom set.
