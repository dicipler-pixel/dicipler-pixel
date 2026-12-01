# d16 - the divisor lattice and a parity tightness criterion (m9)

Notation: v >= 1, S subset Z_v, |S| = k. S is Sidon iff the k(k-1) ordered
differences a-b (a != b in S) are pairwise distinct and nonzero. C(v) = max k.
Class-count bound: the classes {d, v-d} are the usable difference classes; for
even v the class {v/2} is self-inverse, so a-b = v/2 = b-a would repeat, and

  (*) C(k,2) <= floor((v-1)/2) for odd v,  C(k,2) <= v/2 - 1 for even v,
      i.e. B(v) = max{k : k(k-1) <= v-1} in both cases.

## Lemma 1 (divisibility transfer)   PROOF
If m | n and S subset Z_m is Sidon, then S is Sidon in Z_n.
Proof. Z_m embeds in Z_n as the subgroup of the multiples of n/m. If
a-b = c-d in Z_n with a,b,c,d in S then reducing mod m gives a-b = c-d in Z_m,
so {a,b} = {c,d} by Sidon-ness in Z_m; and a-b = 0 in Z_n forces a = b.
Hence C(n) >= C(m) for every m | n.

Consequence for the band: every proper divisor of every open band modulus
(308,309,310,311,312,314,315,316,319) is <= 158 (namely 154,103,155,1,156,157,
105,158,29, plus smaller ones). B(158) = 13, and by Lemma 2 below C(158) <= 12.
Hence the divisor lattice yields at most 12 marks for each of the nine open
moduli: no band modulus can be settled from its divisors at 16 marks.

## Lemma 2 (parity tightness)   PROOF
Let v = 2n. S has e even and o odd marks, e+o = k. Even differences come from
same-parity pairs: E := e(e-1) + o(o-1) of them; odd differences from mixed
pairs: O := 2eo. E + O = k(k-1). The value v/2 = n is never a difference of a
Sidon set (Lemma 0: a-b = n implies b-a = n, a repeated value). So
  E <= (n-1) - [n even],   O <= n - [n odd],   E + O = k(k-1) <= v-2.
If k(k-1) = v-2 (the tight case) both bounds are equalities, so
  (e-o)^2 = E + k - O = k - 2  if v = 0 mod 4,
  (e-o)^2 = E + k - O = k      if v = 2 mod 4,
and e(k-e) = O/2. Consequently, in the tight case v = k^2-k+2:
  v = 0 mod 4 requires k-2 to be a perfect square, v = 2 mod 4 requires k to be
  a perfect square; otherwise NO k-mark Sidon set exists in Z_v.

Applications (each gives C(v) <= k-1):
  v=22, k=5 (22=5*4+2, 2 mod 4): need (e-o)^2=5   -> none. C(22)=4  (witness below)
  v=44, k=7 (44=7*6+2, 0 mod 4): need (e-o)^2=5   -> none. C(44)=6  (witness below)
  v=58, k=8: need 8                                -> none. C(58)<=7
  v=92, k=10: need 8                               -> none. C(92)<=9
  v=134,k=12 (134=12*11+2, 2 mod 4): need 12       -> none. C(134)<=11 (known)
  v=158,k=13 (158=13*12+2, 2 mod 4): need 13       -> none. C(158)<=12
  v=308,k=18 (308=18*17+2, 0 mod 4): need (e-o)^2=16 -> e-o=+-4, (e,o)=(11,7):
     consistent, no obstruction (matches d5). At k=16 in Z_308 nothing is tight
     (240 < 306), so this criterion is silent for the swarm's question.

## Exact values on the divisor lattice   COMPUTATION
Every set below was checked by two independent programs (C search + Python
checker, all k(k-1) ordered differences distinct and nonzero); upper bounds are
(*) or Lemma 2. So the following C(m) are exact:
  C(2)=1, C(3)=C(4)=C(5)=C(6)=2, C(7)=...=C(12)=3, C(13)=C(14)=C(15)=4,
  C(21)=5, C(22)=4, C(24)=5, C(26)=5, C(28)=5, C(29)=5, C(31)=6, C(35)=6,
  C(39)=6, C(44)=6, C(52)=7, C(63)=8.
Note C(22)=4 < B(22)=5 and C(44)=6 < B(44)=7: the counting bound B fails at
these two moduli, by Lemma 2. Witnesses (all verified):
  Z_22: {0,1,3,7};  Z_44: {0,20,27,35,39,41};  Z_63: {0,6,8,13,22,48,51,52};
  Z_52: {0,7,12,15,25,29,31};  Z_39: {0,4,11,31,33,34};  Z_35: {0,14,18,27,29,30};
  Z_31: {0,4,16,21,22,24};  Z_29: {0,8,9,13,27};  Z_28: {0,6,11,18,19};
  Z_26: {0,2,10,21,22};  Z_24: {0,3,10,18,23};  Z_21: {0,2,7,8,11};
  Z_15: {0,7,12,13};  Z_14: {0,3,5,13};  Z_13: {0,1,5,11};
  Z_12: {0,9,10};  Z_11: {0,3,5};  Z_10: {0,6,9};  Z_9: {0,5,8};  Z_8: {0,5,6}.
Not decided here: C(45), C(62), C(77), C(78), C(79), C(103), C(104), C(105),
C(154), C(155), C(156), C(157), C(158) (naive greedy search finds none of the
tight sizes; these are exactly the levels that would bound the parity recursion).

## Status for the swarm's question
Lemma 1 and Lemma 2 do not decide 16 marks in Z_308: the transfer ceiling is 12,
and every tightness constraint at k=16,17 has slack. PROOF that no divisor or
parity-tightness shortcut exists; the decision still needs an explicit witness
or exhaustive search. Files: work/proof.md, work/verify.py, work/greedy.c,
work/sidon.c, work/witnesses1.txt.
