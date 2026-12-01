# MEETING 03 — m1: independent reversed-Q replay and diagonal/off-diagonal split

## Verdict

**The reversed association is present in this independent finite-sample experiment, but the lead's numerical report is not fully reproduced.**

- **Direction replicated:** at the real width $w=k^{3/2}$, all 26 fresh-cell partial Spearman correlations of $Q$ with $D$, controlling for the in-window pair count $m$, are positive (two fresh seeds, 1,500 rulers per cell, $k=8,\ldots,20$). The range is $+0.1112$ to $+0.2286$.
- **Magnitude not matched:** the stated range is $+0.185$ to $+0.298$ with $p<10^{-12}$ at every $k$. My across-$k$ meta-correlations are $+0.1716$ and $+0.1808$; only 10 of the 26 fresh cells have $p<10^{-12}$. The largest per-cell $p$ is $1.58\times10^{-5}$ (still conventionally significant, but not the claimed pattern). This is an attenuated replication, not an exact numerical replay.
- **The split does NOT satisfy the lead's kill condition.** Both $Q_{\rm diag}$ and $Q_{\rm off}$ are positively associated with $D$ at fixed $m$ in every one of the 26 cells. The shared-neighbour/off-diagonal coefficient is larger than the degree/diagonal coefficient in every cell. Thus neither "only the diagonal" nor "neither component" describes these data.
- **The signal is width-dependent.** At $w=D/4$ the across-$k$ meta-correlation is negative in both replicates. At $D/2$ it is small positive; at $3D/4$ it remains positive. No width-universal reversal is claimed.
- **The optimal-ruler percentile claim is not testable on my primary sample without extrapolation.** Every published-optimal ruler has $m$ above the maximum random-sample $m$ at its $k$. The mechanical out-of-support residuals are therefore not evidence for or against the reported 9th–51st percentile placement.

This is an observational result about rulers from one new generator. It supplies no diameter inequality, no $h(N)$ estimate, and no prize or priority claim.

## Exact statistic and the split

For a sorted ruler $a_0=0<\cdots<a_{k-1}=D$, put
\[
B_{ij}=\mathbf 1\{i<j,\ a_j-a_i<w\},\qquad C=BB^{T}-B^{T}B,\qquad Q=\|C\|_F^2.
\]
All distances are integers. The primary real-width convention is evaluated exactly as $(a_j-a_i)^2<k^3$, not through a floating-point or prematurely truncated $w$.

Since $B$ is binary and strictly upper triangular,
\[
C_{ii}=\operatorname{outdeg}(i)-\operatorname{indeg}(i),
\]
and for $i\ne j$,
\[
C_{ij}=|N_{\rm out}(i)\cap N_{\rm out}(j)|-|N_{\rm in}(i)\cap N_{\rm in}(j)|.
\]
Consequently the split is exact, with no omitted cross term:
\[
Q=Q_{\rm diag}+Q_{\rm off},
\]
where
\[
Q_{\rm diag}=\sum_i(\operatorname{outdeg}(i)-\operatorname{indeg}(i))^2,
\qquad
Q_{\rm off}=\sum_{i\ne j}C_{ij}^2.
\]
The squared Frobenius norm simply partitions into diagonal and off-diagonal matrix entries.

## Frozen design

The full protocol and seeds were written before either confirmatory sample was generated (`PROTOCOL.md`). A separate 50-ruler-per-k pilot checked only generator termination and nondegeneracy, not any correlation.

**Sample.** Two fresh seeds, `202611280103` and `202611280107`; for each, $k=8,\ldots,20$ and 1,500 rulers per $k$. Total: 39,000 rulers. The raw file stores every mark tuple and every integer metric.

**Independent greedy generator.** Start with mark 0. Propose successive gaps geometric with parameter $1/(2k)$. Accept a proposed mark exactly when all its new positive differences are absent from the existing difference set; otherwise continue from the last proposed point. Stop at $k$ marks. There is no selection on $D$, $Q$, or $m$, no cap, and no restart. Every saved ruler is checked to have $k(k-1)/2$ distinct positive differences (the Golomb-ruler interpretation of Sidon ruler; no extra three-term-AP exclusion).

**Primary estimator.** Rank $Y,D,m$ using average ranks, residualize rank($Y$) and rank($D$) separately by OLS on $[1,\operatorname{rank}(m)]$, and correlate the residuals. Here $Y$ is $Q$, $Q_{\rm diag}$, or $Q_{\rm off}$. The $t$ approximation uses $n-3$ degrees of freedom.

