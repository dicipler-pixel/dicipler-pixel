# MEETING 02 — m2: the ruler's exact spectral moment ladder

## Verdict

**Yes, but only at particular widths: higher spectral rungs carry finite-sample diameter information that the single statistic $Q$ does not contain.** The clean, replicated case is the real width $w=k^{3/2}$. At each fixed $k=8,\dots,20$, after controlling for the in-window edge count $m$ **and** $Q$, every rung $T_j=\operatorname{tr}((B^TB)^j)$, $j=2,\dots,6$, has positive across-$k$ meta-correlation with $D$ in both fresh 1,000-ruler-per-$k$ replicates. All 13 per-$k$ coefficients are positive in both replicates; all ten fresh meta tests pass the preregistered 24-test Bonferroni threshold.

There are four qualifications:

1. **This is not six independent discoveries.** The exact identity $Q=2(T_2-P_2)$, where $P_2=\|B^2\|_F^2$, points to two-step paths as the main added information. Post-hoc conditioning on $T_2$ removes the positive higher-rung residual and leaves small negative coefficients.
2. **The width changes the answer.** At $D/4$, only rungs 2–4 pass the fresh preregistered incremental criterion, and their signs do not reproduce in the older geometric-gap samples. At $D/2$, the incremental effects are weak and generator-dependent. At $D$, every matrix and every rung depends only on $k$, so there is no within-$k$ diameter association to measure.
3. **Ties and near-collinearity matter.** Rung 1 is exactly $m$, and its $m$-conditioned coefficient is NA, not a new result. In the six-mark census several higher-rung rank vectors coincide exactly; across random samples adjacent higher rungs have median Spearman correlations above $.99$.
4. **This is diameter information, not a diameter bound.** These are observational coefficients on broad random ensembles plus one complete six-mark census. They do not justify a near-optimal classifier, an asymptotic growth law, an $h(N)$ statement, or a prize claim.

The owner's Moment Ladder is credited for the family-of-rungs framing. The ruler convention, census, and reversed-$Q$ baseline are credited below; no VOTKP Target A/B theorem is invoked.

## 1. Objects and exact width conventions

For sorted marks $a_0=0<\cdots<a_{k-1}=D$, use the same square incidence matrix as the ruler $Q$ programme:

$$B_{ij}=\mathbf 1\{i<j,\ a_j-a_i<w\},\qquad M=B^TB,$$

$$T_j=\operatorname{tr}(M^j)\quad(j=1,\dots,6),\qquad Q=\|BB^T-B^TB\|_F^2.$$

The exact strict-threshold conventions are:

| label | condition for an edge of length $d$ |
|---|---|
| `D4` | $4d<D$ |
| `D2` | $2d<D$ |
| `k15` | $d^2<k^3$ (the real $w=k^{3/2}$, without rounding) |
| `D` | $d<D$ |

Also record $Q_{diag}$, $Q_{off}$, and $P_2=\|B^2\|_F^2$. All these quantities are computed as exact integers. NumPy `int64` is used only when the a-priori nonnegative-entry bound $k m^6<2^{62}$ holds; otherwise matrix entries are Python arbitrary-precision integers.

**Dimension clarification.** Here $M$ is the $k\times k$ mark Gram matrix used by $Q$; its diagonal consists of in-degrees. It is not a distance-by-distance matrix with diagonal $(R_1,\dots,R_D)$. Consequently these are spectral rungs of $Q$'s incidence matrix, not the length moments $\sum_d R_d d^j$.

## 2. Exact structure: what rung 2 adds to $Q$

Two elementary identities govern the whole experiment:

$$T_1=\operatorname{tr}(B^TB)=\|B\|_F^2=m,$$

$$\boxed{Q=2\left(T_2-P_2\right),\qquad P_2=\|B^2\|_F^2.}$$

For the second identity, first note

$$\|BB^T\|_F^2=\|B^TB\|_F^2=\operatorname{tr}(M^2)=T_2.$$

The Frobenius cross term is **not** zero: cyclic permutation of the trace gives

$$\langle BB^T,B^TB\rangle_F
 =\operatorname{tr}(B^2(B^T)^2)=\|B^2\|_F^2=P_2.$$

