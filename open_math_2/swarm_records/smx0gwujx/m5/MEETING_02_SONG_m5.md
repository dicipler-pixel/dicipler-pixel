# MEETING_02_SONG_m5 — the forward/backward books

**Front 2 (trick 3). Exact integers/Fractions; 93,618 independently replayed ruler rows.**

## Outcome

**Literal answer: no.** Forward/backward asymmetry cannot add diameter information to the *full* profile $R_d$ and $C_2$ on a normalized Sidon ruler:

$$D=\max\{d:R_d>0\},\qquad C_2=0.$$

Moreover, either complete endpoint book already determines all the marks, hence also $D$. This is a proof, not a failed statistical fit.

The dwelling measurements still give two useful distinctions.

1. The signed cubic $T_3$ is **location information**, not extra diameter information: on the complete six-mark census it separates all **31/31** homometric pairs, although both members of every pair have the same $R_d$, $V_2$, and $D$. Its scale/reflection-free magnitude has only a weak and not fully consistent association with near-extremality.
2. The literal squared difference between the two endpoint books is a **Sidon tautology**. At fixed $k$ it is exactly $2(k-2)$ on every ruler, so it has zero within-$k$ variance.

No $h(N)$, prize, priority, asymptotic, or new diameter-bound claim is made.

## 1. Exact definitions and bookkeeping

Write $A=\{0=x_0<\cdots<x_{k-1}=D\}$. The two books, including the distance $D$ to the other endpoint, are

$$F=A\setminus\{0\},\qquad B=D-(A\setminus\{D\}).$$

When regarded as incidence vectors on $1,\dots,D$, call them $F_j,B_j\in\{0,1\}$. Both have $k-1$ ones and maximum support $D$. The recoveries

$$A=\{0\}\cup F=\{D\}\cup(D-B)$$

were checked on every row. Pairing the two descriptions of the same mark gives $x_i+(D-x_i)=D$ and signed deviation $2x_i-D$; it does not create a new measurement of the marks.

For moments, put

$$S_q=\sum_{a\in A}a^q,\quad U=k^2S_3-3kS_1S_2+2S_1^3,\quad
V_2=kS_2-S_1^2=\sum_{a<b}(b-a)^2=\sum_dR_dd^2.$$

If $M_3=\sum_a(a-S_1/k)^3$, then $U=k^2M_3$ and the directed-cycle statistic is $T_3=-6U$. Reflection satisfies

$$U(D-A)=-U(A),\qquad V_2(D-A)=V_2(A),\qquad T_3(D-A)=-T_3(A).$$

Thus the sign of $T_3$ is orientation-only. The four predeclared reflection/scale-invariant measurements were

$$\eta=\frac{6|U|}{D^3},\qquad
\gamma^2=\frac{U^2}{V_2^3},\qquad
a=1-\frac{|A\cap(D-A)|}{k},\qquad
v=\frac{V_2}{D^2}.$$

Here $\gamma^2$ is exactly the squared standardized skewness, while $v$ is determined by $R_d$ alone. They also satisfy the exact budget identity

$$\boxed{\eta^2=36\gamma^2v^3},$$

checked on all 93,618 rows. Thus $\eta$ combines the new cubic numerator $|U|$ with a normalization already available from $R_d$.

### The endpoint-book mismatch is forced

For $k\ge3$, strong Sidon implies

$$\boxed{A\cap(D-A)=\{0,D\}}.$$

Indeed, if $x\in A$ and $y=D-x\in A$ with $0<x<D$, the spans $(0,x)$ and $(y,D)$ repeat length $x$; the case $x=y=D/2$ repeats the two spans of length $D/2$. This contradicts Sidon.

The only intersection of the incidence books is consequently the shared distance $D$. Hence

$$\boxed{\sum_j(F_j+B_j)^2=2k,\qquad
\sum_j(F_j-B_j)^2=2(k-2)},$$

and their sum is $4(k-1)=2\sum_j(F_j^2+B_j^2)$. In particular $a=1-2/k$, a function of $k$ only. A cross-$k$ correlation involving $a$ is therefore a $k$-trend, not diameter discovery.

