# Pre-registration: Pool A ground truth

KILL LINE: the ladder reading fails if on two independent pools (i) every T in {1,2,3,6,34,35} deletes no atom all-ones does not, and (ii) the optimal price vector's per-step T_n are not constant; if it fails, say so and give the residuals. This lane supplies neither ladder deletions nor optimal prices, so it cannot adjudicate that line by itself.

The declared restricted row family is

F_(1/2)(k,D) = { R_(e,h,d) : e is an index pair, h=d, 1 <= d <= floor(D/2) }.

The normalized restriction is d/D <= 1/2 (with the integer cutoff floor(D/2)); it is independent of k except for the canonical index-pair domain. No full off-diagonal row family is used for a residual claim.

Before enumeration, I fix these expectations and checks:

* Pool A consists of all 7-subsets of {0,...,24} containing 0 and 24, lexicographically enumerated. Its cardinality must be binomial(23,5)=33,649.
* The calibration pool consists of all 6-subsets of {0,...,17} containing 0 and 17. Its cardinality must be binomial(16,4)=1,820 and its Sidon count must be 8.
* N_d is computed afresh from all k*(k-1)/2 index pairs using exact Python integers.
* An atom is Sidon exactly when N_d<=1 for every positive d. A declared F_(1/2) row is positive exactly when its distance d is repeated. Thus the linear residual consists exactly of atoms with no repeated distance at most floor(D/2).
* The full diagonal row family (h=d, every 1<=d<=D) deletes every non-Sidon atom and no Sidon atom; this is the stated triviality, not a new certificate.
* The independent audit will decode the exported integer bit masks and compare every row with a fresh enumeration. A second named worker must still replay the result before it counts under swarm rules.
* The deliberately false certificate will claim zero F_(1/2) linear residual on Pool A. The checker must reject it using an explicit survivor and must reject any fabricated positive row outside the declared family.
* Exact integers and Fraction(1,2) only; no floating-point arithmetic and no h(N) claim.

Only a k,D-uniform rule scheme, such as a proved recurrence in distance-indexed prices, could offer a prize path. This finite ground-truth lane supplies calibration and residue data, not progress on h(N).
