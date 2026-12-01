# Cyclic Sidon sets / modular Golomb rulers in the band 307..342: reduction, verified tool, and honest status

Member m3, swarm smwz2wff1. Every claim below is labelled PROOF / COMPUTATION / GUESS.
Commands and output lines are reproduced verbatim at the end. Files: `atlas_all_cards.md` (all 211
cards), `proof_checks.txt` (the verification battery), `bin/exmgr.c` (the exhaustive searcher),
`certificate.lean` (kernel-checked finite certificate).

## 0. What was asked and what is delivered

Asked: prove delta(v) <= 2 for all v, i.e. C(v) >= B(v) - 2, where B(v) = max{k : k(k-1) <= v-1}
and C(v) is the largest Sidon set in Z_v. The band v = 307..342 has B(v) = 18; the previous pass
left nine moduli open: 308, 309, 310, 311, 312, 314, 315, 316, 319. A 16-mark Sidon set in Z_v for
each of them closes the band.

Delivered: (i) the exact reduction of the modular problem to an integer Golomb-ruler problem with a
complement-avoidance side condition (PROOF, Lemma 1); (ii) a spread lemma that generalises
Buratti-Stinson Lemma 2.1 and shows exactly why the Singer set at q=17 does *not* settle the band
(PROOF, Lemma 2 + COMPUTATION, Prop. 3); (iii) a validated exhaustive MGR searcher that reproduces
the published MGR(7..10) data exactly (COMPUTATION); (iv) the leave/parity test of Buratti-Stinson
Theorem 3.6 applied to all nine moduli, with no obstruction (COMPUTATION); (v) a kernel-checked
certificate for the Singer set. NOT delivered: any witness or obstruction for the nine moduli. I make
no negative claim: a timeout is not a nonexistence proof.

## 1. Lemma 1 (the reduction). PROOF

Let v >= 2, let S = {x_0 < x_1 < ... < x_15} be 16 integers with 0 <= x_i <= v-1, and let
D = {x_i - x_j : i > j} be its 120 positive distances.

S is a Sidon set in Z_v (all 16*15 = 240 directed differences x_i - x_j mod v distinct) if and only if

  (a) |D| = 120 (S is an integer Golomb ruler), and
  (b) no two elements of D (not necessarily distinct) sum to v.

