# MEETING-01 audit — m15 — Rule R primal side at (9,43)

## Outcome

**PROOF (finite integer certificate): Rule R is infeasible at $(k,D)=(9,43)$. Hence no primal probability law satisfies Rule R at this cell, and the lead's fixed `feasible` kill condition does not fire here.**

The certificate has 1,254 nonnegative integer prices. Two independently written exhaustive verifiers, followed by the coordinator's verifier on the correct invocation, all checked exactly $26{,}978{,}328=\binom{42}{7}$ configurations and obtained minimum integer score $167{,}863$. The integer prices sum to $Q=999{,}999{,}992$. Therefore the normalized certificate has exact margin **lower bound**

$$\frac{167863}{999999992}>0.$$

This is a lower bound, not a claim that the finite max–min optimum equals that fraction. The last floating LP gave $0.00016786853165930154$; that number is search output, not the exact optimum.

## Exact model checked

A configuration is an ordered integral ruler

$$c=(0=x_0<x_1<\cdots<x_7<x_8=43).$$

There are $\binom{42}{7}=26{,}978{,}328$ configurations, independently recomputed with Python's exact `math.comb`. Let $R_d(c)$ count spans of length $d$. For each configuration define the integer row entries

$$A_{0,d}(c)=R_d(c)-1\quad(1\le d\le43),$$

and

$$A_{i,a,d}(c)=\mathbf 1_{\{x_i=a\}}(R_d(c)-1)$$

for $i=2,\ldots,6$, $i\le a\le43-(8-i)$, and $1\le d\le21$. These are precisely Rule R's unconditioned rows and central-mark conditioned rows; each of the five marks has 36 sites. The resulting row count, recomputed by the LP builder, is

$$43+5\cdot36\cdot21=3823.$$

A primal law is $\lambda_c\ge0$ with $\sum_c\lambda_c=1$ and $\sum_c\lambda_c A_j(c)\le0$ for every row $j$.

## Why the integer certificate is conclusive

The file `artifacts/cert_9_43_scale1e9.txt` assigns a nonnegative integer $q_j$ to each row, with omitted entries equal to zero. The exhaustive scan proves

$$S(c):=\sum_j q_jA_j(c)\ge167863\quad\text{for every }c.$$

If a primal law $\lambda$ existed, nonnegativity of the $q_j$ would give

$$\sum_c\lambda_cS(c)=\sum_jq_j\sum_c\lambda_cA_j(c)\le0,$$

whereas the exhaustive bound and $\sum_c\lambda_c=1$ give the same quantity at least $167863$. This contradiction proves infeasibility. Dividing by $Q$ gives the stated normalized margin lower bound.

As a separate pointwise check, Python rebuilt all span loads of the reported argmin $(0,2,4,12,17,25,32,38,43)$ and recomputed its integer score as $167{,}863$ from the certificate text.

## Independent verification

All commands below were run in this VM from `.ultramath/smwzuxrns/m15/`.

| Check | Enumeration/score method | Configurations | Minimum | Result |
|---|---|---:|---:|---|
| `scripts/verify_certificate.cpp` | iterative lexicographic combinations; `__int128` accumulation | 26,978,328 | 167,863 | valid |
| `scripts/verify_certificate_dfs.cpp` | recursive DFS ruler enumeration; `__int128` accumulation | 26,978,328 | 167,863 | valid |
| coordinator `.scratch/ruleR/verify_exact` | independent existing map-based checker | 26,978,328 | 167,863 | valid |

Raw outputs are in `artifacts/cert_9_43_verify.out`, `artifacts/cert_9_43_verify_dfs.out`, and `artifacts/cert_9_43_verify_coordinator_with_mode.out`. The certificate SHA-256 and tool versions are recorded in `artifacts/certificate_manifest.txt`.

To repeat the two new checks:

```bash
sh reproduce.sh
```

The direct commands are:

```bash
scripts/verify_certificate 9 43 artifacts/cert_9_43_scale1e9.txt
scripts/verify_certificate_dfs 9 43 artifacts/cert_9_43_scale1e9.txt
../../../.scratch/ruleR/verify_exact verify 9 43 artifacts/cert_9_43_scale1e9.txt
```

## Search history and grades

**COMPUTATION (floating search only):** I generated low-collision atoms with seeded local search, reflected them, built independent sparse primal rows, and alternated restricted minimax LPs with exhaustive reduced-cost separation. The first 646-atom pool had residual $0.013124187495858738$. Exhaustive separation visited all $26{,}978{,}328$ configurations in every pricing round, not merely the saved working pool.

Inactive saved columns were pruned only from individual working LPs. Every later separator again scanned every configuration, so pruning did not restrict the final exact model. Rounds 2–38 were not converged; for example, round 30 still had full-stream minimum $-0.00039745424974394931$ against restricted residual $0.00016796398724020187$. Rounds 39–44 had matching positive restricted and full-stream minima to floating precision. The complete un-fitted raw table is `artifacts/cg_history.csv`; no fit or extrapolation is made from it.

The final prices were converted from their saved decimal representations using Python `Decimal`, scale $10^9$, and nearest-integer rounding. Only the subsequent all-configuration integer scan, not the float convergence, supplies the proof. Relevant scripts include:

- `scripts/primal_lp.py`, `scripts/dual_lp.py`: independent sparse row construction and LP searches;
- `scripts/separate.cpp`: exhaustive floating separator;
- `scripts/gen_atoms.cpp`: seeded low-collision atom generator;
- `scripts/prune_pool.py`: working-pool management;
- `scripts/integerize_prices.py`: deterministic decimal-to-integer conversion;
- `scripts/verify_certificate.cpp`, `scripts/verify_certificate_dfs.cpp`: exact verifiers.

**GUESS:** none is used in the conclusion. There is no asymptotic, other-cell, or true-diameter conclusion in this report.

## Separate tooling finding

**COMPUTATION / reproducibility defect:** the coordinator's current `.scratch/ruleR/verify_exact.cpp` documents `verify_exact k D pricefile`, but lines 18–19 read `argv[2]`, `argv[3]`, and `argv[4]`. The documented invocation without a dummy first argument segfaulted in my run. Prefixing the dummy mode `verify` made it pass, as shown above. This is an argument-indexing issue in that utility, not a failure of the certificate. The original utility was not modified.

## Credits and fixed scope

Rule R and its fixed kill condition are the tree worker's construction as recorded in `results/meeting01/drive/LEAD_v11.md` and `CERT_STRUCTURE_v1.md`. The coordinator wrote the original column-generation machinery and standalone verifier; the primal code, exhaustive separator, integer certificate, and two new exact verifiers used here are this member's independent implementation. SciPy/HiGHS was used only for floating search. The coordinator's verifier was used solely as a third independent check.

This result settles only Rule R feasibility at $(9,43)$. It does not test $(10,54)$, does not establish a general-$k$ rule, and does not make any $h(N)$, prize, or priority claim.
