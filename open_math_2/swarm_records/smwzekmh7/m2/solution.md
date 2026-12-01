# Adversarial constructions for interval Sidon capacity

## Scope and replay

All computations use direct integer unordered sums, including doubles. The packet was extracted to `run.py` and replayed with exit status 0 in 1.39 seconds. Every required value matched: 66457/66426/31/{2:31}; padding rows 18/8/7, 21/14/13, 23/16/15, 20/16/13, 22/20/17; training 14 and held out 3; both hard witnesses and unit/cyclic tests; and pilot rows `[36,0,0],1,1,5` and `[35,0,0],2,2,5`. Full output is `replay.txt`.

The results below delimit what cheap certificates can determine. They do not give an asymptotic estimate for `h(N)` and do not invalidate any of the proved upper bounds tested.

## 1. Exact largest-capacity construction (PROOF)

For a finite integer window `W`, write `h(W)` for the largest size of a Sidon subset of `W`. For every `0 <= s <= h(W)`,

```
max { cap(A,W) : A is an s-mark Sidon seed in W } = h(W)-s.
```

Indeed, any completion gives a Sidon set of size `s+cap(A,W)`, proving `<=`. Conversely, choose a maximum Sidon set `B` and an arbitrary `s`-subset `A` of `B`. Then `S=B\A` is a feasible extension of size `h(W)-s`, proving `>=`.

Consequently, an upper rule depending only on `W` and `|A|` cannot be smaller than `h(W)-|A|`; at a sub-seed of a maximum ruler that rule must allow the known completion. This is the precise realizability barrier for seed-size-only rules, not a claim about richer seed-dependent rules.

COMPUTATION, COMPLETE for every Sidon seed in `[0,n-1]`, `1<=n<=10`: `constructions.py --max-n 10` checks this identity for every admissible `s` and gives explicit maximum rulers/witnesses. Output: `constructions-10.out` and `constructions-10.json`.

## 2. Isomorphic pair shadows need not have equal capacity

### Small triple-only control (COMPUTATION, COMPLETE)

In `W=[0,19]`, take

```
X = {1,7,11},                  Y = {3,7,13},
U(X) = (0,2,8,10,12,14,16,18,19),
U(Y) = (0,2,4,6,12,14,15,16,18).
```

The relabelling `phi:U(Y)->U(X)`

```
0->14, 2->2, 4->0, 6->8, 12->12,
14->10, 15->19, 16->18, 18->16
```

is an isomorphism of the full pair-conflict graphs. Each has 9 vertices and 21 edges, and their common pair-shadow independence polynomial is

```
1 + 9z + 15z^2 + 7z^3.
```

In particular `alpha(G_2(X))=alpha(G_2(Y))=3`. Every isomorphism-invariant integer bound computed from the pair graph alone is therefore identical for `X` and `Y`.

The full censuses differ:

```
seed   exact c polynomial           capacity   minimal [2,3,4]-edges   nu   9-nu
X      1+9z+15z^2+2z^3                 3          [21,5,0]            4      5
Y      1+9z+15z^2                      2          [21,7,0]            4      5
```

For `X`, feasible largest extensions are `{0,16,19}` and `{16,18,19}`. For `Y`, all seven pair-independent triples are precisely the seven minimal forbidden triples

```
(0,2,15), (0,12,15), (2,15,16), (0,15,18),
(4,15,18), (6,15,18), (15,16,18).
```

Thus the higher hypergraph proves capacity 2 for `Y`, while neither the whole pair graph nor any of its isomorphism invariants can separate `3` from `2`. The full matching bound is 5 on both.

The script `isomorphic_shadow_20.py` independently enumerates all `2^9` candidate subsets, checks the explicit isomorphism and every displayed value in 0.04 seconds. Output: `isomorphic_shadow_20.out`.

### Larger control with a quadruple level (COMPUTATION, COMPLETE)

In `W=[0,17]`, seeds `X={2,8}` and `Y={3,9}` similarly have isomorphic full pair shadows on 14 vertices. Their common shadow polynomial is

```
1+14z+62z^2+112z^3+81z^4+18z^5,
```

but their exact censuses begin

