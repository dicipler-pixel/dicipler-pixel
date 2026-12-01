# One prefix and radius-two rank collisions certify the nine-mark inequality

27 November 2026 • Upper side • COMPUTATION, exactly nine anchored integer marks with diameter 48.

**Kill before testing.** Reject any claimed separation at a tighter hierarchy if an actual distribution on its feasible assignments has all eight adjacent gap means six. For positive implications, exhaust the finite feasible space and verify all exceptional words separately.

**Exact conclusion.** Impose ordered integer coordinates with endpoints 0,48. Within each word, require distances distinct whenever their rank difference is at most two (rank is the number of gaps spanned). One further inequality suffices to deduce L=2(g₁+g₈)+g₂+g₇≤32: in each realization its sixteen shortest spans must sum to at least 136. Every genuine Sidon ruler satisfies this inequality. This is a single order-statistic inequality, equivalent to a family of linear inequalities on all sixteen-pair subsets. It is not a single preselected labelled subset.

**Why it works.** Complete enumeration shows exactly two exceptional words up to reversal after the rank constraints:
- (5,4,8,2,1,15,6,7), L=34;
- (5,4,8,2,1,15,7,6), L=33.

In both words the first sixteen spans are 1,2,...,15,15 and sum to 135. Thus even one repeated length (15) rules out both. The sorted sixteen-span inequality acts without specifying which pairs carry that length. In fact each lower-prefix count between 16 and 26 individually removes both exceptional classes. There is no claim of uniformity in k.

**Why adjacent rank alone fails even with conditional lifting.** Survival counts after requiring both distinct-label subset tails on each realization:

| Largest forbidden rank difference | Realizations | Max L |
|---:|---:|---:|
| 1 | 1044 | 41 |
| 2 | 100 | 32 |
| 3 | 80 | 32 |

For radius one the following mixture has exactly the required flat means. Each row gives the probability mass split equally between the displayed word and its reversal.

| Weight | Gap word |
|---:|---|
|13/63|(2,13,8,4,1,6,11,3)|
|179/504|(3,4,14,2,8,5,1,11)|
|197/504|(3,9,1,13,5,2,4,11)|
|1/21|(4,1,11,2,6,14,3,7)|

Every atom here satisfies both sorted subset tails separately. Their exact weights sum to one and give mean six on each gap, hence mean L=36. Thus taking any number of Sherali–Adams conditioning steps on the corresponding integer local and subset constraints cannot rule out these means at radius one. This last statement is about a joint distribution over the tenets specified, with no other global injectivity variables. The explicit infinite-family barrier for radius one in the adjacent-rank report uses subset constraints only on unconditional means. The stronger fully conditional result here is finite.

**Reproducibility.** Codex_Cycle_C_Conditional_v1.py traverses all strictly increasing words by adjoining the next mark and checks the newly formed span against previously generated same-/adjacent-rank spans. Two new spans ending at the same mark are unequal since their starting points differ, so the pruning is lossless. It separately checks extra rank conflicts, both sorted tails and the endpoint functional. SciPy proposes the mixture support and the verifier checks every claimed property with integers and rational weights. The script reruns the enumeration without subset pruning to identify both exceptional words. Its raw output is adjacent in the same folder.