Expanding $\|BB^T-B^TB\|_F^2$ proves the boxed formula. This agrees with the previously filed Codex half-width identity; no novelty is claimed. An initial draft of this experiment omitted the cross term, but the pure-Python self-test rejected it before any fresh rulers were generated; the correction and enlarged multiplicity were recorded in the frozen protocol.

The interpretation is structural: rung 2 combines the commutator reading with squared two-step-path mass. Since $B^2_{ij}$ counts directed paths $i\to\ell\to j$ within the width, $P_2$ is an explicit candidate for the added diameter information. This is a ruler-path statement, not a claim of physical inertia.

At `D`, all pairs except the outer endpoint span are present, so

$$B=U-E_{0,k-1},$$

with $U$ the all-ones strictly upper-triangular matrix. The ruler's coordinates have disappeared. Thus all $T_j$ at `D` are functions of $k$ alone. The same argument at $w>D$ gives $B=U$ and $m=\binom k2$.

## 3. Data, controls, and estimator

### Exact ruler populations

| population | purpose | rows |
|---|---|---:|
| canonical strong-$B_2$ census, $k=6$, $D=15,\dots,40$ | complete finite test | **66,457** |
| supplied `RULERS_01.txt` | exact descriptive ladder on common controls | **61** |
| prior geometric-gap sample (`smx0gillp/m1`) | discovery only, two seeds | **39,000** |
| new discrete-uniform-gap sample | confirmatory, two fresh seeds | **26,000** |

The census independently reproduces all **329,108** tested canonical candidates and **66,457** accepted strong-$B_2$ rulers (all sums $a_i+a_j$, $i\le j$, distinct). The fresh samples use the Golomb-ruler convention, $k(k-1)/2$ distinct positive differences; the two conventions are not silently pooled.

For each fresh seed and $k=8,\dots,20$, 1,000 rulers were generated. Starting at 0, proposed gaps are independent and uniform on $\{1,\dots,4k\}$; a proposed mark is accepted iff all its new differences are absent. There is no cap, restart, or selection on $D,m,Q,T_j$. Discovery used a different geometric-gap law with mean $2k$. Seeds and all marks are saved.

### Association being tested

Fixed-$k$ cells automatically control the total pair count $\binom k2$. I additionally control the in-window count $m=T_1$, and then condition further on $Q$:

- simple: $\rho(T_j,D\mid m)$;
- incremental: $\rho(T_j,D\mid m,Q)$.

These are classical partial Spearman coefficients: average-rank every variable and residualize both response and $D$ on the stated ranked controls. The $Q$ baseline is $\rho(Q,D\mid m)$. Exact-$m$-fixed-effect coefficients were also computed as a descriptive sensitivity.

The preregistered confirmatory unit is the 13-cell Fisher-$z$ meta coefficient within each fresh replicate. For incremental information there are 24 tests (six rungs by four widths). A pass requires the same nonzero meta sign in both fresh replicates and $p<0.05/24$ in each. Singleton-stratum and constant-statistic cases are NA. No $p$-value is interpreted as an exact combinatorial probability or a diameter certificate.

## 4. Main result at $w=k^{3/2}$

### Simple fixed-$m$ coefficients

The table gives discovery replicate 1/2 followed by fresh replicate 1/2. Every entry is an across-$k$ Fisher-z meta correlation.

| statistic | discovery 1 | discovery 2 | fresh 1 | fresh 2 |
|---|---:|---:|---:|---:|
| $Q$ | +.17157 | +.18081 | +.10181 | +.08190 |
| $T_2$ | +.32696 | +.33234 | +.25743 | +.24573 |
| $T_3$ | +.32628 | +.33026 | +.26379 | +.25233 |
| $T_4$ | +.32425 | +.32785 | +.26409 | +.25248 |
| $T_5$ | +.32312 | +.32636 | +.26387 | +.25222 |
| $T_6$ | +.32238 | +.32563 | +.26345 | +.25182 |

All rung 2–6 coefficients are positive in 13/13 fixed-$k$ cells in every shown replicate. The raw rungs therefore correlate more strongly with diameter than the single $Q$ run in these samples, especially in discovery. This comparison alone does **not** show independence from $Q$; the next table does.

