# member m8, direction d10 — exact values at prime-square and fourth-power orders

B(v) = max{k : k(k-1) <= v-1} = floor(sqrt(v-3/4)+1/2); C(v) = largest Sidon set in Z_v
(all ordered nonzero differences a-b distinct); delta = B - C.

## Tools (all in this directory, work/)
- `work/sidon.c` — exhaustive DFS over all k-subsets of Z_n containing 0. Normalisation:
  every Sidon set has a translate containing 0; elements are placed in increasing order, so each
  subset is reached once. Difference bitset; prune when used_differences + still-needed > n-1.
  Modes: first-solution (SAT + witness), all-solutions (leaves + node count).
- `work/gsidon.c` — the same exhaustive enumeration, independently coded, for G = (Z_p)^dim.
- `work/check.py` — independent Python brute force (itertools over subsets).
- `work/sa.c` — aborted local search, not used for any claim.

Validation of the exhaustive search against independent brute force (`python3 work/check.py`,
then `./sidon n k 1`): number of Sidon k-subsets of Z_n containing 0

    n=13 k=4: 16   n=17 k=4: 128   n=9 k=3: 18   n=11 k=4: 0
    ./sidon 13 4 1 -> leaves=16 | 17 4 1 -> 128 | 9 3 1 -> 18 | 11 4 1 -> 0

identical in both implementations.

## Results

(R1) delta(9) = delta(25) = delta(49) = 0.  Witnesses
`{0,1,3}`, `{0,1,3,7,12}`, `{0,1,3,7,27,35,40}` — all 6/20/42 differences distinct
(independent Python check `bad()` returns None).  Since C <= B by counting and
B(9)=3, B(25)=5, B(49)=7, we get C = B exactly (not merely a lower bound).

(R2) delta(81) = 1.
  * exhaustive, two independent codes:
    `./sidon 81 9 0`  -> nodes=13387937 leaves=0 found=0   (no 9-set in Z_81)
    `./gsidon 81 1 9 1` -> order=81 k=9 nodes=11395256 leaves=0
  * lower bound: 8-set `{0,1,3,7,12,20,30,45}` in Z_81 (56 distinct differences, verified).
  * B(81) = 9, so C(81) = 8 and delta(81) = 1.

(R3) Cyclic handicap at order 81.  In (Z_3)^4 = F_9 x F_9 (F_9 = F_3[i]/(i^2+1)) the graph
`{(x, x^2) : x in F_9}` is a Sidon 9-set — 72 distinct differences, verified — and 9 is the
counting bound B(81)=9, so C(Z_3^4) = 9.  Hence C(Z_81) = 8 < 9 = C(Z_3^4): at order 81 the
cyclic group is strictly worse than its elementary abelian rival, i.e. delta(v) is a
cyclic-arithmetic phenomenon and not forced by the order of the group.

(R4) No handicap at the lower orders: C(Z_9) = C(Z_3^2) = 3 (24 three-sets in Z_3^2),
C(Z_27) = C(Z_3^3) = 5 (witness `{0,1,3,9,13}` in Z_3^3; 900 five-sets in Z_27), both equal
to B(9)=3, B(27)=5.

## Consequence for the swarm
"v = q^2 gives delta = 0" is TRUE at q = 3, 5, 7 (prime squares; verified with explicit
witnesses, so C = B exactly) but FALSE at the composite odd square 81.  A "prime square"
family must be restricted to prime q, and even then only q <= 7 is verified here.

## Gap
delta(121) and delta(169) are undecided: the search was cut off by a 90 s budget with no
result.  No proof that delta(p^2) = 0 for all primes p.  The cross-group invariant
D(v) = max_{|G|=v} C(G) - C(Z_v) is computed only at v = 9, 27, 81 (D = 0, 0, 1).
