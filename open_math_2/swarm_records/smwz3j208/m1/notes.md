# m1 (swarm smwz3j208): 16-mark Sidon sets in Z_308 — what was established

Question: is there a 16-element S in Z_308 with all 240 ordered differences a-b (a!=b) distinct and nonzero?

Status of this note: NO decision obtained. Everything below is either a proof or an exact computation that was
re-run/self-checked. The direction (descent from the Singer set at 307) is exhausted and fails.

## 1. Product / multiplicative route: dead (proof)

For |A|,|B| >= 2, A x B is never Sidon in a direct product: the difference (0, b1-b2) occurs once for every a in A.
Explicit: A={0,1} in Z_4, B={0,12} in Z_77 give {0,12,77,89} in Z_4 x Z_77 = Z_308 with 0-12 = 77-89 = 296.

Stronger, no Z_4-fibred product can work at all at k=16: two fibres of size 8 would need the
2*C(8,2)=56 ordered within-fibre differences to be 56 distinct nonzero elements of Z_77, i.e. 112 distinct nonzero
residues, but Z_77 has only 76. (Integer mixed-radix Sidon multiplication does not descend to Z_n.)

## 2. Descent from the perfect difference set at 307: exhausted, fails (computation)

Singer set at q=17, n=307, from the GF(17^3) trace with primitive x^3+x+3 (mod 17):
D = {1,13,17,41,73,83,106,177,183,191,192,194,221,228,241,246,267,289}, |D|=18,
306 ordered differences distinct and nonzero (verified).

Marks lie in [0,306] inside Z_308, so two differences collide mod 308 iff they differ by +-308.
Sweep over all 306*307 = 93,942 affine images u*D+b (u unit mod 307, b shift) and all
C(18,16)+C(18,17) = 153+18 = 171 subsets of each: NO 16-subset and NO 17-subset is Sidon in Z_308
(sweep.c; every image has mod-308 collisions that survive deleting any one or two marks).

Also exhausted: the 307*308 translation-times-cut injections x -> x + [x>=c] (inserting one extra gap),
14,467,068 subsets, none Sidon in Z_308 (cut.c).

## 3. Level structure Z_308 = Z_4 x Z_77 (gcd 4,77=1, so a genuine isomorphism): no 2-adic obstruction

Let n_e = |S cap ({e} x Z_77)|, sum n_e = 16. Ordered differences with level-difference c land in {c} x Z_77:
c=0 in 76 nonzero slots, c=2 in 77 slots, c=+-1 in 77 slots each. Hence necessary conditions
  (i) sum_e n_e(n_e-1) <= 76,  (ii) 2(n_0n_2+n_1n_3) <= 77,  (iii) n_0n_1+n_1n_2+n_2n_3+n_3n_0 <= 77.
Exhaustive: 303 of the C(19,3) splits satisfy all three; the balanced split (4,4,4,4) gives 48, 64, 64.
So no counting obstruction at this level. (Note Z_308 is NOT Z_2 x Z_154 since gcd(2,154)=2; the parity split is an
extension, not a product, and the cross values 2*delta+1 mod 308 require |E-O| = 64 as a set in Z_154.)

## 4. Delsarte / LP (negative information)

The flat profile a(0)=k, a(d)=k(k-1)/(n-1) for d!=0 is positive definite (a^(chi) = k - a(d) >= 0) and satisfies
a(d) <= 1 whenever k(k-1) <= n-1, i.e. for k <= 18 at n=308. Hence the two-level Delsarte LP bound at 308 is the
counting bound 18, and no positive-definite f with f(0)=1 can force k <= 15. (Matches m15's d8.) Route A cannot obstruct.

## 5. Searches run (no witness found; no negative proof either)

- tabu / min-conflicts on the 16-subset with cost = 240 - #distinct differences: best cost 13 from random starts,
  best cost 10 from a seed (see 6). Cost 0 = Sidon.
- CP-SAT (ortools) class formulation x_0<...<x_15, c_ij = min(x_j-x_i, n-(x_j-x_i)), AllDifferent over 120 classes:
  no solution for n=308 (or 273) within minutes.
- CP-SAT boolean formulation (b_x, at-most-one pair per difference class, exactly 16): solves (57,8) in 2.8 s,
  fails on (307,18) in 40 s.
- cadical 2.1.2 on a 7,253,041-clause DIMACS encoding of the same (at-most-one per class + cardinality >= 16 + 0 in S
  + reflection break): 4 runs x 380 s, ~36k conflicts each, no result; propagation over 7M clauses is the bottleneck.
- A 15-mark Sidon set at 308 is easy (tabu found one in 7.7 s: {0,13,35,52,89,119,129,138,210,234,242,260,265,280,307});
  the best single-element extension of that set has cost 10, so naive 15+1 does not work.

## 6. Literature data that reframes the question (OEIS A004136)

A004136(n) = least modulus k such that Z_k has an n-element set with all pair sums distinct (= a modular Golomb
ruler / the Sidon condition here): a(15)=a(16)=255, a(17)=273, a(18)=307.
a(16)=255 with explicit lexicographically first set {0,1,3,7,15,26,31,53,63,98,107,127,140,176,197,215}.
So 16 marks are possible well below 308. Also computed here: for k=6 the only n in [31,75] without a 6-mark set is
n=33, and for k=7 every n in [48,95] works — gaps above a(k) are rare. This makes 16 marks at 308 plausible and says
the difficulty is search, not counting.
Tested and rejected: that explicit 255-set (and all 32,640 of its affine images mod 255) in Z_308; the 273-set and all
668,304 (affine image, 16-subset) pairs mod 273 in Z_308; {2^i-1}, {2^i}, i^2, i^3, triangular numbers mod 308;
two-scaled-block ansatz A8 u (v*A8+c) for all v,c. None is Sidon in Z_308.

## What remains
(a) find an explicit 16-mark Sidon set at 308 (most likely it exists), or
(b) a complete enumeration proving none exists (needs a far stronger engine than anything tried here).
