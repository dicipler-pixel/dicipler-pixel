# NGC-8 independent rank-gap scoring protocol

This protocol follows the public `m3/FREEZE.md`, timestamped
`2026-11-29T03:17:19Z`.  The Checker does not import, inspect, or execute the
selector.  It consumes only frozen selected integer gaps and raw coordinates.

## Linear target (the frozen rule)

For ranks `0 <= i < j < n`, an interval has length `x[j]-x[i]` and rank gap
`j-i`.  A collision edge is an unordered pair of distinct intervals with equal
integer length and non-nested rank supports.  Gap `k` is active iff at least one
collision edge has an endpoint of rank gap `k`.

For positive linear lengths, strict nesting already implies a strict length
inequality.  Therefore the non-nested condition does not remove an equal-length
pair; it is retained literally for fidelity to Face Lab and the frozen target.

The budget is `B = min(8,n-1)` distinct gaps.  TP/FP count selected active/inactive
gaps, and FN/TN count unselected active/inactive gaps.  Hit rate is `TP/(TP+FP)
= TP/B`.  An edge is recalled if either endpoint's gap is selected; an edge with
both endpoints in one selected class is counted once.  Edge recall is reported
separately from class hit rate.

The fixed baseline is always `1,...,B`, with exactly the same B.  No answer key
or selected-active flags are accepted as input.  The scorecard enumerates all
collision edges, all realizing labels and gaps, and each selected gap's incident
edges.  Thus a hit is traceable to marks rather than to a summary count.

## Circular controls (separate, not the frozen linear experiment)

If a ruler explicitly supplies `modulus N`, and the scorer is invoked with
`--metric circular`, it instead uses `d_N(i,j) = min((x[j]-x[i]) mod N,
(x[i]-x[j]) mod N)` over the same unordered rank pairs.  Ball 2's circular layer
counts all equal-`d_N` pairs; the linear non-nested filter is not applied after
wrapping.  Linear and circular results are never pooled.  NGC-8 was frozen for
linear repeats, so a circular performance test requires its own declared target
and predictions; it cannot silently inherit linear validation.

## Failure and scope

A selected inactive gap is an individual miss.  A comparative loss is a ruler
where the rule has fewer TP than the fixed baseline, or equal TP but lower edge
recall.  Minima are sorted by mark count, span, then gap/budget and are explicitly
labelled as minima in the supplied suite only.  They are not exhaustive global
minima, deletion-coefficient bounds, or prize claims.

## Commands

```bash
python3 -m unittest -v test_checker.py test_gap_checker.py
python3 gap_checker.py rulers.json predictions.json > linear_scorecard.json
python3 gap_checker.py controls.json predictions.json --metric circular > circular_scorecard.json
```

Predictions use `{"methods": {"rule": {ruler_id: [k,...]}}}`.  The baseline is
added independently.  All target arithmetic is exact integer arithmetic;
`Fraction` is used only to serialize rates.  `test_gap_checker.py` independently
compares the collision engine with a separate four-loop reference on randomized
linear and circular rulers and checks the published N=24/N=14 control distances.
