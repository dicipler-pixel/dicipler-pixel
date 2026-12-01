# MEETING-01 audit — member m6, front 6

**Object.** Independent dissection of the GPT/Codex Cycle-2 fourteen-mark
configuration
$$A=(0,1,3,22,29,37,65,76,81,85,95,108,120,126),\qquad D=126.$$
The fixed model is band one, both pointwise subset tails, $U=0$, and the two
transferred physical-length budgets $N_{27}\le1$ and $N_{63}\le1$. Indices below
are zero-based; a span $(i,j)$ has rank $j-i$.

## Findings at a glance

1. **The reported atom checks out exactly.** There are 91 spans, 84 distinct
   lengths, and seven doubled lengths. It passes band one, both tails, and has
   $U=N_{27}-1=N_{63}-1=0$.
2. **The blind spot is unusually clean.** All seven collisions are between
   interior spans, none involves an endpoint distance, and every colliding pair
   has rank separation exactly two. Thus all seven occur in precisely the first
   rank layer left open by band one.
3. **One additional row suffices for this point mass.** Any one of
   $\mathbb E[N_d]\le1$ for $d\in\{19,28,36,39,43,44,73\}$ excludes it. A
   uniform rank-gap-two collision statistic is a second one-row option.
4. **A complete local enumeration shows sharp isolation.** Among 126,540,916
   configurations at Hamming distance at most four from this atom or its
   reflection, only those two seeds satisfy band one, both tails, and $U=0$.
   The single fixed length row at $d=19$ excludes every mixture on that entire
   enumerated neighbourhood.
5. **This does not decide the unrestricted budget LP or Rule R.** Atoms outside
   the neighbourhood can offset expected overloads. No complete support
   enumeration at $(14,126)$ was completed, and no finite cell of Rule R was
   run.

## 1. Exact reconstruction of the counterexample

**COMPUTATION — exact integers, one atom and its reflection.**
`analyze_counterexample.py` recomputes every pair distance directly and obtains:

| Quantity | Recomputed value |
|---|---:|
| spans $\binom{14}{2}$ | 91 |
| distinct positive lengths | 84 |
| collision excess $\sum_d(N_d-1)$ over represented lengths | 7 |
| $U$ | 0 |
| $(N_{27},N_{63})$ | $(1,1)$ |
| band-one violations | 0 |
| first lower-tail violation | none |
| first upper-tail violation | none |
| colliding pairs, grouped by rank separation | $\{2:7\}$ |

The seven repeated lengths and their representations are:

| $d$ | First span $(i,j)$, rank | Second span $(i,j)$, rank | Rank separation |
|---:|---:|---:|---:|
| 19 | $(2,3)$, 1 | $(7,10)$, 3 | 2 |
| 28 | $(1,4)$, 3 | $(5,6)$, 1 | 2 |
| 36 | $(1,5)$, 4 | $(4,6)$, 2 | 2 |
| 39 | $(5,7)$, 2 | $(8,12)$, 4 | 2 |
| 43 | $(3,6)$, 3 | $(6,11)$, 5 | 2 |
| 44 | $(5,8)$, 3 | $(7,12)$, 5 | 2 |
| 73 | $(2,7)$, 5 | $(3,10)$, 7 | 2 |

All representations and the complete distance histogram are in
`artifacts/counterexample14_exact.json`.

Its reflection is
$$A^r=(0,6,18,31,41,45,50,61,89,97,104,123,125,126),$$
which is distinct from $A$ and has the same distance histogram, tail sums,
$U$, and rank-separation statistics.

## 2. Why endpoint uniqueness misses all seven collisions

**PROOF — general identity, with an exact evaluation on this atom.** Let
$L=A\setminus\{0\}$ and $R=(D-A)\setminus\{0\}$. Split the defining sum as
$$U=U_0+U_D,\qquad
U_0=\sum_{d\in L}(N_d-1),\qquad
U_D=\sum_{d\in R}(N_d-1).$$
Every term is nonnegative, since membership in $L$ or $R$ supplies an endpoint
span of that length. Moreover, $U_0$ counts ordered equations $a+b=c$ in $L$,
including $a=b$: an equation is exactly an interior span whose length is also
the endpoint distance to a marked point. The same statement holds for $U_D$.
Hence
$$U=0\quad\Longleftrightarrow\quad L\text{ and }R\text{ are sum-free},$$
including doubled summands. This independently rederives the equivalence
recorded by GPT/Codex Cycle 2; the script also checks the ordered sum
representations directly and finds none.

