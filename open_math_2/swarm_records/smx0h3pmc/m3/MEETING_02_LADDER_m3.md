# Meeting 02 — Negative rungs of the ruler Moment Ladder (m3)

## Verdict

**Negative moments contain diameter information that fixed-width $Q$ does not, but the tested signal is not a new diameter law.** On the exhaustive six-mark census, $S_{-1}$ and $S_{-2}$ have nonzero diameter associations after controlling for the short-pair count and $Q$ (and also after controlling for $Q_{\rm diag},Q_{\rm off}$). Every sign replicated on a separate exhaustive set of 249,499 rulers with $41\le D\le50$, although the effects were smaller there. An exact remote-endpoint family makes the information gap explicit: $B(w),m,Q,Q_{\rm diag},Q_{\rm off}$ are frozen while diameter changes and every $S_{-r}$ changes strictly.

The negative ladder is nevertheless short-distance dominated. The partial correlations nearly saturate from $r=3$ through $r=6$, and

$$\lim_{r\to\infty}S_{-r}^{-1/r}=d_{\min},$$

not $D$. The simple counting bounds obtained from these moments are valid but weak. In a post-hoc exact check, the $r=6$ bound is just $B_6=15+d_{\min}$ on every one of the 315,956 tested census and fresh rulers. There is no evidence here for an $h(N)$ or prize claim.

The Moment Ladder and VOTKP framework are the owner's prior work. This note only tests the proposed ruler analogue.

## Definitions, populations, and exactness

For a Sidon ruler $A=(a_0,\dots,a_{k-1})$, write

$$S_{-r}=\sum_{d\ge1}R_d d^{-r},\qquad R_d\in\{0,1\},\qquad K=S_0=\binom{k}{2}.$$

The matrix convention is $B_{ij}=1$ exactly when $i<j$ and $a_j-a_i<w$, and $Q=\lVert BB^T-B^TB\rVert_F^2$. I used $w=14=\lfloor6^{3/2}\rfloor$ for both six-mark populations.

* **Discovery:** all 66,457 reflection-normalized six-mark Sidon rulers with $15\le D\le40$. Raw marks came from the supplied `smx0gillp/m4/q_census_66457.csv` (SHA-256 `51b5ebd96087fa43296fc6ab6659d5e4ffe6bf674040f279906f857adbc830c9`). I recomputed every $D,m,T,Q,Q_{\rm diag},Q_{\rm off},X$ column from the marks and matched every supplied value.
* **Fresh replication:** all 249,499 reflection-normalized six-mark Sidon rulers with $41\le D\le50$, enumerated from scratch after freezing the protocol. The counts by $D=41,\dots,50$ are respectively 13,704; 14,495; 18,027; 19,043; 23,536; 24,188; 29,689; 31,271; 37,282; 38,264. There were 731,536 reflection-normalized candidates.
* **Seeds:** all 61 rows of `RULERS_01.txt`, with exact rational $S_{-1},S_{-2}$ in `seed_exact_moments.csv`.

For $D\le60$, put $\Lambda_r=\operatorname{lcm}(d^r:1\le d\le60)$. Every calculation of a six-mark moment began with the exact integer $Z_r=\Lambda_rS_{-r}$; binary64 was used only afterward for numerical correlations. Literal dense-matrix and `Fraction` controls were run periodically. An independent C++ enumerator matched every per-$D$ count in both censuses, including the empty $D=15,16$ cells, and an independent SciPy replay reproduced all 100 saved correlation checks with maximum absolute difference $0$.

The full count is fixed at $K=15$ throughout the six-mark analysis. It therefore cannot explain any within-census diameter association. The separate $m=\sum B_{ij}$ is the number of pairs with distance $<14$.

## Correlations and controls

Spearman coefficients use average ranks for ties. Partial coefficients residualize both ranks by least squares on the indicated covariates, with an intercept. These are descriptive finite-population statistics; no random-sample $p$-values are attached.

Below $S^*_{-r}=S_{-r}-D^{-r}$ removes the single explicit diameter summand. It is a sensitivity diagnostic, not a legitimate diameter predictor, and the other distances can still depend on the endpoint. Exact values before rounding are in `negative_moment_results.json`.

