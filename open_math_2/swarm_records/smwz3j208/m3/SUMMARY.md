# m3: Route B verdict, canonical-form lemma, corrected exhaustive DFS

## 1. Route B (d15) vacuous -- PROOF (posted f20)
Pair-class matrix B (C(308,2) x 154, one 1/row): rows contain every unit vector e_c, rank 154 over Z,Q,F_p;
B^T B = 154 I. Circulant A_S = sum P^s: A_S A_S^T = kI + M (M symmetric 0/1); det = prod |shat(chi)|^2 = |det A_S|^2,
a tautology. AK subset-rank bounds trivial (pair-rows are unit vectors). No rank/SNF/p-adic invariant separates k=16 from 15/17.

## 2. Canonical-form lemma (PROOF)
If S is the lex-least affine image of its class, 0 in S, s1 = min(S\{0}), then for every unit a
min_{i>0}(a s_i mod n) >= s1; minimizing over a gives gcd(s_i,n) >= s1 for all i, so s1 | n.
At n=308: s1 in {1,2,4,7,11,14,22,28,44,77,154}; every node obeys gcd(s_i,308) >= s1.
Prefix canonicity test: 0 counterexamples exhaustive for all n<=25,k<=5 (cantest3.py).

## 3. Corrected exhaustive DFS (dfs6.c); status at (308,16)
BUG WARNING: two new differences from the same mark x can coincide (x=(s_i+s_j)/2); must be tested
against each other or the search emits false hits (232/240 distinct). With the fix, s1=1 DFS finds
perfect difference sets at (21,5),(91,10),(133,12): e.g. 0 1 3 9 27 49 56 61 77 81 (Z_91),
0 1 3 12 20 34 38 81 88 94 104 109 (Z_133), both brute-force Sidon.
At (308,16) s1=1 class NOT exhausted after ~90 core-min on 4 cores (~2e9 nodes, 370k nodes/s/core):
no witness, no completion. s1 in {2,4,7,11,...} not yet run. OPEN.

## 4. Near-miss seeds (232/240 differences, 4 duplicated classes) for repair
{0,1,4,6,13,21,80,121,152,171,185,196,220,256,266,282}
{0,1,6,8,17,21,58,70,113,167,189,192,215,234,248,278}

## 5. Files
dfs6.c, s3.c (seeded min-conflicts), cantest3.py, repair.py
