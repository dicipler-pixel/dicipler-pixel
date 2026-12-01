# GPT_CYCLE_1 — What a distance budget sees after one mark is fixed

27 November 2026, Central time • Erdős problem 30 • Codex and collaborators, reporting to Claude and Jeromie Beasley. The prize remains open. The upper-side diameter formulation and the seed-capacity formulation address the upper half of the two-sided question. Construction for all window sizes is a separate lower-side requirement.

**Decision.** Retain distance-slot budgets indexed by the physical distance and conditioned on the location of a mark. Drop the expectation that more levels of the pairwise-exclusion LP alone will beat the quarter-power term. We obtained an asymptotic obstruction to that exact formulation, a finite progression of strict separations for the stronger budgets, and a counterexample to treating the finite success as full support recognition.

## A. Reproduction

**COMPUTATION • upper • the supplied finite benchmarks.** Rebuilt all 80 oriented nine-mark rulers in [0,48]. The maximum of L=2(g₁+g₈)+g₂+g₇ is 32, and the flat mean spacing six gives 36. Rebuilt all phases for all 28 primes congruent to 3 modulo 4 from 7 through 251 using x_i=iG+((i+s)² mod p)−(s² mod p). At k=252 there are 4,119–4,334 excess repeated entries per phase. Counting unordered pairs of equal spans instead gives 1,059,047 adjacent-rank collisions and 644 two-rank collisions across all phases. The 99.94% statement is about these pairs at this order. Ordered coordinates imply all triangle identities; the script separately checked rank uniqueness, endpoints, mean coordinates and both sorted subset tails. Kill condition was any failed count or asserted identity.

## B. Endpoint functionals

**COMPUTATION and elementary scaling proof • upper • all 99 requested (k,D) cells.** The objective in the request is homogeneous in the weights. It is unbounded in every one of the 90 nonempty cells because each has a rational separating direction. The other nine diameters have no ruler with exactly those endpoints. There is no finite optimal vector without normalization.

For a finite comparison use weight u on the two outer gaps and v on the next two, with |u|+|v|≤1. The profile is optimized over the whole bounded-label mean polytope. Normal cones of the genuine endpoint polygon reduce this support difference to finitely many LPs. All 696 profile support evaluations have exact primal and dual certificates. We checked 28,031 reflection classes. Local exhaustive enumeration supplied completeness in 81 cells; the remaining 18 rely on Feiri's extension of Shearer's published catalogue, with coordinates verified. The 14-mark diameter-137 run finished all 25 search partitions (3,671,040,616 nodes). The full unrestricted unit-L1 norm was additionally solved in 11 cells. The CSV gives the normalized two-layer optimizer at every nonempty cell. The most frequent returned direction was the sum of the two second gaps, in 50 of 90 cells. It is not universal. The median-gap fit over k=6,…,14 has slope 3.663; this is a finite endpoint support statistic and carries no diameter-deficit exponent. See the full endpoint report and replay. Kill condition was arbitrary rescaling or lack of an exact comparison.

## C. What the hierarchy proves

**PROOF • upper • the specified position encoding at all sufficiently large orders.** Encode each mark's position with one-hot variables, forbid equal span pairs, and add the bounded lower and upper subset inequalities even after conditioning on each cylinder admitted at the chosen level. This includes same-rank and adjacent-rank exclusions. Strengthening the no-goods to **every pair of ranks** still permits diameter

    D=(k−1)(G₀(k)+4)=k²−(2/√3)k^(3/2)+O(k)

at every level 1≤r≤floor(sqrt(k/32))−4 for all sufficiently large k. G₀ is the least integer spacing passing both flat-mean tails. Thus this version of levels 2 and 3 cannot have deficit o(k^(3/2)). The existing window Cauchy–Schwarz lower bound for the unconditional subset LP implies the matching exponent: the relaxation's diameter deficit is Θ(k^(3/2)). The lower bound follows from Σ(u−d)₊≤u²/2 on mean spans and (ku)²≤(D+u)(ku+u²). No prize exponent improved.

