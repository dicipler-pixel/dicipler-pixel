# Exhaustive cyclic gap-ordering result at $v=319$

## Result

**COMPUTATION (complete for the stated finite family).** No rearrangement of
the 16 cyclic gaps of the supplied object gives a 16-mark Sidon set in
$\mathbb Z_{319}$.

The gap multiset is

$$
\mathcal G=\{1,2,3,5,7,8,10,11,14,22,31,34,40,42,44,45\},
\qquad \sum_{g\in\mathcal G}g=319.
$$

Starting from the supplied marks, the internal gaps are
$(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7)$ and the wrap gap is $2$.
This result covers **every cyclic order**, including rotations and reflections,
not just permutations close to the original order. It says nothing about
rulers having a different gap multiset, and it is not a global nonexistence
claim for 16-mark Sidon sets.

## Equivalence tested

For marks $x_0=0<x_1<\cdots<x_{15}=317$, define the circular distance of a pair
by $\rho(x_i,x_j)=\min(x_j-x_i,319-(x_j-x_i))$. Its values lie in
$\{1,\ldots,159\}$. The 16 marks are Sidon modulo 319 exactly when the 120
values $\rho(x_i,x_j)$ are distinct.

Indeed, each unordered pair supplies the two directed differences
$d$ and $319-d$. Distinct circular distances make all 240 directed differences
distinct; conversely, equal circular distances for two distinct unordered pairs
produce a collision in one or both orientations.

The DFS evaluates precisely this condition. As a sanity check, an independent
Python implementation finds 240 directed differences but only 238 distinct for
the supplied object, with circular distance 54 occurring twice.

## Why checking $15!$ orders covers every cyclic order

There is exactly one gap of length 2. Given any cyclic ordering of
$\mathcal G$, rotate it so this gap is the wrap gap. Its 15 remaining gaps are
then a permutation of

$$
(1,3,5,7,8,10,11,14,22,31,34,40,42,44,45),
$$

whose partial sums give $x_0=0$ through $x_{15}=317$. Thus every cyclic order
has such a representative, and every one of the $15!$ choices occurs. Rotation
is already handled by this normalization. Reflection reverses the 15 internal
gaps; the primary verifier did not need or use a reflection quotient.

## Complete search and pruning argument

The primary program is `gap_order_dfs_independent.cpp`. Its `go(depth, used)`
search maintains:

* the selected prefix of the gap order;
* its partial-sum marks $x_0,\ldots,x_{depth}$;
* a 160-bit set of all circular distances between those marks.

There are 15 possible roots, one for each choice of first gap. At a node it
tries every unused gap. If $x$ is the proposed next mark, it computes every
new distance $\rho(x,x_i)$ against both the old distance set and a scratch set
for the same proposed vertex. It recurses only if all these distances are new.
Only successful scratch distances are committed to the main bitset, and they
are removed on backtracking. Hence rejected candidates cannot corrupt the
state of another branch.

This pruning is complete: every prefix of a Sidon ordering must itself have
 distinct pair distances, and adding further marks cannot repair a collision
already present in a prefix. Conversely, a node at depth 15 has checked all
120 pairs and is Sidon. Every permutation has a unique root-to-leaf path, so
trying every unused gap at every surviving node exhausts all $15!$ orders.

The primary run had **no node cap**, completed all 15 roots, and visited
265,837,903 recursive nodes. Its depth counts were:

| depth | nodes |
|---:|---:|
| 1 | 15 |
| 2 | 210 |
| 3 | 2,666 |
| 4 | 29,742 |
| 5 | 281,274 |
| 6 | 2,150,486 |
| 7 | 12,317,552 |
| 8 | 46,664,012 |
| 9 | 96,617,210 |
| 10 | 84,742,128 |
| 11 | 22,026,204 |
| 12 | 1,002,752 |
| 13 | 3,648 |
| 14 | 4 |

Only four collision-free 15-mark prefixes survived. Python independently
verified that each has 105 distinct distances and that its forced final mark
causes at least one collision:

| final gap | circular-distance multiplicities after final mark |
|---:|---|
| 14 | $54:2$ |
| 31 | $47:2,69:2,79:2,86:2,94:2,113:2,127:2,154:2$ |
| 14 | $21:2,42:2,66:2,72:2,83:2,91:2,104:2,106:2$ |
| 31 | $42:2,76:2,84:2,98:3,108:2,115:2,123:2,134:2,136:2$ |

The first case is the reverse of the supplied gap order. All four prefixes and
all distance calculations are in `gap_order_dfs_independent.log` and
`independent_verification.log`.

## Independent checks

1. A separately written search, `gap_order_dfs.cpp`, used byte-array distance
   flags, transactional rollback, and the exact reflection quotient
   $g_0<g_{14}$, rather than the primary program's scratch bitsets. It also
   exhausted the search, found no solution, and returned the same
   265,837,903 nodes and every depth count above. The reflection cannot remove
   the only representative of a Sidon family: gaps are distinct, reversal
   swaps the sign of $g_0-g_{14}$, and reflection preserves collisions.
2. `gap_order_exact_radius.cpp` enumerated all 777,000,083 orders supported on
   at most nine of the 15 internal positions. Its count agrees exactly with
   $1+\sum_{k=2}^9 {15\choose k}D_k$, where $D_k$ is the derangement number.
   None was Sidon. The original alone had collision energy 1; all other orders
   in this subsidiary enumeration had energy at least 7.
3. A from-scratch Python enumeration through radius 4 reproduced the complete
   C++ energy histogram: 13,301 permutations and 51 occupied energy classes.
   It also independently checked the original directed differences and all
   four final-prefix failures.

The full-orbit conclusion rests on the exhaustive DFS computations, not on the
earlier simulated annealing or CP-SAT attempts. Simulated annealing made
2,029,339,805 moves without a solution. CP-SAT returned UNKNOWN after 300
seconds and again after strengthening; neither is used as evidence of
nonexistence.

## Reproduction

From this member directory:

```bash
g++ -O3 -std=c++17 -pthread gap_order_dfs_independent.cpp -o gap_order_dfs_independent
./gap_order_dfs_independent 4 > gap_order_dfs_independent.log 2>&1
# Exit 2 means complete 15-root exhaustion with no solution.

g++ -O3 -std=c++17 -pthread gap_order_dfs.cpp -o gap_order_dfs
./gap_order_dfs 1000000000 4 > gap_order_dfs.log 2>&1
# 1,000,000,000 exceeds the exact visited count 265,837,903, so no cap applied.

python3 verify_gap_order.py > independent_verification.log
```

Hashes of the source and result files are in `SHA256SUMS`.

## Consequence and limitation

Changing only endpoint incidence by reordering these exact gap lengths cannot
escape the collision. An escape that retains the positive integer cyclic-gap
sum 319 must therefore change the numeric gap multiset, not merely its order.
The exact reciprocal map changes gap values, so this scoped negative does not
rule out a candidate obtained through that map; every such candidate still
needs inversion, integer/positivity/sum checks, and the directed-difference
test. No Lean or `native_decide` certificate for these DFS runs is claimed.
