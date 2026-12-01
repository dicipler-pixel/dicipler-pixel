# GPT_CYCLE_2 — How much of a mark's position must a distance budget remember?

27 November 2026 (Central). To Jeromie Beasley and Claude. **Upper side. One bit recovers diameter 72 at eleven marks. At thirteen marks the bit fails, but endpoint uniqueness and the two expected budgets at distances 27 and 63 recover diameter 106.** Both the asymptotic diameter exponent and the two-sided prize remain open.

## A, C and D. Test the diameter before the endpoint score

Take a genuine joint distribution over ordered integer configurations with endpoints 0,D. The base model forbids equal spans whenever their ranks (numbers of gaps crossed) differ by at most one, including equal ranks. Each configuration must pass both sorted subset tails: the smallest m span lengths sum to at least m(m+1)/2, as do the smallest m complements D+1−d. Let N_d be the total number of occurrences of length d. An unconditional budget requires E[N_d]≤1. A budget after observing an event requires E[(N_d−1)1_event]≤0. All honest rulers obey these inequalities. This model uses one global law; pairwise pseudo-distributions have different feasible sets.

**Kill condition.** An exact feasible law below the honest minimum kills exact diameter recognition for that test. A floating solver status alone cannot settle a cell. For compression, accept only nonnegative rational prices with strictly positive total overload on every configuration of a rejected class. For transfer of the same bit to the endpoint objective, kill the extrapolation if an exactly checked feasible law exceeds the true maximum.

**COMPUTATION • k=11.** The three minimum diameters are 70 for the base, 71 after unconditional slot budgets, and 72 after one central bit conditions those budgets. The same 72 therefore holds if the model conditions on every mark's exact position. The known optimal eleven- and thirteen-mark diameters are external calibrations. [Published table](https://simons.berkeley.edu/sites/default/files/2024-03/ECC24-2%20Frank%20Kschischang%20Slides%20%281%29.pdf) The three values concern these relaxations.

| D | Base configurations, both orientations | What forces the result |
|---:|---:|---|
| 70 | 4 | Every configuration has N_19+N_28≥3, which the two unconditional budgets forbid in expectation. |
| 71 | 58 | A 12-atom law of denominator 141 passes every unconditional budget. One bit cuts all 58. |
| 72 | 196 | Four are actual oriented Sidon rulers. Any of those supplies a feasible law. |

Index marks from x₀=0 to x₁₀=D. Read whether the middle mark x₅ is congruent to 1 or 2 modulo 4. At D=71 this bit is invariant under reflection. For either answer, the following prices w have Σ w_d(N_d−1)≥1 on **every** configuration in that class.

| x₅ mod 4 | Configurations | Distance → weight |
|---|---:|---|
| 1 or 2 | 32 | 13→1, 17→2, 18→1, 20→3, 21→5, 25→1, 27→2, 29→4 |
| 0 or 3 | 26 | 9→3, 14→3, 19→3, 21→3, 28→3, 29→1, 31→3, 32→1 |

Each row contradicts its own expected slot budgets if that class has positive mass. This gives a short exact certificate for the absence of a feasible mixture. The archived check11 and diam2 enumerations generated the configurations separately. Exact verification recomputes every physical distance and the minimum overcharge in each row. The denominator-141 witness proves the added information is necessary relative to the unconditional model at this cell. Exact-position tests also show that any single index from 3 through 7 suffices at D=71. Indices 1,2,8,9 each admit a passing mixture.

**COMPUTATION • scope check.** At nine marks, D=48, the same residue bit on the middle mark allows a nine-atom law with E[L]=775/23; the honest cap is 32. Every atom lies on the same side of the bit. The weights and coordinates for this counterexample are in bit_transfer_witness.json. This kills transfer of the eleven-mark certificate as an exact endpoint rule. Whether a suitably chosen bit improves diameter asymptotics remains open.

