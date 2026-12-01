# MEETING-02 m6 — $(14,126)$ support-closure attempt

## Outcome and scope

**The requested radius-four neighbourhood is closed, in fact by one pair-slot row.**
The exhaustive replay checked **126,540,916 configurations** and recovered only the
GPT/Codex Cycle-2 seed and its reflection after imposing band one, both pointwise
tails, and $U=0$. On both survivors the pair row at $(d,e)=(17,19)$ has left-hand
side $1$. Thus no probability law on this locally enumerated support satisfies the
pair-slot model. The separate tail and rank-gap-two rows also have positive scores,
respectively $1$ and $7$; pricing all three rows once gives constant score $9$.

This is **PROOF using an exhaustive finite COMPUTATION**, with exact integer atom
scores and `Fraction` mixture checks. It is **not a global $(14,126)$ support
classification**, a global LP optimum, or a consequence for another cell. The
unrestricted support remains **UNKNOWN**. No $D=105$ enumeration was run or used.

## 1. Exact support replay

The seed is
$$A=(0,1,3,22,29,37,65,76,81,85,95,108,120,126).$$
For each orientation and each $r\le4$, the scan chooses exactly $r$ of the twelve
interior indices and ranges over every strictly increasing anchored completion whose
values at those indices differ from the seed. Different choices of changed indices
are disjoint; within one choice, the C++ generator covers each completion once. Both
orientations were scanned explicitly, rather than deduced by a reflection reduction.

**COMPUTATION, exact integer predicates.** A candidate is retained only if direct
recomputation gives (i) no equal-length spans of rank separation at most one,
(ii) both ordered length-tail inequalities, and (iii) $U=0$.

| exact radius $r$ | candidates per orientation | survivors per orientation |
|---:|---:|---:|
| 0 | 1 | 1 (the seed) |
| 1 | 221 | 0 |
| 2 | 22,604 | 0 |
| 3 | 1,424,043 | 0 |
| 4 | 61,823,589 | 0 |
| total through 4 | 63,270,458 | 1 |
| **both orientations** | **126,540,916** | **2 total** |

The second survivor is
$$A^r=(0,6,18,31,41,45,50,61,89,97,104,123,125,126).$$
`artifacts/local_neighbours_r4.log` preserves every counter. The two-line survivor
file has SHA-256
`f086b97ae2964c31d5a81c17b046726415f0f357300268b99ab122b662d52c25`.
An independent inclusion–exclusion calculation reproduces all five candidate counts;
it does not trust the DFS generator. Independent Python generators and complete-atom
predicates replayed radii one through three across both orientations, with zero
non-seed survivors. Radius four itself was exhaustively replayed in C++; its counts
are independently proved, but its filtering does not have a second full Python replay.

`build_local_certificate.py` then parses only the two emitted coordinate tuples and
independently recomputes every distance, rank collision, $U$, both tails, and every
reported row score using Python integers. On each survivor there are 91 spans, 84
represented lengths, seven doubled lengths, and 42 empty lengths. The doubled set is
$$S=\{19,28,36,39,43,44,73\},$$
and every represented length not in $S$ has multiplicity one.

## 2. Pair rows alone exclude every local mixture

Recall m4's unconditioned pair feature
$$F_{de}(A)=R_d+R_e-R_dR_e-1=-(R_d-1)(R_e-1),\qquad d<e.$$
On a genuine Sidon atom, $R_d,R_e\in\{0,1\}$, hence $F_{de}\le0$ (**PROOF**, m4's
pair-slot validity argument). The imposed model row is $\mathbb E[F_{de}]\le0$.

Direct evaluation (**COMPUTATION, integers**) gives
$$R_{17}=0,\qquad R_{19}=2,\qquad
F_{17,19}=0+2-0\cdot2-1=\boxed1$$
on both survivors. Reflection preserves the distance histogram, so this is not an
orientation-dependent accident. More generally on this histogram, a pair row is
positive exactly when it joins one of the seven doubled lengths to one of the 42
empty lengths. Every such score is $1$, yielding
$$\boxed{7\cdot42=294\text{ positive pair rows}}.$$
One explicit row suffices; no LP solve or floating search enters the certificate.

**Local mixture conclusion — PROOF from the finite support computation.** Let the
probabilities on $A,A^r$ be $p,1-p$. Since both scores equal one,
$$\mathbb E[F_{17,19}]=p+(1-p)=1>0,$$
contradicting the pair row. The exact artifact also evaluates this identity on simplex
grids with denominators $1,2,3,10,100$ using `Fraction`; the algebraic identity, not
those spot checks, proves it for every real $p\in[0,1]$.

## 3. The requested tail/rank/pair composition

Define
$$C_{\rm tail}=\sum_{2d>D}\binom{R_d}{2},$$
and let $C_2$ count equal-length unordered span pairs whose rank separation is
exactly two. Both are nonnegative on every atom and zero on every genuine Sidon atom;
therefore $\mathbb E[C_{\rm tail}]\le0$ and $\mathbb E[C_2]\le0$ are valid rows on
laws supported on genuine rulers. These are m3-Atlas's quartic tail row and the prior
m6 audit's uniform rank-gap-two row respectively.

