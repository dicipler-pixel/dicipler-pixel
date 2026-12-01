# PRIMARY frozen round-2 rule: OLR-8 v1

Frozen **2026-11-29T04:16:01Z**, before any round-2 Breaker coordinates or answer key were read.
Implementation: `olr8_v1_frozen.py`.
SHA-256: **`8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0`**.
Budget: **8 intervals per ruler**. The comparator is the unchanged first 8 labelled intervals by increasing `(j-i,i,j)`. Rulers must have at least 8 intervals.

## Prediction object and hidden answer

For integer marks `x[0]<...<x[n-1]`, a candidate is the reader path `I=(i,j,d=x[j]-x[i],rank=j-i)`. Select exactly 8 distinct candidates. Each selected interval predicts that its global linear distance multiplicity is at least two. The selector never computes that multiplicity. Hit/miss truth is to be established only afterward by the independent Checker from coordinates. Nesting supports cannot produce a genuinely distinct equal positive-length interval and therefore need not be inspected as collision partners.

## Frozen formula

For each rank `k`, let `mu[k]` and `v[k]` be the exact rational mean and population variance of the lengths in that labelled rank class, and `q[k]=v[k]+1/12`. At the reader's full-packet midpoint `c=floor((n-1)/2)`, assign each path to `L` if `j<=c`, `R` if `i>=c`, and otherwise `X`. These are respectively inside-left, inside-right, and suffix-joined-to-prefix across the P/S/E cut.

For every candidate `I` and every nonnested `J != I`, define

    A(I,J) = (q[k]+q[l]) / (q[k]+q[l]+(d(I)-d(J))^2).

This positive Cauchy affinity is a smooth opportunity model. The implementation computes the squared coordinate displacement but **does not test whether it is zero**, does not threshold a repeat, does not use the reader's collision rows, and builds no distance histogram. Start with `w=1`; multiply by `5/4` if `k != l`, and by another `5/4` if the two paths occupy different P/S/E regions. Then

    S(I) = sum_{J != I, nonnested(I,J)} w(I,J) A(I,J).

Sort by decreasing exact rational `S`, with ties by increasing `(j-i,i,j)`, and inspect the first 8. The unequal-rank factor is the frozen generalization of R08's rank-2/rank-3 discovery; the region factor asks whether a cross-cut path and an inside path supply a similar opportunity. Scores are equivariant under launch reversal. Exact ties alone use the explicit left-to-right tie key, so no complete reflection-invariance claim is made.

## Blinding and scope

The rule uses individual labelled path lengths, their rank-class second moments, and P/S/E region labels from the HTML engine. This is more information than DIG-8's class-only partner summaries, but selection still occurs before global multiplicities are counted. It is a predictive heuristic, not a certificate and not a repeat display. The horizon blocked/survivor machinery is not used in this version: on a ruler that already contains a collision the HTML refuses the horizon read, and harvesting prefix first-collision locations would leak the answer being predicted.

R01–R08 are legacy regression inputs from round 1 and may be replayed only after this freeze; they are not blind round-2 evidence. Any change prompted by their outcomes or by fresh answers is round-3 material and must not overwrite this file or its hash. Fresh suite performance is the primary test. No h(N), Sidon-bound, or prize-bound claim follows.

Grade: implementation and exact-rational ranking are **COMPUTATION**; the predictive formula is a **GUESS** until the frozen fresh replay; hit truth and comparisons require independent **COMPUTATION**.

## Post-freeze erratum (2026-11-29T04:19Z; source unchanged)

The sentence claiming that scores are launch-reversal equivariant is **false** for even `n`. Reflection maps the floor midpoint `c` to `n-1-c`, not to `c` when `n` is even, so the `L/R/X` region factor can change under reversal. `test_olr8.py` contains a passing regression that exhibits the disagreement. The frozen implementation and hash remain unchanged; this is a declared target for the Breaker's orientation variants, not a concealed fix. REPAIR (round 3 only): evaluate both full-packet cuts and launch directions and sum their affinities before ranking, or use a reflection-invariant path-layer label. Do not claim reversal invariance until an independent test verifies both scores and selected labels.
