# PREDECLARATION — growth law, recurrence, and kill (m2)

Frozen 2026-11-30 before reading any larger-q or dilation output from this swarm.

## Estimands

For each verified ruler, at `N=max(A)`, let `rho=tau(H_N(A))`. A core is
`C subseteq H_N(A)` with `tau(C)=rho`. The primary exact integers are

* `e = min {|C| : C is a core}`;
* `i = min {sum_{E in C}|E| : C is a core}`.

A deletion witness `X` must hit every full-hypergraph edge and have size rho.
Minimum-edge/minimum-incidence claims require exhaustive enumeration, a zero-gap
integer solve, or a matching lower bound plus matching upper witness. Greedy or
merely inclusion-minimal cores are diagnostics and will not be mixed into the
primary series. In particular, the archived 20-cut Part-73 series is a different,
greedy/superset-reduced estimand and is retained only as a calibration diagnostic.

## The owner's kill, copied before computation

The R(N) reading is killed if `e/k` or `i/k` is bounded below by a positive
constant across both families, or if no recurrence in core size survives on the
two families independently. A finite sample cannot prove an asymptotic liminf;
therefore every numerical verdict below is graded COMPUTATION with its stated
q-range and motivates the requested finite-scope kill, not an asymptotic PROOF.

## Frozen operational decision rule

Analyse Singer and Bose separately. Distinct q values are the growth points;
dilations at fixed q are repeated samples, never additional q degrees of freedom.
Also analyse all valid individual rulers to expose a false mean-only trend.

1. **Linear-growth kill.** For each response `y in {e,i}`, fit independently in
   each family the frozen through-origin model `y=k*c` and affine model
   `y=a+k*c`, by ordinary least squares on q-aggregated means (equal weight per
   q), and record exact-observation ratios `y/k`. Predeclare the empirical linear
   kill if, in **both** families, every one of the largest three distinct q
   growth points has `min_{dilations at q} y/k >= 1/100` **and** the largest-q
   lower 10th percentile of dilation ratios is at least half the corresponding
   smallest-q lower 10th percentile. Also report the weaker sustained-positive-
   ratio observation when the rigid numerical triggers are not met. The 1/100
   threshold is a numerical guard against roundoff-like zero, not an asymptotic
   theorem; all inputs are exact integers so no tolerance is used in the values.
2. **Sublinear candidate.** The only admissible mean laws fixed now are
   `y=c*k^alpha`, `0<alpha<1`, and `y=c*k/(log(k))^gamma`, `gamma>0`, plus the
   reference linear models above. No model may be added after seeing the data.
   Fit the power law by OLS of `log y` on `log k`; fit the logarithmic law by OLS
   of `log(y/k)` on `log(log k)` (the slope is `-gamma`) whenever log(k)>1;
   report c, exponent and every residual `y_observed-y_fitted` in original units.
   Floating point is used only for descriptive fits; CSV values and ratios are
   emitted as exact Fractions. The lower 10th percentile means the order statistic
   at zero-based index floor(0.1*(n-1)), hence the minimum for fewer than 11
   replicates. A candidate is selected on training median absolute percentage
   error, never on held-out error.
3. **Recurrence/transfer test.** Freeze each family's candidate using all its q
   values strictly below the 80th percentile of available distinct q. Predict its
   largest q values without refitting. Then transfer the source family's form and
   exponent to the other family and back: refit only the target's multiplicative
   scale on the target's own training rows, never using its held-out rows. This
   tests recurrence of shape without pretending that Singer and Bose have equal
   absolute scales. A recurrence survives independently only if the fitted exponent
   is in `(0,1)` (or gamma>0) in both families, both exponent-transfer directions
   beat their linear baselines, and, on each family's held-out
   largest-q values, median absolute percentage error is strictly smaller than
   that of the frozen through-origin linear fit trained on the same rows. With
   fewer than five distinct q in either family the recurrence test is OPEN, not
   a win. If there is only one dilation per q, this test still runs but its lack
   of within-q variance estimate is stated.
4. **Win gate.** A win requires both e and i to pass the sublinear and transfer
   tests on both families, no linear-kill trigger, and residuals small enough to
   show a stable held-out law. Even then the conclusion is only a recurrent
   finite-sample compression diagnostic, never an h(N) or R(N) upper bound.
5. **Kill gate.** File KILL if the linear trigger above holds for either response
   across both families, or no candidate satisfies the independent recurrence
   test for both responses. Otherwise file INCONCLUSIVE/OPEN; finite data must
   not be inflated into either an asymptotic proof or disproof.

## Hostile safeguards

A malformed certificate checker call is not a failed certificate. Include one
deliberately altered deletion witness and have a real coverage/cardinality check
reject it. Check row uniqueness, q/k conventions, exact integer fields, Golomb
and modular-Sidon status supplied by the constructors, and SHA256 manifests.
All final empirical claims need a named second worker's independent replay.

NEEDS: calibrated exact-core CSV/JSON from the family workers, including family,
q, dilation, k, N, full edge/incidence counts, rho, e, i, exact certificate paths,
method/lower-bound, and per-ruler runtime.

FOR THE OWNER: kill the R(N) interpretation if the predeclared cross-family test
fails; retain at most a compression diagnostic, and make no h(N) claim.

## Convention addendum found during control replay (before larger-q output)

The prompt's literal nonempty-union wording and the Part-73 implementation differ.
`one_sided` admits a wrap edge when only one of d,N-d is a ruler distance;
`both_required` requires both and reproduces the named legacy rho=1/2 control.
These are distinct objects. Never merge them in one fit. Run the identical frozen
protocol independently on any available convention and label the latter series
Part-73-comparable legacy. If only one convention has larger-q data, the other is
OPEN. This changes no model, threshold, holdout split, or verdict rule.
