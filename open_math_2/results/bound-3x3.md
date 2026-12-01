# The 3x3 bound, closed as far as it goes

Kernels on the 512 matrices:  A = (9, −1, 0),  B = (6, 0, −1), meaning
`+9` on rank-1 differences, `−1` on rank-2 (resp. rank-3), `0` on the other.

## 1. Proved: the single-cut bound, for every subset

For any 0-1 indicator u on the 512 matrices, with û the ±1-character transform,

    9*S1(u) - S2(u) = ( 128 * sum_{rank 2} |uhat|^2 + 224 * sum_{rank 3} |uhat|^2 ) / 512  >= 0
    6*S1(u) - S3(u) = ( 128 * sum_{rank 2} |uhat|^2 + 160 * sum_{rank 3} |uhat|^2 ) / 512  >= 0

Equality iff û vanishes on every character of rank >= 2. Not just cuts: every subset.
Derivation: the kernel is 9*A1 - A2, whose eigenvalues by rank of character are
147, 147, 19, -77 (sum 0, checked); then Parseval collapses the rank-0 and rank-1
terms because their eigenvalues are equal. Checked against direct summation on 309 subsets.

**Where equality lives.** Exactly 50 of the 512 linear cuts are tight: the cuts
{X : <f,X> = 0} for f of rank <= 1. That is 1 + 49 — the zero matrix and the
49 rank-1 matrices u v^T. Equality sits on the Fano x Fano grid.

## 2. Reduced: trees need only laminar pairs

A tree metric is d = sum_e w_e * 1_e with w_e >= 0, so

    d^2 = sum_{e,f} w_e w_f 1_e 1_f   and   1_e 1_f = (1/2)(1_e + 1_f - 1_{e xor f})

hence Q(d) = sum_{e,f} w_e w_f Q(e,f),  Q(e,f) = (q_e + q_f - q_{e xor f})/2.

All terms have w >= 0, so it is enough that **Q(e,f) >= 0 on laminar pairs**
(any two edges of a tree have cuts with one of the four cells empty).
Non-laminar pairs may and do go negative; they never come from a tree.

## 3. Checked

| family | count | result |
|---|---|---|
| all laminar pairs of linear cuts | 1023 | 0 violations, min 0 (tight) |
| random laminar pairs (nested and disjoint), general subsets | 2000 | 0 violations, min 6364 |
| explicit weighted trees, 3 to 11 leaves, random weights | 300 x 2 kernels | Q(d) >= 0, min 23.4 |

## 4. The one gap, stated exactly

Remaining: Q(e,f) >= 0 for arbitrary laminar pairs, equivalently

    disjoint  A, B :   q(A u B)  <= q(A) + q(B)
    nested    S <= T:  q(T \ S)  <= q(S) + q(T)

Neither follows from q >= 0. Both hold in every test above and are tight only at
the 50 rank <= 1 cuts. That is the honest remaining step.

## Files
`verify/pairs2.py` (closed form), `verify/laminar.py` (all three tables).