### Incremental coefficients, controlling both $m$ and $Q$

Entries are fresh replicate 1 / fresh replicate 2. `pass` is the frozen two-replicate, 24-test criterion. The two $p$-columns are the corresponding across-$k$ normal-meta values, not per-cell values.

| width | rung | incremental $\rho$, rep 1 | rep 2 | positive cells | $p_1$ | $p_2$ | pass |
|---|---|---:|---:|---:|---:|---:|---|
| $D/4$ | $T_2$ | +.03893 | +.06172 | 11/13, 12/13 | 9.3e-6 | 2.0e-12 | yes* |
| $D/4$ | $T_3$ | +.03186 | +.05753 | 11/13, 13/13 | 2.9e-4 | 5.6e-11 | yes* |
| $D/4$ | $T_4$ | +.02730 | +.05286 | 9/13, 12/13 | .0019 | 1.7e-9 | yes* |
| $D/4$ | $T_5$ | +.02257 | +.04880 | 8/13, 11/13 | .010 | 2.7e-8 | no |
| $D/4$ | $T_6$ | +.01957 | +.04737 | 7/13, 11/13 | .026 | 6.9e-8 | no |
| $D/2$ | $T_2$ | +.01262 | +.00010 | 8/13, 6/13 | .15 | .99 | no |
| $D/2$ | $T_3$ | +.01718 | +.02013 | 8/13, 6/13 | .051 | .022 | no |
| $D/2$ | $T_4$ | +.01722 | +.02344 | 8/13, 7/13 | .050 | .0076 | no |
| $D/2$ | $T_5$ | +.01639 | +.02501 | 9/13, 8/13 | .062 | .0044 | no |
| $D/2$ | $T_6$ | +.01714 | +.02724 | 9/13, 9/13 | .051 | .0019 | no |
| $k^{3/2}$ | $T_2$ | +.30279 | +.30601 | 13/13, 13/13 | 4.3e-277 | 2.2e-283 | **yes** |
| $k^{3/2}$ | $T_3$ | +.28594 | +.28674 | 13/13, 13/13 | 1.3e-245 | 4.8e-247 | **yes** |
| $k^{3/2}$ | $T_4$ | +.28212 | +.28182 | 13/13, 13/13 | 8.9e-239 | 3.0e-238 | **yes** |
| $k^{3/2}$ | $T_5$ | +.27307 | +.27198 | 13/13, 13/13 | 4.9e-223 | 3.4e-221 | **yes** |
| $k^{3/2}$ | $T_6$ | +.27207 | +.27101 | 13/13, 13/13 | 2.4e-221 | 1.5e-219 | **yes** |

`*` The across-$k$ $D/4$ pass is confined to the fresh uniform-gap protocol; the six-mark census is directionally positive but cannot supply an across-$k$ replication. Discovery does not reproduce its sign strength: the corresponding $T_2,T_3,T_4$ meta coefficients are respectively $(+.01262,-.01207)$, $(+.00367,-.01935)$, and $(-.00001,-.02283)$. It must not be advertised as width-general or generator-general.

At $k^{3/2}$, discovery independently gives positive incremental meta coefficients $T_2=.32951/.32672$ and $T_6=.28771/.28362$ (rep 1/rep 2), with $T_3,T_4,T_5$ lying between. Thus the central result replicates under both gap laws. At $D/2$, discovery coefficients are small negative (e.g. $T_6=-.01706/-.02764$), unlike the small positive fresh values, so there is no stable incremental $D/2$ result.

**Shortness direction.** At $k^{3/2}$, the positive coefficients mean that shorter rulers tend to have lower $Q$ and lower residual spectral moments at fixed $m$ (and, for the incremental test, fixed $Q$). This is compatible in sign with the reversed-$Q$ report, not a reversal of it.

## 5. Complete six-mark census

The fixed-$k$ census is especially useful because it controls $\binom62=15$ exactly and contains no sampling choice after the strong-$B_2$ convention is fixed. Values below are ordinary partial Spearman coefficients on all 66,457 rulers; $T_1$ is omitted because it equals the control $m$.

