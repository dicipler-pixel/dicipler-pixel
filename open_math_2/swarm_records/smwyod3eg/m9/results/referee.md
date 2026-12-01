# Referee report (m9, direction d13): false lemmas used in the current search space,
# corrected replacements, and exact ground truth for v <= 40

Conventions. B(v) = max{k : k(k-1) <= v-1} = (isqrt(4v-3)+1)//2  (identity verified for v=2..299).
C(v) = max size of A subset Z_v with all ordered differences a-b (a != b) distinct; delta(v)=B(v)-C(v).
"Sidon set" = such an A. All witnesses below were re-checked by an independent brute-force difference
test (work/verify_claims.py).

## 1. FALSE: the CRT / supermultiplicativity lemma  C(ab) >= C(a)C(b)  (gcd(a,b)=1).

Structural proof that the product map cannot work: for gcd(a,b)=1 use Z_{ab} ~ Z_a x Z_b and take
A, B Sidon with |A|,|B| >= 2. For distinct x1,x2 in A and every y in B,
   (x1,y) - (x2,y) = (x1-x2, 0),
one and the same difference for |B| >= 2 pairs. So A x B is Sidon only if |A|=1 or |B|=1.
Numerics (work/fix.py, work/verify_claims.py): with exact C(v) for v <= 40 there are 240 pairs
(gcd(a,b)=1, a,b <= 40, ab <= 2000) with C(a)C(b) > B(ab); smallest: C(3)C(4)=4 > B(12)=3,
then C(3)C(7)=6 > B(21)=5, C(4)C(7)=6 > B(28)=5, C(7)C(8)=9 > B(56)=7, C(13)C(31)=24 > B(403)=20.
Correct replacements (elementary and true):
  (a) d | v  =>  C(d) <= C(v)                                  [subgroup]
  (b) C(Z_a x Z_b) >= max(C(a),C(b)), nothing better is inherited  [A x {0}]
  (c) graph transfer, the only sound CRT statement: if f : Z_a -> Z_b satisfies
      "for every d != 0 in Z_a, x |-> f(x+d)-f(x) is injective", then {(x,f(x))} is Sidon in Z_a x Z_b.
      The injectivity hypothesis cannot be dropped (see item 3).

## 2. FALSE: d3's fibre bound N_d = sum_i c_i c_{i+d} <= b-1.  Correct bound: N_d <= b.

a | v, b = v/a, gcd(a,b)=1, c_i = |A cap (fibre i)| over Z_a. A pair (x,z) with z-x = d (mod a),
d != 0, has z-x in the coset d + aZ_v; that coset has exactly b elements and excludes 0, and distinct
pairs give distinct differences (Sidon), so N_d <= b. The extra -1 is not available.
Exact counterexample (work/verify2.py): v=10, a=5, b=2, A={0,1,3}, c=[1,1,0,1,0], N_2 = 2 = b.
Over all 44 admissible (v,a) pairs with v <= 40: E = sum_i c_i(c_i-1) <= b-1 holds 44/44 (that bound
is correct), N_d <= b-1 holds only 26/44, N_d <= b holds 44/44.
Any UNSAT certificate that assumes "N_d <= b-1" is unsound as stated.

## 3. FALSE: {(x, g^x mod b) : x in Z_a} is Sidon in Z_{ab} under "b prime, a <= b-1, ord_b(g) >= a".

work/lemmas2.py: 141 tested (a,b,g) instances satisfying those hypotheses, 62 are not Sidon.
Smallest: a=3, b=5, g=2 -> {6,7,14} in Z_15, where 14-7 = 6-14 = 7 (mod 15): the difference 7 repeats.
Reason: the x-difference has to agree only mod a, so (x1,x2) can collide with (x1-t, x2-t) unless the
Costas property holds; ord_b(g) >= a does not give it. It does hold in the Costas setting a = b.

## 4. FALSE: the premise "delta(v) = 0 exactly at planar-difference-set moduli v = q^2+q+1".

Exact computation of C(v) for 2 <= v <= 40 (corrected DFS, complete enumeration with 0 in A and
increasing order; independently brute-forced over all C(v-1,k-1) candidate sets for v <= 28):
   delta(v) = 0 for every 2 <= v <= 21;  delta(22) = 1;  delta(v) = 0 for 23 <= v <= 31;
   delta(32) = delta(33) = delta(34) = 1;  delta(v) = 0 for 35 <= v <= 40.
So delta <= 1 throughout [2,40] and delta = 1 exactly at v = 22, 32, 33, 34.
delta = 0 at v = 23, 25, 26, 28, 29, 36, 37, 38, 39, 40, and none of 23, 25, 26, 28, 29, 36, 37, 38,
39, 40 lies in any of the three families (checked by integer arithmetic, work/verify_claims.py):
   e.g. v=23: q^2+q+1=23 needs q^2+q=22 (disc 89), q^2-1=23 needs q^2=24, p^2-p=23 needs disc 93.
Witnesses of size B(v): 23:{0,1,3,8,14}, 25:{0,1,3,7,12}, 26,28,29:{0,1,3,7,12},
36:{0,1,3,8,23,27}, 37:{0,1,3,7,16,26}, 38:{0,1,3,7,17,30}, 39:{0,1,3,7,12,22}, 40:{0,1,3,7,17,28}.

## 5. TRUE and useful (also a bug trap): for even v, v/2 is never a difference.

If x - z = v/2 then z - x = -v/2 = v/2 (mod v), so the pairs (x,z) and (z,x) give the same value.
Verified: 0 violations over all exact maximum sets for even v <= 40. My own first DFS omitted this and
produced phantom witnesses (e.g. a "5-set" {0,1,3,7,12} in Z_22 whose difference 11 occurs twice);
the corrected table above is the result after fixing it. Recommend this check in every search loop.

## Scripts (all run as `cd work && python3 -u <script>`)
referee1.py (B identity), fix.py (exact C(v) for v<=40, supermultiplicativity test), lemmas2.py
(fibre bounds, graph-lemma test, even-v check), verify_claims.py and verify2.py (independent re-checks,
family check, E/N_d counts).