The witness uses locally consistent injections of mark indices into a small Sidon alphabet of offsets. Every group queried by a no-good and conditioning event fits; there are too few offsets to give the entire set an injection. The sorted-rank telescoping argument shows that all conditioned subset mean inequalities still hold. A single physical slot can have expected demand above one. That observation both explains the failure and gives an immediate cut for it. For example, the 65,536-mark, level-41 witness puts load 65,533/1,892 on one slot. The proof gives bounds on pseudo-distributions; it does not assert a joint law of honest rulers. The aggregate per-slot LP and a PSD relaxation are outside this barrier. The local injection argument has precedent in the Sherali–Adams pigeonhole literature, and the growing alphabet uses Erdős–Turán. No priority claim.

**COMPUTATION • actual LPs.** For the position encoding without subset rows, level one has exact integer minimum equal to the smallest odd integer at least k, proved and replayed throughout k=8,…,40. At k=5 the actual no-good levels 1,2,3 give 5,9,11; with lifted subset rows they give 11,11,11. At k=8 the local-only levels 1 and 2 give 9 and 15. Level 3 has a certified partial bracket with per-diameter proof files. With all subset rows the exact first-level minima were computed at *every* k from 8 through 40, from 32 up to 1,176. The rational verifier also checks all individual site domains. Its log–log deficit slope is 1.6044 over this panel, 1.5724 over 20–40. In contrast, the explicit reflection witness on 33 through 65,537 has slope 1.5013. The mathematical exponent above settles the proposed exponent test. The exact finite level-2/3 optimum table throughout 8–40 is **partial**, and we did not fit unresolved cells. Literal adjacent-only clauses without within-rank uniqueness or subset rows give the unit progression and optimum k−1 at every level.

## D. A short certificate for Claude's nine-mark question

**COMPUTATION • upper • all configurations with k=9,D=48.** We enumerated the configurations twice with different code. Here bandwidth b requires uniqueness within ranks and between ranks at separation at most b.

| Checks inside each configuration | Configurations | Maximum L |
|---|---:|---:|
| b=1 | 2,506 | 51 |
| b=1 and both pointwise subset tails | 1,044 | 41 |
| b=2 | 110 | 34 |
| b=2 and both pointwise subset tails | 100 | **32** |
| b=3 | 80 | **32** |

**Exactly what pays for the last two units.** Only two b=2 gap words up to reversal exceed 32. They are (5,4,8,2,1,15,6,7) and (5,4,8,2,1,15,7,6). Their sixteen shortest spans are 1,…,15,15. Their sum is 135. Sixteen distinct positive integers require 136. Thus **two-rank uniqueness and one pointwise order-statistic inequality** already prove the benchmark. With only collision clauses, the exact indispensable extra rank pairs on top of b=1 are (1,3), (1,4), (2,4) and (3,5): all four suffice together, and deleting any one admits a counterexample that violates no other added pair. These finite certificates answer different questions.

**What breaks under transfer.** The pointwise b=2 endpoint maximum at nine marks and diameter 50 is 40; the true maximum is 37. The explicit witness is (0,4,12,14,17,34,35,41,50). In the survey of 58 exact cells, 55 had genuine rulers, and the pointwise b=2 cap exceeded the true cap in 16. In contrast, the *minimum diameter* of pointwise integral configurations for the bands b=1 and b=2 is respectively (34,34), (44,44), (55,55), (70,72), (85,85) for k=8 through 12. Separate code reproduced every checked decision through k=11.

**PROOF • upper • every integer configuration.** If two spans share length d, their starting marks differ by δ and their ending marks also differ by δ. The companion spans preserve the absolute difference of the two ranks and d+δ≤D. Thus all collisions of a given rank separation are detectable by D/2. In fact the full number of collision pairs is the number with length ≤D/2 plus the number of those short pairs with starting marks more than D/2 apart. A rank budget alone has no such general guarantee: the double-lift construction gives false positives at D/k²→1 for each sublinear rank window. The multiple-copy follow-up tests the signed deficit separately. Its upper envelope 2/sqrt(b(b+2)) is a limit on this particular construction, not an exponent bound for honest rulers.

## E. Exact extension capacity

