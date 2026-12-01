# Erdős 30: the cyclic Sidon conjecture C(v) ≥ B(v) − 1, checked

Jeromie Beasley. Session record, 27 November 2026.

## The question
Open Math's run smwymw7g6 asks whether every modulus v has a Sidon set within one of the counting bound.
- C(v) is the largest Sidon set in Z_v: all nonzero differences are distinct, so no two pairs share a difference and no pair differs by v/2.
- B(v) = ⌊√(v − 3/4) + ½⌋ is the counting bound, from k(k−1) ≤ v − 1.

If C(v) ≥ B(v) − 1 for every v, then h(N) ≥ C(N) ≥ B(N) − 1 ≥ √N − 2, because a Sidon set mod N is a Sidon set of integers in [0, N − 1].

## Method 1: exact depth-first search
Fix 0 in the set, which loses nothing because any set can be translated to contain 0. Add elements in increasing order, keeping every difference used at most once.
- `cyc_sidon_v1.c` gives C(v) exactly for v = 3–91.
- `feas_v2.c` tests whether a set of size B(v) − 1 exists, for v = 92–140.

## Results
- **v = 3 to 133: C(v) ≥ B(v) − 1 for every v.** Deficit 1 occurs at v = 22, 32–34, 43–47, 58–62, 74–79, 81–84 and 111–114 (from the exact C(v) values in `cyc`). In 92–140 the witnesses for B(v) − 1 are in `feas_92_140.txt`.
- **v = 134: NO Sidon set of size 11 = B(134) − 1.** The exhaustive search finished after 3,491,369,000 nodes. So C(134) ≤ 10 = B(134) − 2, and the conjecture fails at v = 134, one past the perfect modulus 133 = 11² + 11 + 1.
- v = 135 to 140 are back to deficit ≤ 1, with explicit witnesses.

## Method 2: independent SAT check (`sat_check_v1.py`, CaDiCaL)
Different code and a different algorithm.
- Positive controls came out SAT, with the witnesses re-verified: (133, 12), (133, 11), (135, 11).
- (134, 11): the SAT run hit the 2-hour limit with no answer, so it neither confirms nor refutes the counterexample.

## Method 3: published table
- OEIS A260999 (Haanpää–Huima–Östergård 2004; Cariboni 2017, n up to 295) is the same quantity C(v). Our exact values match it at all 24 checked moduli, 61–84. The entry for 134 is in the b-file b260999.txt, which this session could not reach.

## What this means
- The conjecture as stated is false at v = 134, pending the SAT confirmation.
- The implication route to h(N) ≥ √N − 5 needs a repaired statement. Two possibilities are "deficit ≤ 2 for all v", which is also untested past 140, or a statement only about v near q² + q + 1.
- This does not touch h(134) itself: a Sidon set in [1, 134] is a different object from a Sidon set mod 134.

## Method 4: reduced exhaustive search, new code (`check3/sym01_v1.c`)
- Reduction: an 11-mark set mod 134 has 110 differences among 133 nonzero residues; 66 residues are units, so at least 43 differences are units. Multiplying by the inverse of one and translating puts 0 and 1 in the set. So searching sets containing {0,1} is complete.
- Controls: finds sets at (133,12), (133,11), (135,11), (120,11), (73,9); finds none at (74,9), matching OEIS A260999 a(74)=8. Witnesses re-checked by unordered sums including doubles.
- **(134, 11): NONE, 204,964,887 nodes, 77 s.** Two independent exhaustive searches agree: C(134) ≤ 10 = B(134) − 2. The conjecture C(v) ≥ B(v) − 1 is false at v = 134.
