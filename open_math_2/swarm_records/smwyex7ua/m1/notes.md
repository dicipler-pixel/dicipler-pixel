# Erdős problem 30 (Sidon sets): certified data, the Singer dictionary, and what the numbers say

**Status of this note.** Nothing here proves or disproves the conjecture, and no published
constant is improved. It contains (a) two standard lemmas written out in full and machine
checked, (b) an explicit Singer construction, built from scratch and verified, plus a sharp
form of the lower bound at N = q^2+1, (c) *certified* exact values of h(N) for every
N <= 128, and (d) a precise statement of what that data does and does not imply.
Every number below is the output of a script in this directory; the commands are in §6.
Legend: **PROOF** = written argument, checkable line by line. **COMPUTATION** = result of a
script here, with the exhaustive-search certificate described in §3. **CITED** = quoted from
the literature via the problem statement, not re-derived here. **GUESS** = explicitly labelled.

Notation: A ⊆ {1,...,N} is *Sidon* if the sums a+b (a ≤ b, a,b ∈ A) are pairwise distinct.
h(N) = max|A| over Sidon A ⊆ {1..N};  s(k) = min{N : h(N) ≥ k} = least N carrying a Sidon
k-set.  A Sidon k-set, in the marks a_1 < ... < a_k, is the same thing as a k-mark **Golomb
ruler** of length a_k - a_1, so s(k) = (optimal k-mark ruler length) + 1.

---

## 1. Two lemmas (**PROOF**), machine checked

**Lemma 1.** For A ⊆ Z with |A| ≥ 2, TFAE: (i) A is Sidon; (ii) a ↦ b difference map
(a,b) ↦ a-b is injective on {(a,b) : a,b ∈ A, a ≠ b}; (iii) the positive differences
{a-b : a,b ∈ A, a > b} are pairwise distinct.

*Proof.* (iii) ⇒ (i). Suppose a+b = c+d with a,b,c,d ∈ A, a ≤ b, c ≤ d and {a,b} ≠ {c,d}.
The two unordered pairs are distinct, and they cannot share an element: b = d forces a = c,
and b = c forces a = d, and either way {a,b} = {c,d}. So a,b,c,d are distinct; let a be the
least of them. Then a < c, a < d, and b = c+d-a > max(c,d). Hence a < min(c,d) ≤ max(c,d) < b
and b - max(c,d) = min(c,d) - a is a positive difference realised by the two distinct ordered
pairs (b, max(c,d)) and (min(c,d), a) — distinct because b > max(c,d) ≥ min(c,d) > a.
Contradiction with (iii).
(i) ⇒ (iii). Suppose a > b, c > d and a-b = c-d. Then a+d = b+c, so {a,d} = {b,c}. If
a = b then a > b fails; hence a = c and d = b, i.e. (a,b) = (c,d). ∎ The equivalence with
(ii) is the same statement with signs.

**Consequence used by the search.** For x > max S, S ∪ {x} is Sidon iff x - s ∉ Δ(S) for
every s ∈ S, where Δ(S) = {|u-v| : u,v ∈ S, u ≠ v}: the new differences x-s are distinct
from each other automatically (s distinct) and must avoid the old ones. Hence the search
state is exactly (S, Δ(S)); this is what span.c/span2.c and search.py run.

**Lemma 2.** Let v ≥ 2, D ⊆ {0,...,v-1}, and suppose every nonzero residue mod v is a
difference of exactly one ordered pair of distinct elements of D (a *perfect difference set*;
this forces |D|(|D|-1) = v-1). Then D is a Sidon set of integers.

*Proof.* Suppose a+b = c+d with a,b,c,d ∈ D and {a,b} ≠ {c,d}. If a = c then b = d and the
pairs agree, so a ≠ c, and then d ≠ b; moreover a-c = d-b ≠ 0 and |a-c|, |d-b| < v, so
a-c ≡ d-b (mod v) is an equality of the differences of the ordered pairs (a,c) and (d,b).
Those pairs are distinct, since a = d would give c = b, i.e. {a,b} = {c,d}. This contradicts
the defining injectivity of the difference map. ∎

A perfect difference set is thus a Sidon set that is "as dense as possible": |D|(|D|-1) = v-1
is exactly the number of nonzero differences, so *every* nonzero residue is used once. A
Sidon set of size k inside a window of length N with N = k(k-1)+1 therefore has all its
differences distinct and *filling* the range, i.e. is a perfect difference set mod N.
This is the exact sense in which the Sidon problem *is* the perfect-difference-set problem;
Sidon sets are the "sparse" generalisation of it.