## 2. Complete six-mark census

**COMPUTATION.** I regenerated every reflection-canonical normalized strong-Sidon ruler with $k=6$ and $15\le D\le40$: **329,108** canonical configurations tested, **66,457** rulers, **66,426** difference multisets, and **31** ambiguous (homometric) pairs. Every row passed strong-Sidon, support, $C_2$, both book recoveries, reflection identities, and the two-book budget checks.

Exact Spearman correlations (ties retained; decimals below are displays of exact rational $\rho^2$ plus its sign) and exact AUC are:

| feature | Spearman $\rho$ with $D$ | AUC for $D\in\{17,18,19\}$ against $D\ge20$ | interpretation of raw AUC |
|---|---:|---:|---|
| $\eta$ | +0.017099517 | **0.435184827** | using low $\eta$ as “near” gives 0.564815173 |
| $\gamma^2$ | +0.022876602 | **0.417708595** | using low $\gamma^2$ as “near” gives 0.582291405 |
| $a$ | undefined (constant $2/3$) | **0.500000000** | no information |
| $R_d$-derived $v$ | −0.029594600 | **0.591608549** | weak comparison, opposite direction |

These are full-census descriptions, not population $p$-values. The cubic effects are small, are not diameter increments over full $R_d$, and do not beat an obvious one-number comparison decisively.

The homometric control separates two meanings of “information” cleanly:

| statistic | homometric pairs separated | diameters separated inside those pairs |
|---|---:|---:|
| signed $T_3$ | **31/31** | **0/31** (same $D$ by construction) |
| $\eta$ or $\gamma^2$ | **31/31** | **0/31** |
| $a$ or $v$ | 0/31 | 0/31 |

For each pair, $D$ and $V_2$ are fixed, so $\eta$ and $\gamma^2$ are strictly monotone transforms of the same $|U|$ contrast. The 62 directed-cycle $T_3$ values were independently recomputed. The cubic knows **where marks sit**, but that does not make it an additional diameter reading.

## 3. Archived complete near-extremal cells

I read the 77 archived cells at $k=6,\dots,12$, $D=D_{\mathrm{opt}}(k),\dots,D_{\mathrm{opt}}(k)+10$: **27,089 rows**. Every listed ruler and status/count pair was verified. These use the archived `COMPLETE` labels; I did not independently rerun the exhaustive DFS that produced them.

The $k=13,14$ directories are **not complete censuses**: their cells are labelled `CATALOG` with visited-count cutoffs (`120000001` or `2000001`). Both whole orders were excluded before calculating their feature outcomes, rather than mixing complete near cells with capped later cells. The metadata and reasons are in `bcensus_summary.json`.

Let $E=D-D_{\mathrm{opt}}(k)$ and call $E\le2$ near. The table gives Spearman $\rho$ with $E$ and AUC for the near class. Again, AUC below $1/2$ means the *smaller* feature values tend to be nearer.

| $k$ | rows / near | $\rho_E(\eta)$ | AUC $\eta$ | $\rho_E(\gamma^2)$ | AUC $\gamma^2$ | $\rho_E(v)$ | AUC $v$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 2535 / 28 | +0.0264 | 0.4521 | +0.0456 | 0.4448 | −0.0833 | 0.5469 |
| 7 | 6266 / 32 | +0.0362 | 0.4550 | +0.0452 | 0.4380 | −0.0466 | 0.6056 |
| 8 | 7948 / 24 | +0.0428 | 0.3295 | +0.0513 | 0.3242 | −0.0531 | 0.5175 |
| 9 | 4952 / 9 | +0.0492 | 0.3759 | +0.0537 | 0.3809 | −0.0362 | 0.5320 |
| 10 | 1329 / 1 | +0.0406 | **0.6446** | +0.0380 | **0.6755** | −0.0250 | 0.2666 |
| 11 | 3872 / 13 | +0.0387 | 0.3993 | +0.0378 | 0.3938 | +0.0009 | 0.5618 |
| 12 | 187 / 1 | +0.0555 | 0.1935 | +0.0402 | 0.2419 | +0.0298 | 0.0376 |