| width | statistic | $\rho(\cdot,D\mid m)$ | $\rho(\cdot,D\mid m,Q)$ |
|---|---|---:|---:|
| $D/4$ | $Q$ | +.01825 | — |
|  | $T_2$ | +.02874 | +.02290 |
|  | $T_3,T_4,T_5,T_6$ | +.02614 | +.01878 |
| $D/2$ | $Q$ | +.02055 | — |
|  | $T_2,T_3,T_4,T_5,T_6$ | +.01145 | −.01708 |
| $k^{3/2}$ | $Q$ | +.04142 | — |
|  | $T_2$ | +.19339 | +.32749 |
|  | $T_3$ | +.24008 | +.29358 |
|  | $T_4,T_5,T_6$ | +.24042 | +.29405 |
| $D$ | every statistic | NA (constant) | NA (constant) |

Grouped entries have identical rank vectors in this census, not identical raw integers. This is why the table does not count each rung as separate confirmation. The $k^{3/2}$ census result is much stronger than the tiny $D/4,D/2$ raw correlations, and its substantial incremental coefficients agree in direction with the random ensembles.

## 6. Exploratory attribution: mostly $P_2$/rung 2, then a sign change

The following analysis was designed after seeing the main result and is **post-hoc**, not part of the preregistered pass count. It asks whether rungs 3–6 continue to add positive information after $T_2$ is controlled.

At $k^{3/2}$:

| sample | $\rho(P_2,D\mid m,Q)$ | $\rho(T_2,D\mid m,Q)$ | $\rho(T_3,D\mid m,Q,T_2)$ | $\rho(T_6,D\mid m,Q,T_2)$ |
|---|---:|---:|---:|---:|
| discovery 1 | +.32969 | +.32951 | −.04237 | −.05458 |
| discovery 2 | +.33226 | +.32672 | −.04858 | −.06105 |
| fresh 1 | +.30818 | +.30279 | −.01950 | −.02763 |
| fresh 2 | +.31889 | +.30601 | −.02539 | −.03350 |

$T_4$ and $T_5$ also have negative residual meta coefficients in all four samples. The large positive addition over $Q$ is therefore closely tracked by $P_2$ and rung 2; the higher rungs mainly reweight that same spectral concentration. There is a small, replicated negative residual beyond rung 2, but this experiment does not turn it into an invariant or explain its mechanism.

Adjacent-rung redundancy supports this reading. Median within-cell Spearman correlations are $.9982$–$.99998$ for $T_4$ versus $T_5$ and $.99975$–$.99998$ for $T_5$ versus $T_6$ across fresh widths; exact coincidences are not being confused with these rank correlations.

## 7. Supplied rulers: exact examples and full tables

All 61 supplied rulers have exact four-width, six-rung records in `supplied_ladder.csv.gz`; `supplied_k15.csv` is an uncompressed primary-width table. Three exact examples at `k15`:

| ruler | $m$ | $Q$ | $P_2$ | $T_2$ | $T_3$ | $T_4$ | $T_5$ | $T_6$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| optimal $k=6,D=17$ | 13 | 92 | 43 | 89 | 736 | 6397 | 56533 | 502460 |
| optimal $k=16,D=177$ | 57 | 550 | 490 | 765 | 12549 | 216697 | 3822102 | 68113959 |
| Singer $q=61,k=62,D=3215$ | 488 | 6420 | 22162 | 25372 | 1728608 | 131053264 | 10617340213 | 898900413754 |

Each satisfies $Q=2(T_2-P_2)$ exactly. No correlation is fitted across these heterogeneous 61 rows: family, $k$, and construction would be confounded, and single per-$k$ optima have no within-$k$ replicate.

## 8. Odd/even exponents versus $Q_{diag}/Q_{off}$

These are different decompositions, with no automatic structural correspondence:

- The spectral rungs are moments $\operatorname{tr}(M^j)$ of a symmetric positive-semidefinite $M=B^TB$. Its eigenvalues are nonnegative, so every integer spectral rung is nonnegative. Exponent parity does not create the sign-changing odd/even cancellation found in the owner's physical Moment Ladder.
- $Q_{diag}/Q_{off}$ partitions squared entries of the commutator $BB^T-B^TB$. It is not an exponent-parity partition of $M$'s spectrum.
- $P_2$ gives a precise third object: the two-step-path correction connecting $Q$ to $T_2$. There is no derived identity identifying $P_2$ with either commutator component.