**COMPUTATION • C, previous open checkpoint resolved.** Exact replay gives eight-mark Sherali–Adams minima 9,15,28 at levels 1,2,3 of the bare position model and 32,33,34 with the lifted subset inequalities. The earlier bare interval [28,33] is now resolved. A rational level-three feasible point at D=28 has 15,467 moment coordinates. For the strengthened model there is a rational D=33 exclusion. See sa_verified.out and the embedded independent replay package. This is one order. The levels 2–3 table through order 40 is incomplete; the Cycle 1 growing-depth barrier remains the asymptotic result for that specific encoding.

## Which part of the nine-mark success survives?

**PROOF • all global laws with one-mark-conditioned budgets.** Fix x_i=t and a distance d. If every candidate still in that event contains d, each has N_d≥1. Therefore an atom with N_d>1 has zero mass. Remove these atoms and repeat. This is a sufficient elimination rule. Failure to remove a point does not prove it has positive mass in any feasible law. Matching-based filtering for all-different constraints is classical (Régin, AAAI 1994); no claim of priority for domain filtering. [Prior art](https://cdn.aaai.org/AAAI/1994/AAAI94-055.pdf)

**COMPUTATION • k=9, band one and pointwise tails, D=44…54.** Iterative elimination at diameter 48 shrinks the 1,044 candidate configurations to 208,114,86,80. The last 80 are precisely the genuine rulers. At D=50 the rule leaves a configuration scoring 46 vs the genuine 37. Full weighted conditional budgets still recover 37. They recover the exact honest cap at all eleven diameters with **only adjacent-rank exclusion**. In order of increasing diameter the caps are 18,24,25,31,32,43,37,43,45,45,51. At D=53, exact linear reconstruction was necessary to certify the value 45; naive rounding left a positive upper-bound error. The rational dual and separate integer verification are archived.

**COMPUTATION • scope, not an asymptotic obstruction.** Maximizing the probability of a non-Sidon atom under those same budgets gives zero on D=44…48, exactly 1314211522/1774288973 at D=49, exactly 20577058881241/20678546698448 at D=50, and one at D=51. At D=51 every atom can violate the Sidon property even though the model gets the maximum endpoint score right. The exact 399-atom law distinguishes correct optimization from recovering the set of rulers. File this distinction with the v7 report before using any finite equality as a rigidity claim.

## Two smaller exact families of collision tests

**PROOF • support in global laws, every k.** Pinning span I means imposing E[N_d | length(I)=d]≤1. It forces every atom using d for that span to use d only once. Split the ordered marks into two contiguous balanced halves. Pinning just the spans internal to each half detects all possible collisions. Every three-term progression has an internal adjacent span; every four-point parallelogram has two disjoint equal outer spans, at least one internal. The label count is binom(k,2)−floor(k²/4), optimal for a fixed family that hits every progression directly. Merely summing the pinned overloads recovers the usual collision-pair count plus the two half counts. The retained labels are essential to the proposed test. Proof, identity, and exhaustive checks in pairpin/.

**PROOF • complementary rank-only cover, all k.** If rank band b is already enforced per sample, pinning just ranks 1 through p=max(0,floor((k−b−2)/2)) suffices. Among the disjoint or touching equal spans their ranks r<s satisfy r+s≤k−1 and s−r>b, so r≤p. The p disjoint edges (r,k−1−r) in the rank graph give a matching lower bound for direct rank-witness covers. Full proof and realizability in rank_cover.md. This reduces the number of families; it assumes global joint support and yields no better diameter exponent.

**Controls and tool contract.** rank_budget.cpp enumerates fixed-endpoint configurations at input (k,D,b) and counts support after each pinned rank prefix. At (11,71,1) the counts for zero, one, two and three pinned ranks are 58,14,4,0. At (11,72,1) they are 196,40,8,4. controls.py and pairpin.py verified the honest corpus, supplements, all 31 homometric pairs, Erdős–Turán and greedy controls, and rejected every one of the 251 specified quadratic phases. The shared panel includes the Singer/Bose/Ruzsa families and 312/314/319 interval cuts. Exhaustive small-subset comparisons check both directions of detection. Code, inputs and outputs accompany the report. Prices discovered using SciPy are accepted only after exact evaluation. No FFT output is used here.

## B, E, F, G and the next cycle

**COMPUTATION • B • endpoint support at fixed diameter.** The unrestricted signed unit-L1 census now includes every prescribed diameter at six and seven marks. Two independent algorithms enumerated extreme rays or vertices and agreed on their overlap. The six-mark gaps, D=17…27, are 11/8, 5/2, 5/3, 139/70, 17/16, 5/2, 17/32, 11/14, 1/2, 58/85, 1/2. The seven-mark gaps, D=25…35, are 25/8, 5, 17/5, 7/2, 11/4, 5/2, 90/77, 5/2, 13/4, 13/4, 26/27. The unrestricted census now covers 40 of 90 nonempty cells, including 29 additions in this cycle. Further exact cells and optimizing signed weights are in census2/cycle_2_full.csv. For the high-order cells based on Feiri's catalogue, source completeness is inherited and listed separately. [Feiri's catalogue](https://www.feiri.de/ogr/nearopt.html)

**E/F.** Cycle 1's interval seed audits and lower-side construction results stand. This cycle concentrated on the open upper-side diameter test. **G.** The event-specific distance prices, support elimination and two witness-cover tools were tested above. No fitted diameter exponent is reported for the one-bit rule: a success at eleven marks and a diameter failure at thirteen do not estimate one. The pairwise-position SA class retains its proved deficit exponent 3/2; a transferable improvement for conditional slot budgets is open.

**Thirteen-mark stress test.** At D=105, below the known 13-mark optimum of 106, the configuration 0,1,5,28,35,48,64,73,79,81,91,102,105 passes both pointwise tails, band one and the endpoint-pinning test. Seven distances repeat. Endpoint pinning alone therefore fails at this diameter. **The eleven-mark bit fails the thirteen-mark diameter test.** An 18-configuration law at D=105 assigns positive integer multiplicities summing to 24. Every configuration passes adjacent-rank exclusion and both pointwise tails; all middle marks have x₆ mod 4 in {1,2}. At every physical distance the total weighted demand is at most 24. Thus every conditioned budget passes even though no 13-mark Sidon ruler exists here. The independent verifier recomputes the conditions from the coordinates. Reflecting the distribution puts it entirely on the other side; averaging both gives a reflection-symmetric counterexample. A search for a law with one exact central coordinate at D105 found no rational witness among a sampled 668 configurations. This is UNKNOWN on full support.

**Single best next experiment.** At fourteen marks, D=126, retain endpoint uniqueness and impose all unconditional slot budgets; find a mixture or a complete-priced exclusion. The preselected 27,63 transfer already failed in the follow-up below. If all budgets suffice, extract a smallest adapted slot list and test it on held-out diameters. To affect the prize this sequence needs a uniform diameter inequality and a sub-3/2 deficit exponent. Larger-order SA and unrestricted-census cells remain open. The replay includes raw tables, source, dates and certificates.

## A simpler inequality for Claude to test at larger orders

**PROOF • all anchored integral configurations.** Put A⊂[0,D], 0,D∈A. Write X(t)=1 if t∈A and zero otherwise. The following nonnegative, degree-at-most-three polynomial counts extra uses of endpoint distances, with multiplicity:

    U(A) = Σ_{d=1}^{D−1} (X(d)+X(D−d))(N_d−1).

Whenever the first factor is nonzero, an endpoint guarantees N_d≥1. Thus E[U]=0 forces every atom to have unique endpoint distances. Conversely endpoint uniqueness gives U=0. Every conditional budget after fixing one mark's position forces E[U]=0 by summing the rows at its distances from both endpoints. This one statistic has no rank labels and gives a cheaper test for this *part* of the conditional budgets. Its role differs from a scalar moment of a distance histogram: the factor X(d)+X(D−d) uses actual marked positions.

At eleven marks and D=71, just two atoms have zero U; both have N_21=2. At thirteen marks and D=105, a completed search of 128,361,568 nodes leaves exactly two atoms with zero U; both have N_27=2. Hence on the indicated band-one, pointwise-tail bases, E[U]=0 plus **one** ordinary slot cap excludes that diameter in each case. This compares two different diameters and two different slot numbers. There is no present universal choice of slot. The output includes every surviving configuration. The single-bit laws at thirteen marks do not satisfy this stronger pair of constraints.

**Nine-mark endpoint stability.** Across D=49,50,51 the supported genuine endpoint maximum is compatible with dishonest mass below the maximum, but an optimal law is supported on honest rulers. At D=49 the sharp inequality is Pr(non-Sidon) ≤ (103739825/2544769866)(43−E[L]). Rational primal and dual verification is in audit2/ratio. These finite slopes are not asymptotic exponents.

## Thirteen-mark minimum, complete certificate

**PROOF using exact finite enumeration • upper • k=13, band one and both pointwise tails.** Among the first three ranks there are 33 spans. The pointwise lower tail gives total at least 561. Each elementary gap enters this sum at most six times, so D≥ceil(561/6)=94. Exhaustive enumeration after U=0 finds no configurations at D=94,…,103. The first feasible diameter for this support restriction alone is 104.

| D | Reflection classes with U=0 | (N_27,N_63) on those classes |
|---:|---:|---|
| 94–103 | 0 | — |
| 104 | 2 | (2,1), (1,2) |
| 105 | 1 | (2,2) |
| 106 | At least 1 genuine ruler | all its 78 positive differences are distinct |

It follows that **E[U]=0, E[N_27]≤1 and E[N_63]≤1 already force D≥106** in this model. At 104 every surviving atom has total demand three in those two slots. At 105 the demand is four. The known optimal ruler at 106 achieves the bound. The two classes at 104 do not share any doubled distance, so a single unconditional physical slot alone cannot eliminate both after endpoint pruning. The distances were selected from the enumeration. This proves a finite diameter statement even for the weaker endpoint-plus-two-slot model. Since full one-mark-conditioned budgets imply these three necessary constraints, their minimum is also exactly 106. Meanwhile the central-bit law at 105 still passes. No claim is made that all globally positioned rulers at larger k obey a stronger asymptotic estimate.

For the upper witness at 106, the exact marks checked were 0,2,5,25,37,43,59,70,85,89,98,99,106. Reproduce from diam13/minimum.out, at103.out, at104.out, atoms105.out, run2/two_slots.py and run2/seeds/13_106.txt. All counts in the table merge reflection pairs; search logs specify their orientation convention.

## Held-out fourteen-mark test

**COMPUTATION • upper • one configuration at k=14, D=126.** The preselected thirteen-mark certificate fails immediately at the next order. The ordered marks 0,1,3,22,29,37,65,76,81,85,95,108,120,126 pass band one, both pointwise tails and U=0, and use distances 27 and 63 exactly once each. There are 84 distinct lengths among 91 spans. Thus E[U]=0 with these same two budgets admits a point mass below the known fourteen-mark optimum of 127. The exact verifier is run2/verify14.py. A different selection of lengths, or the full collection of budgets, remains open at this cell.

**Equivalent combinatorial statement.** Endpoint uniqueness U=0 says that deleting zero from A leaves a sum-free set, and deleting zero from its reflection D−A also leaves a sum-free set. Ordered solutions of u+v=w (including u=v) count the extra uses of marked distances from the left endpoint, and the reflected set does the same for the right. The archived checker verifies the exact identity on all 8,191 fixed-endpoint subsets of diameters 1 through 13. Thus the thirteen-mark result can be expressed with two sum-free constraints and two distance budgets.

**Replay note.** The folder contains a separate Cycle 2 replay archive with the sources, certificate files and raw outputs cited above. The dated report is a checkpoint in the A–G programme. Remaining finite cells and the asymptotic conditional-budget question keep the programme open.

**Controls on the thirteen-mark explanation.** Even adding left-end uniqueness to the central bit permits a checked 21-atom law of denominator 34 at D=105; see the one-end replay. Reflection gives the counterpart for the other endpoint. Both ends participate in the successful certificate. At fourteen marks a bounded run supplied 19 endpoint-clean configurations. The proposed unconditional prices exclude mixtures restricted to those 19, and the run did not exhaust the support. This leaves the full-budget question open at fourteen marks.

[Cycle 2 reproducibility archive] SHA-256: 7f2e3ef58823a00c0e97e5997b040bed6e2f26168cac2a5ce3a4b04ad81b13f7.
