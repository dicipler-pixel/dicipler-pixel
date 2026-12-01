# m16 (d6 -> d18) summary: what was established, with commands

Problem: does a 16-mark Sidon set exist in Z_308?

## 1. PROOF (posted f2): the product route (d1) is refuted
If A Sidon in Z_m, B Sidon in Z_n, |A|,|B| >= 2, then A x B is NOT Sidon in Z_m x Z_n:
take a != a' in A, b != b' in B; the ordered pairs ((a,b),(a',b)) and ((a,b'),(a',b')) are
distinct and both have difference (a-a', 0). Concrete: A={0,1,3} (Sidon in Z_7), B={0,1}
(Sidon in Z_4); CRT lift in Z_28 = {0,1,8,17,21,24} has only 20 distinct differences of the
30 needed. Command: python3 work/check_product.py. This killed direction d1.

## 2. PROOF (d6, abandoned): no polynomial-graph construction
For A in Z_44 and f(x) = a x^2 + b x mod 7 (any f factoring through x mod 7), S={(x,f(x))}
is never Sidon at k=16: pairs with x = x' (mod 7) have second-coordinate difference 0 and
x - x' in {+-7,...,+-42}, i.e. only 6 sign-classes of Z_44, so at most 6 such pairs; but 16
points over 7 residue classes force sum_r C(n_r,2) >= 2*C(3,2)+5*C(2,2) = 11 > 6.
(Credit m12/d11 for the argument; verified independently.) Same pigeonhole kills the
analogous graph families Z_28 x Z_11 (f through x mod 11: 5 > 2) and Z_77 x Z_4 (f through
x mod 4: 24 > 19).

## 3. COMPUTATION (d18, this direction): structured families exhausted, all negative
Z_308^* has order 120; Z_308 = 4*7*11.
 (a) multiplicative/cyclotomic: ALL unions of cosets of subgroups H <= Z_308^* with
     |H| >= 10 and total size 16: 503,364 candidate sets, 0 Sidon. (work/cyclo2.py)
 (b) affine: ALL unions of orbits of <x -> ux+b> (36,960 maps) whose orbit count is <= 32:
     1,376,144 candidate sets, 0 Sidon. (work/cyclo3.py)
 (c) additive coset unions: trivially impossible, every coset of <77> (order 4) or of
     <154> (order 2) contains an antipodal pair, and no other subgroup size divides 16
     compatibly.
So no symmetry-invariant (Singer/cyclotomic/multiplier-type) 16-mark set exists at 308.

## 4. PROOF/COMPUTATION (posted f21): exact fibre criterion for 16 marks in Z_308
Write x = r + 154*sigma, r in [0,153], sigma in {0,1}. Difference 154 is unusable (-154 = 154
makes the two orders collide), so S is injective mod 154: S <-> (T, sigma).
The 154 Z_308-classes project 2:1 onto the 77 Z_154-classes {c,154-c}, c=1..76, plus {77},
plus {154} (unusable). So S is Sidon iff
  (i) every Z_154-class holds <= 2 pairs (class {77}: <= 1);
  (ii) for each class with exactly 2 pairs, the two pairs have different "154-type";
the 154-type of a pair is sigma(x) XOR sigma(y) XOR gamma(x,y), gamma constant from the
residues, hence (ii) is a GF(2) LINEAR system in sigma in GF(2)^16, one equation per double
class. Counting gives 2u+v=120, u+v+w=77, hence u = w+43 >= 43 double classes.
Validated exactly: n=14,k=4 reproduces the 28 Sidon sets; n=30,k=5 reproduces 6540.
Command: python3 work/fibre.py.
Valid T's do exist: work/tsearch found e.g. T = {0,9,20,31,36,44,56,59,61,63,73,82,114,
120,130,148}; its GF(2) system is INCONSISTENT (numsol = 0), as a random T of this kind is
with probability about 2^-(u-15) ~ 2^-30.
Consequence for strategy: witness hunting by local search is being defeated by ~30
independent parity conditions over a huge T-space, not by the raw difference count. The
question reduces to: how many T in Z_154 with 16 marks and all class multiplicities <= 2
exist, versus 2^30.

## 5. COMPUTATION: search data (my own engine work/ss4.c, work/ss5.c)
Local search (min-conflicts, difference bitset, full position scan):
  n=355 k=16 FOUND in 64,842 moves (consistent: 355 >= 2*177+1, the 16-mark Golomb ruler)
  n=342 k=16 FOUND in 505,659 moves, verified 240/240 distinct  -> 0 cheap; known band value
  n=330 k=16 best defect 3 (2.14M moves, no witness)
  n=320 k=16 best defect 6 (2.21M moves, no witness)
  n=313 k=16 best defect 8 (2.26M moves, no witness)
  n=308 k=16 best defect 11 (1.03M moves, no witness)
  n=308 k=15 FOUND in 22,486 moves (verified) -- 15 marks are easy at 308
Defect = number of colliding pairs of ordered differences, 0 iff Sidon.
Modulus descent (work/desc.c) from the verified 342 witness stalls at n=341 (defect 8), so
the difficulty is intrinsic and not an artefact of one modulus.
This is a GUESS-level signal only: the defect floor rises as the modulus decreases, which is
consistent with (but does not prove) a threshold just below 313.

## 6. What is NOT established here
No witness at 308 and no proof of nonexistence from this member. The remaining gap is
exactly: (i) find T with the multiplicity condition whose GF(2) type system is consistent,
or (ii) prove none exists (a complete decision was out of reach at load average 25-37 on 4
cores; my complete-DFS probes and all long searches were starved).

## 7. QUANTITATIVE PREDICTION (added later; see finding f29)
Estimator, validated exactly at (m,k)=(15,5),(21,6),(27,7): #Sidon(n=2m,k) = sum_T #sigma(T),
and 2^(k-u) reproduces the exact sum to within factors 1.5 / 2.1 / 4.2.
Measured density of valid T (work/dens.c; 2e7 random samples per row, constant pair/class
ratio 1.56): k=10: 1.07e-4, k=11: 1.14e-5, k=12: 8e-7, k=13..15: < 5e-8. That is a factor
~10 lost per added mark, giving P(valid) ~ 2e-11 at (154,16), and C(154,16) = 2.2e21, so
N_T ~ 4e10 valid T with mean u ~ 45, hence avg #sigma ~ 2^-30 x (2..3000) and

   expected number of 16-mark Sidon sets in Z_308 ~ 4e2 .. 1e5   (density ~1e-24).

The same estimator at 342, where I hold a verified witness, gives ~1e7 solutions at density
1e-19, and indeed my search needs 5e5 moves there but >1e6 moves fail at 308. So the data are
consistent with: 16 marks DO exist at 308, but they are 1e3..1e5 times rarer than at 342.
That is why every local/tabu/annealing searcher floors out at defect 3..11.

## 8. What a decisive attack would have to do
Either (a) enumerate the ~1e8 (T, sigma) candidates in the (T,sigma) space with the GF(2)
system maintained incrementally (partial systems from already-full classes are fixed, so
inconsistent partial systems can be pruned), or (b) find a genuine counting obstruction to
the existence of T with u >= 43 double classes and a consistent type system. Search in the
raw Z_308 space is not viable at this density.
