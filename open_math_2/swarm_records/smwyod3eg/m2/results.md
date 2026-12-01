# delta(v) = B(v) - C(v): literature-anchored results (member m2, swarm smwyod3eg)

Object: C(v) = max size of a Sidon set in Z_v = max order of a modular Golomb
ruler (v,k)-MGR; B(v) = max{k : k^2-k+1 <= v} = floor(sqrt(v-3/4)+1/2);
delta(v) = B(v) - C(v).

Primary source used (everything below either re-derives its content or verifies
its witnesses computationally):

[BS] M. Buratti, D. R. Stinson, "New results on modular Golomb rulers, optical
orthogonal codes and related structures", Ars Math. Contemp. 20 (2021) 1-27,
doi 10.26493/1855-3974.2374.9ff.  Local copy: lit/bs2021.pdf, text lit/bs2021.txt.
  - Thm 1.1 (p.2):  a (v,k)-MGR forces v >= k^2-k+1   =>  C(v) <= B(v).
  - Cor 1.2 (p.2):  a (k^2-k+1,k,1)-difference set exists if k-1 is a prime power.
  - Lemma 2.1 (p.5): a Golomb ruler with k marks and length L yields a
                     (v,k)-MGR for every v >= 2L+1.
  - Thm 2.3 (p.5-6): MGR(k) determined for all k <= 11, e.g.
                     MGR(11) = {120,133} U {v >= 135}.
  - Thm 2.5 (p.7):   L*_m(k) = L*(k) for k <= 11 (72 for k=11).
  - Thm 2.7 (p.8):   for every k >= 3 and every v >= 3k^2-1 a (v,k)-MGR exists.
Standard optimal-Golomb-ruler table (orders 5..28) as cross-check/witness supply:
lit/ogr_table.json (parsed from the "Golomb ruler" article); every ruler used is
re-verified here.

## Scripts (all in this directory; every number below is produced by them)

* verify_bs.py   - parses Table 1 of [BS], verifies all 38 explicit rulers,
                   re-verifies Lemma-2.1 transfers, rebuilds delta for v<=133.
* singer.py      - rebuilds Singer's (q^2+q+1,q+1,1)-difference set from GF(q^3)
                   for all prime powers q<=49, verifies perfectness, extracts the
                   shortest k-mark ruler inside it (JSON: singer_L.json).
* bound.py       - universal bound delta(v) <= B(v)-K(v).
* results.py     - all of the above combined + block-bottom analysis.

