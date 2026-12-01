# MEETING 02 — m1, Front 4: read the ruler Moment Ladder as a vector

## Verdict

**The ladder and fixed-width $Q$ are complementary, not nested.** There are exact six-mark rulers for which $Q$, $Q_{\rm diag}$ and $Q_{\rm off}$ are frozen while the diameter and every nonzero distance moment change. Conversely, all 31 homometric census families have identical distance-moment ladders at **every** rung, while complete $Q(w)$ profiles distinguish the two arrangements in every family.

**The vector helps held-out diameter regression in these finite samples, but it does not beat the best single rung in the near-extremal AUC task.** In the frozen log-ladder model, relative out-of-sample $R^2$ rises from $0.8667$ to $0.9851$ on the six-mark census and from $0.8999$ to $0.9487$ (then $0.8994$ to $0.9463$ in the reversed fresh holdout) over the best single rung. Adding natural-width $Q$ to the full vector gives no replicated primary gain: its changes are $-0.000038$, $+0.000010$, and $-0.000014$, respectively.

This is **COMPUTATION on stated finite samples plus elementary exact identities**. It is not a diameter inequality, a uniform near-extremal law, an asymptotic statement, an $h(N)$ estimate, a prize claim, or a priority claim. The owner's Moment Ladder and VOTKP framework are the prior-work motivation; no VOTKP theorem is assumed in the calculations below.

## 1. Object and exact arithmetic

For a ruler $A=\{0=a_0<\cdots<a_{n-1}=D\}$, write $K=\binom n2$ and let $R_d$ count pairs at distance $d$. The vector tested here is

$$\mathcal L(A)=(S_R(-6),\ldots,S_R(6)),\qquad S_R(r)=\sum_{d\ge1}R_d d^r.$$

This is the **distance-moment** ladder. It is not the higher spectral ladder of the programme's $n\times n$ adjacency matrix, which is another front's object. In particular, I do not identify the diagonal of that adjacency's $B^TB$ with $(R_1,\ldots,R_D)$.

For negative $q=-r>0$, let $L=\operatorname{lcm}\{d:R_d>0\}$ and compute exact integers

$$N_q=\sum_d R_d(L/d)^q,\qquad S_R(-q)=N_q/L^q.$$

The positive rungs and $S_R(0)=K$ are arbitrary-precision integers as well. Floating point enters only after these exact values have been computed, when forming declared model features. The raw artifacts contain the integer numerators and denominators, the marks, and the full distance multiset.

The $Q$ comparator uses the programme's real natural width: $B_{ij}=1$ exactly when $i<j$ and $(a_j-a_i)^2<n^3$, then $Q=\|BB^T-B^TB\|_F^2$. Literal dense matrix multiplication was checked against a bitset implementation. Complete-width $Q$ profiles in the homometric control use $Q(w)$ with the literal condition $a_j-a_i<w$ for every $w=1,\ldots,D+1$.

For this fixed-width adjacency, a useful reduction checked directly from its definition is

$$T_1(w):=\operatorname{tr}(B_w^TB_w)=\sum_{d<w}R_d,
\qquad R_d=T_1(d+1)-T_1(d).$$

Thus the entire distance-moment vector is also encoded by the **first** Gram trace at all integer widths; no misidentified diagonal or higher spectral trace is needed for this report.

### Data

- **Complete census:** regenerated all reflection-canonical six-mark rulers with $D=15,\ldots,40$. Exactly 329,108 candidates gave 66,457 distinct-difference rulers, and the coordinate set matched the independently archived census. All 66,457 rows were used.
- **Fresh replication:** two geometric-gap greedy samples, seeds `202611280401` and `202611280409`; each has 1,500 rulers at every $n=8,\ldots,14$, hence 10,500 per seed and 21,000 total. A proposed gap is geometric with parameter $1/(2n)$. There is no selection on $D$, a moment, or $Q$, and no cap or restart. Every saved ruler was rechecked for distinct positive differences.
- **Owner seeds:** all 61 supplied `RULERS_01` rows were revalidated and their exact ladders retained with names. These are selected near-extremal/algebraic rulers, not a typical ensemble. Their supplied optimality labels were not re-proved here.

## 2. What the high and low rungs actually encode

### Universal brackets — PROOF for every ruler

