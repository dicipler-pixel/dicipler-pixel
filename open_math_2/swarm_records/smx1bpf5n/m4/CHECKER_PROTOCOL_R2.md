# Round-2 independent Checker protocol — frozen before fresh coordinates

Frozen 2026-11-29T04:21:30Z. Checker implementation SHA-256: `14ecef61bc6431bdf48ed40fcec6bd617dece95c308b3eb1b25e1079ebdf194f`.
Independent selector-replay implementation SHA-256: `d6c180c7120614c04e88e6cdc68ba80205d73d27f1302be5aae665a7ff222a51`.
The only selector accepted for primary scoring is OLR-8 v1 source SHA-256
`8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0`, with exactly 8 checks per ruler and the fixed comparator regenerated as the first 8 intervals in increasing `(j-i,i,j)`.

## Truth and validation

Coordinates are strictly increasing JSON integers, with zero-based ranks. A
selected interval `[i,j]` is a hit exactly when `x[j]-x[i]` has global labelled
multiplicity at least two. The Checker constructs incidence from raw coordinates
using exact Python integers. It never imports or executes the selector, never
opens a Breaker answer key, and rejects truth-shaped prediction payloads. Both
methods must contain exactly 8 distinct valid intervals for every ruler; missing
or extra ruler ids, duplicate checks, wrong budgets, noninteger marks, and a
supplied fixed list that differs from the independently regenerated list are
errors. The CLI can require the frozen selector hash and fails closed on mismatch.

## Frozen reports

Aggregate and per-ruler checks/hits/misses use exact rational rates.
Repeated-labelled-interval coverage is selected hits divided by all labelled
intervals whose distance has multiplicity at least two; distinct repeated-delay
coverage is reported separately. Per-ruler wins/losses/ties compare rule hits
against fixed hits at the same budget. Results are grouped by mark count, by
check budget, and by any coordinate-file group label. The smallest individual
false prediction sorts by `(N,D,check,id)`; the smallest comparative loss sorts
by `(N,D,checks,id)`. These are minima in the supplied suite only, not global
minima. R01–R08 legacy regression results are reported separately from fresh
blind evidence and from DIG-8's recorded 19/64; they are not silently pooled.
Every selected interval's distance, multiplicity, realizing intervals, collision
mates, rank gap, reflection, and hit/miss value is exported, and a coordinate-only
full-collision audit is emitted independently of predictions.

## Independence and execution

`checker_r2.py` uses only the Python standard library. `test_checker_r2.py`
compares 3,718 outcomes against a separately written brute-force loop and
replays both recorded R1 scorecards. `selector_replay_r2.py` is a separate
exact-Fraction, ordered-partner implementation used only to verify that the
frozen prediction lists follow the published OLR-8 formula; it contains no truth
function. Fresh blind coordinates and predictions will be copied byte-for-byte
into this directory with their raw hashes before scoring. No answer-key file is
copied or read.

Scope: this certifies interval-repeat arithmetic and equal-budget comparisons on
the supplied rulers. It does not prove instrument completeness, a global minimum,
a Sidon bound, h(N), or a prize claim.

NEEDS: the Breaker's frozen blind coordinates and m3's predictions carrying the required source hash.

FOR THE OWNER: the scoring rule and diagnostics are fixed before fresh answers, so the coming win or loss can test discovery rather than retroactive display; this front remains instrument validation only.