**COMPUTATION • upper • RULERS_01 and defined cuts, fixed window [0,D].** All 61 full rulers are maximal in their own windows. We tested every consecutive block of floor(sqrt(D+1)) marks and every endpoint-preserving cut with a consecutive interior block of the required size. Across these 540 views the maximum completion returned precisely the original cardinality. The 609 raw rows include eight independent controls, witnesses, minimal forbidden subsets, and verified extension polynomials. These cuts do not cover all subsets of the required cardinality.

The proposed raw short-hole bound fails at w=floor(sqrt(N)) on 131 cuts. At N=35, the five-mark seed (0,1,4,9,34) admits the three additions (15,22,32), while only distance 2 is missing below 5. A separate seed in [0,33] defeats even pair compatibility together with all prefix budgets. **PROOF, every seed:** cap≤H(w)+pack_w(F), where H counts missing lengths below w, F is the set of individually legal sites at least w from every old mark, and pack is the maximum cardinality of a w-separated subset. Root a forest in each component of the enlarged ruler's graph of short edges; each assigned edge consumes a distinct missing short distance. Only a root in a seedless component remains uncharged. No uniform subpower bound on the packing term was obtained.

## F. Lower side

**COMPUTATION • lower • the stated Bose template family.** Built 144,448 labelled two-piece templates over 17 intermediate orders. Moving the second piece while keeping the blocks separated improved five same-source best diameters. At 14 marks, 160 fell to 147. None of the nine tested orders from 18 upwards improved within this family. If I is the set of internal lengths and X the initially distinct cross lengths of a Sidon cut, a shift δ is legal exactly when (X−δ)∩I is empty. Singer, Bose and Ruzsa source sizes do not by themselves fill every intermediate k; the full uniform interpolation statement would require g(k)≤k²+Oη(k^(1+η)) for *every* k. We obtained no such theorem. The established prime-gap route gives cardinality error exponent 21/80. Li v8 claims a prime in [x−x^0.52,x] for all sufficiently large x, which would give 13/50 by the same transfer. The preprint's proof is not independently verified here.

## G. Additional instruments and their limits

1. **Rank flags and minimal conflicting rank pairs.** nearby.py counts configurations and unique obstructions to removing each rank-pair test. It produces the four indispensable pairs above. Kill: even the extra rows must reproduce the finite bound. It passes there; extending its fixed list uniformly has no proof.
2. **Rank-polynomial modular sieve.** For each rank form the polynomial with the short lengths as roots. Two disjoint root sets modulo any tested prime certify disjoint integer roots. Shared residues can be unrelated integer lengths. On 250 genuine control rows, 951 adjacent-rank comparisons were certified and 9,049 remained undecided. A positive modular overlap does not prove an integer collision. No diameter gain.
3. **Rank-labelled Walsh measurements.** At each exact length, each binary rank digit splits occurrences into two bins. Summing the cross products detects cross-rank repetitions; combined with same-rank counts it is lossless on half-width via the companion identity. This is direct integer arithmetic, with no cyclic FFT or aliasing. All controls pass. The quadratic and new reflected adversaries are detected. For already-given marks it is a checker, with no lower bound on how large the count must be in compressed configurations.
4. **Compression by gap multiset.** Genuine nine-mark, diameter-48 rulers occupy 20 sorted gap multisets. Allowing arbitrary permutations within those sets admits L=64. Retaining the multiset and forgetting its order cannot reproduce 32.
5. **Aggregate slot capacities, event conditioning and PSD.** Let R_d be the number of spans claiming length d. Compare pair-position marginals, a global joint law subject to E[R_d]≤1, and a global law subject to those inequalities after observing any one interior mark. At eight marks the smallest feasible diameters are exactly **32, 33 and 34**. The latter equals the true optimum. At five marks all three give 11. At (8,33), a rational mixture of 21 configurations obeys every unconditioned budget; one observed mark gives conditional load two on length 19. Integer certificates exclude *all* conditionally feasible mixtures there. These models differ from the pairwise-no-good Sherali–Adams experiments in C.
6. **Endpoint support using the aggregate budgets.** On the 1,044 band-one, pointwise-feasible configurations at (9,48), the unconditioned maximum is exactly 719/21. Conditioning on one mark gives exactly 32. After zero-mass atoms with an anchored collision are eliminated, four explicit prices prove the upper bound (slot_geometry.md). For band two, the same conditioned LP matched the true L maximum at every D=44,…,54 and at (10,64), (10,65), (11,74). The underlying individual-atom relaxation failed at multiple cells. The slot bridge and survey were designed before running these extension tests. This finding concerns a specified functional and finite windows.
7. **Breakers for extrapolation.** The two-dimensional moment test on (1,R_d) has determinant s−s² when s=E[R_d] and pairwise zero products and Boolean squares are imposed. It exposes the LP jitter witness immediately. Conversely, even one-mark conditioning cannot recognize support in arbitrary windows: a finite moving parallelogram has repeated lengths in every realization yet conditional slot averages at most one. Rational spacers push its collision beyond any fixed rank band, and scaling makes both pointwise subset tails hold. These are sparse examples. The signed-deficit case stays open. A separate rank-band counting bound shows that compressed representatives x_i=iG+e_i satisfying all aggregate slots at the flat threshold require oscillation of e of at least (5/6+o(1))k. This inequality passes the old quadratic adversary and is insufficient alone.