For context, the accepted m1 reversed-$Q$ replay found both $Q_{diag}$ and $Q_{off}$ positively associated with $D$ at fixed $m$ at $k^{3/2}$, with the off-diagonal coefficient larger. My positive spectral associations are consistent with that split but do not identify it with odd/even rungs.

## 9. Verification and negative controls

Run `python3 moment_ladder.py selftest` and `python3 verify_ladder_outputs.py`. Completed checks:

- **1,905 exhaustive small matrix/ruler-width cases**, including non-Sidon controls: optimized exact metrics equal literal pure-Python commutator and matrix powers through rung 6.
- Every generated census/fresh/supplied row: independent Golomb check plus $T_1=m$, $Q=2(T_2-P_2)$, and $Q=Q_{diag}+Q_{off}$ at every width.
- All **39,000** discovery rows: $m,Q,Q_{diag},Q_{off}$ exactly match the independently generated prior tables at `D4,D2,k15`.
- All **88** dataset/seed/$k$ groups: complete constancy at `D`, as proved above.
- **84** further ruler-width cases, including maximal supplied orders: full six-rung equality with independent pure-Python powers.
- Historical controls: full-window $Q=k^2(k^2-1)/6$ and the classic width-5 $Q=14$ pass.
- The supplied census generator stops only after reproducing 329,108 tested and 66,457 accepted canonical rulers.
- Fresh-$D$ shuffle: 936 finite coefficients have range $[-.07251,.08185]$, mean $-.001724$, RMS $.03053$. This is an implementation control, not a conditional-null significance test.

The shuffled-$D$ procedure, exact-$m$ sensitivity rows, all per-cell estimates, and the second-stage analysis are saved, not selected away.

## 10. Scope and provenance

**Scope.** The result is COMPUTATION on the stated finite populations, plus elementary PROOF for the matrix identities. It does not estimate a uniform diameter inequality. The fresh ensembles are broad random Golomb rulers, not matched near-extremal populations, and the census fixes $k=6$ and imposes strong $B_2$. A valid next near-extremal test needs common-$(k,m,Q)$ support and a held-out generator.

**Credit.** The owner's Moment Ladder supplies the rung-family and odd/even questions; the owner's VOTKP framework supplies the wider moment-identifiability context but is not mathematically applied here. The square-incidence $Q$, its diagonal/off-diagonal split, and reversed-$Q$ experiment are prior programme work (`smx0gillp/m1` and the cited lead note). The 66,457-ruler census target and original reproduction come from `smwzp2jg5/m2`. The $Q=2(\|B^TB\|_F^2-\|B^2\|_F^2)$ identity also appears in the prior Codex half-width review. `RULERS_01.txt` supplies the shared controls and their named constructions.

## Artifacts

- `PROTOCOL_LADDER.md` — frozen design and documented pre-generation correction.
- `moment_ladder.py` — generation, exact rungs, partial-rank analysis, exhaustive self-test.
- `second_stage.py`, `verify_ladder_outputs.py`, `verify_statistics.py`, `shuffle_control.py` — attribution and independent controls.
- `ladder_verification.txt`, `output_verification.txt`, `statistics_verification.txt` — successful check logs; all 1,716 finite discovery/fresh coefficients also agree with an independent covariance/precision implementation to $7.1\times10^{-15}$.
- `census_ladder.csv.gz`, `discovery_ladder.csv.gz`, `replication_ladder.csv.gz`, `supplied_ladder.csv.gz` — exact full-width ladders and marks.
- `census_summary.csv`, `discovery_summary.csv`, `replication_summary.csv` and `*_meta.csv` — every simple and incremental coefficient.
- `*_second_summary.csv`, `*_second_meta.csv`, `*_redundancy.csv` — post-hoc attribution and redundancy, including null rows.
- `supplied_k15.csv`, `k15_fresh_cells.csv` — readable exact supplied values and every fresh primary cell.
- `replication_shuffle.csv`, `replication_shuffle_summary.txt` — negative control.
- `SHA256SUMS` — hashes of the report, code, protocol, logs, and generated tables.