---

## 2. Singer's construction (**CITED** theorem, **PROOF** of the sharp corollary, construction **COMPUTATION**)

**Theorem (Singer 1938, CITED).** For every prime power q, v = q^2+q+1 has a perfect
difference set of size q+1. Consequently h(q^2+q+1) ≥ q+1.

*Explicit construction used here* (singer.py). Let F = GF(q^3) = GF(q)[z]/(g), g an
irreducible cubic over GF(q), and θ a primitive element of F*. The nonzero elements of F
form v = (q^3-1)/(q-1) classes under multiplication by GF(q)*, i.e. the points of PG(2,q),
and since θ^v has order q-1 it lies in GF(q)*, so θ^0,...,θ^{v-1} is a transversal of them.
Take the line U = GF(q)-span{1,z} and D = {i ∈ {0,...,v-1} : θ^i ∈ U}. Then |D| = q+1 and D
is a perfect difference set mod v. Both facts are checked by script, not asserted: for
q = 2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32 the script verifies that all v-1 nonzero
residues occur exactly once as a difference (singer.py, 18 values, all pass), and the
"gap.py" run below does the same for **every prime power q ≤ 199**.

**Corollary (PROOF + COMPUTATION): h(q^2+1) ≥ q+1, so the excess is 1 - 1/(2q) + O(q^-2).**
The q+1 points of D on a circle of circumference v have cyclic gaps summing to v, so some
gap has length ≥ v/(q+1) = q + 1/(q+1), i.e. ≥ q+1. Cutting the circle at that gap places a
translate of D inside an interval of length v-(q+1) = q^2, i.e. inside {1,...,q^2+1}. By
Lemma 2 that is a Sidon set of size q+1. Hence h(q^2+1) ≥ q+1 = sqrt(q^2+1) + 1 - 1/(2q) + O(q^-2).
Verified for **every prime power q ≤ 199** (60 prime powers) by building the set, cutting
at the largest gap and re-checking Sidon-ness with the *sums* criterion (gap.py; every row
prints "True"; the script asserts `diam <= q*q` and `maxgap >= ceil(v/(q+1))`).
Note h(7) = 4 > 3 = q+1 at q = 2: the construction is not optimal at the smallest case.
I do not claim this corollary is new: it is the standard reading of Singer sets as rulers.

Sample rows (gap.py output), deficit = |A| - sqrt(N):

| q | v | |D| | maxgap | diam | N=diam+1 | deficit = |D|-sqrt(N) |
|---|---|---|---|---|---|---|
| 2 | 7 | 3 | 4 | 3 | 4 | 1.0000 |
| 3 | 13 | 4 | 6 | 7 | 8 | 1.1716 |
| 5 | 31 | 6 | 14 | 17 | 18 | 1.7574 |
| 11 | 133 | 12 | 31 | 102 | 103 | 1.8511 |
| 49 | 2451 | 50 | 197 | 2254 | 2255 | 2.5132 |
| 199 | 39801 | 200 | 1405 | 38396 | 38397 | 4.0485 |

(The N=q^2+1 rows are the "cut at largest gap, largest gap happens to be exactly q+1-ish"
instances; for q = 2,3,5,... the table in gap.py's section "the N=q^2+1 claims" gives
N = q^2+1 and size q+1 with deficit → 1: e.g. q=169: N=28562, h(N) ≥ 170, deficit 0.99704.)

**Lower bound for every N in a range (COMPUTATION).** Define LB(N) = max{q+1 : diam(q) ≤ N-1}
over the computed prime powers. Then on 1 ≤ N ≤ 38397: LB(N) ≥ sqrt(N) - 7.1851 for every N
(the minimum is attained at N = 35791, LB = 182), and LB(N) ≥ sqrt(N) - 0.542 N^{1/4} for
every N (worst ratio at N = 9079: 90 - sqrt(9079) = -5.28 = -0.541 N^{1/4}); the largest
positive excess is +4.8123, at N = 35792 (LB = 194). The deficit here is a prime-power
gap effect, not a defect of the method: it is O(1) at N = q^2+1 and grows with the largest
gap between consecutive prime powers below sqrt(N).

---

## 3. h(N) exact for every N ≤ 128 (**COMPUTATION**, with optimality certificate)