Proof. The directed differences are exactly +d and -d for d in D, taken mod v. Since 0 < d <= v-1,
the 120 residues {d} are distinct mod v and so are the 120 residues {-d}. A collision can only be
d = -d' mod v, i.e. d + d' = v (this includes d = d' when v is even), or d = d' with d != d', which
is (a). Conversely if (a) and (b) hold there is no collision. QED

Consequence: a 16-mark Sidon set in Z_v is the same object as an integer Golomb ruler of order 16,
of length <= v-1, whose 120 distances form an independent set of the perfect matching d <-> v-d on
{1,...,v-1}. This is the form in which the search is run. It also shows that the condition is a
*matching-independence* condition on the distance set, so only distances > v/2 are dangerous.

## 2. Lemma 2 (spread). PROOF

Let S be a Sidon set in Z_m whose representatives 0 <= x < m satisfy |x_i - x_j| <= L for all i,j.
Then S is a Sidon set in Z_v for every v >= 2L+1.

Proof. The directed differences are integers in [-L,L]. If two of them are congruent mod v, their
difference is a nonzero multiple of v of absolute value <= 2L < v. Contradiction. QED

Buratti-Stinson Lemma 2.1 is the case where L is the length of a Golomb ruler. The general form is
what is needed here because a difference set in Z_m need not be an integer ruler of length m-1: its
*distance spread* L can be much smaller than its diameter.

## 3. Proposition (the Singer set does not lift to the band). COMPUTATION

The Singer difference set for q = 17 is
S = {0,1,9,15,86,109,119,151,175,179,191,210,232,253,258,271,278,305} in Z_307. Verified: 18 marks,
306 distinct directed differences (a perfect difference set). Its 153 positive distances are distinct
but max(D) = 305, so Lemma 2 gives only v >= 611, and Lemma 1's condition (b) fails immediately in
Z_308: 9 - 232 = 86 - 1 = 85 (mod 308). Over all 153 sixteen-element subsets of S the *minimum*
number of colliding directed-difference pairs is 25 at v=308, 34 at 309, 32 at 310, 28 at 311, 26 at
312, 26 at 314, 20 at 315, 24 at 316, 26 at 319. The tempting argument "every nonzero residue mod 307
occurs once, hence every positive distance is <= 153, hence the set is Sidon in every Z_v with
v >= 307" is FALSE: a pair whose difference is r mod 307 has integer distance r *or* 307-r. I record
this because it is the one error that would make the whole band look trivial.

## 4. The exact searcher and its validation. COMPUTATION

`bin/exmgr.c` is a depth-first search for k marks in Z_v, marks increasing with first mark 0,
maintaining the set of used directed differences, pruned by (i) the optimal-Golomb-length bound
G(m) for the remaining m marks, (ii) the exact side condition of Lemma 1(b) including the
self-pair 2x = S_i + S_j + v, and (iii) the scaling canonicity test: at every node the partial set
must be lexicographically least among its images a*S (a a unit of Z_v). Pruning (iii) is sound:
if a*P < P first differs at index t then a*Q has t+1 elements below P_t while Q has only t, for
every extension Q of P; so non-canonical prefixes have no canonical extension.

Validation against the published exhaustive results (Buratti-Stinson 2020 Table 1; Gordon 2024
MGR(12..15)):
  MGR(7)  = {v >= 48}:     v=43 -> NOSOL (1066 nodes),  v=48 -> FOUND 0 1 3 15 20 38 42
  MGR(8)  = {57} u {v>=63}:v=57 -> FOUND 0 1 3 13 32 36 43 52
  MGR(9)  = {73,80} u {v>=85}: v=74 -> NOSOL (81388 nodes), v=80 -> FOUND 0 1 3 9 22 27 34 38 66
  MGR(10) = {91} u {v>=107}: v=91 -> FOUND, v=92 -> NOSOL (661184 nodes), v=100 -> NOSOL (1997353)
All six verdicts agree with the published sets. So the searcher is exact on this range.

## 5. Buratti-Stinson Theorem 3.6 on the nine moduli. COMPUTATION

For v = k^2-k+2l with k=16 (so v = 240+2l) the theorem requires a perfect square among
k-2l+4i (v = 0 mod 4) resp. k-2l+2+4i (v = 2 mod 4), 0 <= i <= l-1:
  v=308: l=34, squares 0,4,16,36,64 admissible -> no obstruction
  v=310: l=35, same -> no obstruction
  v=312: l=36, same -> no obstruction
  v=314: l=37, same -> no obstruction
  v=316: l=38, same -> no obstruction
  v=309,311,315,319 are odd: v - 240 is odd, the theorem does not apply.
So the leave/parity method gives no obstruction for any of the nine. This is a real check, not an
assumption: the admissible i are i = 13,14,17,22,29 for l=34, etc.

## 6. Status of the nine moduli: open, with the evidence stated

No 16-mark Sidon set was found for any of the nine moduli. What was tried, all failing:
- `bin/exmgr` (exact DFS, canonicity): v=308 for 230 s; v=313 and v=317 for 100 s each. The same
  searcher fails at 313 and 317, which are NOT among the nine open moduli, so the earlier pass must
  have settled them by a method other than this search order. That is the key diagnostic: the failure
  is a property of my search order, not evidence of nonexistence.
- randomised DFS with {0,1} normalisation and restarts (`bin/rdfs`), tabu and min-conflicts local
  search on the collision count (`bin/tabu2`, `bin/mc`, `bin/mconf`), CP-SAT with 16 positions, 120
  all-different differences and all 7140 "no two distances sum to v" constraints (`bin/cpsat2.py`),
  Golomb-preserving local search from the optimal 16-mark ruler 0,1,4,11,26,32,56,68,76,115,117,134,
  150,163,168,177 (`bin/gls`, `bin/gls2`), the exhaustive quadratic family {ak+bk^2 mod v} over all
  v^2 parameter pairs (`bin/quad`), and a two-cluster family A u (t+B) with |A|=4 (`bin/two`).
- The obstruction to exhaustion is measured, not guessed: the number of canonical partial Sidon sets
  in Z_308 with minimum mark 0 is 4.2 million already at size 5 (memory cap hit), so a complete
  search at size 16 by this route is out of reach; a negative result here would need a new argument,
  not more machine time.

Best partial numerical facts obtained (all COMPUTATION): the optimal 16-mark integer Golomb ruler
above has, as a subset of Z_v, exactly 4 colliding pairs at v=311 and is a local minimum under all
Golomb-preserving single-mark moves; the best sixteen-element subset of the Singer set has >= 20
colliding pairs at every one of the nine moduli. So the band is not reachable by perturbing either
known structure with single-mark moves.

## 7. Atlas mapping (see atlas_all_cards.md for all 211 cards)

Six bridges carry a transferring mechanism: B37 "a finite count makes it finite" (finite certificate),
B77 "the dictionary's extremal limit is a packing number" (B(v) is that packing number), B104
"silence is certified by finitely many moments" (second-moment obstruction), B103 "three cumulants
recover three transmissions" (Newton identities = moment-to-count, the computation side of B104),
B132 "a probe set either certifies the target or leaves an invisible perturbation" (the logical form
of any completeness argument), B146 "a balanced replication carries the seed to every multiple"
(= the divisibility lifting Sidon in Z_m => Sidon in Z_{mt}). Three transfer as argument structure:
B60 (saturation of a counting bound is structural; the converse fails -- exactly delta(v)), B76
[grade C] (a counting bound that is not attained), B188 (a finite rational certificate of excess over
a proven bound -- the model for a negative certificate). B128 is the only card whose content is
arithmetic in a cyclic group Z_d (clock and shift), and it is adjacent only. No Atlas bridge carries
a construction or an obstruction for cyclic Sidon sets. All ten grade-C cards were read individually;
only B76 and B77 bear on the problem.

## 8. Reproduction

    python3 bin/singer2.py                 # builds and verifies the Singer set
    python3 - <<'PY' ... PY                # the battery in proof_checks.txt
    ./bin/exmgr 91 10 1 ; ./bin/exmgr 92 10 1 ; ./bin/exmgr 100 10 1
    ./bin/exmgr 74 9 1 ; ./bin/exmgr 80 9 1 ; ./bin/exmgr 43 7 1 ; ./bin/exmgr 48 7 1
    ./bin/exmgr 308 16 1                   # times out: NOT a negative result