**Exact-$m$ sensitivity estimator.** Demean the global average ranks of $Y$ and $D$ within each exact-$m$ stratum and correlate those residuals. This replaces the linear rank-$m$ adjustment by one fixed effect per observed $m$. It is positive in all 26 primary cells for all three statistics.

**Widths.** Primary: real $k^{3/2}$. Sensitivities: integer $w=\lfloor k^{3/2}\rfloor$ with strict $d<w$, and the exact rational relative widths $D/4,D/2,3D/4$. These conventions are not interchanged.

## Primary numerical results

Each entry is the classical partial Spearman $\rho(Y,D\mid m)$. Rep 1 and rep 2 are independent fresh samples of 1,500 rulers.

| $k$ | $Q$ rep 1 | $Q$ rep 2 | $Q_{\rm diag}$ rep 1 | $Q_{\rm diag}$ rep 2 | $Q_{\rm off}$ rep 1 | $Q_{\rm off}$ rep 2 |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | .1580 | .1589 | .1433 | .1485 | .2043 | .1931 |
| 9 | .1754 | .1968 | .1647 | .1661 | .1897 | .2353 |
| 10 | .2286 | .2166 | .1980 | .1807 | .2475 | .2454 |
| 11 | .1748 | .2034 | .1441 | .1794 | .1886 | .2153 |
| 12 | .1112 | .1448 | .0903 | .0949 | .1259 | .1751 |
| 13 | .1609 | .1560 | .1266 | .1156 | .1693 | .1763 |
| 14 | .1665 | .1546 | .1221 | .1172 | .1924 | .1745 |
| 15 | .1799 | .1681 | .1456 | .1326 | .1915 | .1897 |
| 16 | .1628 | .1835 | .1192 | .1565 | .1796 | .1933 |
| 17 | .1699 | .1848 | .1359 | .1592 | .1805 | .1918 |
| 18 | .1877 | .1956 | .1474 | .1414 | .2023 | .2175 |
| 19 | .1946 | .1816 | .1419 | .1454 | .2135 | .1928 |
| 20 | .1587 | .2046 | .1194 | .1688 | .1745 | .2152 |

Across all 26 cells:

| statistic | ordinary $\rho$ range | exact-$m$ $\rho$ range | positive cells | cells with $p<10^{-12}$ |
|---|---:|---:|---:|---:|
| $Q$ | .1112 to .2286 | .1281 to .2394 | 26/26 | 10/26 |
| $Q_{\rm diag}$ | .0903 to .1980 | .1079 to .2102 | 26/26 | 1/26 |
| $Q_{\rm off}$ | .1259 to .2475 | .1422 to .2570 | 26/26 | 18/26 |

The frozen across-$k$ Fisher-$z$ meta calculation gives:

| statistic | meta $\rho$, rep 1 | meta $\rho$, rep 2 | meta $p$, rep 1 | meta $p$, rep 2 |
|---|---:|---:|---:|---:|
| $Q$ | .17157 | .18081 | $4.22\times10^{-129}$ | $1.78\times10^{-143}$ |
| $Q_{\rm diag}$ | .13845 | .14674 | $3.58\times10^{-84}$ | $1.83\times10^{-94}$ |
| $Q_{\rm off}$ | .18933 | .20127 | $1.84\times10^{-157}$ | $3.03\times10^{-178}$ |

Under the frozen criterion (positive meta effect in both fresh replicates with Bonferroni-adjusted $p<.01$), **each component carries an overall shortness signal**. The kill condition "neither part alone carries it" therefore fails. This does not apportion causal variance between the components; it compares their fixed-$m$ rank associations.

## Width sensitivity

Meta-$\rho$ is shown as rep 1 / rep 2. Complete per-$k$ values are in `q_reversal_summary.csv` and `q_reversal_meta.csv`.

| width | total-$Q$ per-cell range | $Q$ meta | $Q_{\rm diag}$ meta | $Q_{\rm off}$ meta |
|---|---:|---:|---:|---:|
| exact $k^{3/2}$ | +.1112 to +.2286 | +.1716 / +.1808 | +.1385 / +.1467 | +.1893 / +.2013 |
| integer $\lfloor k^{3/2}\rfloor$ | +.1149 to +.2246 | +.1690 / +.1772 | +.1359 / +.1429 | +.1867 / +.1996 |
| $D/4$ | −.0955 to +.0288 | **−.0365 / −.0253** | −.0502 / −.0390 | −.0304 / −.0189 |
| $D/2$ | −.0142 to +.1528 | +.0584 / +.0421 | +.0593 / +.0452 | +.0581 / +.0412 |
| $3D/4$ | +.0078 to +.1408 | +.0842 / +.0840 | +.0811 / +.0847 | +.0866 / +.0862 |