| $r$ | $\rho(D,S_{-r})$ census / fresh | $\rho(D,S_{-r}\mid m,Q)$ census / fresh | $\rho(D,S^*_{-r}\mid m,Q)$ census / fresh |
|---:|---:|---:|---:|
| 1 | -0.336322 / -0.167451 | **-0.269718 / -0.134585** | -0.264595 / -0.131610 |
| 2 | -0.251498 / -0.113895 | **-0.222823 / -0.096782** | -0.222210 / -0.096505 |
| 3 | -0.234417 / -0.104211 | -0.215743 / -0.091464 | -0.215643 / -0.091428 |
| 4 | -0.230352 / -0.101835 | -0.214614 / -0.090306 | -0.214594 / -0.090299 |
| 5 | -0.229284 / -0.101180 | -0.214386 / -0.089989 | -0.214381 / -0.089987 |
| 6 | -0.228993 / -0.100973 | -0.214338 / -0.089877 | -0.214337 / -0.089876 |

For reference, $\rho(D,Q)$ is $-0.244587$ on the discovery census and $-0.109823$ on fresh rulers, while $\rho(D,Q\mid m)$ is $+0.075113$ and $+0.068612$, respectively. The negative-moment associations stay negative after the stated controls. Splitting the matrix control gives $\rho(D,S_{-1}\mid m,Q_{\rm diag},Q_{\rm off})=-0.278713$ (census) and $-0.143022$ (fresh), and the corresponding $S_{-2}$ values are $-0.232568$ and $-0.103676$.

A second direct check groups rulers with exactly the same $(D,m,Q)$. On discovery, 350 of 364 nonempty cells have within-cell variation in each of $S_{-1}$ and $S_{-2}$, containing 66,442 of the 66,457 rulers. On fresh rulers, 218 of 219 cells vary, containing 249,498 of 249,499 rulers. Thus these moments are not functions of $(D,m,Q)$. The partial correlations, rather than this cell count alone, are the evidence for residual diameter association.

**Interpretation.** Larger negative moments track shorter diameter in these ensembles, and $S_{-1}$ has the largest tested residual association. The fresh effect sizes are about half the discovery values, so no stable coefficient, monotone law, or transfer to near-extremal classification follows. The nearly flat $r=3,\dots,6$ rows are a warning against treating the negative rungs as six independent measurements.

## Exact mechanism: diameter changes while fixed-width $Q$ is frozen

Fix a prefix $a_0<\cdots<a_{k-2}$ and append one endpoint $t$. Once $t-a_{k-2}\ge w$, none of the new pairs is an edge of $B(w)$. Consequently $B(w),m,Q,Q_{\rm diag},Q_{\rm off}$ are independent of $t$. On the other hand,

$$S_{-r}(t)=C_r+\sum_{i=0}^{k-2}(t-a_i)^{-r},\qquad
C_r=\sum_{0\le i<j\le k-2}(a_j-a_i)^{-r},$$

so, viewed along real $t$,

$$\frac{dS_{-r}}{dt}=-r\sum_{i=0}^{k-2}(t-a_i)^{-r-1}<0.$$

All but finitely many integer $t$ give a Sidon ruler: a collision involving a new distance requires $t-a_i=\delta$ for one of the finitely many old distances $\delta$, and two new distances cannot equal one another. Since $a_0=0$, $D=t$, and $S_{-r}$ is strictly diameter-sensitive along this family while fixed-width $Q$ is constant.

The first three valid examples for prefix $(0,1,4,10,12)$ at $w=14$ are:

| appended endpoint $t=D$ | $m$ | $Q$ | $Q_{\rm diag}$ | $Q_{\rm off}$ | $S_{-1}$ (decimal shown) | $S_{-2}$ (decimal shown) |
|---:|---:|---:|---:|---:|---:|---:|
| 26 | 10 | 100 | 40 | 60 | 3.018198190698 | 1.518722171615 |
| 27 | 10 | 100 | 40 | 60 | 3.004820567800 | 1.517214518434 |
| 28 | 10 | 100 | 40 | 60 | 2.992827080327 | 1.515944508336 |

The corresponding exact $S_{-1}$ values are $10876379/3603600$, $36289843/12077208$, and $497767/166320$; exact $S_{-2}$ fractions are preserved in the results JSON. This proves an information gap for absolute fixed-width $Q$. It does **not** compare like with like at full width: the full distance multiset already contains $D$ as its largest element.

## What diameter bound do negative moments give?

There is one immediate exact certificate beyond the unweighted count. Since a six-mark Sidon ruler has 15 distinct distances in $[1,D]$,

$$S_{-r}\ge \underline L_r(D):=\sum_{j=0}^{14}(D-j)^{-r}.$$

