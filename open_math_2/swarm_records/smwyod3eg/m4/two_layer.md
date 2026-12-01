# Two-layer (even-modulus) constructions for Sidon sets in Z_v

Direction d11 (member m4). Everything below is either labelled PROOF or COMPUTATION.
All numbers come from scripts in this directory (`verify_two_layer.py`, witnesses in
`two_layer_witnesses.json`).

## 0. Notation

v = 2m. A set S in Z_v is *Sidon* if the k(k-1) ordered differences a-b (a!=b) are
pairwise distinct; B(v) = max{k : k(k-1) <= v-1}; delta(v) = B(v) - C(v).

## 1. Lemma (two-layer, integer-ruler form). PROOF.

Let m >= 2, L <= m/2, and let A0, A1 be subsets of {0,1,...,L-1} such that

 (i)  each Ai has all its nonzero integer differences distinct (an integer Golomb ruler);
 (ii) no nonzero integer difference of A0 equals +-(a nonzero integer difference of A1);
 (iii) A0 cap A1 = empty.

Then S = A0 union (m + A1) is a Sidon set in Z_{2m} with |S| = |A0| + |A1|.

Proof. |S| = |A0|+|A1| because A0 in [0,L) and m+A1 in [m,m+L). Let V = a-a'
(a,a' in A0, a!=a'), V' = b-b' (b,b' in A1), W = (a-b)-m, W' = m+(b'-a').
Differences of S are exactly {V} u {V'} u {W} u {W'}. We have |V|,|V'| < L <= m/2 and
|W|,|W'| in (m-L, m+L) c (m/2, 3m/2). (a) V-values are mutually distinct by (i);
likewise V'. V != V' by (ii). (b) V != W, V != W' mod 2m: V is in (-m/2,m/2), whereas
W,W' lie in (m/2,3m/2) or (-3m/2,-m/2) (reduce mod 2m), and these arcs are disjoint from
(-m/2,m/2); the only possible coincidences V = W - 2m or V = W' + 2m land in
(-3m/2,-m/2) resp. (m/2,3m/2), again outside (-m/2,m/2). (c) W = W'' iff a-b = a'-b';
that forces a-a' = b-b' != 0 (or b=b',a=a'), contradicting (ii), unless both pairs
coincide. W = -m (i.e. a=b) and W' = m (b'=a') would give the same residue, which is
excluded by (iii). Any other cross coincidence forces a-b+a'-b' = 2m, impossible since
the left side is < 2L <= m. QED

Consequence (PROOF): writing k_i = |A_i|, condition (ii) gives the counting constraint
k0(k0-1) + k1(k1-1) <= 2L-2 <= m-2, and therefore
	k0+k1 <= sqrt(2m+2) - 1 + O(1),
i.e. the two-layer shape is *asymptotically optimal* (it can reach sqrt(2m) = sqrt(v)),
and it can never reach more.

## 2. Counting facts for two-layer sets. PROOF.

The difference sets D0 = {a-a' : a!=a' in A0} and D1 = {b-b' : b!=b' in A1}, taken in
Z_m (not Z_{2m}), are disjoint subsets of Z_m \ {0}; otherwise a-a' = b-b' gives the
same residue from two different ordered pairs of S. Hence

	k0(k0-1) + k1(k1-1) <= m-1,   k_i = |A_i|.				(*)

(*) is the same budget as for a perfect difference set in Z_m, so the two-layer shape is
*asymptotically optimal*: maximised at k0 ~ k1 it gives k0+k1 <= sqrt(2m)+1 = sqrt(v)+1.
Being perfect, i.e. k0+k1 = B(2m), is NOT excluded by (*): with k0 = k1 = j it needs
m >= 2j^2-j+1 (from B(2m) = 2j) while (*) only needs m >= 2j^2-2j+1, so e.g. (j,m) =
(3,16) passes both. I make no claim here about perfect two-layer sets; all certificates
below are for size B(v)-2. (Section 4 prints (*) for every recorded witness.)

## 3. Necessary conditions for the modular (non-interval) form. COMPUTATION.

The 88 witnesses below were NOT restricted to integer rulers: they were searched as
arbitrary A0,A1 in Z_m satisfying "S = A0 u (m+A1) is Sidon in Z_2m". Each one is
re-verified from scratch by `verify_two_layer.py` (direct O(k^2) difference test).
So the certificates do not depend on Lemma 1 being the only route.

## 4. Certified even moduli. COMPUTATION.

For every even v in the list below, `two_layer_witnesses.json` holds (m, k, A0, A1)
with m = v/2, k = B(v)-2 = |A0|+|A1|, A0,A1 in [0,m), A0 cap A1 = empty, and
S = A0 u (m+A1) a Sidon set of size B(v)-2 in Z_v. Hence delta(v) <= 2 for those v.

 v = 14,16,...,156 (all even v from 14 to 156),
 and additionally 160,162,164,168,170,172,174,176,178,180,182,204,206,208,210,238.
 Total 88 even moduli, largest v = 238.

So delta(v) <= 2 is certified by two-layer witnesses for all 72 even v in 14..156
and for 16 further even v (160,162,164,168..182,204..210,238), 88 moduli in total.
The moduli 158,166,184..202,212..236 were NOT resolved here: the greedy search of
section 3 failed on them, which is a failure of the search, not a proof of
nonexistence. No claim is made about them.

## 5. What is NOT established here.

 (a) No infinite family: Lemma 1 reduces delta(2m) <= 2 to the existence of two integer
     Golomb rulers in [0,m/2) with disjoint difference sets, and the two difference
     sets must be disjoint subsets of Z_m minus 0, which at the certificate sizes uses
     75-80% of the budget (*) (e.g. 72 of 118 at m = 119); every explicit one-parameter
     construction tried fails: dilating one layer by a unit, the mixed radix family
     {i*d + (i^2 mod d)}, and using subgroups as a cheap layer. Subgroups are worthless
     because a subgroup is never a Sidon set: for H <= Z_m, H-H fills H with
     multiplicity |H| (e.g. {0,4,8} in Z_12 gives 4-0 = 8-4).
 (b) No obstruction is proved for odd v, and nothing here touches the least v with
     delta(v) >= 3.