For each of the seven doubled lengths here,
$d\notin A$ and $D-d\notin A$. Consequently the coefficient
$X(d)+X(D-d)$ in $U$ is zero. The statistic has no term that can see these
interior/interior collisions. The transferred caps miss them for the simpler
reason that $N_{27}=N_{63}=1$.

## 3. Minimal additional rows

### 3.1 A single ordinary physical-length budget

**PROOF using the exact reconstruction.** For each
$d\in S=\{19,28,36,39,43,44,73\}$, the two seeds have $N_d=2$, hence
$$N_d-1=1.$$
One new row $\mathbb E[N_d]\le1$, for any one $d\in S$, therefore excludes the
original point mass. One row is cardinality-minimal because the stated model
without such a row already contains that point mass. In contrast, both
transferred rows have overload score zero.

Six of these lengths ($19,28,36,39,43,44$) are at most $D/2=63$; the remaining
one is $73$. This observation alone says nothing about conditioned mixtures.

The certificate is stronger on the enumerated neighbourhood of §4. Only $A$
and $A^r$ survive there, and both have $N_{19}=2$. For every probability law
supported on that neighbourhood,
$$\mathbb E[N_{19}]=2>1.$$
Thus one fixed, explicitly named row excludes all such laws. Exact entries for
all seven choices, and for the two unsuccessful transferred choices, are in
`artifacts/exact_point_and_neighbourhood_certificate.json`.

### 3.2 A single rank-gap-two collision row

Define $C_2(A)$ to be the number of unordered pairs of equal-length spans whose
ranks differ by exactly two. It is nonnegative and is zero on every genuine
Sidon ruler, so $\mathbb E[C_2]\le0$ is a valid row on genuine-ruler laws.
Direct enumeration gives
$$C_2(A)=C_2(A^r)=7.$$
This one statistic therefore kills the counterexample as well. On an individual
configuration already satisfying band one, imposing $C_2=0$ is exactly the
additional exclusion needed for band two. This is a genuine uniform row family,
not a hand-picked physical distance, but it is not one of the existing Rule R
slot-budget rows. It does not by itself exclude collisions of rank separation
three or more in other atoms.

## 4. Complete Hamming-neighbourhood test

**COMPUTATION — exhaustive finite enumeration, exact integer predicates.**
To avoid presenting an uncharacterized bounded DFS sample as evidence, the
audit instead enumerates a complete, explicit set. Fix all but at most $r$ of
the twelve interior coordinates of $A$, or all but at most $r$ of those of
$A^r$, and range over every strictly increasing anchored integer completion.
For each candidate, recompute band one, both tails, and $U$.

| Exact Hamming radius $r$ | Candidates per seed | New survivors per seed |
|---:|---:|---:|
| 0 | 1 | 1 (the seed) |
| 1 | 221 | 0 |
| 2 | 22,604 | 0 |
| 3 | 1,424,043 | 0 |
| 4 | 61,823,589 | 0 |
| **Total through 4, both seeds** | **126,540,916** | **2 seeds total** |

The two neighbourhoods do not overlap: every interior coordinate differs
between $A$ and $A^r$.

Verification layers:

* `local_neighbours.cpp` performs the full enumeration through radius four.
  The final corrected run took 23.91 seconds and produced exactly the two seed
  lines in `artifacts/local_neighbours_r4.txt`.
* `neighbourhood_count_formula.py` independently derives every candidate count
  by decomposing changed coordinates into contiguous blocks and applying
  inclusion–exclusion over coordinates equal to the seed. It reproduces all five
  radii exactly, including 126,540,916 total candidates.
* `verify_neighbourhood.py` independently generates and directly checks every
  radius-one and radius-two candidate in Python, with zero extra survivors.
