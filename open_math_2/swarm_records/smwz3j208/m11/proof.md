# Structural lemmas on k-mark MGRs (Sidon sets) in Z_308 — direction d7 (m11)

Convention. S subset Z_n is an MGR of size k (the problem's "Sidon set": all k(k-1)
directed differences a-b, a != b, distinct and nonzero). N=308, M=154, all arithmetic
in the stated group.

## Lemma 1 (self-inverse class is unusable)
n even, S an MGR. No two elements of S differ by n/2.
Proof. If a-b = n/2 then b-a = -(a-b) = n/2 as well, so the two ordered pairs (a,b)
and (b,a) give the same directed difference; distinctness fails. []
Corollary at n=308: the class {154} carries NO pair, so only 153 of the 154 classes are
usable and C(k,2) <= 153 (slack at k=16 is 33, not 34). Any search whose cost is
sum_c max(0,cnt_c-1) over c=1..154 silently accepts one distance-154 pair and is unsound.

## Lemma 2 (exact mod-4 sector counts)
Let s_a = #{x in S : x = a mod 4}, a in Z_4. Classes of differences by residue mod 4:
 residue 0 : {4,304},{8,300},...,{152,156}                          -> 38 classes
 residue 2 : {2,306},...,{150,158}, plus the self-inverse {154}     -> 38 usable classes
 residue odd: 154 odd residues, none self-inverse                   -> 77 classes
(38+38+77 = 153 usable). A pair's difference is 0 mod 4 iff its members are congruent
mod 4, is 2 mod 4 iff their residues differ by 2, is odd otherwise. Since distinct pairs
use distinct classes:
   (i) sum_a C(s_a,2) <= 38,  (ii) s_0 s_2 + s_1 s_3 <= 38,  (iii) (s_0+s_2)(s_1+s_3) <= 77.
(i)+(ii)+(iii) counts all C(k,2) pairs, so equality in all three = every usable class used.
Same lemma in CRT form Z_308 = Z_4 x Z_77 (x |-> (x mod 4, x mod 77)): the four fibres are
exactly the residue classes mod 4, sectors (0,.), (2,.), (+-1,.) have 38, 38, 77 classes.

Exact enumeration of (s_0,s_1,s_2,s_3) satisfying (i),(ii),(iii), sum = k, up to the
order-8 symmetry (rotation of Z_4 and reversal):
  k=16: 303 raw, 46 classes;  none tight;  example (4,4,4,4): 24/38, 32/38, 64/77.
  k=17: 184 raw, 27 classes;  none tight;  example (4,4,4,5): 28/38, 36/38, 72/77.
  k=18:   8 raw,  1 class:  (2,4,5,7) with 38/38, 38/38, 77/77 -- ALL THREE TIGHT.
So no counting obstruction for k <= 18 (the brief's parity splits are all still alive:
e = s_0+s_2 = 4 occurs, e.g. (0,6,4,6)), but at k=18 the profile is forced to (2,4,5,7)
with every usable class used exactly once, and (e,o) = (7,11).

## Lemma 3 (folding: injection into Z_154, and a GF(2) criterion)
Write each x in Z_308 uniquely as x = t + 154*eps, t = x mod 154 in [0,153], eps in {0,1}.
Let pi(x) = t, T = pi(S).
(a) (Lemma 1) pi is injective on S: |T| = k, S is a graph over T.
(b) For t != u in T put delta = (t-u) mod 154 in [1,153], m = [t<u]. Then
      (t+154 eps_t) - (u+154 eps_u) = delta + 154 (eps_t - eps_u - m),
    so the Z_308 class of the pair {t,u} depends only on the Z_154 class {delta,154-delta}
    and on the bit b = eps_t + eps_u + m (mod 2). Only two classes of Z_308 lie over each
    Z_154 class, so:
      (b1) every class of Z_154 carries at most 2 pairs of T;
      (b2) for each class carrying exactly 2 pairs {t,u}, {v,w}, orient each pair so that
           (first - second) = delta (mod 154) and let m_1, m_2 be its [first<second] bits;
           the Sidon condition is exactly the GF(2) equation
              eps_t + eps_u + eps_v + eps_w = 1 + m_1 + m_2   (mod 2).
    Conversely (b1)+(b2) for all doubled classes imply S is an MGR.
Consequences at k=16: 120 pairs over 77 classes with multiplicity <= 2 forces at least
   2*43 + 1*34 = 120, i.e. x doubled + y single with x+y<=77, 2x+y=120  =>  x = 43 + z,
   y = 34 - 2z, z >= 0: at least 43 equations in 16 unknowns, i.e. a heavily overdetermined
   GF(2) system; a solution is a very special 16-subset of Z_154.
At k=18: 153 pairs, capacity 2*77 = 154. Counting unordered pairs: 76 classes doubled and
   exactly one class single. Refined: the single class must be {77}, because the element 77 of
   Z_154 is its own negative, so it occurs twice as a directed difference as soon as a single
   pair sits in that class. Hence every nonzero element of Z_154 occurs exactly twice as a
   projected difference:
   ** 18 marks in Z_308  <==>  T subset Z_154 is a (154,18,2) cyclic difference set  **
   (the "biplane of order 16" parameter set; the lift also needs the GF(2) system of (b2) to
   be consistent, so the arrow back needs that extra check). The order-2 character of Z_154
   then gives sum_delta m_delta chi(delta) = 4 sum_c chi(c) - 2 chi({77}) = -2, hence
   (a-b)^2 = 18 - 2 = 16 with a,b = #even,#odd marks of T, i.e. {a,b} = {7,11}: consistent,
   so k=18 is NOT excluded by counting or by this character. Excluding it would require
   proving nonexistence of a cyclic biplane of order 16, which is a classical open question.
Validation (computation, not proof): for the 15-mark MGR
   {7,31,43,46,47,52,74,81,106,123,136,187,224,243,257} in Z_308 (210 distinct directed
   differences, verified by verify.py) the criterion reproduces: 15 distinct projections,
   73 classes, max multiplicity 2, 32 doubled classes, GF(2) system 32 equations, rank 15,
   consistent. []

## Lemma 4 (integer-ruler criterion; equivalent formulation used for search)
For S subset [0,307], S is an MGR in Z_308 iff (a) the 120 positive integer differences are
pairwise distinct, (b) no two of them sum to 308, (c) 154 is not a difference.
Proof. Two directed differences agree mod 308 iff they agree as integers in (-308,308) or
differ by +-308; the latter is d_1 + d_2 = 308 with d_1 > 0 > d_2; and d = -d iff d = 154. []

## What is NOT proved here
No witness for k=16 at 308 was found (see search_log.md), and no obstruction is proved.
The counting of Lemma 2 does not obstruct k <= 18; Lemma 3 shows the k=16 problem is
equivalent to a 16-subset of Z_154 with class-multiplicity <=2 and an overdetermined
consistent GF(2) system, which is a finite but still hard search space.
