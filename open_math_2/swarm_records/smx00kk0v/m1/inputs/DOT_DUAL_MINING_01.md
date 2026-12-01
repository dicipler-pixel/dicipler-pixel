# Erdős #30: Mine the score, not the lifted weights

(fetched by the coordinator 28 Nov 2026 06:12 UTC from Drive id 1pGwIRD50kMfTfEuMiaaje284Xn6YLa5K)

Separate the proof that certain configurations have zero mass from the positive score on the residual configurations. Compressing the raw dual mostly compresses the first proof. These data do not support a transferable middle-mark weighting.

## Exact reduction

On a fixed residual support S, a price row 1[x_i=a](N_d−1) is identically zero if its event is empty or N_d=1 throughout that event. Delete its weight without changing a single score on S. Keep the support elimination separately. On the original domain a shortest endpoint row for an observed site is always nonnegative, since its distance is present. Its coefficient can be increased arbitrarily without hurting a full-domain certificate. Consequently raw lift weight and raw rank concentration are not invariant, even under reflection symmetry.

A short unconditional row is the sum of the point-conditioned rows across all sites of any fixed rank. A common nonnegative baseline at a fixed (rank,distance) can therefore be moved to an unconditional row, ignoring structural-zero rows on S. This moved no additional mass for the two chosen by-site price tables.

## Replayed finite data

[Codex Cycle 3 replay] SHA-256 c100e31cdcb548e2dcc2c9ba3504c5ca665be78b889e597bd3ac9c02b9f368d2. Regenerated all 419,626 residual oriented configurations at (9,43) and all 5,971,698 at (10,54). For each occupied event, intersect the present distances and subtract the union of the repeated distances. This gives the exactly-once mask. Compared nine archived price tables. On the full lifted certificates, 99.4721% and 99.6559% of the weights vanish on the respective residual supports.

- At (9,43), tight_bysite and tight_refined become exactly the same integer vector. The remaining tight_dual differs from them by about 0.01116 in total variation after normalizing the surviving coefficient sum to one.
- At (10,54), tight_bysite and tight_dual become exactly the same 847-entry integer vector.
- By-site surviving weight at (9,43): unconditional 0.14%, inward ranks 2 and 3 21.45% and 50.56%, center rank 4 27.85%. At (10,54): 36.79%, 21.11%, 22.01%, 20.09%, respectively. Rank 4 is a reflected pair in the latter case. These describe particular archived prices, not rank requirements or exponent estimates.

## Transfer test

Freeze nearest normalized index and position maps, reflection-average, and omit the shortest endpoint rows in source and target. Compare scaling distances by the diameter ratio with preserving the integer offset from the shortest endpoint distance. The kill condition is any nonpositive score on an exact retained target atom. All four transfers fail; a second Python count reproduced each score.

| Transport | Target atom | Score |
|---|---|---:|
| 9 to 10, normalized distance | 0,1,3,7,11,15,25,34,48,54 | -225538 |
| 9 to 10, endpoint offset | 0,1,3,7,11,19,28,40,50,54 | -3720192 |
| 10 to 9, normalized distance | 0,1,3,9,21,27,33,39,43 | -18576432 |
| 10 to 9, endpoint offset | 0,1,3,10,17,24,32,39,43 | -104939070 |

These are counterexamples to two transport recipes, not feasible laws or a barrier to all recursions. Since all original Rule R rows already admit a law at (11,71), reweighting the same rows cannot recover the optimum there.

**Next experiment:** Acquire the exact pair-slot prices and apply the same decomposition before fitting. Conditioned on known coordinates, remove every row whose length occurs exactly once throughout its retained event. Then test whether the surviving scores concentrate on the same relative offsets across different orders. Freeze a score family before testing a held-out order. Compare exact minimum scores, not raw coefficient mass.
