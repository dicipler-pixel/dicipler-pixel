# MEETING 02 — SONG, m2: the signed $C$ matrix

## Outcome

The second book is worth keeping, but on these rulers it does **not** reveal a new, transportable sign law for shortness.

* On all 66,457 six-mark census rulers, the complete reflection-canonical sign pattern has a real but small association with $D$ after fixing $(m,Q)$. Two-fold held-out MSE falls from $6.545967$ to $6.501113$: a gain of $0.044854$ ($0.685\%$). After also fixing the existing location statistic $T$, the gain is $0.007582$ ($0.116\%$).
* The exhaustive-census permutation test is decisive for that finite population ($p=0.005$, the smallest value available from 199 permutations). However, the complete-pattern predictor does **not** transport to the independent $k=8,\ldots,20$ sample: no $k$ improves held-out MSE in both replicates. Sparse patterns make the in-sample $R^2$ look large, often near one, under both the data and the null.
* A low-dimensional effect does replicate: $\operatorname{diag\_nz}=\#\{i:C_{ii}\ne0\}$ has negative fixed-$(m,Q)$ rank association with $D$ in all 26 random cells. This is primarily **zero/nonzero support**, not a preferred plus/minus direction. Adding $T$ weakens it and removes its universal sign.
* The key ablation kills a broad sign interpretation. In the census, signed patterns and zero-support patterns are one-to-one. Across the 105,457 census/random rulers, no observed canonical $|C|$ pattern has two different sign codes. Thus the census full-pattern gain is entirely support information, and no additional sign code is observed after recording the full unsigned matrix pattern.
* Exact witnesses rule out identifiability: one census class with the same $(m,Q,T,\mathrm{sign\ pattern})$ contains $D=23,\ldots,39$; an isolated-endpoint construction changes $D=248$ to $1248$ while leaving **all of $B$ and $C$** unchanged.

This is a finite empirical result, not a diameter inequality or an asymptotic claim.

## 1. Exact object and what its signs mean

For $a_0=0<\cdots<a_{k-1}=D$, the primary window is the exact real $w=k^{3/2}$:

$$B_{ij}=\mathbf 1\{i<j,\ (a_j-a_i)^2<k^3\},\qquad C=BB^T-B^TB.$$

No floating threshold is used. This includes a length exactly equal to $\lfloor k^{3/2}\rfloor$ when its square is below $k^3$; it is not the legacy strict $d<\lfloor k^{3/2}\rfloor$ convention. I record $m=\sum B_{ij}$, $T=\sum_{i<j}(j-i)B_{ij}$, $Q=\|C\|_F^2$, and its diagonal/off-diagonal split.

For $i<j$, the neighbour formula simplifies to

$$C_{ij}=\#\{h>j:(a_h-a_i)^2<k^3\}
          -\#\{h<i:(a_j-a_h)^2<k^3\}.$$

So a positive entry means more shared successors of the pair than shared predecessors; a negative entry means the reverse. The diagonal is $C_{ii}=\operatorname{outdeg}(i)-\operatorname{indeg}(i)$.

Two exact signed identities are useful checks:

$$\sum_{i<j}C_{ij}=0,\qquad
\sum_i(2i-k+1)C_{ii}=-2T.$$

The first balances positive and negative off-diagonal mass. The second shows that a linear diagonal-sign/degree moment is not independent of the existing location book.

### Reflection is the first obstruction to a directional reading

Writing $\rho$ for ruler reflection and $P$ for index reversal,

$$B^\rho=PB^TP,\qquad \boxed{C^\rho=-PCP},\qquad Q^\rho=Q.$$

Every entry flips sign under reflection. There is no reflection-invariant sense in which “more positive entries” alone points to shorter rulers. I therefore compare the row-major sign matrix with its $-PCP$ transform and use the lexicographically smaller code. Counts such as $\#\{C_{ii}\ne0\}$, $|\#\text{positive}-\#\text{negative}|$, and absolute signed-index moments are reflection invariant.

For example, the optimal six-mark ruler $(0,1,4,10,12,17)$ has exact $C$

```text
 4  3  2  1  0  0
 3  2  1  0 -1  0
 2  1  1  0 -1  0
 1  0  0 -1 -2 -1
 0 -1 -1 -2 -3 -2
 0  0  0 -1 -2 -3
```

with $(m,T,Q,Q_{\rm diag},Q_{\rm off})=(13,26,92,40,52)$. Three of the four census representatives at $D=17$ have this same matrix; the fourth has $Q=52$. The named-seed CSV records every sign code rather than reducing all rulers to this example.

## 2. Populations and preregistered comparison

The protocol was fixed before computing signs (`PREREGISTRATION.md`). Inputs are:

1. all 66,457 reflection representatives of six-mark Sidon rulers, $D=17,\ldots,40$;
2. the existing independent Q replay: two seeds, 1,500 rulers per cell for each $k=8,\ldots,20$, 39,000 total, preserved with marks;
3. all 61 named optima/construction cuts in `RULERS_01.txt`, used descriptively.

Every random row reproduced the prior exact $Q,Q_{\rm diag},Q_{\rm off},m$ at the real window. On genuine Sidon rulers every used span has $R_d=1$, so the overload $R_d-1$ and collision statistic $C_2$ vanish identically. The zero/one **support** of $R_d$ still records the distance set; I have not conditioned on that richer vector. My incremental comparisons are specifically beyond the stated $m,Q,T$ baselines, not a claim to exhaust all repetition-profile information.

For baseline $b$, the complete-pattern statistic is the fraction of within-$b$ diameter sum of squares explained by pattern means. I used 199 within-baseline permutations of $D$, plus two-fold exact-rational target means. The sign predictor is used only with at least five training rows in its $(b,\mathrm{pattern})$ cell, otherwise it falls back to the baseline mean.

## 3. Complete sign pattern: census signal, no transportable predictor

| population / baseline | observed $R^2$ | permutation mean | excess over null | perm. $p$ | held-out MSE, baseline $\to$ sign | MSE gain |
|---|---:|---:|---:|---:|---:|---:|
| census / $m$ | .341790 | .000562 | .341228 | .005 | 9.869105 $\to$ 6.501113 | 3.367992 |
| census / $(m,Q)$ | .00704966 | .00004266 | .00700700 | .005 | 6.545967 $\to$ 6.501113 | .0448543 |
| census / $(m,Q,T)$ | .00132779 | .00003595 | .00129184 | .005 | 6.508695 $\to$ 6.501113 | .00758225 |
| 26 random cells / $(m,Q)$ | .212202 to 1 | .187702 to 1 | −.010170 to +.055371 | 6/26 at $\le.05$ | see below | 2 positive, 4 negative, 20 zero |
| 26 random cells / $(m,Q,T)$ | .180902 to 1 | .174484 to 1 | −.014707 to +.028359 | 0/26 at $\le.05$ | see below | 2 positive, 4 negative, 20 zero |

The primary random-cell held-out gains range from $-24.7508$ to $+3.49865$. There is no $k$ with a positive gain in both replicates. At $k\ge11$, no repeated pattern reaches the five-row training threshold, so the sign model always falls back and its gain is exactly zero: these cells are **uninformative about the full pattern**, not proofs that it has none. At $k=8,9,10$, where it is used, occasional in-sample associations do not become reliable held-out gains. At large $k$, many singleton baseline-pattern groups force $R^2=1$ even under permutation; quoting the raw $R^2$ without its null would be misleading.

The census pattern model happens to produce the same sign-model MSE for all three baselines because its 48 repeated sign codes almost completely subsume the baseline strata. Its incremental value beyond $Q$ is nevertheless small, and the next section identifies what the codes carry.

## 4. Which signed summaries replicate?

These scalar tests were secondary after the complete-pattern analysis; their permutation $p$-values are nominal, not adjusted over seven explored features. Each coefficient is a fixed-stratum Spearman correlation with $D$.

| reflection-invariant feature | census $(m,Q)$ | 26 random cells, $(m,Q)$ | random cells after adding $T$ |
|---|---:|---|---|
| off-diagonal nonzero support | $\rho=-.02608$ | range −.0321 to +.1079; 10/13 $k$ positive in both replicates | range −.0743 to +.1622; mixed |
| off-diagonal sign-count imbalance | constant within strata | range −.0150 to +.1867; 12/13 positive in both; 21/26 nominal $p\le.05$ | median −.0178; only 3/26 nominal $p\le.05$ |
| **diagonal nonzero support** | $\rho=-.02262$ | **range −.2056 to −.0177, negative 26/26; 18/26 nominal $p\le.05$** | median −.0366, range −.1976 to +.1107; negative in both replicates at 10/13 $k$; 5/26 nominal $p\le.05$ |
| diagonal sign imbalance | $\rho=-.09382$ | range −.0885 to +.0674; mixed | mixed |
| absolute off-diagonal index moment | constant within strata | 12/13 positive in both; 24/26 nominal $p\le.05$ | 2/13 positive versus 6/13 negative in both; only 3/26 nominal $p\le.05$ |
| absolute physical-distance sign moment | $\rho=+.01118$ | only 1/26 nominal $p\le.05$ | mixed |

Here off-diagonal imbalance is $|\#\{i<j:C_{ij}>0\}-\#\{i<j:C_{ij}<0\}|$, and the index moment is $|\sum_{i<j}(j-i)\operatorname{sgn}C_{ij}|$. Its disappearance after conditioning on $T$ is exactly the kind of accommodation the two-books analogy warns about: what looked like a new signed effect is largely an existing index-location effect. The diagonal-support effect is the one summary that retains some residual association, but it is weaker and not uniformly signed after controlling $T$.