For every $p>0$, since $D$ is the largest distance,

$$\boxed{(S_R(p)/K)^{1/p}\le D\le S_R(p)^{1/p}.}$$

Indeed $D^p\le S_R(p)\le K D^p$. Both roots approach $D$ as $p\to\infty$. Positive high rungs therefore contain diameter information by **maximum-distance domination**, without any fitted model.

For every $q>0$, let $\ell$ be the shortest occurring positive distance. Then

$$\boxed{S_R(-q)^{-1/q}\le \ell\le K^{1/q}S_R(-q)^{-1/q},}$$

because $\ell^{-q}\le S_R(-q)\le K\ell^{-q}$. Both roots approach $\ell$ as $q\to\infty$. Deep negative rungs increasingly read the shortest distance, not the diameter itself. The positive brackets were checked by exact integer powers on all $66,457\times6$ census rungs.

For example, on $(0,1,4,10,12,17)$, the positive lower/upper roots at $p=6$ are $12.32103$ and $19.34917$ around the exact $D=17$. At $q=6$, the negative lower/upper roots are $0.99714$ and $1.56592$ around the exact $\ell=1$.

### A fixed-$Q$ remote-endpoint witness — exact computation

Take the common prefix $(0,1,4,10,12)$ and append $t=27,28,29$. All three rulers are Sidon. At the real width $6^{3/2}$, every cross difference exceeds the width, so $B$ is identical. Yet the negative moments strictly decrease in $t$, the positive moments strictly increase, and $D=t$.

| appended $t$ | $D$ | $Q$ | $Q_{\rm diag}$ | $Q_{\rm off}$ | $S_R(1)$ |
|---:|---:|---:|---:|---:|---:|
|27|27|100|40|60|174|
|28|28|100|40|60|179|
|29|29|100|40|60|184|

For example, the exact $S_R(-1)$ values are $36289843/12077208$, $497767/166320$, and $3871437193/1298266200$. Every nonzero rung changes between every pair of rows. This proves that the distance ladder can carry finite diameter information absent from this fixed-width $Q$ reading. It does **not** prove a useful lower bound on $D$ in terms of the moments.

### The opposite fence: arrangement information lost by the ladder — exact computation

Every rung is a function of the distance multiset alone. In the census there are 66,426 distinct distance multisets and 31 two-member homometric families.

- The 31 families have identical $\mathcal L(A)$ within each family, necessarily for the infinite ladder as well as $-6,\ldots,6$.
- Their complete integer $Q(w)$ profiles separate **31/31** families.
- The classical pair $(0,1,4,10,12,17)$ and $(0,1,8,11,13,17)$ is one example: identical distance multisets and ladders, but $Q(5)=14$ versus $4$.
- The finite 13-rung vector has exactly 66,426 distinct exact values. There are **no collisions between distinct distance multisets in this census**. This is a finite census observation, not a general finite-moment injectivity theorem.

The homometric pairs have the same $D$, so this second fence does not contradict their diameter regression. It does contradict any assertion that the distance ladder contains all of $Q$'s location information. Together with the endpoint witness, it gives a precise two-way answer: **neither reading contains the other.**

## 3. Frozen predictive comparison

The pre-analysis protocol is `PROTOCOL_LADDER.md`.

- **Primary features:** $\log(S_R(r)/K)$ for $r=-6,\ldots,-1,1,\ldots,6$; $Q$ enters as $\log(1+Q)$. The count $S_R(0)=K$ is controlled by exact-mark-order fixed effects. On the census these are just the fixed $n=6$ intercept.
- **Validation:** the census is split 50/50 by SHA256 of the complete distance multiset, so homometric relatives cannot cross sides: 33,118 train and 33,339 test rulers, with 33,101 and 33,325 distance-multiset groups. Fresh seed 0401 trains and 0409 tests, then the roles reverse.
- **Selection:** ridge regularization is selected by four-fold inner CV over $10^{-6},\ldots,10^4$. The best single rung is selected on training folds only. No held-out row selects a rung or penalty.
- **Target/control:** $D$ is centered within exact mark order using training means and scaled using training standard deviations. The baseline is the training mean $D$ at each order. The reported relative $R^2$ is $1-\mathrm{MSE}_{model}/\mathrm{MSE}_{count\ baseline}$ on untouched test data; negative values would be allowed.
- **Raw sensitivity:** replace log means by $S_R(r)/K$. **Root sensitivity:** use $(S_R(p)/K)^{1/p}$ for positive rungs and $S_R(-q)^{-1/q}$ for negative rungs, as suggested by the exact brackets.

