# Relay addendum, written before the relay run

## Protocol correction to Test 2 in PREDECLARATION.md

The two-value prefix scores tested there are **one-jump monotone** prices (nonincreasing for (2,1), nondecreasing for (1,2)), not general prices with one turning point. Rename the result accordingly; the zero-deletion verdict is unchanged.

Likewise, `H1` rigorously defeats nonincreasing prices, nondecreasing prices, nonnegative sums of them, and one-valley (U-shaped) prices by the two summation-by-parts identities. It does **not** defeat one-peak (Lambda-shaped) prices: [0,1,0] is a counterexample to the broader decomposition originally stated. No result will claim otherwise.

# Test 5 — cross-certificate relay

Object: the fixed library L of all accepted row traces in (i) the four separate depth-7 dyadic certificates, (ii) the four separate AP-band certificates, and (iii) the four separate local quantitative certificates (`local_quantitative_certificate.json`, 1,882 rows total). A band supplies unit prices; a quantitative step supplies its listed nonnegative integer prices.

Input: exactly the 15,116-atom residual after the verified 358-row pooled local certificate. In fixed order (source fiber in the report order; dyadic, AP, quantitative; then archived trace order), evaluate every row on every atom in the current live pooled bucket for its event/key. Accept only if its minimum integer score is at least zero and its maximum is strictly positive; delete all strictly positive atoms. Continue fair sweeps until a full sweep has no accepted row. Rows remain identified by source fiber, but no supplier is omitted from the score check.

This is the closure of the union of archived finite deletion rules, not a claim of a new uniform family. Independently replay all accepted relay steps with Python integers, beginning at the same residual.

KILL: no accepted relay deletion in the first full sweep. If this fires, the static veto atlas has no immediate certificate payoff from these three libraries and the relay idea ends. If any row is accepted, report only the new finite deletions and retain the original 15,116-atom result as the starting point.

Diagnostic, not a success criterion: count how many of the first 100 greedy veto atoms from Test 3 are still in the input residual, and how many statically blocked incidences have all of their recorded negative witnesses removed.
