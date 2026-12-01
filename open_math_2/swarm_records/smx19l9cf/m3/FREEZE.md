# Frozen rule NGC-8 v1

Frozen at **2026-11-29T03:17:19Z**, before reading any Breaker fresh ruler or answer key.
Selector source: `ngc8_v1_frozen.py`
SHA-256: `3106ee8b7c3f772f2022b3ea2e629dc5c9c1c1cd525baf5462f9f586b82004e1`.

## Inspection object and answers

A ruler is a strictly increasing integer mark vector `x[0..n-1]`. An interval `(i,j)`, `i<j`, has labelled rank gap `k=j-i` and length `x[j]-x[i]`. One inspection chooses one rank gap `k` and reveals all repeat incidences touching intervals of that rank gap. The budget is exactly `min(8,n-1)` inspections per ruler. No other gap is inspected.

A collision edge is a pair of distinct intervals with equal integer lengths and non-nested rank-index supports. A gap is **active** iff it is the rank gap of at least one interval in at least one collision edge. `TP` = selected active, `FP` = selected inactive, `FN` = unselected active, `TN` = unselected inactive. Edge recall counts an edge as covered when at least one of its two rank gaps is selected. These answers are computed only after prediction, from exact integers. The fixed-list comparator is the smallest eight gaps, `1..min(8,n-1)`, at identical budget.

## Selector (no repeat lookup)

For each `k`, let `L[k]` be the vector `(x[i+k]-x[i])_{i=0..n-1-k}`, with arithmetic mean `mu[k]` and population variance `v[k]`. Let `E(k,l)` be the number of non-nested interval pairs with one interval of rank gap `k` and one of rank gap `l`; within-class pairs are counted once. No distance equality is tested in computing `E`.

Set `q=1/12` and define the Gaussian rounded-length proxy

    p(k,l) = exp(-(mu[k]-mu[l])^2 / (2*(v[k]+v[l]+2*q)))
             / sqrt(2*pi*(v[k]+v[l]+2*q)).

The score is the pseudo-expected number of incident collision edges

    lambda[k] = E(k,k)*p(k,k) + sum_{l != k} E(k,l)*p(k,l).

Select the eight largest `lambda[k]`; break exact or floating-point ties by smaller `k`. Output selected gaps in ascending order. The implementation uses deterministic double precision for heuristic scores only; targets and multiplicities are exact integers. If `n-1<=8`, every gap is selected.

The selector computes no distance histogram, no multiplicity, no pairwise equality predicate, and no exact target. It uses only Ball 2's labelled rank-gap organization, interval-count/support combinatorics, and two length moments per class. Thus its prediction is made without seeing the fresh repeat answers; it is not a collision display.

## Scope and grading

The selector and its determinism are **COMPUTATION**. The Gaussian proxy is a **GUESS / heuristic model**, not a theorem. Fresh performance, all hits/misses, and the smallest failure must come from the independent Checker. The pre-freeze synthetic experiment is a sanity check only, not a guarantee and not a Sidon/prize claim.
