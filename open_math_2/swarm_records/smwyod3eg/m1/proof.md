# delta(v) <= 2 for all 157 <= v <= 240  (member m1, direction d8)

## Definitions used
C(v) = largest size of S subset of Z_v with all ordered differences a-b (a != b) distinct
(Sidon set). B(v) = max{k : k(k-1) <= v-1} = (isqrt(4v-3)+1)/2 = floor(sqrt(v-3/4)+1/2).
delta(v) = B(v) - C(v). All numbers below come from the scripts in this directory.

## Lemma (proof) - the characterisation the search uses
Let V >= 3, S subset of Z_V, represented by integers 0 <= s < V, and let
P = {a-b : a,b in S, a > b} be the set of positive differences.
Then S is a Sidon set in Z_V iff (i) the elements of P are pairwise distinct as
integers, and (ii) no two elements p,q of P satisfy p+q = V (p=q allowed).

Proof. The ordered differences are exactly P and -P, read modulo V. Injectivity
means P and -P are pairwise different as residues. Since P subset of [1,V-1],
two elements of P agree mod V iff they agree as integers; likewise for -P.
p = -q mod V iff V | p+q, and 1 <= p+q <= 2V-2, so iff p+q = V.  QED

(Checked independently: validate.py compares this with the definition on ~11k
random sets for 3 <= v < 40: "characterisation mismatches: 0".)

## Enumeration (complete, no cases lost)
Every Sidon set is a translate of one containing 0, and translation does not
change the difference multiset. So enumerate increasing tuples
0 = s_0 < s_1 < ... < s_{j-1} <= V-1; each set with 0 has exactly one such
enumeration. The DFS prunes a candidate x only when the extended set violates
a difference condition of the lemma (x-s in old P, or V-(x-s) in old P, or two
new differences summing to V, i.e. 2x = V+s_i+s_k). Hence the search is exact:
EXISTS gives a witness, completion without a leaf certifies C(V) < j.

Validation (computation): for every 3 <= v <= 16 the program's verdict at
j = C(v) (EXISTS) and j = C(v)+1 (UNSAT) equals an exhaustive subset
brute force: "exhaust vs brute force mismatches: 0". For v=134, j=11 the search
found no set in 173,291,647 nodes (145 s, time-capped, NOT a completed
exhaustion) - consistent with the published UNSAT (Buratti-Stinson 2021,
k=11 block: "v=134 does not exist"). Total exhaustion of v=134,j=12 was not
reached either (199M nodes, 175 s, aborted).

## Main computational result
witnesses.json holds, for each v in [157,240], an explicit set of size B(v)-2;
final_verify.py recomputes B(v) from v and checks all B(v)(B(v)-1) ordered
differences mod v. Output:
  moduli with a verified witness of size B(v)-2: 84
  interval [157,240] fully covered: True
  hence delta(v) <= 2 for all v in [157,240]
Since C(v) <= B(v) always, delta(v) >= 0, so delta is now known to be <= 2 on
[157,240] (previously settled only up to 156). Sizes used: 11 for 157-182,
12 for 183-210, 13 for 211-240.

## Commands (all in this directory)
  gcc -O2 -march=native -o sidon sidon.c -lm
  python3 validate.py                       -> characterisation mismatches: 0
  python3 val2.py                           -> exhaust vs brute force mismatches: 0
  python3 driver.py 157 210 6 300000        -> 157..210 all FOUND
  python3 driver.py 211 272 8 400000        -> 211..240 FOUND (212 after retry)
  python3 final_verify.py                   -> 84 verified, [157,240] covered
  ./sidon exhaust 134 11 0 145              -> no set, 173291647 nodes

## Status / gap
* delta(v) <= 2 : certified here (computation) for all 157 <= v <= 240.
* No v with delta(v) >= 3 was found; nothing below 157 was re-checked.
* Open here: v >= 241 (needs 14-element sets; my search failed so far), and any
  upper bound C(v) < B(v)-2 for large v (no exhaustion completed there).
* Structural question registered (d8): is A(j) = {v : a j-set exists} upward
  closed? If so delta(v)<=2 for all v would reduce to MGR values.
  Not decided: A(12) contains 133 (Singer) and all v in [183,210]; whether
  134 is in A(12) (defect 1) was not decided (search aborted).

## Second phase (d8): the 16-mark target 308..342
Symmetry lemma (proof): for v < 482 every 16-element Sidon set has a unit
difference; else some d|v, d>1 divides all differences, the set lies in a coset
of dZ_v and is Sidon in Z_{v/d}, which needs v/d >= 16*15+1 = 241. Hence WLOG
0,1 in S (used in ls2.c).
Computation: no 16-set found at any of 308..319. Best states (NOT solutions):
319: 236 of 240 directed differences distinct ("LS v=319 j=16 none restarts=6
moves=1766992 bestcost=4"), 316: 235 (bestcost=5), 315: 234, 314: 234.
Calibration: the same code decides every 13-mark modulus 211..240 in under a
second, but cannot find a strong 16-set at v=288 where Bose-Chowla (q=17) gives
one; algebraic 16-mark moduli are 255 (BC q=16), 272 (Ruzsa p=17), 273 (Singer
q=16 punctured), 288 (BC q=17).
Referee note (reading a shared file, not my result): m3/work/mksat.py adds, for
each directed difference d, only clauses forbidding two ordered pairs with that
same d; it never forbids d and v-d coexisting, so its models are weak (oriented)
modular rulers, not Sidon sets. 16-mark claims from that pipeline need a
240-difference directed recheck.