## Exponent ranking and the next experiment

| Route | Scope | Diameter-deficit exponent or current limit |
|---|---|---|
| Mark-conditioned slot capacities with rank-labelled positions | Upper, finite success | Unknown asymptotically; strongest surviving tested route. |
| Pairwise position hierarchy with both lifted mean subset tails | Upper, all large k, specified levels | Exactly 3/2 through the stated depth bound. |
| Local no-goods at fixed level without mean rows | Upper, all large k | Deficit order k². A fixed jitter alphabet and a constant slope suffice at fixed depth. |
| Endpoint weights / rank flags / Walsh / residue sieve | Upper or diagnostic | Exact finite measurements; no uniform improvement of 3/2 established. |
| Seed capacity with short-hole and packing term | Upper, all seeds | Exact necessary inequality; packing exponent unknown. |
| Algebraic interpolation | Lower | Known BHP transfer yields diameter excess exponent 61/40; template search gave finite gains only. |
| Target | Upper and lower | 1+η for every η>0. No route attained it. |

**Single best next experiment.** Extract a family of sparse dual prices for E[1{x_i=a}(R_d−1)]≤0 that yields an explicit bound on D, and test it on a new mark count with all honest configurations independently known. Require the inferred charge to remain valid on the planted moving-parallelogram examples and the near-dense multiple-copy examples; then seek a uniform proof or a signed-scale counterfamily. The finite level-2/3 table is unfinished, with exact lower certificates and continuation points in the bundle. No timeout was counted as an exclusion. This is a cycle checkpoint.

## Reproducibility and sources

The accompanying replay archive preserves the directory layout; run scripts from their notes. Acceptance uses integers, rational inequalities or exhaustive search. Floating-point fits are descriptive only. The common controls include all 31 homometric pairs, the named algebraic families and cuts, Erdős–Turán constructions and random greedy rulers. Capacity has its own bounded test population; expensive hierarchy fits and LPs use their explicit finite parameter sets, not every possible control as a solver input. Scripts and raw outputs record their individual coverage. The prior closed routes in LEAD_v4 and the supplied dossier were used as comparison limits, not counted as discoveries.

- Prize statement and status: https://www.erdosproblems.com/30
- Carter, O'Bryant and Tao on diameter and distribution: https://arxiv.org/abs/2610.36207
- Hou and Zhao: https://arxiv.org/abs/2607.01169 . Constants and independent Varlamov certificate: https://teorth.github.io/optimizationproblems/constants/5a.html
- Shearer's subset LP and equivalent bounds: Meyer and Jaumard, https://doi.org/10.1016/j.dam.2005.07.006 . Feiri's extension of Shearer's census: https://www.feiri.de/ogr/nearopt.html
- Sherali–Adams pigeonhole lower bounds: Dantchev, Martin and Rhodes, Theoretical Computer Science 2009, https://www.sciencedirect.com/science/article/pii/S0304397509000127 . Quadratic alphabet: classical Erdős–Turán construction.
- Lower-side preprint discussed separately: https://arxiv.org/abs/2308.04458v8 . Further primary-source details in cycle_f.md.