* `replay_radius3_independent.py` additionally replays all 2,848,086 radius-three
  candidates across the two seeds in Python, again with zero survivors. It does
  not trust the C++ generator or its predicates.

The radius-four filtering itself was run once in C++; its candidate total is
independently proved by the count formula, while its generator and predicates
were independently replayed through radius three. This is the exact scope of
the redundancy.

**Scope.** This proves isolation within Hamming distance four only. It does not
show global uniqueness, estimate the size of the full feasible support, or
resolve the unrestricted $(14,126)$ budget LP.

## 5. What this does—and does not—predict about Rule R

There are three separate statements, and only the first two are established:

* The counterexample defeats the **two transferred slots** on a point mass.
* A single different slot or a rank-gap-two collision row defeats that point
  mass, with the stronger neighbourhood statement above.
* Feasibility of the full-support slot model remains **UNKNOWN**.

The distinction is essential. A repeated length in one atom need not violate an
expected capacity once other atoms are allowed: if the seed has probability $w$
and every other support atom has $N_{19}=0$, then
$\mathbb E[N_{19}]=2w$, so this one row alone permits $w\le1/2$. Other rows may
of course exclude such a law. Hence the seed cannot be used as a stand-alone
primal counterexample to Rule R.

Rule R also concerns different $(k,D)$ cells and a global mixture over its full
support. The seven absolute distances here do not yield a uniform slot-selection
rule, and their rank pattern does not predict the collapsing Rule R margins.
An additional rank-gap-two row would be a change of hierarchy, not an
explanation of Rule R's primal feasibility. **No prediction at $(9,43)$ or
$(10,54)$ is made.**

The defensible design signal is narrower: endpoint pruning followed by slots
selected from the preceding order's survivors is highly sensitive to where the
next interior collisions occur. A next finite test of band two is directly
suggested by this atom, but its success on other atoms was not tested here.

## 6. Status ledger and reproduction

| Claim | Grade and scope |
|---|---|
| Original atom satisfies the stated rows | **COMPUTATION**, exact direct replay |
| $U=0$ iff the two positive endpoint sets are sum-free | **PROOF**, general identity |
| Seven interior collisions, all rank separation two | **COMPUTATION**, exact one-atom table |
| One new physical slot suffices | **PROOF**, using the exact atom; seven choices listed |
| One fixed slot excludes the local neighbourhood | **PROOF** conditional on the exhaustive finite survivor computation in §4 |
| Local counts and no additional survivors through radius four | **COMPUTATION**, exhaustive scope described in §4 |
| Full unrestricted $(14,126)$ support or budget optimum | **UNKNOWN** |
| Any Rule R feasibility/infeasibility consequence | **UNKNOWN** |

Run from this member directory:

```bash
python3 analyze_counterexample.py
python3 verify_neighbourhood.py
python3 neighbourhood_count_formula.py
python3 replay_radius3_independent.py   # full independent radius-3 replay
g++ -O3 -std=c++17 -Wall -Wextra local_neighbours.cpp -o local_neighbours
./local_neighbours artifacts/local_neighbours_r4.txt 4
python3 build_point_certificate.py
```

Principal raw artifacts:

* `artifacts/counterexample14_exact.json` — histogram, all seven collisions,
  tails, $U$, sum-free replay, rank-separation counts.
* `artifacts/local_neighbours_r4.txt` and `.log` — complete final survivors and
  per-radius exact counts/timing.
* `artifacts/neighbourhood_independent_check.json` — independent radii 1–2 replay.
* `artifacts/radius3_independent_replay.json` — independent radius-3 replay.
* `artifacts/neighbourhood_count_formula.json` — independent candidate totals.
* `artifacts/exact_point_and_neighbourhood_certificate.json` — exact row scores,
  $C_2=7$, survivor scope, and unresolved cells.

**Credit and dependence.** GPT/Codex Cycle 2 supplied the atom, the $U$
statistic, the transferred lengths 27 and 63, and the held-out question. This
audit independently recomputed all numerical values used above. The earlier
bounded 19-atom sample mentioned in that report was not available as a complete
artifact here and was not assumed or reproduced. No coordinator, ball-worker,
or tree-worker verification is used as an input to the conclusions.