```
X: [1,14,62,52,0,0,...], capacity 3;
Y: [1,14,62,48,1,0,...], capacity 4, uniquely witnessed by {0,5,16,17}.
```

Their full minimal-obstruction histograms are `[29,60,2]` and `[29,64,3]`; both matching bounds are 7. The explicit mapping and exhaustive `2^14` verification (0.42 seconds) are in `isomorphic_shadow_18.py` and `.out`.

These are finite counterexamples to exactness of pair-only methods, not counterexamples to the inequality `cap<=alpha(G_2)`.

## 3. Mixed local-capacity-cover LP barrier (PROOF + EXACT COMPUTATION)

On `Y={3,7,13}` above, the mixed cover LP allowing

* every pair clique `C`, with local capacity `beta_C=1`, and
* every higher forbidden `r`-edge `C`, with `beta_C=r-1`,

has optimum exactly 3. Hence its integer upper bound is 3, although the exact capacity is 2.

A primal cover of value 3 is

```
(0,4,6,16), (2,12,14,18), (15),
```

with weight 1 on each pair clique. A dual feasible vector on `U(Y)` in its displayed order is

```
z = (1/2, 1/2, 0, 1/2, 0, 0, 1, 0, 1/2),    sum z = 3.
```

`lp_barrier_20.py` exhaustively checks all 61 pair cliques and all seven triple edges for `sum_(v in C) z_v <= beta_C`. Weak duality is elementary: for any nonnegative cover `y_C` covering every vertex at least once,

```
sum_C beta_C y_C >= sum_C y_C sum_(v in C) z_v
                  = sum_v z_v sum_(C containing v) y_C >= sum_v z_v = 3.
```

The primal cover attains 3, so no improved primal/dual selection within this block family exists. For `X`, the isomorphic image of the primal cover has value 3 and the actual feasible triple forces every valid upper bound to be at least 3; its optimum is therefore 3 too. On this pair, the mixed LP fails to distinguish capacities 3 and 2. This is a witnessed limitation, not an invalidity claim.

The exact clique-cover value 3 follows from the displayed cover together with `alpha(G_2)=3`: no clique cover can have fewer blocks than an independent set has vertices, because an independent set meets each clique at most once. The standalone main counterexample needs no external spectral or degree computation.

## 4. Higher-edge counts and matching still do not determine capacity

In `W=[0,17]`, the nondegenerate three-mark seeds

```
P={0,1,11},  Q={2,7,14}
```

have the same tuple

```
(|U|, #pair conflicts, [numbers of 2,3,4 minimal edges], nu, alpha(G_2), c1, c2)
= (11,36,[36,5,0],5,3,11,19).
```

Nevertheless,

```
c(P)=[1,11,19,1,0,...], cap(P)=3, witness {8,13,17};
c(Q)=[1,11,19,0,...],   cap(Q)=2.
```

`P` has six pair-independent triples and five triple obstructions; `Q` has five pair-independent triples, all forbidden. Hence no exact formula using only the displayed cheap scalars exists. `adversarial_18.py` gives an independent brute-force verification in 0.08 seconds; output is `adversarial_18.out`.

## 5. Exact finite search convention

The displayed witness computations are COMPLETE exhaustive enumerations of the stated candidate powersets, not sampled or timeout results. The rank-four reduction used to generate minimal obstructions is exact: one sum collision has at most four marks; deleting old seed marks leaves a forbidden set of at most four new marks, so an inclusion-minimal forbidden set has size at most four. The supplied `{0,2}` quadruple test shows that four is necessary. Full feasibility counts are also checked directly with sums, independently of obstruction generation.

The exploratory program that located the isomorphic controls stopped at the first discovered capacity split in each of window sizes 18 and 20, so those discovery runs are not exhaustive censuses and no absence claim is made from them. A later window-21 extension hit its 300-second shell deadline and is UNKNOWN, not a negative result. All displayed witness verifications themselves are COMPLETE enumerations.

## Replay commands

From this directory:

```
python3 run.py
python3 constructions.py --max-n 10 --json constructions-10.json
python3 isomorphic_shadow_20.py
python3 isomorphic_shadow_18.py
python3 adversarial_18.py
python3 lp_barrier_20.py
```

Every listed command has been run successfully. Total runtime is a few seconds, dominated by the packet replay.
