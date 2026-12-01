# MEETING-02 SONG m3 — margin shapes, not margin wishes

## Outcome

I collected **23 certified cells**: five primary Rule R cells, seven pair-slot cells (five frontier and two at $k=11$), three model-3 cells, and eight M4 cells. All tabulated margins, differences, and normalizers use integers/Fractions. The new work includes an all-actual-row normalization of the M4 certificates and explicit separation of clean-section minima from globally certified lower bounds.

**Answers, scoped to the supplied certificates.**

1. **Rule R is nonmonotone, not a detected oscillation.** Its primary normalized margins fall at $k=6,7,8,9$ and jump by $11.2747309477\ldots$ at $k=10$. One upturn does not identify a period or an asymptotic law.
2. **Pair-slot is strictly decreasing and discretely convex on its five frontier cells.** Zero-limit exponential and zero-limit power-law fits perform almost equally. A positive-floor exponential fits the last three points exactly but fails on the earlier two. Nothing in the prefix selects the limit.
3. **Model 3 is strictly decreasing on only three cells.** Its fastest displayed decay is not a threshold result. Those three points do not lie on any admissible single exponential $c+Ar^k$ with $c\ge0$, $A>0$, and $0<r<1$.
4. **M4 has no single shape until the margin convention is fixed.** Its published free-price, clean-section frontier rises then falls; its full-price clean-section frontier decreases; its guaranteed global normalized lower bound also decreases, but at a very different scale. At fixed $k=11$, even monotonicity depends on which of these quantities is used.
5. **No supplied family has a proved nonzero lower bound uniform in $k$.** A finite functional fit cannot supply one. This is not a claim that such a bound is impossible.
6. The best descriptive fixed-$k$ shape is M4 versus the slack $s=72-D$: the clean-section data are fitted better by $s^p$ than by an exponential in $s$, with $p\approx1.52$ (full-price normalization) or $p\approx1.22$ (free-price normalization). These are five certificate points, not a proved boundary exponent.

No exclusion certificate is weakened by these bookkeeping distinctions. There is no $h(N)$, prize, priority, or untested-$k$ claim.

## 1. The three quantities that must not be merged — PROOF and exact computation

For nonnegative integer prices $q_r$, write

$$S_q(A)=\sum_r q_r f_r(A),\qquad T(q)=\sum_r q_r.$$

If an exhaustive argument proves $S_q(A)\ge g>0$ on every atom, then $\mu=g/T(q)$ is a normalized, globally certified positive lower bound for that certificate. It need not equal the family's exact max–min optimum.

### Rule R, pair-slot, and model 3

The selected Rule R and pair-slot scans evaluate every atom. The selected model-3 full scans also establish the global minimum, including dirty atoms. Thus their primary tables use the exact scanned global minimum $m$ and $\mu=m/T$.

For model 3, with free conditioned-price sum $W$, $n=D-k+2$, and $\beta=2W+1$,

$$T=2W+2(k-2)n\beta.$$

This includes both orientations of the free prices and every fixed dirty-penalty row. The free-price diagnostic $m/W$ is not the same measurement.

### M4: a necessary clean/dirty distinction

Let $W_c,W_u,W_q,W_v$ be the conditioned, ordinary, pair, and quartic free-price sums. Define

$$W=W_c+W_u+W_q+W_v,$$
$$\beta=2W_c+W_u+(k-2)^2W_q+1,$$
$$T=(2W_c+W_u+W_q+W_v)+2(k-2)(D-k+2)\beta.$$

I reconstructed this full dual explicitly. The first parenthesized term counts the two conditioned orientations and the other free rows once. The last term writes $\beta P$ using every physical conditioned row once. The construction checks $T$ by summing the expanded integer dictionary, not merely by evaluating the formula.

The archived M4 scans give an exact clean minimum $m>0$, while the analytic dirty bound is only

$$S(A)+\beta P(A)\ge1\qquad(P(A)\ge1).$$

Consequently:

* $m/T$ is an exact **clean-section** normalized minimum;
* $m/W$ is the previously published **free-price, clean-section** diagnostic;
* the globally certified normalized lower bound supported by the archive is **$1/T$**, because $m>1$ in these certificates.

The actual dirty minima may be much larger than $1$, but they were not recorded. I therefore do not call $m/T$ an exact global M4 minimum. This distinction does not affect infeasibility: positivity on both sections is enough.

At every M4 minimizer and its reflection, and at an explicitly dirty grid atom and its reflection, my independent direct score of the fully expanded dual agreed exactly with $S+\beta P$. These are structural and point checks, not new exhaustive scans.

## 2. Exact frontier observations

Decimals below are displays of exact Fractions in `margin_cells.csv`; ellipses are not rounding-based claims.

