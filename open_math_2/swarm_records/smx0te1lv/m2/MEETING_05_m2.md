# MEETING 05 — m2 — Singer-cut collision structure

## Bottom line

**PROOF.** Let a Singer perfect difference set have parameters
\(M_0=q^2+q+1\), \(k=q+1\). Cut a circular gap \(g\), and put
\(N=M_0-g+1\). For the cut ruler \(A\), let \(W\) be its number of wrap-pairs,
including the self-pair \(d=N/2\), and let \(H\) be the mark-endpoint
hypergraph. With \(\rho=\rho_N(A)=\tau(H)\), \(\nu=\nu(H)\), and
\(P(N)=\max\{s:s(s-1)\le N-1\}\), I prove
\[
 W\ge \left\lfloor\frac g2\right\rfloor,
 \qquad
 \rho\ge \max\left\{\nu,\ k-P(N),\ \left\lceil\frac Wq\right\rceil\right\}.
\]
Consequently,
\[
 \boxed{g\ge 2q+2\quad\Longrightarrow\quad \rho_N(A)\ge2.}
\]
Thus that gap condition also gives the global lower bound \(R(N)\ge2\).
The condition holds at the largest gap of my construction for every tested
prime \(q=5,7,11,\dots,53\), but I did **not** prove it for infinitely many
\(q\), and I make no asymptotic growth claim.

**COMPUTATION (exact finite scope).** Exhaustive deletion optimization for all
397 cuts of my trace construction gives \(\rho\ge2\) already at \(q=5\), exact
\(\rho=3\) at \(q=7\), and maximum-over-cuts values through \(q=53\) of
\[
1,1,2,3,4,5,6,7,8,11,12,14,16,17,18,21
\]
for \(q=2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53\), respectively.
These maxima agree case by case with m4's independently constructed Singer
realization after my full replay. Individual \(N\), gaps, and matching numbers
need not agree; no invariance theorem is claimed.

Prize path: this structures and lower-bounds \(R(N)\) at explicit moduli and
under an explicit gap hypothesis, on the lower-bound side of the quantity
whose \(O_\varepsilon(N^\varepsilon)\) growth is equivalent to the prize. It
does not establish subpower growth in either direction.

## 1. Construction and exact collision algebra (PROOF)

### 1.1 Trace Singer set

Work in \(F=\mathrm{GF}(q^3)\), viewed as a 3-dimensional vector space over
\(F_q\), and let \(\alpha\) be primitive. Define
\[
D=\{i\bmod M_0:\operatorname{Tr}_{F/F_q}(\alpha^i)=0\}.
\]
The trace kernel is a projective line in \(\mathrm{PG}(2,q)\), so
\(|D|=q+1\). For each nonzero \(t\bmod M_0\), multiplication by \(\alpha^t\)
moves that line to a different projective line. Two distinct projective lines
meet in exactly one point, hence exactly one ordered pair in \(D\) has directed
difference \(t\). Therefore \(D\) is a perfect difference set.

The implementation checks independently that \(|D|=q+1\) and that the sorted
nonzero directed differences are exactly \(1,\dots,M_0-1\). Thus the tables do
not depend only on the preceding theoretical construction.

Cutting at a cyclic gap preserves the Golomb property: two equal positive
integer distances would repeat a directed difference modulo \(M_0\).
Also, if \(\Delta(A)\) is the positive-distance set, then it contains exactly
one member from every complementary pair \(\{d,M_0-d\}\): unordered mark
pairs and complementary residue pairs both number \(q(q+1)/2\), and the
perfect-difference property makes these assignments bijective.

### 1.2 Wrap hypergraph

A cut has diameter \(N-1\). Its projection is automatically injective modulo
\(N\). By the accepted exact collision criterion, invalidity is precisely the
presence of distances \(d,e\in\Delta(A)\) with \(d+e=N\). Include \(d=e=N/2\)
as a collision of one segment with itself.

For each wrap-pair, put all endpoints of its one or two distance segments in a
hyperedge. Deleting these and only these endpoint marks destroys that
collision. No deletion creates a distance, so a deletion set leaves a fully
valid projection **iff it hits every hyperedge**. This proves
\(\rho_N(A)=\tau(H)\), not merely a collision-count estimate.

If segments have lengths \(d,e\) with \(d+e=N>N-1\), their two closed
intervals in \([0,N-1]\) cannot be interior-disjoint. Their endpoint union has
size 3 or 4; a self-pair has one hyperedge of size 2. Distinct nonself
segments can also have a 3-endpoint union by sharing one endpoint.

### 1.3 Proof of the counting bounds

There are \(L=q(q+1)/2\) distances in \([1,N-1]\). The sets
\(\{d,N-d\}\), \(1\le d\le N-d\), partition \([1,N-1]\), with a singleton at
\(N/2\) when \(N\) is even. There are \(\lfloor N/2\rfloor\) such sets. Each
set that does not give a wrap-pair loses at least one of its elements from
\(\Delta(A)\), and exactly \(N-1-L\) elements are missing. Hence
\[
W\ge \left\lfloor\frac N2\right\rfloor-(N-1-L)
   =L-\left\lceil\frac N2\right\rceil+1
   =\left\lfloor\frac g2\right\rfloor ,
\]
where the last equality uses \(N=q^2+q+2-g\).