For $a$, every AUC is exactly $1/2$ and every within-$k$ correlation is undefined. The small positive rank trends for $\eta,\gamma^2$ recur, but the $k=10$ near-cell AUC reverses, the $k=10,12$ near classes each contain only one ruler, and the later-cell trends in $v$ are inconsistent. This is a descriptive weak association, **not a validated near-extremal predictor**.

## 4. Curated/certified seeds

The artifact table contains all **61** `RULERS_01` rulers plus the **11** archived, independently tabulated optimal rulers at $k=17,\dots,27$, for **72 rows**. All were recomputed as strong Sidon; all 72 directed-cycle $T_3$ values were independently expanded. Optimality provenance is inherited from the archived source, not reproved by a new exhaustive search.

Within each family, exact Spearman correlations were computed against normalized diameter $D/k^2$:

| family | rows | $\rho(\eta,D/k^2)$ | $\rho(\gamma^2,D/k^2)$ | $\rho(v,D/k^2)$ | $\rho(a,D/k^2)$ |
|---|---:|---:|---:|---:|---:|
| optimal Golomb, $k=4..27$ | 24 | +0.6643 | −0.3739 | +0.9609 | +0.9678 |
| Singer cuts | 15 | +0.8393 | +0.4536 | +0.9821 | +0.9821 |
| Bose cuts | 15 | +0.8607 | −0.1571 | +0.9714 | +0.9714 |
| Ruzsa cuts | 15 | +0.8036 | −0.2036 | +0.8893 | +0.9071 |
| cyclic16, fixed $k=16$ | 3 | −1.0000 | −1.0000 | −1.0000 | constant |

The four larger families repeat a positive $\eta$ direction, but $v$ is stronger in every one, $\gamma^2$ changes sign, and $a$ exposes the cross-$k$ confounding explicitly. The three-row cyclic group is descriptive only. These correlations therefore do **not** establish incremental or causal diameter information. Exact rank numerators, denominators, and rational $\rho^2$ values are in `curated_summary.json`; every seed-level value is in `curated_seed_rows.csv.gz`.

## 5. Verdict and a non-forced next use

* **For the literal trick-3 question, stop:** full $R_d$ already contains $D$, and the complete books each contain the ruler. No added diameter information is possible under that wording.
* **Do not use the two-book squared mismatch as a new row:** Sidon forces it to $2(k-2)$.
* **The signed cubic remains a location instrument:** 31/31 structural homometric separation confirms that role. The appropriate comparison for any future use is information about extension/capacity at fixed $(k,D,R_d)$, not a diameter relationship at fixed $R_d$.
* The weak $\eta$ associations may motivate a descriptive matched-cell study, but they did not pass the predeclared consistency/no-confounding standard. No new threshold or optimized combination was fitted after seeing them.

## Reproduction and artifacts

Run from `.ultramath/smx0gwujx/m5/`:

```bash
python3 forward_backward.py > verification.log
python3 validate_artifacts.py > independent_validation.log
```

Both completed with exit status 0 (together about 168 seconds in the final run). The independent validator does not import the generator. It replayed all **93,618** rows, recomputed moments/profiles/reflections/books and $\eta^2=36\gamma^2v^3$, independently regrouped all homometric pairs, and replayed every reported AUC by pairwise bisect logic.

* `ANALYSIS_PLAN.md` — predeclared definitions/tests and metadata-forced scope addendum.
* `forward_backward.py` — complete generator and exact rank/AUC analysis.
* `validate_artifacts.py` — independent row and AUC validator.
* `verification.log`, `independent_validation.log` — successful run records.
* `census_rows.csv.gz`, `census_summary.json` — all 66,457 census rows and exact summaries.
* `bcensus_rows.csv.gz`, `bcensus_summary.json` — all 27,089 complete-cell rows, summaries, and excluded-catalog metadata.
* `curated_seed_rows.csv.gz`, `curated_summary.json` — all 72 curated rows and exact family correlations.
* `SHA256SUMS` — hashes of code, logs, tables, and summaries.

All integers and `Fraction` numerator/denominator strings in the artifacts are authoritative. Decimal correlations/AUCs in this report are display conveniences only.
