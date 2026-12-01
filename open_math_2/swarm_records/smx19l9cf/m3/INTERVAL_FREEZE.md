# PRIMARY frozen rule: DIG-8 v1 (labelled intervals)

Frozen **2026-11-29T03:20:08Z**, before any Breaker fresh ruler or answer key was read.
Source: `dig8_v1_frozen.py`.
SHA-256: `85d53294474e0c5782fbb4424884029f9756b43f4042c1e55e1afc8f514788e8`.
This supersedes no mathematical result; the earlier rank-class NGC-8 file is an auxiliary, different-unit experiment. **The fresh Checker protocol below is the only primary one.**

## Objects, prediction, and comparator

For integer marks `x[0]<...<x[n-1]`, every candidate is a zero-based labelled interval `I=(i,j)`, `i<j`, with rank gap `k=j-i` and exact integer length `d(I)=x[j]-x[i]`. Select exactly 8 distinct intervals per ruler (all fresh rulers must have at least 8 intervals). Every selection predicts **HIT iff `d(I)` has global multiplicity at least two among all `n(n-1)/2` linear intervals**, otherwise MISS. Realizing intervals and rank gaps are answers, not selector inputs. Linear and cyclic layers must never be mixed; this selector and scorecard are linear-only.

The fixed comparator is the first 8 intervals in increasing `(j-i,i,j)`, at the same budget. The rule's selected intervals are output in decreasing score order; baseline outputs in its stated fixed order. The Checker computes all hits/misses from coordinates, not this file.

## Frozen selector

Group intervals by their Ball 2 rank-gap label `k`. For each class compute the arithmetic mean `mu[k]` and population variance `v[k]` of its exact integer lengths. Let `q=1/12` and

    phi(d;k) = exp(-(d-mu[k])^2/(2*(v[k]+q)))
               / sqrt(2*pi*(v[k]+q)).

For two rank supports `I=[i,j]`, `J=[u,v]`, nested means `I` contains `J` or `J` contains `I` under rank inclusion. Equal positive lengths can only occur for distinct non-nested supports. Define the pseudo-expected collision opportunity

    S(I) = sum_{J != I, nonnested(I,J)} phi(d(I); rankgap(J)).

Select the 8 largest `S(I)`. Ties are broken by `(j-i,i,j)` ascending. Published inspection order is descending `S`, then the same tie key. Floats are used only to rank the heuristic; every length, multiplicity, hit and miss is checked with exact integers.

**Blinding boundary:** the selector reads each candidate's scalar length and coarse two-moment summaries of rank-gap classes. It never compares two realized lengths for equality, builds no distance histogram or multiplicity table, and computes no answer labels. The partner interval `J` contributes only its rank-gap class summary, not `d(J)`. This is a predictor, not a repeat display. It is not claim of independence from all coordinate information.

## Grade and pre-freeze sanity test

The code/determinism are **COMPUTATION**; the Gaussian density heuristic is a **GUESS**, not a theorem. Fresh performance is **COMPUTATION to be independently checked**. On 670 deterministic synthetic rulers (seed 90210; 5–14 marks; random subset and bounded-gap families plus arithmetic, quadratic, and dyadic rulers), the draft-equivalent formula yielded 3720 hits versus the fixed baseline's 3639: 183 rulers better, 104 worse, remainder tied. These are synthetic, pre-freeze calibration/sanity results, not fresh evidence and not a guarantee. No Sidon, deletion-coefficient, or prize bound follows.
