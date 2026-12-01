# m4 predeclared measurements (before inspecting results)

All scope is finite and post-hoc on the archived 15-mark, diameter-150 pools. No uniform Sidon bound or prize claim is at issue. Inputs are the hash-checked replay extracted from `Erdos30_Exact_Transfer_Tests_2026-11-30.html`.

For atom A let `s_d(A)=N_d(A)-1`, `S_t(A)=sum_{d<=t}s_d(A)`, and `T_t(A)=sum_{d=t}^{75}s_d(A)`.

## Test 1 — two-sided monotone obstruction core

Object: `H0={A:S_t(A)<=0 for all 1<=t<=75}` and `H1={A in H0:T_t(A)<=0 for all 1<=t<=75}`. Measure |H0|, |H1|, their fiber distribution, and the least repeated distance above 75. Also count turns in all 358 archived accepted integer price vectors.

Interpretation to check: H1 atoms individually have nonpositive score under every nonnegative price having at most one interior turning point (decompose such a price into a nonincreasing and a nondecreasing part). This is a statement about this finite price class only.

KILL for a proposed zero/one-turn completion: if H1 is nonempty, that restricted family cannot strictly score every current atom even before event buckets and supplier nonnegativity are imposed. If H1 is empty, the stronger kill condition is that Test 2 accepts no row.

## Test 2 — exact one-turn prefix dictionary on the unresolved pooled residual

Start from exactly the 15,116 `remaining_ids` in the verified local certificate. For every event/key bucket present in that residual, every `c=1,...,74`, and each ordered pair `(a,b)` in `{(2,1),(1,2)}`, test the nonnegative integer price on `1<=d<=75` given by `a` for `d<=c`, `b` for `d>c`. Accept a row only if all scores on the entire current live event/key bucket are nonnegative and at least one is strictly positive; delete the strictly positive atoms, and continue to saturation in the fixed order event, key, c, (a,b). Every cross-fiber supplier is retained. Independently replay every accepted deletion.

KILL: zero accepted deleting rows in the first full sweep. Any nonzero outcome is only a finite deletion from this conditioned residual, not a general price rule.

## Test 3 — directed pooling-veto atlas

For every accepted unit-price band row in every separate-fiber depth-7 dyadic trace, evaluate that same row on all original atoms of every other fiber having the same event/key. A foreign atom with strictly negative score is a veto witness; a row with at least one is blocked. Build the fiber-by-fiber matrix of blocked-row counts and the list of unique foreign veto witnesses. Greedily measure how few witnesses cover blocked row/foreign-fiber incidences (descriptive set cover only).

KILL for targeted-veto follow-up: no cross-fiber blocked row at all, OR neither (i) one foreign fiber accounts for at least half the blocked incidences of some source fiber nor (ii) at most 100 distinct foreign atoms cover at least half of all blocked incidences. Firing means the atlas has no concentrated target; it does not invalidate the original pooling result.

## Optional Test 4 — parity joint signatures, only if time permits

The saved k=10 JSON has only first-kill counts, not the 11,033 list identities. Do not claim joint structure from it. Regenerate the smaller k=9,L=43 positive list with the unchanged filter (recorded at about seven minutes) and record the full pass/fail vector at p=2,3,5,7,11,13,17,19,23 rather than stopping at the first failure. Include the known nine-mark ruler as a positive control.

KILL: failure to reproduce exactly 26,978,328 enumerated lists, 4,588 positivity survivors, and archived first-kill counts; this invalidates the regeneration. Descriptively, if every positivity survivor fails p=2, the deeper-prime joint census has no object; otherwise report all observed signatures and multiplicities.
