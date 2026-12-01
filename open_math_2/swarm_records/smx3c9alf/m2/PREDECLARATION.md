# Order invariant: predeclaration (m2), before any statistic is run

## Scope and exact conventions

For an anchored atom `A=(a_0,...,a_{k-1})`, with `0=a_0<a_1<...<a_{k-1}=D`, and integer `1 <= m <= D`, define

`R_m(A) = {(i,j,d) : 0 <= i < j < k, a_j-a_i=d, d <= m}`.

Thus the ordered pair of **sorted-mark indices** `(i,j)` is part of the datum. All pairs are included, including endpoint pairs `(0,j)` and `(i,k-1)` and the full-span pair `(0,k-1,D)` when `m=D`. Records at different levels are compared as exact sets of integer triples, not multisets of distances. Level 0 is excluded (it is empty for every atom); this does not change any first positive level.

The genuine-ruler set `G(k,D)` consists of every anchored atom all of whose `k(k-1)/2` positive differences are distinct. Atoms and rulers are not quotiented by reversal: two reversals are separate rows. Lexicographic tuple order is the deterministic order for atom indices and for selecting a displayed witness ruler when several rulers survive equally long. There is no tie in the numerical value `m*` itself.

If `G(k,D)` is nonempty, `mstar(A)` is the least `m` such that no `G in G(k,D)` has `R_m(G)=R_m(A)`, and is `INF` if a ruler matches at every level. If `G(k,D)` is empty, `mstar(A)` is `UNDEFINED`, never `INF`. A per-atom `critical_ruler` is the lexicographically least ruler having the longest common initial level record; its last matching level is `mstar-1` for finite `mstar`.

`least_repeat(A)` is the least positive distance represented by at least two different index pairs `(i,j)`, and is `INF` if there is no repeated distance (exactly the genuine rulers in these full anchored pools). `agrees=YES` means exact equality under the conventions `INF=INF` and finite integer equality; `agrees=NO` otherwise. On an empty-ruler pool agreement is `NA_UNDEFINED`, not `YES` or `NO`.

For a non-ruler, a useful exact implementation identity (to be checked independently) is

`mstar(A) = max_G first_bad_level(A,G)`,

where `first_bad_level(A,G)` is the least `d` for which the set of index pairs realising distance `d` differs between A and G. This also proves `mstar(A) <= least_repeat(A)`, since every ruler has zero or one pair at any distance while A has at least two at its least repeat.

## Pools and input provenance

The exhaustive pools are generated as `(0,)+c+(D,)` for lexicographic combinations `c` of `k-2` interior marks from `1,...,D-1`; their expected sizes are binomial coefficients: 1820, 53130, 33649, and 906192. The rulers will be independently re-enumerated from this definition. Existing files to cross-check (without using their code for the computation) are `results/meeting01/drive/gpt_cycle1_replay/cycle01/b_census/{6_17,7_26}.txt` and `results/zenodo_papers/SIDON_FREE_POOLS.py` / `.txt`.

## Kill criteria, fixed in advance

The invariant is dead if (i) it is a function of the difference multiset (the N=24 fence applies unchanged), or (ii) it coincides with least-repeated-distance on both nonempty-ruler pools with fewer than about 1% of atoms differing, or (iii) it is a function of the rho-core hypergraph and hence adds nothing to that lane. Any valid kill will be reported as a result. This m2 computation directly adjudicates the numerical trigger (ii); questions (i)/(iii) also require their own proof/reduction lane and are not prejudged here.

## Verification design

Use exact Python integers and integer bitmasks. Compare a bitmask implementation with an independent tuple/brute-level implementation on every atom of (6,17), every ruler and selected/witness atoms of (7,26), plus exhaustive cross-checks where affordable. Verify atom/ruler counts, endpoint presence, sortedness, ruler difference uniqueness, the claimed critical ruler, and the inequality `mstar <= least_repeat`. Recompute all summaries from the written CSVs. Include a deliberately false witness certificate claiming a different value for a genuine computed witness and require the independent validator to reject it. Acceptance still requires a named second swarm worker to replay with their own code.

No h(N) claim is made.