## 5. Unsigned ablation: stop calling the census effect “sign”

I recomputed canonical zero-support and absolute-entry patterns from exact $C$ matrices.

| population | sign codes | zero-support codes | $|C|$ codes | zero codes with $>1$ sign code | $|C|$ codes with $>1$ sign code |
|---|---:|---:|---:|---:|---:|
| census, 66,457 | 48 | 48 | 49 | 0 | 0 |
| random, 39,000 | 31,717 | 31,510 | 32,085 | 206 (maximum 3 signs) | 0 |

Thus the census sign code adds exactly nothing once its zero locations are known. In the random data, signs can vary within a zero-support code, but no variation is observed after fixing all unsigned entry magnitudes and locations. These are finite-sample ablations, not a theorem for every ruler. They do show why the replicable diagonal **support** summary must not be presented as evidence for a new plus/minus invariant.

## 6. Counterexamples and near-extremal scope

Within the census there are 49 $(m,Q,T,\mathrm{sign\ pattern})$ groups with varying diameter, with maximum spread 16. The largest-spread witness has $(m,Q,T)=(8,36,12)$, 3,450 rows, and every integer $D=23,\ldots,39$. Its endpoints include

$$A=(0,1,3,7,18,23),\qquad B=(0,1,3,12,25,39).$$

They share the full canonical sign code as well as $(m,Q,T)$. Association is therefore not reconstruction.

For an exact diameter fence, take the six-mark rulers

$$(0,1,4,10,12,248),\qquad(0,1,4,10,12,1248).$$

Both are Sidon, the final mark is outside every short pair, and their entire matrices $B$ and $C$ are identical: $(m,Q)=(10,100)$. The same construction was checked at $k=5,\ldots,11$ with a $1000$ diameter increase. No signed-$C$ statistic at a fixed absolute window can separate these pairs. This inherits the known fixed-window translation fence; it is not claimed as a new general fence.

The 61 named rulers are fully tabulated, including optimal $k=4,\ldots,16$. They do not form a common-$m$ ensemble near the random sample. The preserved Q-replay support table has $m_{\rm opt}>\max m_{\rm random}$ at every $k=8,\ldots,20$. Consequently I make **no** statement that either the census association or the scalar correlations holds for near-optimal rulers. Generating such a matched ensemble is the unresolved test.

## 7. Status and artifact map

**What survives:** exact sign/reflection anatomy; a small finite-census association beyond $Q$; a replicable diagonal-support correlation at fixed $(m,Q)$; clear warnings about sparsity, reflection, and unsigned ablations.

**What does not survive:** a universal preferred sign, a transportable complete-pattern predictor, evidence that sign positions predict the near-extremal deficit, or any improvement to a certified ruler bound. The findings do not estimate $h(N)$ and make no prize or priority claim.

### Verification

`verify_signed_c.py` independently rebuilt literal dense matrices for all 105,518 stored rows (66,457 census + 39,000 random + 61 named), checked 168 reflected matrices, matched all source marks and all 39,000 prior Q values, replayed the unsigned ablation counts, and reproduced all 81 observed $R^2$ rows, all 81 cross-fit rows, and all 378 scalar coefficients. Maximum absolute replay discrepancies were $1.04\times10^{-14}$ for $R^2$, $8.73\times10^{-11}$ for MSE, $1.20\times10^{-12}$ for MAE, and zero for the saved scalar coefficients. The permutation implementations and successful run logs are preserved; the independent audit replays observed scalar coefficients rather than repeating every random permutation.

Artifacts in this directory:

* `PREREGISTRATION.md`; `signed_c_analysis.py`; `signed_c_secondary.py`; `signed_c_pattern_ablation.py`.
* `signed_c_census_66457_realw.csv.gz`; `signed_c_random_39000_realw.csv.gz`; `signed_c_named_seeds_61_realw.csv` — exact per-ruler entries and complete sign codes.
* `signed_c_permutation.csv`; `signed_c_scalar_permutation.csv`; `signed_c_crossfit.csv`; `signed_c_scalar_associations.csv`.
* `signed_c_pattern_ablation.json`; `signed_c_summary.json` — unsigned counts, all diameter witnesses and all seven translation fences.
* `signed_c_run.log`; `signed_c_secondary.log`; `signed_c_pattern_ablation.log` successful execution logs.
* `verify_signed_c.py`; `signed_c_verification.json`; `signed_c_verification.log` — independent literal-matrix and numerical replay checks (see final verification log for scope).
* `SHA256SUMS` for result integrity.
