# Leaf peeling: exact identity and obstruction to a Schur induction

Let `C[x,y]=c(x-y)`, and let `x` be a leaf with pendant length `l`, attached at `u`.
Put `g = sum_{y != x} C[x,y] d(u,y)` and `Q0 = Q` with `l` replaced by 0.
Because `sum_y C[x,y]=36`, expanding `d(x,y)=l+d(u,y)` gives

    Q = Q0 + 36 l^2 + 2 l g
      = 36 (l+g/36)^2 + (Q0-g^2/36).

Thus `36 Q0 >= g^2` would imply `Q>=0`, but this strengthened inequality
is not closed under repeated leaf elimination.

For the ordinary star, `Q(z)=z^T P z`, where `P=C+36 I`. Eliminating a
pendant variable is precisely a Schur complement. Eliminate `0`, then `6`.
On the remaining fourteen variables, take

    z[j] = 1/6  for j in {2,3,4,5,10,12},
    z[j] = 0    for all remaining j except 0,6.

The twice-Schur-complemented value is exactly `-139/54`.
Reconstructing the minimizers in the two eliminated variables gives

    z[0] = z[6] = -10/27.

All six positive entries are `1/6`; every other entry is zero. Direct
substitution in `z^T P z` gives `-139/54`, and `(P z)[0]=(P z)[6]=0`.
Hence after two eliminations the Schur form is negative on the nonnegative
orthant of the remaining star arms. The eliminated arms are negative, so this
is not a counterexample to the original star theorem; it only kills naive
repeated Schur-complement induction with this strengthened invariant.

Reproduce with `python3 exact_schur.py` and `python3 verify_obstruction.py`.
The full rational Schur matrix is in `schur_two_matrix.txt`.