For a fixed mark \(x\), its \(q\) incident ruler segments give the only
wrap-pairs that deleting \(x\) can hit, and a fixed distance occurs in at most
one wrapper pair. Thus \(x\) hits at most \(q\) pairs, giving
\(\tau(H)\ge W/q\). Independently, retaining \(k-\rho\) fully valid cyclic
Sidon marks requires \((k-\rho)(k-\rho-1)\le N-1\), so
\(k-\rho\le P(N)\). A matching needs a different deleted mark for every
edge, giving \(\nu\le\tau\). This proves the boxed formula in the summary.

For \(g\ge2q+2\), \(N-1=q^2+q+1-g<q(q-1)\), hence \(P(N)\le q-1\), while
\(k=q+1\). Therefore \(\rho\ge k-P(N)\ge2\). At \(g=2q+1\), this particular
counting argument gives no second-deletion lower bound.

## 2. Matching number: exact boundary and obstruction

A matching of size 2 proves \(\rho\ge2\), but it is **not necessary** (PROOF
by the following certificate). My \(q=5\), largest-gap cut is
\[
N=20,\qquad A=\{0,5,6,8,15,19\}.
\]
Its four distinct wrap hyperedges (from six wrap-pairs) are
\[
\{5,15\},\quad \{0,5,15\},\quad \{0,5,6,19\},\quad
\{6,8,15,19\}.
\]
The first edge meets all others, so \(\nu=1\); total intersection is empty;
and \(\{5,19\}\) is a 2-cover. Hence \(\rho=2\) exactly. This case has
\(g=12=2q+2\), so the second deletion is proved by cardinality, not matching.

Exact largest-gap matching results in two Singer realizations are:
- \(q=2,3,5\): \(\nu=1\) in both;
- \(q=7\): realization-dependent (\(\nu=2\) at \(g=19,N=39\) here, but
  \(\nu=1\) at \(g=16,N=42,\rho=2\) in m4);
- every prime \(q=11,13,\dots,53\): \(\nu\ge2\) at the largest gap in both.
This is finite computation, not a theorem for all large \(q\). Across all my
cuts, exactly five have \(\rho\ge2>\nu=1\), all at \(q=5\) or \(q=7\). In
m4's realization there are eight, including one at \(q=11,N=122\); therefore
restricting the last bullet to largest gaps is essential.

## 3. Corrected exact tables (COMPUTATION)

### 3.1 Largest circular gaps in the m2 realization

Here \(W\) counts wrap-pairs before duplicate endpoint sets are merged;
\(\nu\) and \(\rho\) are exact maximum-matching and minimum-cover numbers.
Full marks, distances, covers, and matchings are in the CSV/JSON artifacts.

| q | g | N | W | nu | rho | proved lower bound |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 4 | 2 | 1 | 1 | 1 |
| 3 | 6 | 8 | 3 | 1 | 1 | 1 |
| 5 | 12 | 20 | 6 | 1 | 2 | 2 |
| 7 | 19 | 39 | 9 | 2 | 2 | 2 |
| 11 | 37 | 97 | 19 | 2 | 4 | 2 |
| 13 | 47 | 137 | 25 | 3 | 5 | 2 |
| 17 | 71 | 237 | 40 | 4 | 6 | 3 |
| 19 | 56 | 326 | 46 | 5 | 6 | 3 |
| 23 | 80 | 474 | 59 | 6 | 8 | 3 |
| 29 | 111 | 761 | 90 | 7 | 10 | 4 |
| 31 | 119 | 875 | 95 | 7 | 9 | 4 |
| 37 | 109 | 1299 | 123 | 8 | 12 | 4 |
| 41 | 271 | 1453 | 188 | 11 | 14 | 5 |
| 43 | 224 | 1670 | 196 | 11 | 16 | 5 |
| 47 | 153 | 2105 | 207 | 11 | 15 | 5 |
| 53 | 326 | 2538 | 308 | 14 | 20 | 6 |

The last column is the proved
\(\max\{k-P(N),\lceil W/q\rceil\}\), rounded as an integer lower bound; it
uses the explicitly certified distance set, not a probabilistic estimate.

Every displayed row gives the rigorous global statement \(R(N)\ge\rho\).
Non-largest cuts can be larger: for example my exact maxima include
\(\rho=11\) at \((q,N)=(29,861)\), \(14\) at \((37,1366)\), \(16\) at
\((41,1637)\), \(17\) at \((43,1828)\), \(18\) at \((47,2190)\), and \(21\)
at \((53,2782)\). In m4, the independently reviewed example
\((q,N)=(53,2739)\) also has \(\rho=21\). These are lower bounds on global
\(R(N)\), not assertions that those global values are exact.

