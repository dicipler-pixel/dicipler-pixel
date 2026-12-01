# m4 — direction d3: parity (halving) decomposition of MGRs in Z_308

Problem object. A 16-mark Sidon set in Z_308 in the sense of the brief (all 240 ordered
differences distinct, i.e. a (308,16)-modular Golomb ruler, MGR) is the same as a 16-set
S = {s_1<...<s_16} in [0,307] whose 120 integer differences are pairwise distinct and no two
of them sum to 308 (and none equals 154). [standard: classes {d,308-d}]

## 1. PROOF/C(=verified) — parity-split lemma (finding f1)

Let m be even, v=2m. For a k-set S in Z_v put
  E = { s/2 : s in S, s even }  ,  O = { (s-1)/2 : s in S, s odd }   (both subsets of Z_m).
Then S is an MGR in Z_v  <=>  (i) E is an MGR in Z_m, (ii) O is an MGR in Z_m, and
(iii) the k_e*k_o values delta = y-x (y in O, x in E) have pairwise distinct classes under the
involution delta ~ -1-delta on Z_m.
Reason: even differences are 2*(Z_m-differences) so their classes are {+-delta} (the even class
space, (m/2+1) classes, of which {m/2} is forbidden); odd differences are 2(y-x)+1 and two of them
are in the same class iff their deltas are equal or sum to -1 (mod m); the two class spaces are
disjoint, so the three blocks are independent.
NOTE: the naive guess "D(E) cap D(O) = empty" is NOT the mixed condition (it is only sufficient
when in addition no two cross-values are complementary; it is even FALSE as a characterisation --
brute force gives 168 mismatches at (v,k)=(14,4), 40 at (10,3), 2496 at (26,4), (v=2m, m odd,
where the class delta=(m-1)/2 is self-inverse and forbidden)).
Verification (`python3 eqtest2.py`): 0 mismatches for (v,k) = (20,4),(28,4),(28,5),(36,4),(20,5),(36,5).
Counts at v=308 (m=154): e(e-1)+o(o-1) <= 153 and e*o <= 77 with e+o=16; feasible (e,o) are
(5,11),(6,10),(7,9),(8,8),(9,7),(10,6),(11,5); e=12 or o=12 is impossible because there is no
12-MGR in Z_154 (Gordon, arXiv:2408.16721v3: MGR(12) = {133} u {156} u {158,159} u [161,inf)).

## 2. PROOF — a "half-modulus window" construction is impossible (dead end for others)

If E,O are 8-MGRs in Z_154 with all 64 cross values y-x lying in [0,76], or all in [77,153],
then the mixed condition is automatic. Both are infeasible: the cross values must then all be
distinct, i.e. D(E) cap D(O) = empty (directed), so D(E) and D(O) must be 56 distinct absolute
values; the window forces max(diameter E, diameter O) <= 76 - 28 = 48 < 56. The "gap" version
(all cross values >= 77) likewise forces d_E + d_O <= 76 with d_E,d_O >= 28, again <= 48 < 56.
So no witness can be built by that scheme; the mixed condition must be met with genuinely
spread-out cross values.

## 3. COMPUTATION — no coset/fiber counting obstruction at 308

For every divisor m of 308, group the marks by residue r mod m and count classes per coset:
coset 0 has (for m|308, m<308) budget = #classes of nonzero multiples of m minus the forbidden
self-inverse class {154}, and every other coset orbit {rho,-rho} has budget v/m.
Budgets: m=2: 76 (even) / 77 (odd); m=4: 38,77,38,77; m=7: 21,44*6; m=11: 13,28*10;
m=14: 10,22*6,11,22*6; m=22: 6,14*10,7 (etc.).
Exhaustive search over all compositions of 16 (`python3 coset.py`) gives a feasible profile for
every m in {2,4,7,11,14,22}: e.g.
  m=2: (4,12)   m=4: (0,4,5,7)   m=7: (0,0,1,4,3,4,4)   m=11: (0,0,0,0,2,1,2,2,3,2,4)
  m=14: (0,...,0,1,1,2,2,1,2,2,1,4)   m=22: (0,...,0,1,1,1,2,1,1,0,2,1,2,0,1,3)
So no counting obstruction of this type exists at 308 (this confirms and extends the parity count
of the brief; it also shows Route-A-style LP relaxations built on coset counts cannot obstruct).

## 4. COMPUTATION — search status (NOT a proof either way)

Tools written here (all in this directory):
- `mc.c`: min-conflicts+tabu on S in Z_v, cost = sum_c C2(#pairs in class c) + PEN*[class v/2 used];
  cost 0 <=> MGR (validated: finds (13,4),(21,5),(57,8)).
- `lns3.c`: the same plus large-neighbourhood search (remove r marks, exhaustive DFS re-place).
- `lin3.c`: DFS for integer Golomb rulers in [0,L] with no two differences summing to v and no
  difference v/2 (= exactly (v,16)-MGRs; correct within-step checks; G(k)-table pruning).
- `dfs2.c`: correct randomized DFS for (v,k)-MGR.
- `singer.py`, `singtest.py`: verified Singer perfect difference set at q=17 in Z_307
  (18 marks, all 306 differences distinct).
- `scan.c`: all 14.4M unit/translate/16-subset deformations of that Singer set into Z_308:
  minimum collision count is 2 (cost 128 in the old scale), i.e. every deformation is >= 2
  collisions away from an MGR.

Results (wall clock is ~5x CPU here; 4 cores shared with two other 16-member swarms):
- v=342: min-conflicts reaches cost 2 in <1 s, cost 1 sometimes; LNS does not close it.
- v=313: cost 4-5 in 60 s. v=308: cost 4-6 in 60 s.
- `lin3` with Lmax=177..185 (200M nodes each) and Lmax=190..230 (100 s each): no solution.
- No 16-mark MGR in Z_308 was found; no completeness was achieved, so NOTHING is proved here
  about existence or non-existence at 308.

## 5. The remaining gap

A witness at 308 (240 differences checked) would settle delta(308)<=2; a complete exhaustive
search with canonicity (Haanpaa test as used by Gordon for MGR(12..15)) would be needed to prove
non-existence. The search difficulty gradient observed here (cost 1-2 at 342, 4-6 at 308) is
consistent with 308 being at or just below the existence threshold for 16 marks, but it is
GUESS-level evidence only.