*Method.* A complete depth-first enumeration of all Sidon sets with an incrementally
maintained difference-set bitmask, using Lemma 1's incremental test. For each k the program
finds the least L such that a Sidon k-set fits in {0,...,L}; it starts at the trivial lower
bound L ≥ k(k-1)/2 (k marks need k(k-1)/2 distinct positive differences) and increments L, so
every smaller L is *exhaustively refuted*, not merely unsearched.

*Certificates used* (all pruning rules are necessary conditions, so a refutation is a proof):
- P1: r marks above the current max m need m+r ≤ L.
- P2: their r(r-1)/2 positive differences are distinct and ≤ L-m-1, so m+1+r(r-1)/2 ≤ L.
- P4: the r remaining gaps are distinct *fresh* positive integers summing to ≤ L-m, so the
  sum of the r smallest fresh values is ≤ L-m.
- P6 (Hall-type): with current marks y_1 < ... < y_s = m and r marks to go, for each i the
  values {x - y_i : x new} ∪ {x - x' : x>x' new} are r(s-i+1) + r(r-1)/2 pairwise distinct
  fresh differences, all ≤ L - y_i; so that many fresh values must be available there.
The search was written twice, independently (span.c, plain difference-list test, prunes
P1,P2,P3,P4; span2.c, forbidden-position mask F = ∪(used << s), prunes P1,P2,P4,P6). They
agree on every k ≤ 14. A third, independent Python implementation (search.py) agrees with
brute force over *all* subsets for N ≤ 18, and with the k-based table for N ≤ 40.

*Result.* s(k), the least N carrying a Sidon k-set, and a witness k-mark ruler in [0,L]:

| k | s(k) | L=s(k)-1 | marks (witness, Sidon set is marks+1 in {1..N}) |
|---|---|---|---|
| 1 | 1 | 0 | 0 |
| 2 | 2 | 1 | 0 1 |
| 3 | 4 | 3 | 0 1 3 |
| 4 | 7 | 6 | 0 1 4 6 |
| 5 | 12 | 11 | 0 1 4 9 11 |
| 6 | 18 | 17 | 0 1 4 10 12 17 |
| 7 | 26 | 25 | 0 1 4 10 18 23 25 |
| 8 | 35 | 34 | 0 1 4 9 15 22 32 34 |
| 9 | 45 | 44 | 0 1 5 12 25 27 35 41 44 |
| 10 | 56 | 55 | 0 1 6 10 23 26 34 41 53 55 |
| 11 | 73 | 72 | 0 1 4 13 28 33 47 54 64 70 72 |
| 12 | 86 | 85 | 0 2 6 24 29 40 43 55 68 75 76 85 |
| 13 | 107 | 106 | 0 2 5 25 37 43 59 70 85 89 98 99 106 |
| 14 | 128 | 127 | 0 4 6 20 35 52 59 77 78 86 89 99 122 127 |

Consequently **h(N) = max{k : s(k) ≤ N} is exact for every N ≤ 128**: s(14) = 128 is
attained, and a 15-mark Sidon set inside {1,...,128} would contain a 14-mark subset of span
≤ 126 < 127 = s(14)-1, contradicting the refutation of L = 126. The full table of
(N, h(N), sqrt N, h-sqrt N, N^{1/4}) for N = 1..128 is in `htable.txt`.
The refutations cost (nodes): k=12: 9.70e7; k=13: 2.76e9 (58 s); k=14 for L = 106..126:
4.24e10 (15 m 38 s, `span2_k14.log`).

*Cross-validation.* The same lengths L(k) = 0,1,3,6,11,17,25,34,44,55,72,85,106,127 for
k ≤ 14 are the published optimal Golomb ruler lengths (CITED: the standard OGR table) — my
independent search reproduces them, sharing no code with that computation. This is
consistency, not proof of correctness; what is *mine* is the exhaustive refutation.

---

## 4. Terrain map: what the exact numbers say about the conjecture

Rewrite everything in terms of the **deficit**  D(k) = k^2 - s(k), i.e. how far below k^2 the
shortest window for k marks is.

