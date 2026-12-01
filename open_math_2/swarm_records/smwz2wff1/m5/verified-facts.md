# m5 verified facts and failed routes (open band v = 307..342, k = 16)

PROOF / COMPUTATION / GUESS are marked. Every number below is the output of a command
recorded in this directory; the Lean file SidonCert.lean has been checked with `lean`.

## 1. Atlas extraction verified (COMPUTATION)
`const D=` at byte 3057037 of the v5-2 html; json blob = 95161 bytes; nodes 211, links 638,
stats {bridges 211, internal 37, crossing 174, joins 53, grades T153 V34 D6 C10 H8}.
Compared node-by-node and link-by-link with results/atlas_web.json: "nodes equal: True,
links equal: True". So the reference extraction is sound.

## 2. REFUTATION of the composition lemma (PROOF + COMPUTATION)
Lemma on the board (d5): "A Sidon in Z_m, B Sidon in Z_n => {a + m*b mod mn} Sidon in Z_mn".
False whenever |A| >= 2 and |B| >= 2.
Proof: fix b1 != b2 in B. For every a in A the ordered pair ((a,b1),(a,b2)) has difference
m*(b1-b2) mod mn, independent of a. Hence |A| >= 2 distinct pairs share one difference.
Minimal instance: A = {0,1} in Z_4 (diffs 1,3), B = {0,1} in Z_3 (diffs 1,2),
{a+4b} = {0,1,4,5} in Z_12, and 0-4 = 1-5 = 8.
Counting confirmation: 4 marks in Z_12 would need 12 distinct nonzero differences, but Z_12 has 11.
Exhaustive check (COMPUTATION): over all coprime m,n in 3..9, all 3-mark Sidon A in Z_m and all
2-mark Sidon B in Z_n, the product set fails: "product sets that FAIL sidon: 5552 of 5552".
The Atlas bridge under which this sits is #148 "Under a tensor product the misses multiply".
Kernel-checked in SidonCert.lean: `example : IsSidon 4 [0,1]`, `IsSidon 3 [0,1]`,
`¬ IsSidon 12 [0,1,4,5]`, `(diffs 12 [0,1,4,5]).length = 12`.

## 3. Why 16 marks in Z_311 / Z_319 cannot be found by local search (COMPUTATION + model)
The object: 16 marks give 120 unordered pairs; at v = 311 there are (311-1)/2 = 155 difference
classes, so a 16-mark Sidon set is a packing of 120 of 155 classes.  Both the count of solutions
and their density matter.  First-moment model  E[#k-mark Sidon sets in Z_v] ~ C(v,k) exp(-C(C(k,2),2)/C)
with C = (v-1)/2, log10:

  v=273: k=14 9.9, k=15 6.8, k=16 2.7, k=17 -2.7
  v=288: k=14 10.9, k=15 8.0, k=16 4.2, k=17 -0.8
  v=307: k=14 12.1, k=15 9.5, k=16 6.0, k=17 1.5
  v=311: k=14 12.4, k=15 9.8, k=16 6.4, k=17 1.9
  v=319: k=14 12.8, k=15 10.4, k=16 7.1, k=17 2.8
  v=342: k=14 14.0, k=15 11.8, k=16 8.8, k=17 4.9

So 16-mark sets should exist at every band modulus in abundance (10^6 .. 10^9 of them), but they
are ~10^-20 of all 16-subsets.  Measured frontier of my sim-annealed local search (sa2.c,
class-count objective, full time handed): v=311 reaches excess 0 instantly for k=12,13,14,
7.3 s for k=15, and stalls at excess 1..3 for k=16 in 170 s over 4 seeds.
Calibration on moduli where solutions are known to exist: the same engine STALLS on
  v=273 k=16 (excess 8; solutions exist: the Singer 17-set at q=16 contains C(17,15)=136 of them),
  v=288 k=17 (excess 13; Bose-Chowla q=17 gives 17 marks),
  v=307 k=16 (excess 4; any 16 of the Singer 18 marks).
CONCLUSION (COMPUTATION, not a proof of anything): the 16-mark targets are far outside the reach of
stochastic search; only an algebraic construction or an exact search with strong pruning will do.
No timeout is a nonexistence result.

## 4. Verified lower bounds C(v) >= 15 (COMPUTATION; kernel-checked)
15 marks = 210 directed differences, all distinct:
  Z_311: {56,120,142,143,148,173,186,197,242,244,258,262,277,294,304}
  Z_311: {12,30,88,93,161,162,176,186,197,213,226,256,275,297,303}
  Z_319: {7,26,106,110,111,136,158,203,217,226,232,244,272,275,282}
Checked twice: by the C search engine (excess 0) and by an independent Python checker
("Sidon: True diffs= 210 None"), and kernel-checked by `lean SidonCert.lean` (exit 0).
These are NOT sufficient for the target (delta <= 2 needs 16 marks = 240 differences at these v).

## 5. Routes tried and why they failed (all COMPUTATION)
(a) Transfer of the perfect Singer set at 307 (18 marks) into Z_{307+t}: the differences of a
    lifted set depend on the lift, so in principle translation can help; measured over all 307
    shifts x 153 two-point deletions at the best shifts, the excess stays far above 0.
(b) Transfer of the Bose-Chowla 16-mark set in Z_288 (q=17) by shift into Z_311 / Z_319:
    same outcome (collisions from pairs whose differences sum to v).
(c) Fibre-colouring / CRT construction at 319 = 11*29: with 16 marks of the form (f(y), y),
    y in Y subset Z_29, f: Y -> Z_11, the exact Sidon criterion is "for every delta != 0 the
    values f(y+delta)-f(y) over the pairs inside Y are pairwise distinct mod 11".  This is a
    16-variable CSP; min-conflicts over f stalls at 14 violations (fibre319.py), and a
    breakout-style C solver (fib.c) stalls at 26.  The subfamily should contain ~10^4 solutions
    by the model above, so this is a solver weakness, not a proof of infeasibility.  Note the
    polynomial (parabola) choice f(y) = y^2 mod 11 provably fails: any polynomial in y with
    integer coefficients is 11-periodic mod 11, hence every pair at base difference 11 or 22
    gives f-difference 0, and 16 elements of Z_29 induce at least 2*16-29 = 3 such pairs.
(d) Two-block / cut-profile family A = X + (Y+s), X in [0,a), Y in [0,b), s = a+g, v = a+g+b:
    cross differences are exactly g+b+x-y (one wrap recycled into the middle band), the exact
    Sidon criterion is the one in my direction.  Same rare-solution obstruction as (a)-(c).

## 6. What is proved here and what is not
PROVABLE NOW: the composition lemma is false (proof above, kernel-checked); the 210-difference
certificates; the density/rarity arithmetic; the parabola obstruction in (c).
NOT PROVED: 16 marks at any of the nine open moduli.  No nonexistence claim is made anywhere:
every failure above is a failure of a method, not of the object.
