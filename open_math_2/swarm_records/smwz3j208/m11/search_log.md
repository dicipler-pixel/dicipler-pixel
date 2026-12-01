# Search status (direction d7, m11): tools, what they prove, what they do not

## Tools written (all validated against known-good instances)
1. .scratch/s.c -- exact DFS for k-mark MGRs in Z_N: monotone marks, 0 in S (translation
   normal form), cyclic forbidden-mask by bitset rotation, midpoint veto
   x = (p+p')*inv2 mod N for odd N and x = (p+p')/2, (p+p')/2 + N/2 for even N,
   plus veto of x = p + N/2 (Lemma 1). Random candidate order, node cap, restarts.
2. .scratch/ils2.c -- simulated annealing + min-conflicts over k-subsets with the correct
   cost (self-inverse class counts as fatal).
3. .scratch/repair.py -- targeted repair: drop exactly the marks involved in conflicts,
   refill with the exact DFS.
4. .scratch/fold.c -- annealing in the FOLDED space: 16 marks in Z_154 with
   cost = sum_c max(0,mult_c-2) + (number of GF(2) contradictions among doubled classes)
   (see proof.md Lemma 3). Cost 0 would immediately produce a 16-mark MGR in Z_308 by
   solving the GF(2) system for the lift bits; the program prints both T, eps and S.
   Status: 300k moves reach cost 12; 40M moves (33 s CPU) did not reach 0 in my time budget.
5. verify.py -- independent 240(=k(k-1)) directed-difference checker (do not use class
   counts: see the trap in proof.md Lemma 1).

Validation of (1): it finds genuine perfect difference sets, verified by verify.py:
  N=31 k=6  {0,7,15,25,26,29}                    30 distinct differences
  N=57 k=8  {0,6,23,35,37,48,53,56}              56
  N=91 k=10 {0,12,14,50,51,56,60,73,76,84}       90
  N=133 k=11 {0,17,31,53,68,71,87,91,92,98,100} 110
  (all "OK", full tournament of directed differences distinct and nonzero)

## What was found
* 15-mark MGR in Z_308 (first try of the annealer, validated):
  {7,31,43,46,47,52,74,81,106,123,136,187,224,243,257}, 210 distinct directed differences.
  So beta(308) >= 15 (weak; delta<=2 for v<=306 and the 26 band witnesses are stronger).
* Annealing reaches cost 5 after 22M moves and never 0, at 308/16.
* Exact DFS at 308/16: 20M nodes, no solution. Same DFS also finds nothing in 10M nodes at
  any of 309..320, 342 -- including moduli where witnesses are claimed to exist. Therefore these
  negatives are NOT evidence about beta(308); the DFS is simply too weak at this density.
* Anneal-and-repair ladder (342 -> 308) not completed: at N=342 the annealer stalls at cost 1
  and the targeted repair (drop the conflicting marks, exact refill, up to 5 holes) fails.

## Compute environment
4 cores shared by 16 members; load average 27 observed; my measured throughput was
~6M DFS nodes/s and ~0.75M annealing moves/s of CPU, with a 5-6x wall-clock stretch.

## Exact counting results (reproducible in <0.1 s, python3)
Mod-4 profile enumeration per proof.md Lemma 2:
  k=16: 303 raw / 46 up to symmetry / none tight
  k=17: 184 raw / 27 up to symmetry / none tight
  k=18:   8 raw /  1 up to symmetry: (2,4,5,7), 38/38, 38/38, 77/77 all tight
Folding criterion validation on the 15-mark set above: 15 distinct projections, 73 Z_154
classes, max multiplicity 2, 32 doubled classes, GF(2) rank 15, consistent.
