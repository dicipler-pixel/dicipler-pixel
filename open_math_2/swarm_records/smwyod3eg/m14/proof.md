# delta(v) <= 2 for every v <= 272  (so the least v with delta >= 3 is >= 273)

## Statement (proof, with the settled input taken as given)
For every v <= 272, C(v) >= B(v) - 2, i.e. delta(v) <= 2.

* v <= 156: settled input (delta <= 1 for v <= 133; delta(134) = 2; 11-sets for 135 <= v <= 156).
* 157 <= v <= 272: explicit witnesses, one k-element Sidon set per v with k = B(v)-2
  (k = 11 for 157..182, 12 for 183..210, 13 for 211..240, 14 for 241..272).
  Table: results/verified_witnesses.json (134 sets). Each set was independently
  re-verified by computing all k(k-1) ordered differences and checking they are
  pairwise distinct (code/sidon.py, function is_sidon).

Command and output (run in code/):
    python3 final.py
    delta<=2 certified for all v <=  272
    missing just above: [273, 274, ..., 294, 307, ...]
    total verified witnesses: 134

## Lemmas used / proved
1. Counting bound. B(v) = max{k : k(k-1) <= v-1}; if A is Sidon in Z_v then the
   k(k-1) ordered differences are distinct nonzero residues, so k(k-1) <= v-1.
2. Parity (torsion) lemma (proof). Let v be even and A a Sidon set in Z_v with
   k elements, e of them even and o odd. Even residues form a subgroup of order
   v/2 with v/2-1 nonzero elements, odd residues are the other coset with v/2
   elements. Same-parity ordered pairs give distinct nonzero even differences, so
   e(e-1)+o(o-1) <= v/2-1; cross-parity ordered pairs give distinct odd
   differences, so 2eo <= v/2. Consequence (computed): for
   v in {158,184,212,214,274,276,278,344,346,348,382,422,424,464,466} (all even,
   <= 500) no split (e,o) with e+o = B(v) satisfies both, so no B(v)-element
   Sidon set exists and delta(v) >= 1 there. E.g. Z_158 has no 13-set, Z_184 no
   14-set.
3. Singer construction (verified). For q in {13,17,19,23,29}, with omega a
   primitive element of F_{q^3}, the set D = { i : the x^2-coefficient of omega^i
   is 0 } in Z_{q^2+q+1} is a perfect difference set of size q+1; verified by
   exhaustive difference check (code/singer.py):
   13 183 14 / 17 307 18 / 19 381 20 / 23 553 24 / 29 871 30  (q, modulus, size).
4. Transfer with dilation/translation/puncturing: u a unit mod n, t a translate,
   reduce (u*D+t) mod n mod v and delete points until no difference repeats;
   every accepted set is re-verified by the full difference check.
5. Consequences for the first "holes" of the interval lift:
   C(211) >= 13 and C(212) >= 13 (13-element sets in the table), and B(211) =
   B(212) = 15, hence delta(211) <= 2 and delta(212) <= 2. The two moduli that
   the lift from optimal Golomb rulers cannot reach (2*106+1 = 213 > 212) are
   therefore not counterexamples.

## Commands that produced the witnesses
    ./sweep 157 283 150000 6        # local search on sum_d C(cnt_d,2), self-checked
    python3 drive.py 211 320        # Singer-seed transfer (./transfer), each checked
    ./dfs 184 184 4000000 ; ./dfs 192 192 4000000   # the two k=12 gaps
Output lines are in code/witnesses.txt, code/trans.txt, code/dfs_out.txt.

## Remaining gap
No witness of size B(v)-2 is known to me for v in 273..282, 284..290, 294 (k=15)
and for most v >= 307 (k>=16); v >= 307 is also where the interval lift from
integer Sidon sets stops (GR(16) = 177 gives only v >= 355). Nothing is known
about upper bounds there: delta(v) >= 1 only at the even v listed in lemma 2,
delta(v) <= 2 only below 273.
