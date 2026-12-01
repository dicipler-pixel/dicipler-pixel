# Frozen k=12 protocol (frozen before the first completed transported scan)

1. Family M4 is exactly groups `c,u,p,v` in `composition_colgen.py`: two-orientation mark-conditioned budgets, ordinary length budgets, all pair-slot rows, C_tail and interior Phat. No rows are tuned after seeing a k=12 minimizer.
2. The affine nearest-even transport from the accepted (11,71) checkpoint is only an LP-search seed. A negative full scan is a counterexample to that price vector, not to M4.
3. A claimed exclusion requires nonnegative integer prices, a complete clean scan with minimum >0, the fixed dirty-penalty proof, and independent exact direct rescoring of the minimizer. Small-cell and published-cell controls must reproduce clean counts and scores.
4. `fast_separator` pre-commits endpoint incident distances; it must reproduce old clean counts and minima. It never discards a duplicate merely because it is an interior collision.
5. A timeout, positive restricted-master gap, or negative/heuristic separation is not a certificate. No true-optimum or asymptotic claim is made without the complete finite interval and a Sidon witness.
6. Initial target: (12,72), at most 12 iterations, top 128 full separators, four threads. If positive full separation occurs, stop discovery and independently round/scan Q=1000,10000,100000 in that order. Only then consider a larger D.

## Amendment 1 (after the completed D=72 certificate, before any D>72 scan)

Test D=73,74,...,80 strictly in order. For every cell use the same (11,71) source dual, the same nearest-even x -> round(x*D/71) transport, and the same Q=1000 independent rounding. There is no per-D reweighting. Run the full exact fast scan. Stop the ascending ladder at the first nonpositive minimum or unfinished scan; later cells cannot repair a gap in a claimed interval. Each successful cell is an individual exclusion only. The original independent enumerator must replay at least the first and last claimed cells.

## Amendment 2 (after the completed D=79 counterexample, before reweighting)

The untuned ladder stops at D=79 (minimum -1). Test M4 itself at D=79 only: seed with the same transported prices and the exact full-scan minimizer, then run at most 8 ordinary full-separation/master iterations with top=128 and the unchanged c,u,p,v row family. If a full floating minimum is positive, stop and try exact Q=1000,10000,100000 in that order. No D>79 scan and no new row type is allowed in this amendment. Nonconvergence at the iteration/time limit is reported as undecided, not feasibility.

## Amendment 3 (after the completed compact D=79 certificate, before any D>79 scan)

Transport the 17-integer-price D=79 M4 certificate to D=80,81,82,83,84 in order by x -> round(x*D/79), again nearest-even, retaining Q=1000 integer weights and adding no rows. Run a complete exact clean scan at each cell. Stop the ladder at the first nonpositive result or unfinished scan. If reweighting is needed, freeze a separate amendment; an unfinished D=84 scan remains undecided. Do not infer exclusions below D=72 or between successfully scanned cells by monotonicity.

## Amendment 4 (after the completed D=80 compact-transport counterexample)

At D=80 only, seed the unchanged M4 family with the compact D=79 prices normalized by 1000 and the exact D=80 minimizer. Run at most 6 full-separation/master iterations, top=128. On the first positive full floating minimum, stop and round Q=1000,10000,100000 in order. No transport to D>80 unless a complete exact D=80 certificate is obtained; any further ladder requires its own frozen rule.

## Amendment 5 (after the completed exact D=80 certificate)

For D=81,82,83,84 strictly in order, transport the immediately preceding successful exact M4 certificate by nearest-even x -> round(x*D/D_previous). Use those integer prices normalized by their sum as the initial floating dual and no initial columns. Run at most 6 full-separation/master iterations (top=128) in the unchanged family. Stop at positive full separation and independently round Q=1000,10000,100000. A cell with no positive exact full scan ends the ladder and is undecided; no subsequent cell is used to claim an interval.

## Amendment 6 (after six completed negative D=84 full scans)

Continue only the D=84 warm checkpoint for at most 4 further unchanged full-separation/master iterations, top=128. If full separation becomes positive, stop and apply the same exact Q ladder. Otherwise D=84 is undecided. No other cell or family changes are permitted.
