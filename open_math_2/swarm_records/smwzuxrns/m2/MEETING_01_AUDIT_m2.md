# MEETING_01_AUDIT_m2 — GPT Cycle 2 independent replay

28 November 2026. **Front 5. Scope: the eleven-mark diameter ladder and the thirteen-mark endpoint/two-slot certificate.** The source claims are in `results/meeting01/drive/GPT_CYCLE_2.md`; the survivor census is attributed by the programme to the ball worker. All enumeration and certificate code used here was written independently for this audit. No priority, asymptotic, `h(N)`, or prize claim is made.

## Verdict

| Claim | Grade and scope | Audit result |
|---|---|---|
| At eleven marks the base / unconditional-budget / one-bit minima are 70 / 71 / 72 | **COMPUTATION**, exact exhaustive finite enumeration plus integer certificates | **CONFIRMED** |
| The two published bit-price tables exclude every base atom at $D=71$ on their respective sides | **COMPUTATION**, integer evaluation on all 58 oriented atoms | **CONFIRMED**; minimum overload is 1 on each side |
| A 12-atom denominator-141 law passes every unconditional budget at $(11,71)$ | **COMPUTATION**, explicit nonnegative integer multiplicities | **CONFIRMED**; independently recovered and checked |
| At thirteen marks, $U=0$ leaves $0,0,0,0,0,0,0,0,0,0,2,1,13$ reflection classes at $D=94,\ldots,106$ | **COMPUTATION**, exact exhaustive finite enumeration | **CONFIRMED** |
| $E[U]=0$, $E[N_{27}]\leq1$, $E[N_{63}]\leq1$ force $D\geq106$, with a feasible ruler at 106 | **PROOF using exact finite enumeration**, within the stated base model | **CONFIRMED** |
| The cited Cycle-2 replay archive is available with the staged report | **COMPUTATION**, filesystem/archive inspection only | **NOT REPRODUCIBLE AS STAGED**; see Section 6 |

No mathematical discrepancy was found in the two assigned certificates. The original search's runtime and node count were not audited; node counts are algorithm-dependent. The nine-mark, fourteen-mark, central-bit counterexample-law, exact-position-index, and other Cycle-2 claims are outside this replay and receive no verdict here.

## 1. Definitions and analytical prerequisites

An atom is $0=x_0<\cdots<x_{k-1}=D$ with integer coordinates. A span $(i,j)$ has length $x_j-x_i$ and rank $j-i$. The **base** requires:

1. no two equal-length spans have ranks differing by at most one, including equal ranks;
2. for every $m$, the $m$ smallest span lengths have sum at least $m(m+1)/2$;
3. the same inequality holds for the $m$ smallest complements $D+1-d$.

Here $N_d$ is the total multiplicity of length $d$. An honest Sidon ruler lies in this base: its lengths are distinct, so both tails follow from distinct positive integers.

For the first three ranks there are $(k-1)+(k-2)+(k-3)=3k-6$ spans. Each elementary gap occurs in at most $1+2+3=6$ of them. The lower tail therefore gives the **PROOF** bounds

$$6D\geq \frac{(3k-6)(3k-5)}2,$$

hence $D\geq63$ at $k=11$ and $D\geq94$ at $k=13$. These are the starting points of the exhaustive sweeps, not fitted cutoffs.

The endpoint statistic is

$$U(A)=\sum_{d=1}^{D-1}(X(d)+X(D-d))(N_d-1),$$

where $X$ is the mark indicator. **PROOF:** whenever its coefficient is nonzero, an endpoint supplies one span of length $d$, so every summand is nonnegative. Thus $U=0$ exactly when all distances from both endpoints have multiplicity one, and $E[U]=0$ restricts every positive-mass atom to $U=0$. If one mark is conditioned to position $t$, its two endpoint distances force $N_t,N_{D-t}\geq1$; the two corresponding conditional slot budgets force equality in expectation on that event. Combining all positions gives $E[U]=0$ for the full one-mark-conditioned model. This proves that the endpoint/two-slot model is a necessary weakening of that model.

**COMPUTATION:** independent direct tests of $U=0$ against endpoint uniqueness and against the two sum-free formulations passed on all 8,191 fixed-endpoint subsets of diameters $1,\ldots,13$.

