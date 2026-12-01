# Joint parity-certificate census, declared before execution

The saved k=10,L=54 artifact is an aggregate first-kill table. Its 11,033 positivity-surviving list identities are absent, so no joint statement will be inferred from that table. The executable first test regenerates the archived k=9,L=43 instance using the unchanged positivity filter and `parity_ok` implementation. The recorded workload is about seven minutes; all-prime factoring is bounded by the two-hour allowance.

Object: for each positive missing-distance list M, the vector `V(M)=(parity_ok(R_M,p):p=2,3,5,7,11,13,17,19,23)`, together with its failure set `F(M)={p:not parity_ok(R_M,p)}`. A prime cover is a subset P of these nine primes meeting every F(M). Exhaust all 2^9 subsets to find the minimum cover cardinality and every minimum/alternative cover. Also save every distinct V(M) and multiplicity, and all full vectors for lists passing p=2.

Calibration gates before interpreting the cover: the nine-mark ruler control must pass every prime; enumeration must return exactly 26,978,328 lists and 4,588 positivity survivors; recomputed first-kill counts must be exactly {2:4081,3:415,5:63,7:23,11:5,23:1}, with none alive through 23. These reproduce the archived k=9 record, not the k=10 sweep.

KILL for regeneration: any failed calibration gate; discard the census rather than repair thresholds post hoc.

KILL for the smaller/alternative-cover idea: the minimum prime cover has cardinality at least six and {2,3,5,7,11,23} is its unique minimum cover. A same-cardinality alternative is a positive result only for the alternative-cover question, not an asymptotic improvement. A smaller cover is likewise only an exact finite fact about the 4,588 conditioned k=9 lists.