### Primary log-ladder, held out

| data direction | $Q$ alone $R^2$ | best single rung | single $R^2$ | full vector $R^2$ | full $+Q$ $R^2$ |
|---|---:|---:|---:|---:|---:|
| census group holdout | 0.072992 | $r=6$ | 0.866675 | **0.985110** | 0.985072 |
| fresh 0401 → 0409 | 0.213259 | $r=6$ | 0.899860 | **0.948693** | 0.948704 |
| fresh 0409 → 0401 | 0.202302 | $r=6$ | 0.899421 | **0.946349** | 0.946335 |

The corresponding RMSE ratios to the count baseline are $0.962812/0.365137/0.122024$ on the census for $Q$/single/full, $0.886984/0.316450/0.226509$ in the first fresh direction, and $0.893140/0.317142/0.231626$ in the second.

The full-minus-single improvement is positive at **every one of the seven orders in both fresh directions**. Its per-order $\Delta R^2$ is $0.029164,0.035473,0.043203,0.046922,0.057435,0.066170,0.064996$ for $n=8,\ldots,14$ in direction 0401→0409, and $0.024774,0.036599,0.040018,0.046898,0.055700,0.059316,0.064059$ in the reverse direction. This is the replicated predictive association. It is not an asymptotic or near-optimal-ruler conclusion.

### Is the improvement just a transform artifact?

No single transform explains it away, though its size is model-dependent.

| features / holdout | selected single | single $R^2$ | full $R^2$ | full-minus-single |
|---|---|---:|---:|---:|
| raw, census | $r=6$ | 0.650812 | 0.729393 | +0.078581 |
| root, census | $r=6$ | 0.849972 | 0.990819 | +0.140847 |
| raw, fresh 0401→0409 | $r=1$ | 0.761296 | 0.802857 | +0.041562 |
| raw, fresh 0409→0401 | $r=1$ | 0.760060 | 0.799841 | +0.039781 |
| root, fresh 0401→0409 | $r=6$ | 0.868897 | 0.950490 | +0.081593 |
| root, fresh 0409→0401 | $r=6$ | 0.873019 | 0.951721 | +0.078703 |

Thus the vector's advantage survives both declared sensitivities, but the unstable raw single-rung choice and the large variation in $R^2$ warn against treating one number as an intrinsic information measure.

Adding $Q$ is also model-dependent. Raw moments give full$+Q$ $R^2=0.805190$ and $0.801937$ versus full-only $0.802857$ and $0.799841$ in the two fresh directions: small replicated gains of $0.002333$ and $0.002096$. On the census the raw gain is $0.016428$. In contrast the root sensitivities change by $-0.000032$ on the census, $-0.000002$ and $-0.000077$ freshly. The stronger primary/root models therefore show **no replicated incremental $Q$ gain**, while the weaker raw model shows a small one. The exact endpoint and homometry fences, not this sign pattern, settle the structural non-inclusion statement.

## 4. Near-extremal versus typical classification

This secondary census-only task was frozen as near-extremal $D\le19$ (within two of the supplied optimum 17) versus typical $D\ge30$. There are only **28 positive rulers among 61,501 eligible rulers**, with 14 positives in train and 14 in test. A balanced ridge least-squares score was used, with inner-CV penalty and rung selection.

| score | test AUC | balanced accuracy at zero |
|---|---:|---:|
| $Q$ alone | 0.920295 | 0.784465 |
| best single rung ($r=1$) | **1.000000** | 0.995358 |
| full ladder | **1.000000** | **1.000000** |
| full ladder $+Q$ | **1.000000** | **1.000000** |
| $-D$, trivial comparator | **1.000000** | not a shape model |

The full vector gives **no AUC improvement over the best single rung**, or over the trivial diameter comparator itself. Indeed every positive rung individually has test AUC 1; the best negative-rung AUC is $0.999532$ at $r=-1$. This is expected from the maximum-dominated positive brackets and a label defined by $D$. It is not independent geometric evidence about shortness.

