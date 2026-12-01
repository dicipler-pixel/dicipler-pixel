# MEETING-01 full-programme audit — m3
## Front 1: Rule R dual separator and column generation

### Outcome

**PROOF (finite exhaustive certificate, independently re-verified): Rule R is infeasible at $(k,D)=(9,43)$.** Its stated kill condition, a feasible Rule R law at $(9,43)$, therefore does **not** fire. An integer price vector with $1{,}248$ nonzero rows and total weight $100{,}010$ scores at least $8$ on every one of the $26{,}978{,}328$ configurations. Two independently written exhaustive scanners and the coordinator's verifier all returned minimum $8$.

The same process regenerated integer certificates at $(6,16)$, $(7,24)$, and $(8,33)$. **COMPUTATION (floating HiGHS LP plus exhaustive floating separation only):** the corresponding numerical max–min margins are approximately $0.035390199637$, $0.003912834209$, $0.000699217426$, and $0.000167868532$. These decimal values are not claimed to be exact optimal rational margins.

No inference is made to any untested cell or to a general-$k$ law. No extrapolation or fit is presented.

### Model actually checked

A configuration is $(0=x_0<x_1<\cdots<x_{k-1}=D)$ with integer coordinates, and $R_d(c)$ counts its pairs at distance $d$. Rule R is exactly the row family in `LEAD_v11.md` / `CERT_STRUCTURE_v1.md`:

$$
\mathbb E[R_d-1]\le0\quad(1\le d\le D),
$$

$$
\mathbb E[\mathbf 1\{x_i=a\}(R_d-1)]\le0
\quad(2\le i\le k-3,\ i\le a\le D-(k-1-i),\ 1\le d\le\lfloor D/2\rfloor).
$$

There are $\binom{D-1}{k-2}$ configurations. The latter count is independently recomputed both as an integer binomial recurrence and as the number of leaves visited. The number of price variables is

$$
D+(k-4)(D-k+2)\lfloor D/2\rfloor,
$$

which gives $208,708,1761,3823$ at the four tested cells, respectively. The separators and the verification summaries print these same values.

### Exact certificate table

The integer score is the sum of the listed residuals weighted by the exported **nonnegative integer** prices. The normalized certified margin column is $S_{\min}/W$ after dividing all prices by their total weight $W$; it is only the margin of this certificate, not the exact LP optimum.

| $k$ | $D$ | Configurations scanned | Rounding denominator used in search | Nonzero rows | Total weight $W$ | Exact minimum $S_{\min}$ | Normalized certified margin | Independent minimizer |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 6 | 16 | 1,365 | 1,000 | 41 | 1,003 | 34 | $34/1003$ | $(0,1,5,9,13,16)$ |
| 7 | 24 | 33,649 | 10,000 | 183 | 9,997 | 34 | $34/9997$ | $(0,2,7,11,16,20,24)$ |
| 8 | 33 | 906,192 | 10,000 | 586 | 9,996 | 2 | $2/9996=1/4998$ | $(0,2,4,12,20,22,28,33)$ |
| 9 | 43 | 26,978,328 | 100,000 | 1,248 | 100,010 | 8 | $8/100010=4/50005$ | $(0,1,12,16,19,32,37,40,43)$ |

At $(9,43)$, denominator $10{,}000$ gives minimum $-6$ and is rejected; denominators $10^5,10^6,10^7,10^8$ give minima $8,162,1671,16779$. Only re-scanned integer vectors are used. Raw data are in `rounding_trials_inc_9_43.json` and `separate_inc_9_43_Q*.out`.

**Why this proves infeasibility of the law.** Let $S_p(c)$ be the integer-weighted sum of the row residuals on configuration $c$. Linearity and the proposed law's inequalities imply $\mathbb E S_p\le0$. Exhaustive scanning proves $S_p(c)\ge8$ pointwise, hence $\mathbb E S_p\ge8$. Both cannot hold. This argument uses no nonnegativity assumption on configurations, no clean/Sidon restriction, and no reflection-symmetry restriction on the law.

### Independent verification

* `independent_verify.cpp` uses recursive increasing-tuple generation, recomputes every span count from all pairs at every leaf, accumulates scores in `__int128`, and checks the binomial total against the visited-leaf total.
* `ruleR_separator.cpp`, used during search and integer pricing, instead updates span multiplicities incrementally in a threaded DFS and keeps a lowest-score heap. It also checks the visited count.
* The coordinator's `verify_exact` uses its own combination iterator, sparse price maps, and `__int128` scores.
* `export_certificates.py` rejects negative/nonintegral/duplicate/out-of-scope rows before producing the small TSV exports.
* `verify_all.py` reruns the independent scanner from the exports and asserts configuration count, row count, total weight, claimed minimum, and positivity. Its fresh result is `verification_summary.json`; all four cells passed.
* The coordinator verifier independently returned the same minima $34,34,2,8$; raw outputs are `coordinator_verify_{k}_{D}.out`.

For $(9,43)$, the decisive raw outputs are `independent_verify_9_43.out` and `coordinator_verify_9_43.out`. The exact data are `certificate_inc_9_43_Q100000.json` (source certificate) and `export_9_43.tsv` (1,248-line independent input). `SHA256SUMS` fixes all four certificates and exports.

### Floating column-generation results (not exact margins)

