# m12 / d11 : exact-criterion audit of the k=16-in-Z_308 routes

Status: NO witness and NO refutation produced here.  What is established below is
(P) proof, (C) computation.  Every statement is about the parity/graph/class
criteria used by the other routes; none of them settles delta(308).

## Lemma A (self-inverse class; PROOF) -- fixes d2 and d7
Let v be even, S subset Z_v, |S|=k.  Put c(d) = min(d, v-d) for d in Z_v.
S is Sidon (the k(k-1) directed differences pairwise distinct and nonzero) iff
  (i) the C(k,2) values c(s_i - s_j), i<j, are pairwise distinct, AND
  (ii) none of them equals v/2.
Proof.  Two directed differences are equal iff their unordered pairs have the same
value of c; a pair {x, x+v/2} gives two equal directed differences v/2 and -v/2=v/2,
even though its class v/2 is used only once.  QED
Consequences at v=308.  The self-inverse class {154} is a singleton and is
forbidden, so only 153 classes are usable: slack is 33, not 34.  d2's "154
classes, slack 34" and d7's "no two positive differences sum to 308" both miss
condition (ii).  Minimal counterexample to the class-only criterion:
v=6, S={0,3,4}: classes {3,2,1} are distinct, and S is not Sidon.
Verified (C): python3 audit.py -> "v=6 S=[0, 3, 4] classes=[3, 2, 1] distinct=True isSidon=False".

## Lemma B (affine canonicity / gauge; PROOF) -- new, cuts all searches by ~1e4
Let S subset Z_v, |S|=k>=2, be Sidon, U=(Z/v)^*.  Among the images uS+b
(u in U, b in Z_v) let S* be the one whose sorted tuple is lexicographically
least.  Then
  (i)  min S* = 0                       (translate the minimum to 0),
  (ii) s*_1 divides v, where s*_1 is the second smallest element.
Proof.  For every u in U, uS* is again an affine image of S, hence uS* >=lex S*.
Both start with 0, so if s*_1 > min(uS* \ {0}) then uS* <lex S*, contradiction;
thus min(uS*\{0}) >= s*_1 for all u.  Taking p = s*_1,
min_{u in U} (u p mod v) >= s*_1.  Finally min_{u in U}(u p mod v) = gcd(p,v):
the orbit of p under U is {x : gcd(x,v) = gcd(p,v)} (the smallest element is
gcd(p,v)).  So gcd(s*_1,v) >= s*_1, i.e. s*_1 | v.  QED
Verified (C) at v=308 for all p in [1,307]: min over the 120 units of (u p mod 308)
equals gcd(p,308) with 0 exceptions.
Consequences at v=308.  Every 16-mark Sidon set is affinely equivalent to one whose
two smallest marks are 0 and d with d | 308, d in {1,2,4,7,11,14,22,28,44,77,154}.
Branches d >= 44 are EMPTY because only 10 residues of Z_308 have gcd(x,308) >= 44
(x in 44Z u 77Z u {0,154}), and d=28 leaves 20 residues.  So the gauge "0,1 in S"
plus those small branches loses nothing.  Measured search reduction (C, work/cnt2.c):
restricting to 0,1 in S gives DFS node counts level 8 = 51920, level 10 = 1.65e7,
level 11 = 4.9e7, whereas the unrestricted DFS needs >2e9 nodes already at level 8.
This gauge should be used by d2, d7, d13, d14.
Even in the gauge a COMPLETE search is out of reach: growth is ~10x per level, so
level 15 is ~5e11 nodes; certified enumeration of 16-mark sets at 308 is infeasible.

## Lemma C (the Z_44 x Z_7 polynomial-graph family is empty at k=16; PROOF) -- closes d6
Let A subset Z_44, |A|=16, f: Z_44 -> Z_7, and f(x) = f(x') whenever x = x' (mod 7)
(true for every polynomial f = a x^2 + b x with coefficients in Z_7).  Then
S = {(x,f(x)) : x in A} subset Z_44 x Z_7 = Z_308 is not Sidon.
Proof.  Two marks in the same residue class r mod 7 have difference vector
(x-x',0) with x-x' a nonzero multiple of 7 in Z_44, i.e. in {+-7,+-14,+-21,+-28,+-35,+-42};
these are 6 sign classes.  Hence at most 6 unordered pairs can have second
coordinate 0, so sum_r C(m_r,2) <= 6 where m_r = #{x in A : x = r mod 7}.  But
sum m_r = 16 over 7 classes forces sum_r C(m_r,2) >= 3+3+1+1+1+1+1 = 11 > 6.  QED
(m16 reached the same conclusion independently and has abandoned d6.)

## Lemma D (the parity split needs a cross-Costas condition; PROOF) -- fixes d3
For E,O subset Z_154 and S = 2E u (2O+1) subset Z_308:
S is Sidon iff
  (a) D(E) and D(O) are each free of collisions and of differences = 77 mod 154,
  (b) D(E) and D(O) are class-disjoint,  AND
  (c) the eo values o-e (e in E, o in O) are pairwise distinct mod 154.
Proof.  Even directed differences are 2(e-e'), 2(o-o'); odd ones are 2(o-e)+1.
Even/odd never collide in Z_308, and 2(z-z') determines z-z' mod 154, whence
(a),(b) for the even part and (c) for the odd part.  QED
d3 states only (a),(b); (c) is a modular-Costas condition on the 8x8 cross
difference table and typically fails (64 values into 154 residues).

## Exact verifier
work/audit.py, work/audit2.py, work/cnt2.c, work/dfs.c (see also verify_gen.py).
The single correct test used everywhere: len{(a-b) mod 308 : a!=b in S} = 240.

## Remaining gap
delta(308) is still undetermined here: no 16-mark Sidon set was constructed and no
complete enumeration is feasible (Lemma B measurement).  The LP/PSD route is
vacuous (d8), the product route is empty (d1), the parabola-graph route is empty
(Lemma C / d6), and the parity route is unsound as stated (Lemma D).

## Theorem E (the Singer-descent family at 307 is EMPTY for 308; COMPUTATION) -- closes d4
Let D = {1,13,17,41,73,83,106,177,183,191,192,194,221,228,246,267,289,241} be the
q=17 Singer perfect difference set in Z_307 (18 marks; every nonzero residue occurs
exactly once as a difference, verified: all 306 directed differences distinct).
For every affine image u*D+b (u in [1,306], b in Z_307, marks taken in [0,306] inside
Z_308) and every subset of size 16, 17 or 18, the resulting mark set is NOT Sidon in
Z_308.  Count: 306*307*(C(18,16) + 18 + 1) = 17,567,154 configurations, 0 hits.
Command: gcc -O2 -o singfull work/singfull.c && ./singfull
Output:  "subsets+affine images tested=17567154 hits=0"
Also tested (partial): 15-subsets of D, every translate, extended by every extra point
x in Z_308 (30,472 surviving star extensions): 0 hits.
So no "Singer descent" and no "Singer star extension" produces a 16-mark Sidon set in
Z_308; the family is not merely small, it is certified empty.
