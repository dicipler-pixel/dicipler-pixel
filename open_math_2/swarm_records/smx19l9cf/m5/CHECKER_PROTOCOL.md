# Independent Checker protocol (before fresh answers)

## Object and rank convention

A ruler is a strictly increasing list of integer coordinates `x[0] < ... < x[m-1]`.
Ranks are zero-based in that order.  An inspected labelled interval `[i,j]`
means `i < j` and has exact integer distance `x[j]-x[i]`, rank gap `j-i`, and
reflected labelled interval `[m-1-j,m-1-i]`.

A selection predicts a repeat: it is a **hit** exactly when the selected
interval's distance has global multiplicity at least two among all `m(m-1)/2`
labelled intervals.  Otherwise it is a **miss**.  Every realizing interval and
all collision mates are recomputed from coordinates, not accepted from an
artifact or answer key.  Multiplicity one is not a collision.

## Equal-budget comparison

The default is eight distinct valid labelled intervals per ruler.  Both methods
must supply exactly the same nonzero budget; the checker rejects duplicates,
extra checks, omitted checks, wrong ranks, noninteger coordinates, and supplied
truth fields.  If fewer than eight intervals exist, the budget must explicitly
be lowered for the entire comparison; no padding is allowed.

The current fixed baseline, if the interval protocol is adopted, is the first
B intervals in increasing `(j-i, i, j)`.  This ordering is structural and never
reads fresh coordinates.  If Ball 2 adopts a different inspection unit, that
unit and its baseline must be frozen before testing; the two are not mixed.

## Reported outcomes

* checks, hits, misses, and exact rational hit rate over all inspections;
* per-ruler checks/hits/misses, any-hit and all-hit status;
* repeated-labelled-interval coverage: selected repeated intervals divided by all
  labelled intervals whose distance has multiplicity at least two (reported as
  `0/0`-convention `\"0\"` only when a ruler has no repeated intervals);
* labelled incidence, rank gaps, and reflection placement for every inspection;
* comparison with the fixed baseline at the same per-ruler budget;
* two distinct failure notions: an individual false repeat prediction and a
  ruler on which the adaptive rule has fewer hits than the fixed baseline.

The "smallest failure" sort is `(mark count, diameter, inspection number)` for a
false prediction and `(mark count, diameter, checks)` for a comparison loss.
These are minima **in the supplied suite only**, not claims of exhaustive global
minimality.  A separate exhaustive attack would be needed for a global minimum.

## Reproducibility and blinding

`checker.py` uses only Python integers (plus `Fraction` for display of rates).
There is no FFT, floating-point arithmetic, rule implementation, or answer-key
reader.  The scorecard includes SHA-256 of canonical marks and frozen prediction
input.  The independent reference tests use a separate brute-force loop.

Example commands, from this directory:

```bash
python3 -m unittest -v test_checker.py
python3 checker.py audit rulers.json > audit.json
python3 checker.py score rulers.json predictions.json --budget 8 > scorecard.json
```

Ruler input is a list of `{"id": ..., "marks": [...]}` objects.  Predictions
use `{"methods": {"rule": {ruler_id: [[i,j], ...]}}}`.  The fixed baseline is
added independently unless `--no-fixed` is requested.

Scope: this verifies interval-repeat predictions and their incidence.  It does
not by itself verify deletion coefficients, modular directed-difference
certificates, the Face Lab wall geometry, or any prize-path claim.
