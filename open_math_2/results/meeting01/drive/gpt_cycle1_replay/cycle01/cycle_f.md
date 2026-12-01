# SCRIPT: CYCLE_F_LOWER_TRANSFER

## Lower-side quantifiers

Let g(k) denote the minimum integer diameter of a k-mark interval Sidon ruler. The lower half of Erdős 30 is equivalent to g(k) ≤ k² + Oη(k^(1+η)) for every η>0. One direction uses N=k²+Ck^(1+η) and any ε<η/2 for the error on √N; the converse chooses k=floor(√N−C′N^(η/2)) and uses the diameter ≤N−1 convention. The constants may absorb all small cases. The change of sign relative to an upper bound on cardinality is essential.

Bose yields q marks in a circle of q²−1 sites for every prime power q. Taking integer representatives preserves unique differences: a repeated directed integer difference would also repeat modulo q²−1. A prime q in [√N−O(N^(θ/2)),√N] supplies h(N)≥√N−O(N^(θ/2)). Baker–Harman–Pintz θ=.525 thus gives 21/80, also recorded explicitly in Hou–Zhao §1. Runbo Li arXiv:2308.04458v8 reports the all-large-x result θ=.52, giving 13/50 if accepted as input. Its prime-gap proof and its numerical sieve have not been independently reproduced here. Almost-all interval statements alone cannot fill this quantifier. Prime-gap bounds of subpower length would suffice for this route, but are unnecessary if direct construction fills intermediate ranks.

## Exact experiment for intermediate ranks

For each consecutive prime pair (5,7), (7,11), (11,13), (13,17), (17,19), (19,23), (23,29), construct a deterministic upper-prime Bose ruler in F(q²) via discrete logs. Keep k consecutive cyclic marks for every intermediate rank k, try each surviving mark as a new left endpoint, and split the line into two nonempty blocks at every index cut. Permit translating the entire right block left by δ integer before it crosses the left block. This explicitly regenerates k=6,8,9,10,12,14,15,16,18,20,21,22,24,25,26,27,28; each is an intermediate rank, even when it is itself a nonprime prime power. The comparison uses the same source and cut family before and after allowing translation.

If I is the union of both blocks’ internal positive differences and X is the set of cross distances y−x, the joined ruler is Sidon iff (X−δ) ∩ I is empty: the unshifted ruler already certifies both internal blocks, disjoint internal distance sets, and all distinct cross distances. For unrelated starting blocks these are hypotheses to check independently. The verifier checks positive differences and unordered sums including doubles for every selected output.

At the 17 tested ranks, 144,448 labelled split templates gave strict gains at five ranks. These are k=6 (25→19), k=8 (45→44), k=9 (62→59), k=14 (160→147), k=16 (201→195). None of the nine ranks tested with k≥18 improves the best unshifted cut within this family. These results concern the named family only. The generated 14-mark example has diameter 147; the known optimum is 127 (OEIS A003022). No record, subpower interpolation, or asymptotic lower improvement follows. At k=6 (smallest control) visited δ values are cross-checked by an independent direct sum oracle. Every output is included in cycle_f.out.

The unresolved sufficient condition is uniform: for every unbounded rank k find an admissible source, pruning choice, two-block cut and legal compression with final diameter ≤ k²+Cη k^(1+η), for every η>0. Merely beating the baseline on an unbounded subsequence would not establish the prize.

## Primary references and status

- Erdős #30 is listed open with a $1000 prize in the project's primary metadata at https://github.com/teorth/erdosproblems/blob/72d2ab3fdb7a9a949b82e7e409a0726328c73545/data/problems.yaml . The target is two-sided.
- Hou–Zhao https://arxiv.org/abs/2607.01169 on smoothing and its introduction’s BHP transfer. Baker, Harman, Pintz, The difference between consecutive primes, II, Proc. London Math. Soc. 83 (2001), 532–562.
- Li https://arxiv.org/abs/2308.04458v8 on the .52 claim.
- Carter–O’Bryant–Tao https://arxiv.org/abs/2610.36207 on the all-k upper coefficient .945 and stronger large-k diameter estimate; https://teorth.github.io/optimizationproblems/constants/5a.html distinguishes independently checked finite Varlamov certificates from the unrefereed claimed smoothing barrier. No upper-side coefficient or uniform lower interpolation theorem is proved here.