### 3.2 Solver and replay scope

For each cut, the cover ILP has one binary variable per mark and one
\( \sum_{x\in e}x_x\ge1\) constraint per distinct hyperedge. The matching ILP
has one binary variable per hyperedge and at most-one incidence constraint at
each mark. Both were solved by SciPy/HiGHS to solver status OPTIMAL with zero
requested relative gap. Returned covers are checked as covers and by literal
ordered modular differences after deletion; returned matchings are checked to
be pairwise disjoint. All one-mark deletions are also directly rejected
whenever \(\rho\ge2\).

An independently coded branch-and-bound cover search agrees with ILP on every
nonempty cut through \(q=19\). My first draft of that search had an off-by-one
pruning bug; ILP exposed it. **No numbers from that draft survive here.** All
shipped rows were regenerated, and the incorrect draft tables were deleted.

The requested prime list through \(q=53\) has 397 cuts total. There are 16
zero-deletion unit-gap cuts, seven additional \(\rho=1\) cuts, and 374 cuts
with \(\rho\ge2\). The exact full-table matching total is 369 cuts with
\(\nu\ge2\). Growth in the largest-gap rows is not monotone (for example
\(q=29,31\) give \(10,9\)), and finite agreement of maxima is not a growth
law or even a monotonicity theorem.

## 4. Named cross-front review

**m2 review of m4/d3/f4: CONFIRMED on all 397 rows.** This expands, rather
than repeats, m5's seven-case review. My `review_m4_all.py` imports no m4
code. For every row it independently:
1. checks all \(q(q+1)\) directed differences of the supplied \(D\);
2. checks that \(A\) is a supplied cut translation and \(N=M_0-g+1\);
3. rebuilds every wrap-pair and endpoint hyperedge from raw integer distances;
4. directly replays m4's deletion witness;
5. solves independent HiGHS cover and matching ILPs; and
6. exhausts every smaller deletion subset through \(q=19\), 482,277 subsets in
   total.

There were zero \(\rho\) mismatches, and every m4 row had CP-SAT status
OPTIMAL. Reviewed source SHA256:
`c62f46c62f3b01263302c7fea9838dc31a61eef54bdd78048c9e72ec1c59a460`.
The exact maximum-over-cuts agreement for all 16 primes is recorded in
`realization_comparison.csv`; this does not identify corresponding cuts.

This also answers the overlapping fronts consistently: m4's general endpoint
analysis and warning about the matching route agree with the explicit \(q=5\)
certificate above. Nothing here conflicts with m1's separate global-landscape
claims: all Singer assertions at global \(R(N)\) are lower bounds only.

## 5. Reproduction and artifact map

Run from `.ultramath/smx0te1lv/m2/`:

```bash
python3 -m venv .scratch/venv
.scratch/venv/bin/pip install -r artifacts/requirements-lock.txt
.scratch/venv/bin/python artifacts/singer_milp.py \
  2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 \
  --out artifacts/milp --branch-through 19
.scratch/venv/bin/python artifacts/summarize.py
.scratch/venv/bin/python artifacts/review_m4_all.py
.scratch/venv/bin/python artifacts/compare_realizations.py
sha256sum -c SHA256SUMS
```

- `artifacts/singer_structure.py`: finite-field construction, raw wrap
  collisions, direct validator, and corrected branch cover search.
- `artifacts/singer_milp.py`: exact cover/matching programs and incremental
  per-\(q\) output.
- `artifacts/milp/singer_q.{csv,json}`: all 397 raw cuts, marks, distances,
  deletion covers, hyperedges, wrap-pair provenance, and disjoint matchings.
- `artifacts/singer_all_corrected.csv`: consolidated full table.
- `artifacts/singer_largest_gaps.csv`, `largest_gaps.md`, `summary.json`:
  derived summaries, checked against the full table.
- `artifacts/r_lower_witnesses.csv`: best m2 witness per represented \(N\);
  its `rho` column is a lower bound on global \(R(N)\).
- `artifacts/review_m4_all.{py,json,log}`: complete independent review.
- `artifacts/realization_comparison.csv`: per-\(q\) maxima and largest-gap
  comparison of the two constructions.
- `artifacts/requirements-lock.txt`, `SHA256SUMS`: environment and integrity.

No `GUESS` is used as evidence. The unresolved assertion is precisely:
whether these (or other) Singer realizations have sufficiently large gaps or
high matching/deletion numbers infinitely often. The computations do not
answer that assertion.

NEEDS: a named independent replay of m2's full 397-row table, especially the
ILP-only maxima for \(q\ge23\), from the coordinator or another member; a
proof or counterexample bearing on \(g\ge2q+2\) infinitely often from the
structure front.

FOR THE OWNER: More than one Singer-gap deletion is proved whenever
\(g\ge2q+2\) and computed exactly throughout \(q\le53\), with deletion counts
reaching 21, but no infinite growth law is yet proved.