| family and convention | cells | normalized sequence | exact finite signs |
|---|---|---|---|
| Rule R, global $m/T$ | $k=6,\ldots,10$ | $0.0353889292,\ 0.00390895700,\ 0.000693,\ 0.000167863001,\ 0.00189261018$ | $-,-,-,+$ |
| pair-slot, global $m/T$ | $k=5,\ldots,9$ | $0.0978195639,\ 0.0531106221,\ 0.0194863595,\ 0.00939812038,\ 0.00802951823$ | $-,-,-,-$ |
| model 3, global $m/T$ | $k=8,9,10$ | $4.61330934\times10^{-6},\ 1.28861074\times10^{-6},\ 1.35787060\times10^{-7}$ | $-,-$ |
| model 3, free $m/W$ | $k=8,9,10$ | $0.00299880048,\ 0.00130156187,\ 0.000200160128$ | $-,-$ |
| M4, guaranteed global $1/T$ | $k=8,9,10,11$ | $2.58400824\times10^{-8},\ 1.06649598\times10^{-8},\ 4.78502587\times10^{-9},\ 1.47476966\times10^{-9}$ | $-,-,-$ |
| M4, clean-section $m/T$ | $k=8,9,10,11$ | $1.22998792\times10^{-5},\ 6.93222388\times10^{-6},\ 3.08155666\times10^{-6},\ 1.65174202\times10^{-7}$ | $-,-,-$ |
| M4, clean-section free $m/W$ | $k=8,9,10,11$ | $0.0476190476,\ 0.0649870026,\ 0.0643935606,\ 0.0111921655$ | $+,-,-$ |

The pair-slot second differences are all strictly positive: the drops themselves strictly decrease. Model 3 has one positive second difference, and both decreasing M4 frontier sequences have positive second differences on their available ranges. This is discrete convexity only; it is not a positive-limit theorem.

The Rule R last-to-previous ratio is exactly

$$\frac{780330369007356998}{69210553460084465}=11.2747309477505\ldots,$$

so its collapse-to-zero narrative is not even a monotone description of the chosen certificates. Conversely, this jump must not be promoted to a jump in Rule R's exact minimax margin: different integerizations at one cell produce different values.

The pair-slot certificates at $(11,55)$ and $(11,60)$ have respective global normalized margins

$$\frac{223114725802}{1000000000000}=0.223114725802,\qquad
\frac{1151}{9993}=0.1151806264385\ldots.$$

They are **not** appended to the $k=5,\ldots,9$ frontier ladder: $(11,71)$ would be the analogous true-optimum-minus-one cell, and it is uncertified. Two isolated $D$ values supply no shape fit.

## 3. Descriptive functional fits — COMPUTATION, not limits

I fitted $\mu=Ae^{-\gamma k}$ by linear regression of $\log\mu$ on $k$, and $\mu=Ak^{-p}$ by regression on $\log k$. “LOO factor” is the (upper) median held-out multiplicative error $\exp(|\widehat{\log\mu}-\log\mu|)$. Exact inputs precede these floating diagnostics; $R^2$ is on the log scale.

| series | $\gamma$ / exponential $R^2$ | $p$ / power $R^2$ | LOO factor, exp. / power |
|---|---:|---:|---:|
| Rule R, global | $0.900476$ / $0.5077$ | $7.49233$ / $0.5728$ | $9.385$ / $8.357$ |
| pair-slot, global | $0.673187$ / $0.9589$ | $4.61902$ / $0.9739$ | $1.284$ / $1.300$ |
| model 3, global | $1.76281$ / $0.9751$ | $15.7025$ / $0.9642$ | $2.651$ / $3.032$ |
| M4, guaranteed global $1/T$ | $0.939175$ / $0.9928$ | $8.80611$ / $0.9843$ | $1.225$ / $1.414$ |
| M4, clean-section $m/T$ | $1.37418$ / $0.8582$ | $12.6956$ / $0.8260$ | $5.195$ / $7.111$ |
| M4, clean-section free $m/W$ | $0.435323$ / $0.4490$ | $3.89246$ / $0.4049$ | $4.395$ / $5.027$ |

**No model-selection conclusion is warranted.** Rule R and free-price M4 fit poorly. Pair-slot's two zero-limit laws are effectively tied. Model 3 has only three observations and poor held-out factors despite visually high $R^2$. The smooth $1/T$ M4 sequence gives a high $R^2$ for a conservative safety-normalizer bound, illustrating why a good fit is not evidence about an intrinsic margin.

### The pair-slot positive-floor alternative

For three consecutive decreasing values, an offset exponential $y_k=c+Ar^k$ requires

$$r=\frac{y_{k+1}-y_{k+2}}{y_k-y_{k+1}},\qquad
c=y_{k+2}-(y_{k+1}-y_{k+2})\frac{r}{1-r}.$$

On pair-slot's last three points this gives exactly

$$r=\frac{6849581353}{50489629196},\qquad
c=\frac{1705512073807}{218243879262843}=0.00781470747114\ldots>0.$$

