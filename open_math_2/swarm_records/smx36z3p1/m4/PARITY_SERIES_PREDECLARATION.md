# Cross-size parity-cover check, declared before k=7,8 execution

Object: `C_k`, the minimum cardinality of a subset of primes {2,3,5,7,11,13,17,19,23} whose self-reciprocal odd-multiplicity failures cover every positivity-surviving missing-distance list in the archived k-mark, L=optimum-1 census. Enumerate every prime subset, as for k=9.

Regenerate only the already small k=6,7,8 censuses with the unchanged chunk filter. Calibration gates are respectively:
- k=6,L=16: 15 lists, 0 positive;
- k=7,L=24: 1,771 lists, 41 positive, archived first-kill support {2,3,7} with counts {30,10,1};
- k=8,L=33: 201,376 lists, 565 positive, archived first-kill support {2,3,5,7} with counts {494,64,4,3}.
The corresponding archived positive rulers must pass every tested prime. Any mismatch discards that row.

Question: is the k=9 existence of a smaller/alternative cover an isolated finite accident, or does later-prime substitution recur at k=7 or k=8?

KILL for recurrence (not for the verified k=9 cover): at both k=7 and k=8, the archived first-kill support is the unique minimum cover and no smaller cover exists. Otherwise report the exact alternative(s), with no prediction at k=10.
