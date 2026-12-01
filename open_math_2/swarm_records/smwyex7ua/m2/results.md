# Commands run and their output (all in this directory)

Everything below was run in `.ultramath/smwyex7ua/m2/` (scripts in `scripts/`; the working
copies were in `.scratch/`). Copies of the scripts are in `scripts/`.

## 1. The addability criterion (Lemma 1), checked against the definition

    $ python3 scripts/check_criterion.py
    simple fails: 3 [1, 3] 2 truth False simple True 2x in A+A: True
    ... (5 lines)
    pairs tested 65334 mismatch simple 4456 mismatch full 0

So on all 65334 pairs (A Sidon ⊆ [N], x ∈ [N]∖A) with N ≤ 16, "A∪{x} is Sidon" agrees
exactly with "x ∉ A+A−A and 2x ∉ A+A".

## 2. Exact mu(N), N ≤ 88 (exhaustive)

    $ gcc -O3 -march=native -o mu_exact scripts/mu_exact.c
    $ ./mu_exact 1 24
    N=1 mu=1 witness=1 nodes=2
    N=2 mu=2 witness=1,2 nodes=6
    N=5 mu=3 witness=1,2,4 nodes=19
    N=11 mu=4 witness=1,2,4,8 nodes=200
    N=23 mu=5 witness=1,2,4,8,19 nodes=7545
    ...
    $ ./mu_exact 25 60 | tail -4
    N=57 mu=6 witness=1,16,25,33,35,36 nodes=3796854
    N=58 mu=6 witness=1,16,26,28,29,37 nodes=3957144
    N=59 mu=6 witness=1,18,21,30,36,40 nodes=4136501
    N=60 mu=6 witness=1,18,21,30,36,40 nodes=4218692
    $ ./mu_exact 61 67 | tail -3          # 4 ranges run in parallel up to N=90
    N=65 mu=6 witness=6,23,26,35,41,45 nodes=18207829
    N=66 mu=6 witness=7,24,27,36,42,46 nodes=21825945
    N=67 mu=6 witness=13,24,30,33,45,52 nodes=33727464
    N=68 mu=7 witness=1,2,4,8,13,32,52 nodes=47051797
    ...
    N=88 mu=7 witness=1,6,36,37,43,51,69 nodes=235094674

Thresholds: mu(N)=1 (N=1), 2 (2-4), 3 (5-10), 4 (11-22), 5 (23-42), 6 (43-67), 7 (68-88).
Full 88 rows: `scripts/exact_mu_1_88.txt`.

Cross-check against OEIS A382397's b-file (n ≤ 183), done in python:

    88 values compared, mismatches vs OEIS A382397 b-file: []

The exact values are therefore **known data reproduced independently**, not new.

## 3. Certified maximal Sidon sets beyond n = 183

    $ python3 scripts/improve2.py        # greedy + ruin-and-recreate, each set re-verified
    N=100     |A|<=9     |A|/(3N)^(1/3)=1.344  SIDON + MAXIMAL
    N=200     |A|<=10    |A|/(3N)^(1/3)=1.186  SIDON + MAXIMAL
    N=500     |A|<=16    |A|/(3N)^(1/3)=1.398  SIDON + MAXIMAL
    N=1000    |A|<=22    |A|/(3N)^(1/3)=1.525  SIDON + MAXIMAL
    N=3000    |A|<=36    |A|/(3N)^(1/3)=1.731  SIDON + MAXIMAL
    N=10000   |A|<=59    |A|/(3N)^(1/3)=1.899  SIDON + MAXIMAL
    N=30000   |A|<=95    |A|/(3N)^(1/3)=2.120  SIDON + MAXIMAL
    N=100000  |A|<=152   |A|/(3N)^(1/3)=2.271  SIDON + MAXIMAL
    N=300000  |A|<=234   |A|/(3N)^(1/3)=2.424  SIDON + MAXIMAL

`scripts/verify.py` re-checks each set from the definitions, e.g.

    $ python3 scripts/verify.py "200:23,72,74,78,90,109,120,135,142,189"
    N=200 |A|=10  SIDON + MAXIMAL  OK

All sets are stored in `scripts/construction_sets.json`; ratios in
`scripts/upper_bounds_table.md`. The ratio |A|/(N log N)^{1/3} grows from 0.98 to 1.50 over
200 ≤ N ≤ 3·10^5, so these constructions do not remove Ruzsa's log factor.

## 4. Honest limits of the search

    $ python3 scripts/chain.py 9 183 184 185 186 188 190
    N=183 k=9 uncovered=4 (kept previous set)
    N=184 k=9 uncovered=5 (kept previous set)
    ...
    N=190 k=9 uncovered=6 (kept previous set)

    $ python3 scripts/longsa.py 9 183 40        # long simulated annealing, k=9, N=183
    seed0 uncovered=2 ... k=9 N=183 uncovered=2 A=42,56,74,78,90,91,121,129,132
    $ python3 scripts/hill.py 9 183 "42,56,..."  # exhaustive 1-swap improvement
    round 0 uncovered=2 / local optimum, uncovered=2

So my heuristics leave 2 uncovered at N = 183 with 9 elements (1-swap locally optimal), although
a 9-element maximal set for N = 183 is known to exist (OEIS A382397). The upper bounds in §3 are
therefore weak and are not claimed optimal; no exact mu(N) for N > 88 was determined here.