**PROOF (equivalence).** The conjecture  h(N) = sqrt(N) + O_ε(N^ε) for all ε > 0  is
equivalent to  D(k) = O_ε(k^{1+ε}) for all ε > 0.
(⇒) At N = s(k) we have h(N) = k ≤ sqrt(s(k)) + C s(k)^ε, and e := k - sqrt(s(k)) ≥ 0, so
e = O(s(k)^ε) = O(k^{2ε}) and s(k) = (k-e)^2 = k^2 - O(k^{1+2ε}).
(⇐) Let D(k) ≤ C k^{1+δ}. For N ∈ [s(k), s(k+1)-1] we have h(N) = k and, for 0 ≤ D ≤ k^2,
sqrt(k^2-D) ≥ k - D/k, hence 0 ≤ k - sqrt(N) ≤ k - sqrt(s(k)) ≤ D(k)/k ≤ C k^{δ-1} and
sqrt(N) < sqrt(s(k+1)) ≤ k+1, so -1 ≤ h(N) - sqrt(N) ≤ C k^{δ-1} = O(k^δ) = O(N^{δ/2}). ∎
So the conjecture is exactly the statement that the number D(k) grows almost linearly, not
like k^{3/2}.

Two-sided bracket (**CITED** upper, **PROOF** lower):
- CITED (Erdős–Turán 1941; Balogh–Füredi–Roy 2021; O'Bryant 2022; Carter–Hunter–O'Bryant
  2025): k ≤ sqrt(N) + c N^{1/4} + O(1) with c = 1 then 0.998 then ... then **0.98183**.
  At N = s(k)-1 this gives sqrt(s(k)-1) ≥ k - c (s(k)-1)^{1/4}, i.e. **D(k) ≤ 2c k^{3/2} + O(k)**;
  for c = 0.98183: D(k) ≤ 1.96366 k^{3/2} + O(k).
- PROOF (Singer + §2): for k = q+1 with q a prime power, s(k) ≤ q^2+q+1 = k^2-k+1, so
  **D(k) ≥ k-1** on that subsequence. So D(k) is between ≈ k and ≈ 1.96 k^{3/2}.

Computed values (**COMPUTATION**, from the table of §3):

| k | 6 | 8 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|
| D(k) = k^2 - s(k) | 18 | 29 | 44 | 48 | 58 | 62 | 68 |
| D(k)/k | 3.00 | 3.62 | 4.40 | 4.36 | 4.83 | 4.77 | 4.86 |
| D(k)/k^{3/2} | 1.225 | 1.282 | 1.391 | 1.316 | 1.395 | 1.323 | 1.298 |

### Extending the deficit table to k ≤ 28, using published optimal rulers