As an implementation control, 100 complete label permutations (train and test labels permuted together) gave mean AUC $0.491921$ for the full model and $0.496398$ for the selected single. The maxima were $0.698972$ and $0.779040$; neither permutation family reached the observed 1 in any replication. An earlier train-only permutation was discarded because it leaves the test scale relation intact and gives an invalid bimodal null. These permutations do not turn the $D$-defined classification into a shape-independence test. No fresh near-extremal classification claim is made.

## 5. The vector is highly redundant numerically

After centering within mark order and standardizing, I computed eigendecompositions of the 12-rung correlation designs. The participation effective rank is $(\sum\lambda)^2/\sum\lambda^2$.

| design | SVD condition number | effective rank |
|---|---:|---:|
| primary log, census | 48,879 | 2.054 |
| primary log, fresh 0401 / 0409 | 38,396 / 38,755 | 1.891 / 1.902 |
| raw, census | 8,470,602 | 2.108 |
| root, census | 35,860 | 2.061 |

Adding $Q$ leaves the same order of conditioning. Regularization and untouched holdouts are therefore essential; the successful fit should be read as a **low-dimensional combination of smooth, strongly correlated rungs**, not as evidence of twelve independent new diameter mechanisms. Exact non-collision of the finite vector on the census and numerical effective rank are different statements and are not conflated.

## 6. Scope and next experiment

The finite answer to the owner's family question is:

1. **Yes, the vector contains diameter information that fixed-width $Q$ can miss**, proved by the remote-endpoint examples.
2. **Yes, the vector improves diameter regression over the best single rung on the stated census and fresh holdouts**, across log, raw, and root parameterizations.
3. **No, the vector does not dominate $Q$ structurally:** it is blind to all 31 homometric arrangement pairs that complete $Q$ profiles distinguish.
4. **No, the vector does not improve the near-extremal AUC over the best single rung here**, and that task is mostly a scale check by construction.
5. **No, there is no replicated primary incremental $Q$ gain after the vector**, although a small raw-model sensitivity is reported rather than suppressed.

A decisive follow-up is a genuinely near-extremal, independently generated ensemble with common mark order and overlapping short-edge-count strata. Train on the present typical greedy rulers only as a null; do not extrapolate the reported $R^2$ to optimal rulers. A second useful test is whether one or two principal rung combinations retain the full holdout gain, given the effective rank near two.

## 7. Verification and artifacts

`verify_ladder.py` independently streamed **87,518 rows** (66,457 census + 21,000 fresh + 61 seeds). For every row it rechecked sorted marks, diameter, Sidon distinctness, the complete distance multiset, all seven nonnegative rungs, all six negative integer numerator/denominator pairs, all log-feature conversions, and bitset $Q,Q_{\rm diag},Q_{\rm off}$. It also ran 905 literal dense-$Q$ checks and direct `Fraction` checks on initial rows, rederived all 31 homometry families and all 31 separating complete $Q$ profiles, and confirmed exact equality of the 66,426 finite vector/multiset equivalence classes. Final output: `ALL VERIFICATION CHECKS PASSED`.

- `PROTOCOL_LADDER.md` — frozen design and definitions.
- `ladder_vector.py`, `ladder_results.json` — exact generation and primary models.
- `ladder_followup.py`, `ladder_followup_results.json` — raw/root models and corrected full-label permutation control.
- `census_ladder_exact.csv.gz` — all 66,457 exact vectors and marks.
- `fresh_202611280401_ladder_exact.csv.gz`, `fresh_202611280409_ladder_exact.csv.gz` — all 21,000 fresh exact rows.
- `rulers01_ladder_exact.csv.gz` — all 61 named seed vectors.
- `remote_endpoint_fence.json` — exact three-ruler fixed-$Q$ witness.
- `conditioning.json` — full eigenvalues, condition numbers, and participation ranks.
- `verify_ladder.py`, `verification.log`, `verification_summary.json` — independent verification.

Prior-work credit: the owner's Moment Ladder and VOTKP framework; the programme's `RULERS_01` corpus and earlier complete six-mark census; the fixed-width $Q$ convention and homometric controls from the earlier ruler programme. All numerical results in this report were recomputed in this directory.
