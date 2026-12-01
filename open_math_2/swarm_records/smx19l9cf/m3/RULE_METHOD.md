# From Ball 2 to a prediction rule

**Prize path:** test whether the owner's position-aware instrument can guide predictions that a position-blind distance list cannot guide, while keeping the prediction separate from the answer display.

## What the maps contribute

Ball 1 (m1, `../m1/ball1.json`) is the actual Face Lab replay, not a generic ball embedding. It keeps exact fixed-span wall clearance, the left/right rank pairs and marks behind every comparison, and exact-integer audits of the padded FFT. In its two-ruler replay, `WALL18_A` and `WALL18_B` have identical ordinary integer distance ladders but different nearest squared wall distances, `5/16` and `5/14`. A nonzero wall clearance is not a repeated integer distance; every ruler labelled Sidon in Ball 1 has zero linear repeat hits.

Ball 2 (m2, `../m2/ball2.py`) takes each linear distance fiber and retains every `[i,j]`, rank gap `j-i`, reflected interval, and all mates. Its cyclic layer is explicitly modular and retains signed rank steps and L/R direction. The accepted N=24 and N=14 rulers are separation controls for that layer; they are not a source of fictitious linear collisions. Ball 2 also supplies the linear homometric pair E/F as a labelled-incidence control.

## Rule readout

The new layer suggests two coordinate-aware, answer-blind features:

1. **Support opportunity.** Distinct equal positive linear intervals cannot be nested. Therefore an interval with few non-nested partners has fewer opportunities to collide. This is combinatorial information unavailable from a position-blind ladder.
2. **Rank-conditioned length density.** A repeated length must land where another labelled rank-gap class has mass. DIG-8 approximates each class by its length mean and population variance and uses a Gaussian integer-rounding density. It never sees the partner's individual length when adding that partner's contribution.

These produce the frozen score `S(I)` in `INTERVAL_FREEZE.md`. Eight intervals with largest `S(I)` are positive repeat predictions. The comparator simply takes eight intervals from the smallest rank gaps. Both receive exactly eight checks.

## Why this is a prediction, not only a display

The selector has no distance multiplicities or collision list, no pairwise realized-length equality, and no access to fresh answers. A partner contributes only the mean/variance of its entire rank class. The map is computed after selection by the Checker, who enumerates exact integer fibers and all collision mates. The rule can and does make false predictions. That falsifiability is the point of the fresh Breaker round.

## Verification layers

* `dig8_v1_frozen.py` — frozen selector, source-hashed and timestamped before fresh rulers.
* `synthetic_sanity.py` / `synthetic_sanity.json` — deterministic pre-freeze synthetic check, not fresh evidence.
* `precision_audit.py` — independent 80-digit numerical replay of the floating-point ranking; it does not compute truth.
* m5's `checker.py` — named second worker's coordinates-only exact scorecard, including every realizing mark pair and the smallest suite failures.

The Google Doc body was not used; its text export is stated to be blocked. This work uses the pasted directive, the local Face Lab source, Ball 1, and Ball 2. No `h(N)` or prize-bound claim is made.