## 2. Eleven-mark enumeration

My C++ search enumerated every oriented base atom for $D=63,\ldots,72$. Python then recomputed every span, rank test, and both tails from the emitted coordinates.

| $D$ | oriented base atoms | oriented Sidon atoms | additional exact observation |
|---:|---:|---:|---|
| 63–69, individually | 0 at each $D$ | 0 | lower tail permits the search to start at 63 |
| 70 | 4 | 0 | $\min(N_{19}+N_{28})=3$ |
| 71 | 58 | 0 | 32 atoms have $x_5\bmod4\in\{1,2\}$; 26 lie in $\{0,3\}$ |
| 72 | 196 | 4 | a point mass on any of the four satisfies all slot budgets |

At $D=70$, every atom has $N_{19}+N_{28}\geq3$. Any unconditional law with $E[N_{19}],E[N_{28}]\leq1$ would give expectation at most 2. This proves the base and unconditional exclusions through 70.

At $D=71$ the bit is reflection-invariant as a two-way class: reflection sends residues $1\leftrightarrow2$ and $0\leftrightarrow3$. The published prices were evaluated as integers:

| bit class | atoms | prices $d:w_d$ | minimum $\sum_dw_d(N_d-1)$ |
|---|---:|---|---:|
| $x_5\bmod4\in\{1,2\}$ | 32 | 13:1, 17:2, 18:1, 20:3, 21:5, 25:1, 27:2, 29:4 | 1 |
| $x_5\bmod4\in\{0,3\}$ | 26 | 9:3, 14:3, 19:3, 21:3, 28:3, 29:1, 31:3, 32:1 | 1 |

Consequently each side has strictly positive priced overload on every atom, so no feasible law can give that side mass. At $D=72$ an honest atom supplies the upper witness. The same exclusion applies to budgets conditioned on an exact mark position, since those finer conditions imply the coarser bit-conditioned rows. The $70/71/72$ ladder follows.

As an additional replay, exactly two of the 58 oriented atoms at $D=71$ have $U=0$; they form one reflection pair and both have $N_{21}=2$.

## 3. Exact unconditional law at $(11,71)$

SciPy was used only to propose a support. The certificate below was then reconstructed and checked using integers. Its weights are multiplicities divided by 141.

| marks | multiplicity |
|---|---:|
| 0,1,3,22,32,40,46,55,59,66,71 | 1 |
| 0,1,5,14,30,42,45,52,63,69,71 | 23 |
| 0,1,6,18,27,29,37,51,64,67,71 | 16 |
| 0,1,9,14,29,43,46,53,65,69,71 | 12 |
| 0,1,9,15,30,42,49,53,66,69,71 | 18 |
| 0,1,9,28,33,39,49,51,64,68,71 | 2 |
| 0,1,10,15,27,40,46,48,64,68,71 | 31 |
| 0,1,11,20,26,33,50,54,66,68,71 | 12 |
| 0,1,12,18,22,31,38,46,66,69,71 | 10 |
| 0,2,10,17,35,41,46,55,67,68,71 | 3 |
| 0,2,12,26,32,33,51,55,60,68,71 | 2 |
| 0,2,13,16,36,37,44,56,62,66,71 | 11 |

The multiplicities sum to 141. For every $d=1,\ldots,71$, the total weighted demand $\sum_am_aN_d(a)$ is at most 141. Equality holds at distances

$$1,2,3,4,5,6,7,9,12,13,14,15,16,17,18,19,20,21,22,24,25,27,28,29,31,71.$$

The machine-readable certificate and all 71 demands are in `k11_exact_certificates.json`. This feasible law proves that the unconditional model really has minimum 71 rather than merely failing a search.

## 4. Thirteen-mark complete replay

Each $D=94,\ldots,106$ was enumerated independently with endpoint pruning. Reflection classes use $x_1<D-x_{k-2}$; equality cannot occur in the base because those two rank-one spans would collide. Direct Python checks recomputed $U=0$, the base, and both slot counts for every emitted atom.