The exhaustive searches here reach k = 14. To see the *shape* of D(k) further out, the
table below uses the published optimal rulers of orders 15..28 (CITED: the "Known optimal
Golomb rulers" table of the Wikipedia article *Golomb ruler*, whose orders 24-28 entries cite
distributed.net's exhaustive searches, OGR-28 completed 2022; transcribed into ogr.py). What
I verify myself (ogr.py) is that each listed mark set is a Sidon set of the stated length —
so each row certifies h(L+1) ≥ k (e.g. h(586) ≥ 28) — while *optimality* of those lengths is
cited, not re-derived. For k ≤ 14 my own exhaustive values agree with the cited lengths.

| k | L (cited) | s(k)=L+1 | D(k)=k^2-s(k) | D/k | D/k^(3/2) | c = D/(2k^(3/2)) |
|---|---|---|---|---|---|---|
| 15 | 151 | 152 | 73 | 4.87 | 1.2566 | 0.6283 |
| 16 | 177 | 178 | 78 | 4.88 | 1.2188 | 0.6094 |
| 17 | 199 | 200 | 89 | 5.24 | 1.2697 | 0.6349 |
| 18 | 216 | 217 | 107 | 5.94 | 1.4011 | 0.7006 |
| 19 | 246 | 247 | 114 | 6.00 | 1.3765 | 0.6882 |
| 20 | 283 | 284 | 116 | 5.80 | 1.2969 | 0.6485 |
| 21 | 333 | 334 | 107 | 5.10 | 1.1119 | 0.5559 |
| 22 | 356 | 357 | 127 | 5.77 | 1.2307 | 0.6154 |
| 23 | 372 | 373 | 156 | 6.78 | 1.4143 | 0.7071 |
| 24 | 425 | 426 | 150 | 6.25 | 1.2758 | 0.6379 |
| 25 | 480 | 481 | 144 | 5.76 | 1.1520 | 0.5760 |
| 26 | 492 | 493 | 183 | 7.04 | 1.3804 | 0.6902 |
| 27 | 553 | 554 | 175 | 6.48 | 1.2474 | 0.6237 |
| 28 | 585 | 586 | 198 | 7.07 | 1.3364 | 0.6682 |

D(k)/k^(3/2) stays in [1.11, 1.41] for every 5 ≤ k ≤ 28 (min 1.1119 at k=21, max 1.4143 at
k=23), i.e. c = D(k)/(2k^(3/2)) stays in [0.55, 0.71]. Since k ≤ 28 is where the published values
stop, the honest reading is: **if** this plateau persisted, h(N) - sqrt(N) would be of exact
order N^(1/4) with constant ≈ 0.65 and the conjecture would be FALSE; the proven ceiling is
c ≤ 0.98183 (CITED), so the data sits a factor ≈ 1.5 under it. I am not claiming that the
plateau persists: over k ≤ 28 the ratio's fluctuation (0.30) is of the same order as any
trend, Singer-type sets only prove D(k) ≥ k-1 on a subsequence, and no infinite family of
rulers with D(k) ~ c k^(3/2) is known. See §7.

The deficit h(N) - sqrt(N) itself, over the exact range:
- max over N ≤ 128: **2.7264** at N = 86 (= 0.895 N^{1/4}); also 2.6559 at N = 107, 2.6863 at N = 128;
- min over 20 ≤ N ≤ 128: **1.0000** at N = 25 (= 0.447 N^{1/4}) — so h(N) ≥ sqrt(N) + 1
  throughout 20 ≤ N ≤ 128, with the excess never exceeding 2.73.
- Both cited bounds hold on the data with room: max over N ≤ 128 of (h - sqrt N - N^{1/4}) is
  **-1.2189** (ET), and of (h - sqrt N - 0.98183 N^{1/4}) is **-0.1692** (CHO).

**What this does and does not imply.** (i) It does not imply the conjecture, does not refute
it, and does not improve any constant. (ii) D(k)/k^{3/2} sits at 1.30-1.40 for 10 ≤ k ≤ 14,
comfortably below the proven ceiling 1.9637 but *not* decreasing; a naive extrapolation of
that plateau would give h(N) - sqrt(N) ≈ 0.65 N^{1/4}, i.e. would make the conjecture false.
I do not believe that extrapolation, and the data cannot support it: at k ≤ 14 the true
asymptotics have not set in (Singer's sets are typically 1-4 marks below optimal here, e.g.
at N = 7 Singer gives 3 while h(7) = 4, and D(k) must stay ≥ k-1 by §2 while it is 68 at
k = 14). All the exact data says is: if the conjecture is true then its "O(N^ε)" must already
be true with a very small constant on this range; if it is false then nothing in N ≤ 128
shows it. The honest summary of the bracket on the computed range is
sqrt(N) - 0.54 N^{1/4} ≤ (best construction) ≤ h(N) ≤ sqrt(N) + 0.982 N^{1/4} (cited), and at
N = q^2+1 the left side sharpens to sqrt(N) + 1 - O(1/q).

---

## 5. The q = 2 case is the Fano plane

D = {0,1,3} ⊂ Z/7 from §2 with q = 2; shifting to {1,...,7} gives A = {1,2,4}. Its 7
translates mod 7 are {1,2,4},{1,3,7},{1,5,6},{2,3,5},{2,6,7},{3,4,6},{4,5,7} — exactly the 7
lines of PG(2,2); every one of the 21 point-pairs lies on exactly one line, and every line is
a perfect difference set mod 7 and hence (Lemma 2) a Sidon set in {1,...,7} (fano.py, all
assertions pass). This is the "same Fano-flavoured object": a Sidon 3-set in {1,...,7} is a
line of the Fano plane, and conversely. h(7) = 4 by exhaustive search, so Singer's q=2 set
is one mark short of optimal.

---

## 6. Files, commands, outputs

All in this directory; run with python3 / gcc as shown.

| file | what it is |
|---|---|
| singer.py | GF(p^e) and GF(q^3) arithmetic, Singer difference sets; `python3 singer.py` verifies perfect-difference-set + Sidon for q = 2..32 |
| gap.py | cuts the circle at the largest gap; `python3 gap.py` verifies h(q^2+1) ≥ q+1 for every prime power q ≤ 199 and prints the LB(N) table |
| search.py | first (Python) exhaustive search; validates itself against brute force over all subsets for N ≤ 18 |
| span.c, span2.c | two independent C searches for s(k) (see §3 for the prunes) |
| span2_k1_12.log, span2_k11_13.log, span2_k14.log, span2_k14_L127.log, span_k12_14.log | raw run logs (the certificate trail) |
| verify.py | re-verifies every witness with the *sums* criterion, builds exact h(N) for N ≤ 128, cross-checks N ≤ 40 with a second DFS, checks ET and CHO against the data; writes htable.txt |
| htable.txt | exact h(N), sqrt N, h-sqrt N, N^{1/4}, and the Singer lower bound, for N = 1..128 |
| fano.py | the q=2 / Fano-plane dictionary, verified |
| ogr.py, ogr_wiki.txt | published optimal rulers (orders 1..28) transcribed and verified Sidon; ogr_wiki.txt is the fetched source table |
| runall.sh, transcript.txt | `./runall.sh` regenerates every number quoted here and captures the output in transcript.txt; report.txt is the one-paragraph summary |

Commands and their output lines (abridged; full logs are the files above):

    $ python3 singer.py            # last lines
    31  993  32  31.5119  0.488097  True  True  True  [1,2,24,...,981]
    32  1057 33  32.5115  0.488464  True  True  True  [1,2,9,...,929]
    ALL ASSERTIONS PASSED

    $ python3 gap.py               # last lines
    over N in [1,38397]: worst (minimal) deficit LB(N)-sqrt(N) = -7.1851 at N=35791 (LB=182)
    q=199 v=39801 |D|=200 maxgap=1405 diam=38396 N=38397 deficit 4.0485 True

    $ ./span2 1 12 0 126           # span2_k1_12.log
    k=12 L= 85 s(k)= 86 marks=[0,2,6,24,29,40,43,55,68,75,76,85] failnodes=97009120 1.79s
    $ ./span2 11 13 72 126         # span2_k11_13.log
    k=13 L=106 s(k)=107 marks=[0,2,5,25,37,43,59,70,85,89,98,99,106] failnodes=2760754698 58.74s
    $ ./span2 14 14 106 126        # span2_k14.log
    k=14 INCOMPLETE: no solution up to L=126 (42414113301 nodes)      # 15m38s
    $ ./span2 14 14 127 127        # span2_k14_L127.log
    k=14 L=127 s(k)=128 marks=[0,4,6,20,35,52,59,77,78,86,89,99,122,127] 88.28s

    $ python3 verify.py
    s(k) = [1, 2, 4, 7, 12, 18, 26, 35, 45, 56, 73, 86, 107, 128]
    agrees for every N = 1..40
    max over N<=128 of h(N)-sqrt(N): 2.7264 at N=86  (= 0.895 * N^(1/4))
    min over 20<=N<=128: 1.0000 at N=25   (= 0.447 * N^(1/4))
    Erdos-Turan ... max of h(N)-rhs = -1.2189
    CHO ... max = -0.1692

    $ python3 fano.py
    its 7 translates mod 7 (the 7 lines): [(1,2,4),(1,3,7),(1,5,6),(2,3,5),(2,6,7),(3,4,6),(4,5,7)]
    every one of the 21 pairs of points lies on exactly one line: Fano plane confirmed

## 7. What was not done

- No proof of the conjecture, no disproof, no improvement of the constant 0.98183 and no
  improvement of the lower-bound error term in the general (all-N) form. The only sharpening
  on the lower side is the O(1/q) statement at N = q^2+1 in §2.
- The exact range stops at N = 128 (k = 14). Pushing to k = 15 (L = 151) needs roughly 30x
  the k = 14 cost, i.e. an estimated 6-10 single-core hours, which was outside this run.
- The optimal-ruler lengths for k ≤ 14 are re-derived here by exhaustive search and agree
  with the published OGR table; for 15 ≤ k ≤ 28 the lengths and their optimality are CITED
  (ogr.py only verifies that the published rulers are Sidon, hence lower bounds). The
  upper-bound constants (ET/BFR/O'Bryant/CHO) are cited from the problem statement and used
  only as a check, never re-derived. So the "0.65 N^(1/4) plateau" of §4 rests on cited
  optimality for k ≥ 15: it is a datum about the literature's exact values, not a theorem,
  and definitely not evidence that can be extrapolated with any confidence.
- k = 1 is special-cased (span 0) in verify.py; the C drivers start from L ≥ 1.