It fits those three points exactly, but back-predicts $0.09384878096$ at $k=6$ instead of $0.05311062212$, and $0.64198900875$ at $k=5$ instead of $0.09781956391$. The positive floor is therefore not a global fit either. The analogous three-point calculation for model 3 gives a **negative** $c\approx-4.76127760\times10^{-7}$, so an admissible positive-floor single exponential is exactly rejected there.

There is no statistical basis here for fitting an oscillation. Rule R has one rise and free-price M4 has one local maximum; that is all.

## 4. The fixed-$k=11$ M4 section

| $D$ | full price $T$ | guaranteed global $1/T$ | clean $m/T$ | clean free $m/W$ |
|---:|---:|---:|---:|---:|
|67|431,799,053|$2.31589206\times10^{-9}$|$1.94303344\times10^{-6}$|0.0839|
|68|398,564,242|$2.50900581\times10^{-9}$|$1.38497121\times10^{-6}$|0.0552055206|
|69|550,626,508|$1.81611307\times10^{-9}$|$7.19180777\times10^{-7}$|0.0396158463|
|70|546,208,788|$1.83080174\times10^{-9}$|$4.46715625\times10^{-7}$|0.0244073222|
|71|678,071,992|$1.47476966\times10^{-9}$|$1.65174202\times10^{-7}$|0.0111921655|

The guaranteed $1/T$ sequence has signs $+,-,+,-$, clean $m/T$ decreases with second-difference signs $-,+,-$, and clean free $m/W$ is discretely convex decreasing. Thus even at fixed $k$, “the margin shape” is not defined until the numerator and denominator are stated.

With $s=72-D$, the log–log power fits are:

| quantity | fitted $p$ in $\mu\approx As^p$ | log $R^2$ | LOO factor |
|---|---:|---:|---:|
|guaranteed $1/T$|0.305966|0.8395|1.057|
|clean $m/T$|1.52488|0.9910|1.117|
|clean free $m/W$|1.21934|0.9938|1.088|

For the two clean-section quantities this is a better description than an exponential in $s$. It is still not a boundary law: the certificates have independently rounded prices, and the $D=71$ search was not converged although its integer exclusion certificate is valid. At $D=72$, a checked Sidon point mass is feasible, so no positive exclusion margin exists there. These points cannot establish a nonzero bound continuing across that boundary.

## 5. Why convex finite decay cannot prove a floor — short PROOF

Suppose the observed values are strictly positive, decreasing, and discretely convex, ending at $y_K$, with last drop $\delta=y_{K-1}-y_K$. Choose any $L\in[0,y_K)$ and then $\rho\in(0,1)$ close enough to $1$ that

$$(y_K-L)(1-\rho)\le\delta.$$

Extend the sequence by

$$y_{K+j}=L+(y_K-L)\rho^j,\qquad j\ge1.$$

The extension remains positive, decreasing, and discretely convex, including across the join, and tends to $L$. Taking $L=0$ or $L>0$ therefore gives two extensions with precisely the same observed monotonic/convex “shape” but different limits. This applies directly to the pair-slot and model-3 prefixes, and it applies even if future values were exact minimax optima rather than selected certificates.

Accordingly, the honest answer to the trick-4 question is: **the observed shapes are useful diagnostics, but none proves a nonzero uniform floor; no such floor is present in the supplied theorem statements.** A proved parametric inequality, not another regression, is required.

The next clean measurement would be a frozen set of full-domain minimax values

$$\mu^*(k,D)=\max_{q\ge0,\ \sum q=1}\ \min_A S_q(A),$$

with identical atom scope and pricing normalization, followed by exact positive-score certification and a held-out $k$. That would remove integerization choice and the M4 clean/dirty ambiguity from the shape data; it still would not by itself prove an asymptotic bound.

## 6. Artifacts and verification

- `margin_cells.csv`: 23 cells, exact numerators/denominators, all three margin conventions, scan provenance, source paths, and source SHA-256 hashes.
- `margin_cells_full.json`: the same data plus M4 normalizer components and expanded-row counts.
- `shape_analysis.json`: exact ratios, first and second differences, local offset-exponential calculations, fit parameters, and leave-one-out diagnostics for every series.
- `analyze_margins.py`: complete reconstruction and analysis; reads, never modifies, prior runs.
- `analysis_run.out`: successful execution output.
- `SHA256SUMS`: hashes of the generated artifacts.

Reproduce from this directory with:

```bash
python3 analyze_margins.py > analysis_run.out
python3 -m py_compile analyze_margins.py
```

I did **not** rerun the prior exhaustive configuration scans. Their scope is recorded per row. The new exact work is the M4 full-dual reconstruction, its total-price and point-score checks, the clean/global margin audit, collection of the isolated $k=11$ pair cells, and all shape calculations. Floating arithmetic is used only for regression diagnostics, never to establish a certificate or an exact table entry.