The right side is strictly decreasing in $D$. Hence, for an observed $S_{-r}$, define

$$B_r=\min\{b\ge15:\underline L_r(b)\le S_{-r}\}.$$

Every integer $b<B_r$ is impossible, so $D\ge B_r$. All threshold decisions in the computation used exact integer cross-products.

| rung | census mean $B_r$ / mean $D-B_r$ / max $B_r$ | fresh mean $B_r$ / mean $D-B_r$ / max $B_r$ |
|---|---:|---:|
| $S_{-1}$ | 17.519584 / 18.427494 / 23 | 18.996236 / 27.464407 / 26 |
| $S_{-2}$ | 16.681388 / 19.265691 / 21 | 17.370174 / 29.090469 / 24 |
| $S_{-6}$ | 16.622327 / 19.324751 / 21 | 17.034746 / 29.425897 / 23 |

Each tested row has $B_r>15$, so the certificate technically improves $D\ge K=15$ on every row. The large mean gaps show that this is not a tight diameter instrument, and the finite improvement must not be promoted to an asymptotic claim.

The deep-rung limitation is structural. If $d_{\min}$ is the shortest realized distance, then

$$S_{-r}=d_{\min}^{-r}\left(R_{d_{\min}}+\sum_{d>d_{\min}}R_d(d_{\min}/d)^r\right),$$

where the bracket tends to $R_{d_{\min}}>0$. Therefore $S_{-r}^{-1/r}\to d_{\min}$. Moreover, a post-hoc exact audit found $B_6=15+d_{\min}$ for every census and fresh row (`posthoc_shortest_audit.json`). The lowest tested rungs carry additional information, but sufficiently deep negative rungs become shortest-gap readouts.

There is also a scale constraint: for integer dilation $tA$,

$$S_{-r}(tA)=t^{-r}S_{-r}(A),\qquad D(tA)=tD(A),$$

so $D^rS_{-r}$ is dilation-invariant. Raw correlations therefore are not dimensionless universal laws.

## Seeds

The 61 exact seed rows are in `seed_exact_moments.csv`, including $Q,Q_{\rm diag},Q_{\rm off}$ recomputed at each row's own $\lfloor k^{3/2}\rfloor$ width and the normalized exact quantities $DS_{-1}$ and $D^2S_{-2}$. Rounded values for the supplied optimal Golomb rows illustrate why cross-$k$ raw comparisons are inappropriate:

| seed | $D$ | $S_{-1}$ | $S_{-2}$ |
|---|---:|---:|---:|
| optimal $k=4$ | 6 | 2.450000000 | 1.491388889 |
| optimal $k=6$ | 17 | 3.301457285 | 1.578260256 |
| optimal $k=8$ | 34 | 3.854061990 | 1.603768135 |
| optimal $k=10$ | 55 | 4.358133489 | 1.621289981 |
| optimal $k=12$ | 85 | 4.733450341 | 1.628612268 |
| optimal $k=14$ | 127 | 5.036291089 | 1.632619380 |
| optimal $k=16$ | 177 | 5.152872902 | 1.630497815 |

Here raw $S_{-1}$ reflects both the growing number of distances and their geometry, while $S_{-2}$ is already dominated by short distances. No seed-only correlation was selected or reported; the fixed-$K$ census is the appropriate controlled test.

## Replay artifacts

* `NEGATIVE_MOMENT_PROTOCOL.md` — frozen before correlations.
* `negative_moments.py` — exact calculation, fresh enumeration, controls, and all saved outputs.
* `negative_moment_results.json` — unrounded numerical summaries and exact mechanism rows.
* `census_15_40_exact_rows.csv.gz`, `fresh_41_50_exact_rows.csv.gz` — raw marks and all six integer-scaled moment numerators.
* `seed_exact_moments.csv` — all 61 exact seed records.
* `verify_fresh_census.cpp`, `verify_census_15_40.out`, `verify_fresh_census.out`, `census_independent_audit.log` — independent complete-census checks.
* `replay_correlations.py`, `correlation_independent_replay.json` — independent 100-check numerical replay.
* `posthoc_shortest_audit.py`, `posthoc_shortest_audit.json` — explicitly post-hoc shortest-gap certificate check.

From this directory, the main replay is `python3 negative_moments.py` (about 344 seconds here), followed by `python3 replay_correlations.py` and `python3 posthoc_shortest_audit.py`. The C++ verifier accepts the diameter endpoints, for example `./verify_fresh_census 41 50`.