| $k,D$ | Restricted-master $t$ | Exhaustive separator minimum | Absolute discrepancy | Final configuration pool |
|---|---:|---:|---:|---:|
| $(6,16)$ | 0.0353901996370236 | 0.03539019963702248 | $1.2\times10^{-15}$ | 403 |
| $(7,24)$ | 0.003912834209327363 | 0.00391283420932304 | $4.4\times10^{-15}$ | 3,206 |
| $(8,33)$ | 0.00069921742606812 | 0.0006992174260414994 | $2.7\times10^{-14}$ | 10,763 |
| $(9,43)$ | 0.00016786853165921814 | 0.00016786848263467105 | $4.91\times10^{-11}$ | 33,353 |

The first three closed to numerical precision. The $(9,43)$ stopping tolerance was $10^{-10}$; its independent integer certificate, not this tolerance, supplies the proof. Full iteration histories are in `colgen_6_16.stdout`, `colgen_7_24.stdout`, `colgen_8_33_fixed.stdout`, `inc_9_43.stdout`, and the corresponding `raw_log_*.json` files.

### Audit findings against the coordinator's replay code

1. **The old `colgen.py` master is not Rule R.** In `score_row`, the `Rd==0` branch assigns $-1$ only to the unconditioned row and leaves every conditioned coefficient zero. But when $a=x_i$, the correct coefficient is $\mathbf 1\{x_i=a\}(R_d-1)=-1$, including when $R_d=0$. `separator.cpp` includes this penalty, so the old master and its separator optimize different objects. Consequently its $t$ values and the message “no new violated configs but stream disagrees — tolerance issue” are not an acceptable calibration.

   Focused exact example: at $c=(0,4,7,10,13,16)$ and row $(i,a,d)=(2,7,1)$, $R_1=0$ and $x_2=7$. The old master coefficient is $0$; the Rule R coefficient is $-1$ (`row_audit.json`).

   Deterministic exhaustive differential tests using integer random prices found master-row discrepancies on $60/84$ configurations at $(5,10)$ and $1281/1365$ at $(6,16)$; the old-master minima were respectively $-7$ and $-10$ versus correct minima $-19$ and $-42$. Direct Python scoring, the flat separator, and the independent recursive scanner agreed on every small test. Raw data: `row_audit.json`, `row_audit.stdout`, `regression_*.out`.

2. **`verify_exact.cpp` has an argument-layout defect.** Its printed usage is `verify_exact k D pricefile`, and that advertised invocation segfaulted in this audit. The implementation reads `argv[2]`, `argv[3]`, and `argv[4]`, ignoring `argv[1]`; the working invocation is `verify_exact verify k D pricefile`. All coordinator replays reported here use that actual layout. This is a driver defect, not a defect in the integer scores.

3. **Original Rule R source artifacts were not available for direct replay.** Searches of the project tree did not find the `cert_k*_D*_cond.json` inputs or `slot_lp.py` named by `CERT_STRUCTURE_v1.md`. Thus this report does not certify the old artifact chain. It independently constructs new certificates for all four cells instead.

### Performance and implementation changes

The corrected masters use sparse rows and include all matched-mark absence penalties. Initial cuts come from an actual exhaustive separation of a uniform price vector, not three ad hoc configurations. The $(8,33)$ sparse replay converged in 213 seconds using two pricing threads. For $(9,43)$, an ordinary SciPy rebuild produced 32,697 cuts before a command time limit; `ruleR_incremental.py` resumed that checkpoint in HiGHS, appended only newly violated rows, retained the basis, and finished after 33,353 cuts. `highspy` 1.15.1 was already installed in the VM.

Using prior `smwzsqfzc/m3` artifacts as context suggested that fast exhaustive pricing was feasible, but no old prices, configurations, or stronger one-mark-conditioned rows enter these Rule R certificates. The exact certificates in this directory stand on the exported integer data and fresh scans alone.

### Reproduction

```bash
# in .ultramath/smwzuxrns/m3/
g++ -O3 -std=c++17 -pthread ruleR_separator.cpp -o ruleR_separator
g++ -O3 -std=c++17 independent_verify.cpp -o independent_verify
python3 audit_ruleR_rows.py
python3 export_certificates.py
python3 verify_all.py
# Optional third implementation, using the real argument layout:
../../../.scratch/ruleR/verify_exact verify 9 43 coordinator_input_9_43.txt
```

To rerun the numerical search, use `ruleR_colgen.py` for a fresh cell and `ruleR_incremental.py` for a saved checkpoint. Floating LP output is search evidence only until exported, re-scanned, and independently verified as above.

### Scope ledger and credits

* **PROOF:** the four finite infeasibility statements in the exact certificate table, scoped to the displayed Rule R constraints and complete integer configuration sets.
* **COMPUTATION:** all decimal LP margins, timings, cut counts, price-nonzero counts, and stopping diagnostics. No exact optimal-margin rational was computed.
* **Not done:** $(10,54)$, a primal law at any cell, direct inspection of the missing old certificate inputs, or an exact rational solve for the maximin optima.
* **GUESS:** none used.

Rule R and its fixed kill condition are credited to the tree worker via `LEAD_v11.md` and `CERT_STRUCTURE_v1.md`. The original separator/verifier/replay being audited is the coordinator's `.scratch/ruleR/` machinery. Earlier conditioned-model work read for context is in `smwzsqfzc/m3`; this audit's final model is strictly the stated Rule R subset with unconditioned rows included.
