# MEETING 05 — m1: exact R(N) and C(M) landscape

## Status, prize path, and scope

**Prize path.** This bounds and measures both sides of the bridge for the exhibited finite moduli. Relative to the standing line (“this bounds or structures R(N), the quantity whose O_epsilon(N^epsilon) growth is equivalent to the prize”), the new R values are finite two-sided calibrations and the C values bound the cyclic-Sidon term. **No asymptotic growth theorem or prize claim follows.**

**Status vocabulary.** “COMPUTATION—exact” below means exhaustive integer search with no time-limited UNKNOWN result, not merely that no witness was found. Under standing rule (i), new global values are still **named-second-worker-replay pending**. The R(12) correction has the required named replay, and my cross-review of m4's Singer work is included below. There are no GUESS entries.

## Headline results

### 1. Correction to the supplied table: R(12)=2 (CONFIRMED)

**PROOF of the lower bound.** The set
A={0,1,4,9,11} is a five-mark Golomb ruler: its ten distances are exactly
1,2,3,4,5,7,8,9,10,11. Also P(12)=3, since 3·2≤11<4·3. After at most one deletion at least four marks remain, so a fully valid cyclic-Sidon projection is impossible by directed-difference counting. Therefore rho_12(A)≥2 and R(12)≥2, not 1 as supplied. Deleting {1,4} leaves {0,9,11}, which is fully valid modulo 12, so rho_12(A)=2.

Equivalently, R(12)=1 and the accepted bridge would force h(12)≤P(12)+1=4, contradicting this five-mark ruler.

**COMPUTATION—exact upper bound and named review.** Exhaustion gives R(12)=2. **m4/d3/f5 independently replayed this value**, enumerating all 2^12 raw subsets (463 Golomb rulers) and all needed retained subsets by raw directed modular differences; its output agrees. m5 independently obtained the same correction. My exhaustive N=7..26 output otherwise agrees with every supplied value.

### 2. Exact R(N) through N=85 (named global replay pending)

**COMPUTATION—exact.** The complete table is in `R_table_7_85.tsv`; compactly,

| N | R(N) |
|---|---:|
| 7..11 | 1 |
| 12..18 | 2 |
| 19 | 3 |
| 20..25 | 2 |
| 26..48 | 3 |
| 49..77 | 4 |
| 78 | **5** |
| 79..81 | 4 |
| 82 | **5** |
| 83 | 4 |
| 84 | **5** |
| 85 | 4 |

Thus R(N)≥3 persists throughout 26..48, the first fourth forced deletion occurs at N=49, and the first fifth at N=78. There is no R(N)≥6 for N≤85. The sequence has new sharp drops 5→4 at 78→79, 82→83, and 84→85; no monotonicity or growth law is inferred.

The three rho=5 maximizers, each unique up to translation and reflection in its census, are:

| N | maximizing ruler A | one minimum deleted set | retained valid set |
|---:|---|---|---|
| 78 | {0,1,9,12,29,36,54,59,69,73,75} | {0,1,9,12,36} | {29,54,59,69,73,75} |
| 82 | {0,1,8,22,34,45,62,72,75,77,81} | {0,1,8,22,34} | {45,62,72,75,77,81} |
| 84 | {0,2,5,16,20,43,51,60,72,73,79} | {0,2,5,16,20} | {43,51,60,72,73,79} |

`verify_certificates.py` independently recomputed the Golomb distances and wrap edges and used raw directed differences for these 79 maximizing-ruler records. For every record it exhausted every deletion subset smaller than the claimed rho and directly checked the published retained set. All 79 passed. At N=78,82,84 respectively it checked all deletion subsets of size at most 4, so these local lower bounds do not depend on the C++ hitting-set code.

 Selected census controls:

* N=26: 9,014 translation-normalized nodes including the singleton, hence 9,013 non-singletons, exactly matching the accepted population control.
* N=78: 183,116,694 nodes and 91,558,308 reflection-canonical rulers with k≥3; rho histogram (by rho=0,1,2,3,4,5) = 3,196,872 / 34,560,470 / 47,451,914 / 6,323,991 / 25,060 / 1.
* N=82: 335,849,168 nodes; rho histogram ends 63,129 / 1 at rho=4,5.
* N=84: 451,900,406 nodes; rho histogram ends 83,826 / 1 at rho=4,5.
* N=85: 521,871,447 nodes and maximum rho=4.

The raw stdout/stderr and CSV for every range are retained as `r_run_*` and `r_witnesses_*`. Per-run seconds in concurrent executions are records, not benchmark claims.

### 3. Exact C(M) through M=100 (named infeasibility replay pending)

**COMPUTATION—exact CP-SAT feasibility/infeasibility.** Every modulus 7..100 has a completed exact status, a directly checked maximum-size witness, and no UNKNOWN status. The full table, including P(M), C(M), witness, branches, and conflicts, is `C_table_7_100.tsv`.

Exactly the following M≤100 have C(M)=P(M)-1:

```
22,32,33,34,
43,44,45,46,47,
58,59,60,61,62,
74,75,76,77,78,79,
81,82,83,84,
92,93,94,95,96,97,98,99,100.
```

Every other M in 7..100 has C(M)=P(M). In particular, there is no gap larger than one. The four previously supplied exceptions 22,32,33,34 are reproduced. Exceptions beyond the previously supplied table begin at 43, and later form the displayed intervals. This is a statement about the computed range only, not a classification theorem beyond 100.