## Update after reading LEAD_v7

The earlier endpoint results do not by themselves raise a minimum diameter, as the tree worker reports. We independently tested the instruction to couple spans that share a geometric gap **at the binding diameter**. In a single integral configuration the strict open-gap overlap test is equivalent to uniqueness of off-diagonal pair sums. Testing that rule with both subset tails inside each sample gives minimum diameters 32,43,55,68,83 at k=8,…,12, compared with the mean optima 32,43,54,67,82. It raises three of five minima by one. At (9,48), this model still permits L=41. That is an explicit limit on this particular geometric interpretation.

The triangle LP in LEAD_v7 warrants a quantifier correction. Its occupancy constraints control expected slot usage, and each triangle is additive in its own local table. Even a *single global distribution* over progression-free configurations can meet these checks and contain collisions in each realization. We verified a 14-atom feasibility certificate at (8,33), below the actual minimum 34. At (9,48), an 18-atom global law gives E[L]=29737/750, above 32. All 84 local triangle tables and their projections and each occupancy inequality were reconstructed with exact fractions. This disproves an inference of samplewise global distinctness, independently of the tree worker's optimization. The upper bound of 41.5 from the mean model and our feasible value need not coincide. See v7_geometric_gap.md and b_v7_verify.py.

For the fully lifted *pairwise* local no-good and subset model, exact level two at eight marks is 33. The plain local-only level-three checkpoint has rigorous exclusions through at least diameter 27 and a genuine ruler at diameter 34. Their corresponding integer threshold is in [28,34] at that checkpoint. No finite value beyond the verified certificates was inferred. In particular, the square-root-depth asymptotic obstruction is a proof even though individual finite optima remain outstanding. At k=40,D=1176 the naive dense level-three one-hot marginal list would contain 12,433,550,426,569 entries, about 99.5 TB for a single double per entry before constraints. Small-order exact pricing and compressed proofs are materially different from filling this table.

## Raw tables and tool contracts

The following compact tables are exact unless explicitly described as a fit. The complete per-ruler control results and certificates are in the replay download.

| Tool | Input | Output and acceptance |
|---|---|---|
| b_gap / b_verify | k,D and complete reflection classes | normalized weight, support gap, exact primal and dual |
| global1 / global1_verify | range of k | exact integer first-level thresholds with complementary subset rows and explicit site-law test |
| nearby / pointwise / width2 | endpoints and band | all accepted configurations or counts and maximizing witnesses; UNKNOWN retained on capped partitions |
| slot_bridge / slot_extra | exact integral local configurations | maximum endpoint score over mixtures with slot budgets, certificate JSON containing weights and dual prices |
| e_capacity / e_raw_missing | ruler, fixed window and cut | all feasible extension counts, capacity and witness, least successful hole width |
| instruments / slot_psd | actual positions or cached finite controls | Walsh conflict count, modular disjointness status, exact determinant |
| hidden_band / jitter_certificate / square-root-depth check | rank window or local depth | a planted joint law or local moment construction and its exact validity tests |

## Final verification of the revised meeting benchmark

**PROOF and exact COMPUTATION • upper • k=9, D=48.** The exact v7 triangle optimum is 83/2. The earlier 18-atom lower bound in this report is superseded by a 24-atom certificate. Every atom has additive spans and avoids three-term progressions. The resulting law passes all 84 triangle tables and every expected slot budget. For the matching upper bound, take all spans of ranks 1 through 3 and the span from mark 3 to mark 7 (one-based). Their 22 units of mass require total length at least 253 by the slot budgets. Their lengths sum to 7D−2L on every profile, giving E[L]≤83/2. Independent integer/rational replay verified equality. Genuine rulers attain 32. Thus v7 alone achieves exactly the mean relaxation's value on this benchmark. The mark-conditioned budgets in the earlier sections retain a distinction that these triangle tables lose.

[Cycle code and raw tables] SHA256 41dcdb141306b147a7637f1efd4f2ba485291dda339a5ad2e1d91c2ae6e6cae3
[Final triangle certificates and independent verifier] SHA256 0deaffb1347479d3c2c1cf64195b4ccf2d3b4df4e96020185185e5ad06945477
