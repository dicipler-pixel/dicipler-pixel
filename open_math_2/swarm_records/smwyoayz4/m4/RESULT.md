# Result: deficit at most 2 through v = 273

Together with the previously settled range through 156, this certifies
`delta(v) <= 2 for every v <= 273`.  Thus any least counterexample has
`v >= 274`.  No nonexistence is claimed at 274.

## Deficit/certificate table

| moduli | B | exhibited size k | conclusion |
|---|---:|---:|---|
| 157..182 | 13 | 11 | delta <= 2 |
| 183..210 | 14 | 12 | delta <= 2 |
| 211..240 | 15 | 13 | delta <= 2 |
| 241..272 | 16 | 14 | delta <= 2 |
| 273 | 17 | 17 | delta = 0 |

The explicit sets are in `certify.py`.  They are: the length-78 ordinary
11-ruler; the length-85 ordinary 12-ruler; a Bose-Chowla 13-set for 211 and
212; the length-106 ordinary 13-ruler; five affine images of a Singer
(183,14,1) difference set for 241..254; the length-127 ordinary 14-ruler;
and a 17-set in Z_273.

For an ordinary ruler of length L, distinct positive differences and their
negatives cannot overlap modulo v when `v >= 2L+1`; this explains the four
ordinary-ruler rows.  The special sets are checked directly, so the proof
does not depend on that lemma.  The Singer-cover assignments are:

* `S14[0]`: 241,242,244,245,247,250,251,253,254;
* `S14[1]`: 243,252; `S14[2]`: 249; `S14[3]`: 248; `S14[4]`: 246.

## Reproduction

Run in this directory:

```
python3 certify.py > certificate.txt
 tail -n 9 certificate.txt
```

(The leading space before `tail` is not required.)  The last lines are:

```
CERT v=255..272 k=14 A=[0, 4, 6, 20, 35, 52, 59, 77, 78, 86, 89, 99, 122, 127]
CERT v=273 k=17; C(273)=B(273)=17; A=[0, 1, 3, 7, 15, 31, 63, 90, 116, 127, 136, 181, 194, 204, 233, 238, 255]
RANGE v=157..273: ALL C(v) >= B(v)-2; count=117; no delta>=3 through 273
NEXT v=274: B=17, required k=15, UNRESOLVED (no nonexistence claim)
```

For every displayed modulus, the script recomputes B by the integer
counting inequality and independently asserts that the supplied k-set has
exactly k(k-1) distinct directed nonzero differences.  Hence the output is a
collection of explicit certificates, not a probabilistic/search conclusion.

## Next modulus and h(N)

At `v=274`, `B=17`; a 15-set is required to certify deficit at most 2,
whereas `C(274) <= 14` would make 274 the least counterexample (deficit at
least 3).  This remains unresolved here.

The maximum deficit established here is 2 only on a finite range.  It gives
no new unconditional asymptotic bound for h(N).  A universal bound
`C(v) >= B(v)-2` would, by the reduction in the question, imply
`h(N) >= sqrt(N)-6` up to the stated absolute-constant convention; this run
does not establish that universal premise.  A later deficit at least 3 would
not itself alter h(N).
