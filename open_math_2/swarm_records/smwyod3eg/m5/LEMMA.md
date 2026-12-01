# Ruler lemma, transfer ceiling, and two dead constructions (m5, direction d2)

Notation. `B(v) = max{k : k(k-1) <= v-1}` (= floor(sqrt(v-3/4)+1/2)), `C(v)` = largest size of
`S subset Z_v` with all k(k-1) nonzero differences `a-b` pairwise distinct, `delta(v)=B(v)-C(v)`.
"Ruler" = finite set of integers whose C(k,2) positive pairwise distances are pairwise distinct
(equivalently: an integer Golomb ruler).

## Lemma 1 (ruler lemma). PROOF

Let `S subset Z_v`, `|S| = k`, and let `S~ = {t_0 < t_1 < ... < t_{k-1}} subset [0,v)` be its
canonical lift. Let `R = {t_j - t_i : j > i}` (the C(k,2) positive distances, as integers).
Then

  `S` is Sidon in `Z_v`  <=>  (i) the elements of `R` are pairwise distinct as integers,
                              (ii) no two elements of `R` (possibly equal) sum to `v`.

Proof. Write `D = {+-r : r in R}` for the k(k-1) signed differences `a-b`, `a,b in S, a!=b`.
Sidon says the map `(a,b) -> a-b mod v` is injective, i.e. no two distinct elements of `D`
are congruent mod v. All elements of `D` lie in `(-v,v)`, so `d1 = d2 mod v` with `d1 != d2`
forces `d1 - d2 = +-v`. Given r1,r2 in R, the four signed combinations give
`r1-r2` (never +-v since `|r1-r2| <= v-2`), `-r1+r2` (same), `r1+r2` and `-(r1+r2)`;
the last is `= +-v` iff `r1 + r2 = v`. (The case of the two ordered pairs `(a,b),(b,a)` of one
unordered pair is exactly `2(a-b) = +-v`, i.e. `r1 = r2 = v/2`, which is case (ii) with
`r1 = r2`.) Two signed differences coincide as integers iff they come from the same ordered
pair with the same distance, which is excluded by (i). This proves both implications. QED

Corollary 1.1 (interval lift). A k-mark ruler of diameter `l` is a Sidon set in `Z_v` for
every `v >= 2l+1` (then `2l < v` and (ii) is vacuous). Verified numerically in
`work/cover2.c` on the Singer 12-set of `Z_133` etc.

Corollary 1.2. `delta(v) >= 3` <=> `Z_v` has **no** Sidon set of size `B(v)-2` (deleting points
from a Sidon set leaves one). So a certificate for `delta(v) <= 2` on a range needs only
*witnesses* of size `B(v)-2`, never an UNSAT run; conversely any `delta(v) >= 3` claim needs a
complete search.

## Transfer ceiling (why Corollary 1.1 cannot settle the question). OBSERVATION

Transfer from rulers certifies `C(v) >= K` only for `v > diam`. By the lemma the extra
condition is exactly `v not in R+R`, and `R+R` contains `l + R` (where `l = diam in R`), so
every modulus in `[l + r_min, 2l]` hit by `l+R` is excluded. Concretely a K-ruler with
diameter `l` gives nothing below `l+1` and gives all `v >= 2l+1`; the moduli where
`B(v)-2 = K` are `v <= (K+2)(K+3)`, while a K-mark ruler has `C(K,2)` distinct distances inside
`[1,l]`, so `l >= C(K,2) ~ K^2/2` and in practice `l` is far larger than that bound. Hence
transfer covers only the *upper* part `v >= 2*diam+1` of each block and leaves the block bottom,
where the deficit is forced, uncovered. Measured: random sampling of 12-mark rulers
(`work/cover2.c`, 250 s, two seeds) produced **0** certificates for the 22 moduli `135..156`.
This is an explanation, not a theorem: it does not exclude a cleverer choice of ruler.

## Dead construction 1: CRT products. REFUTED

"C(mn) >= C(m) C(n)" is FALSE: `C(7) = B(7) = 3` but `C(49) = B(49) = 7 < 9` (counting bound;
`C(49)=7` proven by our exhaustive search, see `data/`). Reason: a product of Sidon sets is not
Sidon, because zero difference in one coordinate is compatible with many values in the other
(e.g. `(3,0)-(1,0) = (3,1)-(1,1) = (2,0)` in `Z_7 x Z_7`). Do not use products.

## Dead construction 2: monotone divisibility. TRUE BUT USELESS

`d | n` implies `C(n) >= C(d)` (multiply by `n/d`). Since `C(d) ~ sqrt(d)`, reaching
`B(n)-2 ~ sqrt(n)` needs `d` close to `n`, so it gives nothing asymptotically.

## Data (computation, all lines end with COMPLETE)

`data/delta_exact_2_40.txt`, `data/delta_exact_41_72.txt`, summary in `data/summary_delta.txt`:
delta(v) is determined exactly for **every** `v <= 72`; `delta(v) = 1` exactly for
v in {22,32,33,34,43,44,45,46,47,58,59,60,61,62} and `delta(v) = 0` for the other 57 values;
no `v <= 72` has `delta >= 2`. Note `delta(8) = delta(9) = ... = delta(12) = 0`, so the claim
that `delta = 0` only at planar moduli `q^2+q+1` is FALSE (8 is not of that form); 43 = 6^2+6+1
does have `delta = 1`, consistent with Bruck-Ryser-Chowla excluding a plane of order 6.

Explicit full-size witnesses found here (each verified twice, `work/sidon verify` and an
independent Python check): `Z_133` has a 12-element Sidon set (Singer, q=11)
0 21 50 61 64 80 84 106 108 115 116 121; `Z_156` has one (Ruzsa family, p=13)
0 1 3 10 18 32 38 43 59 89 93 112. So `delta(133) = delta(156) = 0`. See `witnesses.txt`.
