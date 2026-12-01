# Addendum 02 — natural-window scaling, frozen before new measurements

The natural-window values on k=5..11, together with inspection of the earlier
raw-Q table (not its obsolete weighted-floor X), show that the full-window
scaling used in the first protocol is the wrong normalization for a possible
Theta(k^2) diameter charge. The following is a NEW exploratory test family,
frozen as a whole before calculating its response values:

1. Recompute Q,Q_diag,Q_off,T,m,X' from raw marks at w=isqrt(k^3) for:
   (a) all 61 RULERS_01 rows (local Sidon check); (b) tabulated optimal rulers
   k=17..27, cross-checked against the supplied raw-mark JSON and diameters.
   Do not reuse saved Q. Do not claim a new optimality proof for k>=17.
2. For S in {Q,Q_diag,Q_off,X'}, report exact ratios D/S (direct law D>=cS) and (D-L_m)/S (additive law D>=L_m+cS).
   Sharp c on any listed finite set is the minimum corresponding ratio.
   Report k=5..11 separately, k=6..11 alongside it so the k=5 zero residual
   cannot be hidden, k=5..27, and all 61 supplied rulers. Minima must retain
   their witnesses. These are retrospective necessary constants, not proofs.
3. Predeclare diagnostic log-log least-squares exponents for S versus k on the
   24 optimal-reference rulers k=4..27 (k=4 added only to match the earlier
   fitted corpus), with min/max and first/last ratios. They are descriptive,
   short-range, and selected-family measurements, not asymptotic estimates.
4. On each six-mark census m-stratum and globally, compute the same direct and
   additive minima exactly. If a direct coefficient tends toward zero over the
   supplied families or an additive coefficient is zero, reject that simple
   charge. This cannot rule out a different multi-window or nonlinear theorem.
5. The counting limitation L_m<=K+w-1 remains exact. A useful direct Q law must
   compensate the roughly one-half loss in the pair-count baseline at large k.

## Domain erratum found by the first Addendum-02 run

At k=4, w=8>D=6. The set {w,...,D} is empty, not of size D-w+1=-1, so the
L_m formula applies only for w<=D. That run's negative k=4 additive ratios are
invalid and its log/results are preserved with suffix `domain_bug_v1`. Define
L_m=K when w>D (then m=K and D>=K remains valid). All natural-width k>=5 rows
here have w<=D and are unchanged. No negative residual is used below.