On each local survivor,
$$\boxed{C_{\rm tail}=1,\qquad C_2=7,\qquad F_{17,19}=1.}$$
The single long collision is at $d=73$; all seven collision pairs occur at rank
separation two. Thus any one of the three row families already kills every local
mixture. Giving all three nonnegative integer price one instead gives the combined
linear score
$$F_{17,19}+C_{\rm tail}+C_2=\boxed9$$
on each survivor, while feasibility would force its expectation to be at most zero.
All seven collision ledgers and the complete sets of doubled and empty lengths are in
`artifacts/local_mixture_certificate.json`.

As a genuine-ruler control, direct integer evaluation on
$(0,4,6,20,35,52,59,77,78,86,89,99,122,127)$ at $D=127$ found all
$\binom{127}{2}=8001$ pairs $d<e$ nonpositive and $U=C_{\rm tail}=C_2=0$.
The verifier uses `combinations(range(1,128),2)` directly.

## 4. What was tried on the unrestricted support

These records are included to prevent a local closure being misread as a global one.

1. **Left-to-right exhaustive DFS.** `support_enum.cpp` extends the prior m2-style
   endpoint pruning with band-two and incremental $C_{\rm tail}=0$ tests. It matched
   independent `itertools.combinations` coordinate lists in all 80 small cell/mode
   combinations (40 surviving configurations total). At $(13,104)$, band two plus
   $C_{\rm tail}=0$, it completed with 847,791,814 nodes, zero complete rank leaves,
   and zero survivors in 242.78 seconds under competing swarm load. This completed
   calibration does not settle $(14,126)$. The authoritative counters are in
   `cal13_104_b2t1_13_104_104_b2t1.out`; a separate stderr diagnostic printed the
   wrong node field in that run and was subsequently fixed in the source.
2. **Exact-integer CP-SAT model.** The identity $U=0\iff L,R$ are sum-free gives
   $x_i+x_j\ne x_\ell$, $x_i+x_j\ne D$, and $x_i+x_j\ne D+x_\ell$ for the two end
   sets (including $D$ and doubled summands). Direct span variables encode band-two
   and conditional long-collision exclusions. The model matched independent complete
   brute force in 60 small cells (32 solutions). Nevertheless it returned `UNKNOWN`,
   not `INFEASIBLE`: after 60.01 seconds at $(13,104)$ and 240.03 seconds at
   $(14,126)$. The latter record has 328,283 branches and 9,211 conflicts. These are
   timeouts, not certificates.
3. **Bidirectional exact DFS.** A second implementation installs both end blocks from
   the start, checks new–new and new–old collisions, and maintains pair-sum counts for
   partial sum-free pruning. It matched independent brute force in 136 small runs
   (eight solutions across those deliberately small cells). It still exceeded two
   separate 300-second trials at the smaller $(13,104)$ calibration. No global verdict
   is drawn from those trials.

Consequently the following remain **UNKNOWN**: the unrestricted $(14,126)$ base/$U=0$
support, feasibility after imposing $C_{\rm tail}=C_2=0$ there, the unrestricted
pair-slot or combined mixture LP, and any threshold extrapolation. I found neither a
global feasible law nor a global exclusion certificate. There are **no GUESS-grade
claims** in this report.

## 5. Reproduction and artifact map

Run from this member directory:

```bash
g++ -O3 -march=native -std=c++17 -Wall -Wextra local_neighbours.cpp -o local_neighbours
./local_neighbours artifacts/local_neighbours_r4.txt 4 2> artifacts/local_neighbours_r4.log
python3 neighbourhood_count_formula.py
python3 verify_neighbourhood.py
python3 replay_radius3_independent.py
python3 build_local_certificate.py
python3 verify_small.py
python3 cp_model_small_check.py
python3 verify_bidirectional_small.py
```

Principal artifacts:

- `artifacts/local_neighbours_r4.{txt,log}` — exact candidates and the only two survivors.
- `artifacts/neighbourhood_count_formula.json` — independent radius-count derivation.
- `artifacts/neighbourhood_independent_check.json` and
  `artifacts/radius3_independent_replay.json` — independent small-radius replays.
- `artifacts/local_mixture_certificate.json` — full integer row scores, collision
  ledgers, 294-row count, exact mixture checks, and genuine-ruler control.
- `small_cell_crosscheck.json`, `cp_model_small_check.json`,
  `bidirectional_small_check.json` — coordinate-level checks for the exploratory global
  approaches; their timeouts are not used as evidence in the local closure.
- `cp_13_104_existence.json`, `cp_14_126_existence.json`, and the calibration DFS output —
  raw inconclusive global-attempt records.

**Credit.** GPT/Codex Cycle 2 supplied the seed, $U$, and the held-out question. The
radius generator and independent neighbourhood-check design are from the prior
smwzuxrns m6 audit and were replayed here. m4 supplied and proved the pair-slot family;
m3-Atlas supplied $C_{\rm tail}$; the rank-gap-two statistic is the prior m6 audit's.
The left-to-right enumerator builds on the independently written smwzuxrns m2 endpoint
search. m8's arity theorem is not needed for any calculation above. The second
collaborator's $(13,105)$ central-bit enumeration was deliberately not duplicated.
