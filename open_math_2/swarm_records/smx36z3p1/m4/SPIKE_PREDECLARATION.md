# Two-distance price test, declared before execution

Observation motivating the object: the archived pooled local certificate has 358 accepted rows, of which 311 have one-distance support. This is a descriptive property of that post-hoc trace, not evidence of a uniform rule.

Object: for each event/key bucket, the finite dictionary of nonnegative integer prices supported on at most two distances in 1,...,75. Singletons have weight 1. A pair r<s has the three weight choices (1,1), (2,1), (1,2). The (1,1) pairs are controls already present as two-term AP bands; the two asymmetric choices are the new restricted family.

Input and rule: start at the 15,116-atom residual of the archived pooled local certificate. In fixed order event, key, singleton distance, then pair r,s and weights in the listed order, accept a row only if every current pooled supplier has nonnegative integer score and at least one has positive score; delete exactly the positive atoms. Continue to saturation. Keep all cross-fiber suppliers. Independently replay all deletions with Python integers.

KILL: no accepted asymmetric two-distance deleting row in the first full sweep. Singleton and symmetric-pair rows are controls and do not avert this kill. If the kill fires, the two-distance asymmetric-price idea ends on this residual; it says nothing about larger supports or uniform families.

Also report exact deletion counts in the original 358-row certificate stratified by support size, solely as a trace diagnostic.