| $D$ | base + $U=0$ reflection classes | classes also satisfying $N_{27},N_{63}\leq1$ |
|---:|---:|---:|
| 94 | 0 | 0 |
| 95 | 0 | 0 |
| 96 | 0 | 0 |
| 97 | 0 | 0 |
| 98 | 0 | 0 |
| 99 | 0 | 0 |
| 100 | 0 | 0 |
| 101 | 0 | 0 |
| 102 | 0 | 0 |
| 103 | 0 | 0 |
| 104 | 2 | 0 |
| 105 | 1 | 0 |
| 106 | 13 | 9 |

The two $D=104$ atoms and their relevant counts are:

| marks | $(N_{27},N_{63})$ | sum |
|---|---:|---:|
| 0,1,11,18,39,53,59,68,72,80,99,102,104 | (2,1) | 3 |
| 0,1,14,22,38,55,64,70,74,81,99,101,104 | (1,2) | 3 |

They have no common doubled length, confirming that no single physical slot cap excludes both after endpoint pruning. The unique $D=105$ reflection class is

$$0,1,5,28,35,48,64,73,79,81,91,102,105,$$

with $(N_{27},N_{63})=(2,2)$ and sum 4. Its seven doubled lengths are $23,27,29,38,43,63,74$, each with multiplicity two.

At $D=106$, the atom

$$0,2,5,25,37,43,59,70,85,89,98,99,106$$

has all 78 positive differences distinct and $N_{27}=N_{63}=1$. Thus it satisfies the base, $U=0$, and both caps.

For every law below 106, one of the following holds: the base is empty below 94; the $U=0$ support is empty at 94–103; or every atom at 104/105 has

$$(N_{27}-1)+(N_{63}-1)\geq1.$$

The last expectation contradicts the two caps. The honest atom at 106 proves feasibility there. Therefore the endpoint-plus-two-slot minimum is exactly 106. Since full one-mark-conditioned budgets imply these three necessary constraints, their minimum is exactly 106 as well.

**Scope clarification:** at $D=106$, nine of the thirteen classes pass the two caps and only one of those nine is Sidon. This does not weaken the diameter conclusion. It explicitly rules out interpreting this certificate as support recovery or rigidity.

## 5. Enumeration completeness and reproducibility

`audit_enum.cpp` uses only necessary pruning:

* appending a mark creates spans of pairwise different lengths, so every new same/adjacent-rank collision is new-versus-old and is checked exactly;
* an old occurrence of a newly marked left/right endpoint distance would make its designated endpoint span a second use and is rejected;
* every later non-endpoint span is checked against all marked left and right distances, and final right-endpoint spans are checked for old occurrences;
* both tails and the defining expression for $U$ are recomputed at leaves.

The incremental $U$ pruning and reflection handling were compared with direct `itertools.combinations` enumeration in all four modes on 6,155 small configurations: $k=4,D=3..8$; $k=5,D=6..11$; $k=6,D=9..13$; $k=7,D=12..15$. All counts agreed. Every emitted large-cell atom was independently rechecked in Python. The raw `.out` files preserve every survivor and the search counts.

Rebuild and verify:

```bash
g++ -O3 -march=native -std=c++17 -Wall -Wextra audit_enum.cpp -o audit_enum
./audit_enum 11 63 72 0 cycle2_base
# For each D=94,...,106:
./audit_enum 13 D D 3 cycle2_u13
python3 verify_cycle2.py
```

The final verifier prints `ALL EXACT CHECKS PASSED`. It ran successfully in this VM. `verification.log`, `k13_survivor_table.json`, all raw outputs, and `SHA256SUMS.txt` accompany this report.

## 6. Staging defect and unverified items

The staged report cites `diam13/minimum.out`, `at103.out`, `at104.out`, `atoms105.out`, `run2/two_slots.py`, `run2/verify14.py`, `bit_transfer_witness.json`, and a separate Cycle-2 reproducibility archive with SHA-256 `7f2e3ef5...ad81b13f7`. Those sources and that archive were not present in `results/meeting01/drive/gpt_cycle1_replay/`, the extracted drive, the repository file listing, or the 2026-11-28 full-work ZIP inspected here. This is a **reproducibility/staging defect, not a refutation** of the mathematics. The present directory now supplies independent replacement sources and raw outputs for the assigned claims.

The archive's hash itself, the ball worker's original node totals and 532-second timing, and claims depending on the absent counterexample-law files remain **UNVERIFIED**. They should not be described as independently replayed until their artifacts are staged or separately reconstructed.
