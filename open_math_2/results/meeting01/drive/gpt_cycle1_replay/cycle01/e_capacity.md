# Cycle E · Exact interval capacity on the common rulers

**Decision.** In the fixed natural interval of every shared ruler, the whole ruler has no possible single addition. Removing marks down to floor√N gives nontrivial capacity, but every tested cut completes to exactly its original cardinality. Prefix counts of missing distances happen to recover each cut's capacity. An independent endpoint-containing floor√N seed falsifies that equality in general, even when paired with the full pair-compatibility graph.

## Window, cuts and verification

For each original A⊂[0,D], retain the original interval, N=D+1 and s=⌊√N⌋, after every cut. Check the full seed, each consecutive s-mark block, and both endpoints together with every consecutive block of s−2 interior marks. When s=2 the endpoint pair is included once. These are prescribed families of cuts; no uniform statement for all s-mark subsets follows. Several cut views can coincide.

Build individual legal sites U using distinct distances to the seed and disjointness from its used positive differences. For each subset of U, test whether its old–new and new–new distances are distinct and disjoint from the used distances. A separate oracle counts distinct unordered sums on the entire enlarged ruler, including doubles. Both agree on every enumerated subset. The exact extension-count polynomial, largest witness, all minimal forbidden subsets, and all site labels are included in the raw rows. Rechecking that avoiding those forbidden subsets equals feasibility supplies a further certificate. Maximum candidate count on packet cuts was 11; eight independent controls include one with 12. Exhaustive subset enumeration is complete for the stated inputs.

| Window/seed population | Views | Singleton upper bound strict | Pair upper bound strict | All-prefix upper bound strict | Combined upper bound strict |
|---|---:|---:|---:|---:|---:|
| Full packet | 61 | 0 | 0 | 0 | 0 |
| Consecutive floor cuts | 271 | 30 | 0 | 0 | 0 |
| Endpoint-containing floor cuts | 269 | 44 | 0 | 0 | 0 |
| Independent controls | 8 | 8 | 5 | 5 | 2 |

Across the 540 cut views, there were 721 minimal forbidden pairs and four minimal forbidden triples, counted with view multiplicity. The reported exact capacities are 2–6. Full-packet capacity zero describes maximality within the given interval. A separate control verifies the arity-four obstruction {−5,−3,8,10} for seed {0,1} in [−5,10].

## All-width short-hole test and a separating floor seed

Let H be the missing distances in [1,D]. For a candidate set S, form the multiset L of all distances it introduces (including old–new and new–new). Every legal S obeys

    #{l in L : l < w} ≤ #{h in H : h < w}    for every 1 ≤ w ≤ D+1.

The implementation checks all widths at once by sorting: |L| ≤ |H| and l_j ≥ h_j for every occupied index j. A direct loop over all widths verifies this equivalence on all smaller seeds. Maximizing the number of candidate sites subject to these inequalities supplies a sound upper bound. Conjoining every pair constraint gives the combined bound.

**Counterexample.** In [0,33], A={0,3,20,32,33} has exactly s=⌊√34⌋=5 marks and both endpoints. U={5,9,11,14,22,24,25,27,28}. Exact polynomial 1+9z+9z², capacity 2, attained by {5,9}. The three additions {5,14,24} clear every pair check and every prefix budget. They fail because 5+33=14+24, equivalently distances 9 and 19 both occur twice. There are 27 minimal forbidden pairs and exactly one minimal triple. A local band [8,11) already exposes why a prefix missed this obstruction: it has three available distances but four demands 8,9,9,10. Retaining every singleton band would simply recover all distance constraints.

The cut data are positive examples of finite certificates. The universal assertion that these prefix tests alone, or together with pair compatibility, determine capacity is refuted even at the precise seed size of the prize reformulation. They remain valid upper bounds. These tests yield no uniform asymptotic upper bound and do not exclude another way of bounding their slack.

Replay: run python e_capacity.py with the packet supplied by --input if needed. Every row is in e_capacity.jsonl, with integer arithmetic and two independent feasibility criteria.

## Raw count of missing differences versus number of additional marks

A separate question asks whether the number of additions is at most H(w), the cardinality of the seed's missing positive differences strictly below w. Once exact capacity m has been established, the first qualifying integer width is 1 if m=0, and otherwise 1 plus the m-th smallest missing distance. At w=N the raw claim holds: fix one seed anchor and charge each chosen addition its distance to that anchor. Sidonicity makes these missing distances distinct. This all-distance fact gives no small-width theorem.

| Population | Range of first qualifying widths | Failures at w=⌊√N⌋ | Failures at w=⌊√s⌋, s=seed size |
|---|---:|---:|---:|
| Complete rulers (61) | 1 | 0 | 0 |
| Consecutive floor seeds (271) | 3–102 | 89 | 267 |
| Endpoint-containing floor seeds (269) | 3–72 | 42 | 263 |
| Independent controls (8) | 2–6 | 3 | 7 |

At N=35 the seed {0,1,4,9,34} has both endpoints and size ⌊√35⌋=5. Adding {15,22,32} gives an eight-mark Sidon ruler. Only the distance 2 is missing below width 5. Thus the raw bound fails even without referring to a computer nonexistence result. The computed exact capacity is three and the first successful width is eight. A larger counterexample is the q59 Singer packet row's consecutive cut starting at zero-based index 4: s=54, N=3020, m=6, H(54)=2, first successful width 102. The finite witnesses refute the fully quantified assertion at these natural widths. They do not refute eventual or constant-multiple variants.

A sufficient condition that explicitly encodes coverage is that every individually legal site has distance <w to a seed mark. A distinct nearest-seed distance can then pay for each addition in a legitimate completion. More generally, let F be the individually legal sites at distance ≥w from every old mark; then cap ≤ H(w)+pack_w(F), where pack_w is the largest number of sites mutually separated by at least w. In any completed ruler connect points closer than w. In a component containing seeds, a shortest-path forest rooted at its seeds gives each added site a distinct edge pointing toward a seed. In each seedless component reserve one added root; every other added site receives an edge. Assigned lengths are distinct and absent from the seed. Reserved roots lie in F and distinct components have separation ≥w. The packing is computed exactly by greedily taking sites left to right. A sufficient coverage width and the packing at ⌊√N⌋ were checked on every row. Uniformly controlling these terms in the prize regime remains open. See e_raw_missing.py and e_raw_missing.jsonl for all 609 thresholds.