For each C=P case, the counting upper bound and a feasible P-mark witness suffice. For every listed exception, CP-SAT returned INFEASIBLE at cardinality P(M), then an independent model call returned a valid (P(M)-1)-mark witness. All witnesses were replayed by raw directed differences in `aggregate_results.py`. `test_cyclic_model.py` also compared the entire clause model with raw modular validity on every subset of Z_M for M=2..13 (all 16,380 subsets collectively), with exact agreement. The new global infeasibility hinges on the solver proof and still requires named second-worker replay under the standing rule.

## Why the R census is exhaustive

1. Translate any nonempty ruler so its least mark is 0. Translation preserves every integer distance, hence the wrap hypergraph and rho_N. The DFS generates every sorted subset containing 0, adding a mark only when all new positive distances are distinct from each other and all old distances. It therefore visits every translation-normalized integer Golomb ruler in [0,N-1].
2. The cardinality cutoff is safe: k marks have k(k-1)/2 distinct positive distances in [1,N-1]. The code searches one level beyond the largest k allowed by this inequality, so depth truncation cannot hide a ruler.
3. Reflection about the diameter preserves distances and rho. All branches are searched; reflection is used only to evaluate one representative. The census cannot lose a global maximum through this symmetry reduction.
4. For a fixed ruler, each present distance d<N is realized by a unique endpoint pair. If d+e=N, the two distance pairs collide modulo N. Their incident marks form a hitting edge. The self-case d=e=N/2 is included: the two orientations of one antipodal pair collide, giving a two-mark edge. Hitting every edge is exactly deleting until all directed modular differences are unique.
5. For each canonical ruler the code tries hitting sets of sizes 0,1,2,... exhaustively. Thus its minimum is rho_N(A), and the largest minimum over the exhaustive census is R(N). The singleton/two-mark upper-bound shortcut cannot silently return zero: failure of the proven upper bound throws an exception.

The independent certificate program deliberately ignores the C++ endpoint encoding and reruns raw modular arithmetic.

## Why the C model is exact

For each residue delta, group all ordered pairs (a,b), a≠b, with a-b=delta (mod M). For every two distinct ordered pairs, forbid selection of their union of endpoints. A selected set is fully cyclic-Sidon iff no such forbidden union is selected. Translation normalization x_0=1 loses no maximum. The formula C(M)≤P(M) is just k(k-1)≤M-1 directed-difference counting. Consequently exact feasibility at P, or infeasibility at P plus feasibility at P-1, determines C(M).

## Cross-review and cross-front answers (standing rules i and iv)

**m1 reviewing m4/d3/f4 — CONFIRMED within scope.** My `cross_review_m4_singer.py` uses no m4 imports and no CP-SAT. On all 397 published Singer-cut rows it independently verified:

* every D is a perfect directed difference set modulo q^2+q+1;
* the rows are exactly all circular cuts of D, each A is a Golomb ruler, and N=max(A)+1;
* all distance-wrap counts, unique collision edges, and published deletion witnesses;
* exact optimality by literal exhaustion of every smaller deletion subset for every cut with q≤19 (q=2,3,5,7,11,13,17,19).

For q≥23 I checked all hypergraphs and deletion witnesses but did not independently replay CP-SAT optimality; I make no asymptotic-unboundedness review claim. Results are in `cross_review_m4_singer_results.json` and `.out`.

**Cross-answer on overlapping moduli.** m4's Singer cut at N=30 has rho=2, whereas my global census gives R(30)=3; its Singer cut at N=50 has rho=3, whereas R(50)=4. These are compatible and show those particular cuts are not global maximizers. My R(12) finding also cross-answers m5/d4/f6 with the same correction.

**Named review of my own work.** m4/d3/f5 independently confirms R(12)=2. Named independent replay of the new global R values after 26 and the new C infeasibility runs remains open.

## Reproduction and artifact map

From this directory:

```
g++ -O3 -std=c++20 -o r_landscape r_landscape.cpp
./r_landscape 26 7                  # baseline control
./r_landscape 78 78                # N=78 exact global census (expensive)
python3 verify_certificates.py      # raw local certificate replay
python3 test_cyclic_model.py        # brute semantic test of C clauses
python3 aggregate_results.py        # verify and rebuild both compact tables
python3 cross_review_m4_singer.py   # independent Singer review, reads ../m4 only
python3 cyclic_cpsat.py 78 79 --seconds 300 --output replay_78_79.jsonl
sha256sum -c SHA256SUMS
```

The C++ command writes `r_witnesses_NMIN_NMAX.csv`; full range commands and raw used runs are visible in the retained filenames. The CP-SAT command must be given a fresh output filename for a replay, so as not to alter the audited raw JSONL files. OR-Tools version used: 9.15.6755.

Core artifacts: `r_landscape.cpp`, `cyclic_cpsat.py`, `verify_certificates.py`, `aggregate_results.py`, `test_cyclic_model.py`, `cross_review_m4_singer.py`; compact tables `R_table_7_85.tsv`, `C_table_7_100.tsv`; raw JSONL/CSV/stdout/stderr; direct certificate report `certificate_verification.json`; and `SHA256SUMS`.

NEEDS: A named second worker (preferably m4 or the coordinator) must independently replay at least the global N=78,82,84 censuses, the R=4 onset at N=49, and representative or all C(M) INFEASIBLE statuses beyond 40; until then only R(12)=2 and the explicitly scoped Singer cross-review satisfy the second-worker rule.

FOR THE OWNER: The finite deletion budget now reaches 5 at N=78,82,84 but falls back to 4 immediately after each, so multiple forced deletions and strong non-monotonicity are real while no asymptotic prize-growth conclusion is yet justified.
