# Kill line fixed before reviewer runs (2026-11-30)

The ladder reading fails if on two independent pools (i) every T in {1,2,3,6,34,35} deletes no atom all-ones does not, and (ii) the optimal price vector's per-step T_n are not constant. If it fails, say so and give the residuals.

## Declared hostile-review scope before any pool enumeration

I independently use F_half(k,D)={(e,h,d): 0<=i<j<k, 1<=h<=D, 1<=d<=floor(D/2)}, with ratio rho=1/2 fixed on Pools A=(7,24) and B=(8,33). Linear deletion means some row in F_half is strictly positive. Mixed-slack rungs using both rows from F_half cannot delete anything outside that linear residual: Q>0 forces one factor R>0.

Review falsifiers, fixed in advance:
1. Any claimed quadratic gain using only F_half rows is unsound bookkeeping unless it identifies a row outside F_half; test by exhaustive set inclusion.
2. Any universal rule whose safety check uses only Pool A or Pool B is vacuous, because those pools have zero Sidon atoms. A deliberately wrong Q_plus=R*R' must be rejected on the genuine (6,17) ruler {0,1,4,10,12,17}.
3. T=1 contains negative ladder values. Multiplying by a positive rational cannot make them nonnegative; taking absolute values or adding a shift is a different, explicitly named transformation, not recurrence-preserving normalisation.
4. A claimed canonical LP dual requires a deterministic secondary objective/basis rule: the dual of min-cost set cover need not have a unique maximiser.
5. No count from these pools is an h(N) advance; A003022 reproduction is calibration only.

REPAIR: if the ladder test is inert or undefined, retain exact set-cover costs as diagnostics, declare the row-family extension explicitly, and seek a k,D-uniform rule scheme rather than fitted searched prices.