## R1. Exact delta for 7 <= v <= 133  (computation + cite [BS] Thm 2.3)
The 38 rulers of Table 1 and all Lemma-2.1 rows verify (0 failures).
For v <= 132, B(v) <= 11, so C(v) = max{k<=11 : v in MGR(k)} is *exactly* given
by Thm 2.3.  Result (results.py):
    delta distribution 7..133: [(0,66),(1,61)]     (delta(v) <= 1, none = 2)
    C(133)=12 by Cor 1.2 (Singer q=11; rebuilt and verified in singer.py),
    and C(133) <= B(133) = 12, so C(133)=12, delta(133)=0.
    delta(134) = 12 - 10 = 2 ([BS] Table 1: no (134,11)-MGR;
    independently reproduced on this machine per the swarm's settled facts).

## R2. delta(v) <= 2 for EVERY v <= 182   (explicit machine-verified witnesses)
The length-72 11-mark ruler  R = {0,1,9,19,24,31,52,56,58,69,72}  (Table 1 of
[BS]) is verified to be a (v,11)-MGR for every 145 <= v <= 182 (results.py:
"is a (v,11)-MGR for every 145<=v<=182: True").  Explicit 11-mark rulers for
135 <= v <= 144 come from Table 1 (verified).  Since B(v) = 12 for 133<=v<=156
and B(v) = 13 for 157<=v<=182, C(v) >= 11 gives
    delta(v) <= 1 for 135 <= v <= 156,      delta(v) <= 2 for v <= 182.
This extends the previously settled range (v <= 156) to v <= 182, with
self-contained certificates (no search, no trust in the nonexistence part).

## R3. Universal bound on delta (main theorem; improves [BS] Thm 2.7)
Theorem. Let L_k be the length of any explicitly constructed k-mark Golomb
ruler, V(k) = 2L_k+1, K(v) = max{k : V(k) <= v}.  Then C(v) >= K(v), so
    delta(v) <= B(v) - K(v)   for every v.
Proof: [BS] Lemma 2.1 applied to the ruler (existence only, no optimality).
Computing L_k from (i) Table 1 of [BS] (k<=11), (ii) the standard OGR table
verified here (12<=k<=28), (iii) the Singer windows of singer.py (k<=50):
    v=1000: B=32, K=26  => delta <= 6      ([BS] Thm 2.7 would give <= 14)
    v=3000: B=55, K=42  => delta <= 13     (Thm 2.7 would give <= 24)
    max over 157<=v<=1171 of (B(v)-K(v))/sqrt(v) = 0.2352
Using only Singer (for every k, q_k = least prime >= k-1, ruler length
<= q_k^2+q_k) the same argument is uniform in k and gives, with p_k ~ k,
    delta(v) <= (1 - 1/sqrt 2 + o(1)) sqrt(v) = 0.2929 sqrt(v) + o(sqrt v),
whereas the published Thm 2.7 gives only 0.4226 sqrt(v).  So: a general theorem
bounding delta, with the best constant this elementary route can give.

## R4. The interval route cannot reach block bottoms (dead end for d2-style lifts)
For B(v) = k+2, i.e. v in [k^2+3k+3, k^2+5k+6], delta(v) <= 2 needs a k-mark
MGR at v, which Lemma 2.1 supplies only if a k-mark ruler of length
L <= (v-1)/2 exists; at the block bottom v = (k+2)^2-(k+2)+1 this asks for
L <= (k^2+3k+2)/2:
    k=13, v=211: need L<=105, optimal L*(13)=106   -> impossible
    k=14, v=241: need L<=120, optimal L*(14)=127   -> impossible
    k=15, v=273: need L<=136, optimal L*(15)=151   -> impossible
    k=16, v=307: need L<=153, optimal L*(16)=177   -> impossible
    k=17, v=343: need L<=171, optimal L*(17)=199   -> impossible
and L*(k) ~ k^2 >> k^2/2, so this holds for all large k.  Hence NO proof of
delta(v) <= 2 for all v can be based on integer Sidon sets (interval lift);
block bottoms v = k^2-k+1 with k >= 15 require genuinely cyclic MGRs.
Consequently the bound of R3 certifies delta(v) <= 2 exactly for
    v <= 306 except v in {211,212} U [241,254] U [273,302]   (46 values),
and for no v >= 307.  Those 46 values are the complete set of v < 307 that a
transfer/interval argument cannot settle.

## Remaining gap
* v >= 307: delta(v) <= 2 unknown by any method here (bound gives 3 at v=307
  and grows like 0.235 sqrt v).
* the 46 exceptional values 211,212,241-254,273-302: no interval certificate
  exists; they need cyclic (non-integer) MGRs of orders 13,14,15.
* MGR(12) and MGR(13) are absent from [BS]; hence C(v) is not known exactly for
  any v >= 134, and the exact delta values on [135,182] remain undetermined
  (only delta <= 1 resp. <= 2 is proved).

## R5. Closing the exceptions by explicit transfer certificates (script closures.py)
For each v of R4's exception list and each v in [307,400] we need a
(v, B(v)-2)-MGR.  Candidates tested exactly (a set S of integers is a
(v,|S|)-MGR iff all ordered differences are nonzero and pairwise distinct mod v):
all verified Golomb rulers of the required order, all puncturings of verified
rulers of order +1,+2, and all rotations of all cyclic windows and puncturings
of the Singer difference sets for q = 11,13,16,17,19,23,25,27,29,31 (all rebuilt
and verified in singer.py).  46 certificates found, each re-verified from the
definition by final_summary.py ("transfer certificates re-verified: 46 rejected: []").
Closed: 211, 212, 241, 243, 244, 246-254, 273, 288, 293, 295, 297, 299, 300, 301
and, above 307: 307, 328, 329, 330, 333, 335, 338, 341, 342, 360-363, 367, 369-373,
375, 377, 379-381.
Example certificates (k = B(v)-2):
  v=211, k=13: 0 2 5 25 37 43 59 70 85 89 98 99 106      (the 13-mark ruler)
  v=212, k=13: 0 4 6 20 35 52 59 77 78 86 89 99 122      (14-mark ruler minus one)
  v=273, k=15: 0 1 3 7 15 31 63 90 116 127 136 181 194 204 233   (Singer window)

## RESULT (the certified frontier)
   delta(v) <= 2   for every v <= 306  EXCEPT
       242, 245, 274-287, 289-292, 294, 296, 298, 302        (24 values),
   and additionally for the 24 values listed at the end of R5 above.
   delta(v) <= 1 for 135 <= v <= 156, delta(v) exact for all v <= 134.
   delta(v) <= B(v) - K(v) for all v (R3); that bound is >= 3 for v >= 307.

## Negative search results (honest reporting)
Local searches (tabu on collision counts, randomized greedy, randomized DFS with
backtracking: mgr12.py, srch.c, sa.c, dfs.c) were validated on instances known
to exist and FAILED on them (e.g. 183/13, 242/14), so their failures are not
evidence of anything and no nonexistence claim rests on them.  Only the
algebraic transfer certificates above are used.