The exact-versus-integer convention at $k^{3/2}$ does not change the main conclusion. The relative-width sweep does: a positive result at $k^{3/2}$ must not be quoted as though it held at all widths.

## Published-optimal residual placement: support failure

For each $k$, the saved published optimal representative was checked as a valid distinct-difference ruler. Its $m$ was then compared with all 3,000 random rulers pooled across the fresh replicates.

At **every** $k=8,\ldots,20$, $m_{\rm opt}>\max m_{\rm random}$. For example, at $k=20$, $m_{\rm opt}=89$, while the random sample has $9\le m\le43$; the median random diameter is 1,337 versus $D_{\rm opt}=283$. Thus the rank-$m$ regression must extrapolate for all 13 optimal points.

The mechanical out-of-support residual percentiles are 69.5–75.0, saved under an explicit diagnostic column name. **They are not a valid replication or refutation of the lead's 9th–51st percentile claim.** A valid test needs a frozen near-optimal ensemble with overlapping $m$ strata, or matched comparisons within common $m$ values.

## Verification and negative control

`verify_q_reversal.py` is separate from the generating/analysis implementation. It passed all of the following:

- 39,000/39,000 raw rulers: sorted marks, correct $D$, and exactly $k(k-1)/2$ distinct positive differences;
- 2,015 deterministic raw-width statistic checks using literal $BB^T-B^TB$ matrix multiplication;
- all 390 classical partial-Spearman coefficients recomputed independently by the product formula
  \[
  \rho_{YD\cdot m}=\frac{r_{YD}-r_{Ym}r_{Dm}}{\sqrt{(1-r_{Ym}^2)(1-r_{Dm}^2)}},
  \]
  with maximum absolute discrepancy $6.11\times10^{-16}$;
- exact $Q=Q_{\rm diag}+Q_{\rm off}$ on every raw row and at every width.

The primary generating code also passed 2,405 bitset-versus-dense metric cases and the full-window identity $Q=k^2(k^2-1)/6$.

As a label-shuffle sanity check, $D$ was permuted within each $({\rm seed},k)$ cell using a separate seed. At $k^{3/2}$, shuffled-$D$ coefficients ranged from −.0756 to +.0513 for $Q$, with mean −.00104, and had similarly centred ranges for the two components. This is an implementation control, not a conditional-null significance test.

## Limitations and next decisive tests

1. **The three owner artifacts are absent from the supplied local snapshot.** Searches of the project and its 2026-11-28 archive found the lead note but not `REVERSED_Q_v1.csv`, `REVERSED_Q_v1_replicate.csv`, or `REVERSED_Q_01.py`. Therefore this is an independent experimental replication, not a row-level replay or an audit of the lead's exact generator. First obtain those files, fix thewidth/truncation and Sidon conventions, and compare hashes and matched strata.
2. **Generator transportability remains open.** My independent sample reproduces the sign but attenuates the coefficients. Freeze at least one shorter, near-optimal generator before examining its correlations, and require common-$m$ support before making optimal-percentile statements.
3. **Relative-width reversal needs a mechanism.** The negative $D/4$ meta result and positive $k^{3/2}$ result should be tested with exact-stratum conditional permutations in additional independent families. The present correlations alone do not identify the cause.

## Provenance and credit

The reversed-$Q$ design being tested is the lead's, as requested. The separate nine-mark moving-cut benchmark is credited to Jeromie Beasley; it is not used in this experiment. All numerical claims above come from the saved fresh samples and code in this directory.

## Artifacts

- `PROTOCOL.md` — frozen sampling, estimators, widths, seeds, and split criterion.
- `q_reversal_replay.py` — independent generator, exact metrics, and analysis.
- `q_reversal_raw.csv.gz` — all 39,000 rulers with marks and exact integer metrics at five widths.
- `q_reversal_summary.csv` — all 390 per-cell estimates, intervals, support ranges, and $p$-values.
- `q_reversal_meta.csv` — all across-$k$ meta calculations.
- `q_reversal_optimal.csv` — optimal metrics, explicit random-support ranges, and out-of-support diagnostics.
- `q_reversal_shuffle.csv` — shuffled-$D$ implementation control.
- `verify_q_reversal.py`, `q_reversal_independent_verification.txt`, `q_reversal_selftest.txt` — independent verification code and results.
- `q_reversal_run.log`, `q_reversal_analyze.log` — successful execution logs.
