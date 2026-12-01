# MEETING 01, ROUND 1 continuation — corrected excess: exact endpoint law and verdict

**Outcome (PROOF).** With the corrected binary floor, every ruler satisfies

$$\frac{k(k-2)(k^2-1)}6\ \le\ \max_{1\le w\le D+1}X'(w)\ \le\ k^4.$$

The lower bound is attained at the always-sampled full-window width $w=D+1$. Consequently, along **every** sequence of rulers with $k\to\infty$,

$$\max_w X'(w)=\Theta(k^4),\qquad \frac{\max_w X'(w)}{k^{3/2}}=\Theta(k^{5/2}),$$

Thus every unbounded algebraic/optimal family has growth at least $k^{3/2}$. Under the **fixed, unrevised kill condition**, the door **STAYS OPEN**. The qualifying width supplied by this proof is $w=D+1$; on the listed constructions this is the large, order-$k^2$ window regime, not the separate $w=\lfloor k^{3/2}\rfloor$ regime.

This is a pointwise theorem about the specified matrix metric. It makes no $h(N)$ claim and does not assert that $D+1$ is always the unique maximizer. Finite-range maximum-profile fits and the separate natural-width tables belong to the parallel numerical component; no finite regression can overturn the pointwise bounds above.

## 1. Exact definitions

For normalized ruler marks $0=a_0<\cdots<a_{k-1}=D$, define the binary strictly upper-triangular matrix

$$B_{ij}(w)=\mathbf 1\{i<j\ \text{and}\ a_j-a_i<w\},$$

and

$$C=BB^T-B^TB,\qquad Q(w)=\|C\|_F^2.$$

The corrected index-gap total and floor are

$$T(w)=\sum_{i<j}(j-i)B_{ij}(w),\qquad F(w)=\frac{12T(w)^2}{k(k^2-1)},$$

and the corrected excess is $X'(w)=Q(w)-F(w)$. The strict convention is $a_j-a_i<w$, and the saved profiles scan every integer $w=1,\ldots,D+1$. In particular, $D+1$ is not an extrapolated width: it is part of the prescribed maximum.

## 2. PROOF — corrected floor and an exact excess decomposition

Put

$$\Lambda=\operatorname{diag}\left(i-\frac{k-1}{2}\right)_{i=0}^{k-1},\qquad
\|\Lambda\|_F^2=\frac{k(k^2-1)}{12}.$$

Both $BB^T$ and $B^TB$ have trace $\sum_{i<j}B_{ij}^2$, so $C$ is symmetric and traceless. Its diagonal entries are

$$C_{ii}=\sum_{j>i}B_{ij}^2-\sum_{j<i}B_{ji}^2.$$

Summing by edges gives the exact centered-index identity

$$\operatorname{tr}(C\Lambda)=-\sum_{i<j}(j-i)B_{ij}^2=-T(w),$$

where the last equality uses $B_{ij}^2=B_{ij}\in\{0,1\}$. Cauchy–Schwarz, restricted to the diagonal of $C$, yields

$$T^2\le \|\Lambda\|_F^2\sum_i C_{ii}^2\le \frac{k(k^2-1)}{12}Q,$$

which is precisely the valid corrected floor $Q\ge F$.

There is also a stronger identity, not merely an inequality. Let $d=(C_{00},\ldots,C_{k-1,k-1})$ and let $C_{\mathrm{off}}$ be $C$ with its diagonal set to zero. Since $\Lambda\cdot d=-T$,

$$\boxed{X'(w)=\|C_{\mathrm{off}}\|_F^2+
\|d\|_2^2-\frac{(\Lambda\cdot d)^2}{\|\Lambda\|_2^2}
=\|C_{\mathrm{off}}\|_F^2+\|P_{\Lambda^\perp}d\|_2^2.}$$

This proves nonnegativity directly. Equality holds exactly when $C_{\mathrm{off}}=0$ and the diagonal vector $d$ is proportional to $\Lambda$. The script checks this decomposition with exact rational arithmetic.

## 3. PROOF — the universal full-window formula

At $w=D+1$, every pair $i<j$ satisfies $0<a_j-a_i\le D<w$. Hence $B$ is the complete strict upper-triangular matrix, independently of the ruler's marks.

Using zero-based indices, for every $i,j$,

$$(BB^T)_{ij}=\#\{h:h>i,\ h>j\}=k-1-\max(i,j),$$

$$(B^TB)_{ij}=\#\{h:h<i,\ h<j\}=\min(i,j),$$

so

$$C_{ij}=k-1-i-j.$$

Therefore

$$Q(D+1)=\sum_{i=0}^{k-1}\sum_{j=0}^{k-1}(k-1-i-j)^2
=\frac{k^2(k^2-1)}6.$$

The total index gap is likewise independent of the physical marks:

$$T(D+1)=\sum_{i<j}(j-i)=\sum_{r=1}^{k-1}r(k-r)
=\frac{k(k^2-1)}6.$$

Substitution gives

$$F(D+1)=\frac{12}{k(k^2-1)}\left(\frac{k(k^2-1)}6\right)^2
=\frac{k(k^2-1)}3,$$

and hence the fully exact, mark-independent expression

$$\boxed{X'(D+1)=\frac{k^2(k^2-1)}6-\frac{k(k^2-1)}3
=\frac{k(k-2)(k^2-1)}6.}$$

Moreover, $C_{ii}=k-1-2i=-2\Lambda_{ii}$, so at this width the diagonal is exactly aligned with $\Lambda$. The diagonal mass equals $F(D+1)$, and the excess is exactly the off-diagonal mass. In particular,

$$\frac{X'(D+1)}{Q(D+1)}=1-\frac2k,\qquad
\frac{F(D+1)}{Q(D+1)}=\frac2k.$$

Thus, at the full window, the excess asymptotically accounts for all of $Q$.

## 4. PROOF — two-sided maximum bounds and the fixed kill condition

For any binary $B$, every entry of $BB^T$ and $B^TB$ is an integer between $0$ and $k$. Therefore $|C_{ij}|\le k$, and

$$Q(w)=\sum_{i,j}C_{ij}^2\le k^2\cdot k^2=k^4.$$

Since $F(w)\ge0$, $X'(w)\le Q(w)\le k^4$ for every width. Combining this with the full-window formula proves

$$\boxed{\frac{k(k-2)(k^2-1)}6\le \max_w X'(w)\le k^4.}$$

For $k\ge3$, the lower bound is positive and asymptotic to $k^4/6$. Hence the maximum is $\Theta(k^4)$ on any unbounded-$k$ family. The fixed six-mark homometric census cannot identify an exponent by itself, but it obeys the same pointwise bound $\max_wX'\ge140$ and cannot alter the verdict from the unbounded families.

The normalized lower bound is exact:

$$\frac{\max_wX'(w)}{k^{3/2}}
\ge \frac{(k-2)(k^2-1)}{6\sqrt k}
=\frac{k^{5/2}-2k^{3/2}-k^{1/2}+2k^{-1/2}}6
\sim\frac{k^{5/2}}6.$$

The general upper bound gives the matching $\max_wX'(w)/k^{3/2}\le k^{5/2}$, so the normalized maximum is in fact $\Theta(k^{5/2})$ and tends to infinity on every unbounded family (not necessarily monotonically at every finite step). Applying the kill condition **exactly as fixed**, one family at exponent at least $3/2$ suffices to keep the door open; here every unbounded family has exponent $4$ in the sharp $\Theta$ sense. **Verdict: OPEN.**

At the certifying width, all rulers of the same $k$ are exactly tied: $Q,T,F,X'$ depend only on $k$, not on the marks. There is therefore no mark-dependent “top ruler” ranking at $w=D+1$. This theorem does not claim that no earlier width has a still larger excess.

## 5. PROOF — the floor's own growth is $\Theta(k^3)$ at its maximum

The windows are nested, so $T(w)$ is nondecreasing in $w$. More explicitly, if

$$n_r(w)=\#\{i:0<a_{i+r}-a_i<w\},$$

then $0\le n_r(w)\le k-r$ and

$$T(w)=\sum_{r=1}^{k-1}r\,n_r(w)\le \sum_{r=1}^{k-1}r(k-r)
=\frac{k(k^2-1)}6.$$

The upper bound is attained at $w=D+1$. Consequently,

$$\boxed{\max_wF(w)=F(D+1)=\frac{k(k^2-1)}3\sim\frac{k^3}3.}$$

So the floor itself grows as **$k^3$**, not $k^{3/2}$ or $k^2$, when maximized over the prescribed widths.

### A Sidon-specific bound at narrower widths

There is also a useful exact bound at every width. Write $N_2(w)=\sum_{i<j}B_{ij}(w)$ for the number of close pairs. Their physical differences are distinct integers in $\{1,\ldots,w-1\}$ by Sidonicity, so $N_2(w)\le w-1$.

Furthermore, a pair $(i,i+r)$ spans a consecutive block of $r+1$ marks. That block has $r(r+1)/2$ distinct positive integer differences, all at most $a_{i+r}-a_i$. Therefore

$$a_{i+r}-a_i\ge \frac{r(r+1)}2.$$

If the pair is present, its span is less than $w$, so $r(r+1)/2<w$. Let $R_k(w)$ be the largest index gap that can occur (zero if none can), also capped by $k-1$. Then $R_k(w)<\sqrt{2w}$, and (using $\le$ in the last step also covers the empty $w=1$ case)

$$0\le T(w)\le (w-1)R_k(w)\le(w-1)\sqrt{2w}.$$

It follows immediately that

$$\boxed{0\le F(w)\le\frac{24w(w-1)^2}{k(k^2-1)}.}$$

In particular, along $w_k=\lfloor k^{3/2}\rfloor$,

$$F(w_k)<\frac{24k^{3/2}(k^{3/2}-1)^2}{k(k^2-1)}
=O(k^{3/2}),\qquad \limsup_{k\to\infty}\frac{F(w_k)}{k^{3/2}}\le24.$$

This is an upper bound, not a claim that every family attains exponent $3/2$ at that natural width; the actual exponents there are ruler-dependent and require the numerical tables. There is no contradiction with $\max_wF=\Theta(k^3)$: the maximizing full window has $w=D+1$, of order $k^2$ in the supplied constructions, rather than order $k^{3/2}$.

The heuristic “about $kw$ pairs of index gap at most $w$” is therefore not a universal scaling law. In fact Sidonicity limits the close-pair count by $w-1$ and the possible index gap by $O(\sqrt w)$, giving the sharper bound above. At the maximum, the exact pair/index-gap sum yields the cubic floor already proved.

## 6. COMPUTATION — exact raw endpoint table

All entries below come from the proved formulas and were also recomputed directly from fresh binary matrices. The normalized column is a decimal display only; all stored metric values are integers or exact fractions.

| $k$ | $Q(D+1)$ | $T(D+1)$ | $F(D+1)$ | $X'(D+1)$ | $X'(D+1)/k^{3/2}$ (display) |
|---:|---:|---:|---:|---:|---:|
| 6 | 210 | 35 | 70 | 140 | 9.525793444 |
| 16 | 10,880 | 680 | 1,360 | 9,520 | 148.750000000 |
| 17 | 13,872 | 816 | 1,632 | 12,240 | 174.625650026 |
| 18 | 17,442 | 969 | 1,938 | 15,504 | 203.018213621 |
| 19 | 21,660 | 1,140 | 2,280 | 19,380 | 234.004048548 |
| 20 | 26,600 | 1,330 | 2,660 | 23,940 | 267.657336907 |
| 21 | 32,340 | 1,540 | 3,080 | 29,260 | 304.050260395 |
| 22 | 38,962 | 1,771 | 3,542 | 35,420 | 343.253153333 |
| 23 | 46,552 | 2,024 | 4,048 | 42,504 | 385.334637177 |
| 24 | 55,200 | 2,300 | 4,600 | 50,600 | 430.361739531 |
| 25 | 65,000 | 2,600 | 5,200 | 59,800 | 478.400000000 |
| 26 | 76,050 | 2,925 | 5,850 | 70,200 | 529.513564873 |
| 27 | 88,452 | 3,276 | 6,552 | 81,900 | 583.765272181 |
| 42 | 518,322 | 12,341 | 24,682 | 493,640 | 1,813.578706554 |
| 62 | 2,462,082 | 39,711 | 79,422 | 2,382,660 | 4,880.614880617 |

The complete 61-row `RULERS_01.txt` endpoint table, with names, diameters, and verification flags, is `ruler_endpoint_table.csv`. Every ruler of a given $k$ has the same endpoint values shown by the formula.

## 7. COMPUTATION — independent verification performed

`endpoint_scaling_audit.py` begins with the required `# SCRIPT:` header and uses only exact Python integers and `fractions.Fraction`. Its successful run (`endpoint_scaling_audit.log`, exit status 0) established all of the following:

- **61/61** rulers in `RULERS_01.txt` were re-read and re-verified in this component: normalized increasing integer marks, stated $k$, stated diameter, and all $k(k-1)/2$ positive differences distinct. All 61 also passed the stronger all-pair-sums-including-doubles $B_2$ test.
- Fresh explicit matrix calculations at $w=D+1$ verified $Q,T$ and $C_{ij}=k-1-i-j$ for all 61 listed rulers.
- Fresh endpoint $Q$ calculations matched the saved last-width values for **67/67** six-mark homometric/control JSON profiles, **11/11** optimal-ruler profiles ($k=17,\ldots,27$), and **468/468** algebraic JSONL profiles. Every ruler in those sources was also re-verified for Sidonicity and length.
- Exhaustion of **33,866** binary strictly upper-triangular matrices ($k=2,\ldots,6$) found zero failures of the corrected floor, centered trace identity, $Q\le k^4$, exact excess decomposition, or full-matrix endpoint formulas.

The endpoint checks deliberately do not claim to repeat the parallel component's fresh cross-check at every interior width or its finite-sample regressions. They independently validate the exact endpoint theorem that decides the fixed growth condition and check every saved endpoint against it.

## 8. COMPUTATION — checked fits over the complete numerical run

The parallel recomputation produced 546 profiles (62 homometric, five controls, 468 algebraic/Ruzsa, and 11 optimal rulers). A second independent script, `numerical_results_audit.py`, audited **all 380,143 width rows** in its derived archive. It re-verified every ruler, every exact $Q-F=X'$ identity, nonnegativity, monotonicity of $T$, the Sidon-specific floor bound above, every stored natural/$D/2$/full-width summary, and every maximum. All 546 measured maxima were **unique at $w=D+1$** and exactly equal to the quartic proved above. All 62 fixed-$k$ homometric maxima equal $140$, so that fixed-$k$ census has no growth regression or normalized growth trend.

The same script independently recomputed all 12 response regressions (six for $X'$ and six for the floor on the same points) directly from the raw CSV values; the largest absolute discrepancy in exponent, intercept, standard error, $R^2$, or residual RMS was zero at the saved floating-point precision. The 57 exact raw fit points are preserved in `family_fit_points_crosschecked.csv`, and the fitted statistics in `fits_crosschecked.json`; these are byte-identical copies of the audited parallel outputs. The raw tables, rather than only the summary below, accompany every fit.

| family | width statistic | $n$ | fitted $X'$ exponent | 95% CI | fitted floor exponent | normalized $X'/k^{3/2}$ over sample |
|:--|:--|--:|--:|:--|--:|:--|
| algebraic/Ruzsa | $\max_w$ | 8 | 4.185741 | [4.113755, 4.257728] | 3.012655 | monotone rising |
| algebraic/Ruzsa | $w=\lfloor k^{3/2}\rfloor$ | 8 | 2.456586 | [2.078840, 2.834331] | 1.493393 | non-monotone; last/first rising |
| algebraic/Ruzsa | $w=\lfloor D/2\rfloor$ | 8 | 3.712596 | [3.551297, 3.873895] | 3.059508 | monotone rising |
| optimal | $\max_w$ | 11 | 4.107892 | [4.101867, 4.113918] | 3.004449 | monotone rising |
| optimal | $w=\lfloor k^{3/2}\rfloor$ | 11 | 1.941274 | [0.839888, 3.042661] | 0.828215 | non-monotone; last/first rising |
| optimal | $w=\lfloor D/2\rfloor$ | 11 | 4.377622 | [3.757639, 4.997605] | 3.418940 | non-monotone; last/first rising |

These are finite-sample ordinary log-log fits. For $\max_wX'$, the exact theorem is stronger than either fitted slope: the asymptotic exponent is exactly $4$, and the normalized maximum is $\Theta(k^{5/2})$. The fitted narrow-width floor exponent near $1.493$ on the algebraic points is consistent with the universal $O(k^{3/2})$ bound, while the optimal narrow-width floor fit is smaller.

Because every measured maximum occurs at the full window, the maximizing width scaling is $w=D+1$ (the large, order-$k^2$ regime for these records) on **all** families. At fixed $k$ every ruler is tied for the maximum: the value is the mark-independent quartic. There is consequently no unique “top ruler” within an algebraic $k$ class; among the optimal sample the maximum values increase through $k=27$, where $X'_{\max}=81,900$ at $w=554$. This fully identifies the source of the positive maximum-over-width result without inventing a mark-dependent ranking.

The fresh-interior-$Q$ cross-checks remain those logged by the numerical component (3,780 sampled widths over all 546 rulers). This component independently recomputed every saved endpoint directly and audited every derived width row exactly, but did not freshly recompute all 380,143 $Q$ values from scratch.

## 9. Scope of the positive result

The positive result is rigorous but specifically a **maximum-over-width/full-window result**. It identifies $w=D+1$ as a certifying width, with $D+1\sim k^2$ on the listed algebraic and optimal constructions. For any Sidon ruler, distinct positive differences already imply $D\ge k(k-1)/2$, so this width is at least of order $k^2$; no optimal-length asymptotic is needed or claimed.

The endpoint theorem alone does **not** establish a $k^{3/2}$ law at $w=\lfloor k^{3/2}\rfloor$ or $w=\lfloor D/2\rfloor$. The separate exact numerical fits in Section 8 do, however, give sample $X'$ exponents $2.456586$ and $1.941274$ at $w=\lfloor k^{3/2}\rfloor$ on the algebraic and optimal points respectively. These supplementary natural-width results are not needed for the verdict. No large-window exclusion or other revision of the kill condition has been introduced: under the condition as actually specified, the endpoint is included and the verdict is unambiguously **OPEN**.

## Files

- `MEETING_01_OPENMATH_part2.md` — this proof/computation component.
- `endpoint_scaling_audit.py` — reproducible exact script, with `# SCRIPT:` header.
- `endpoint_scaling_audit.json` — exact verification results and all 61 listed-ruler endpoint rows.
- `ruler_endpoint_table.csv` — complete raw endpoint table.
- `endpoint_scaling_audit.log` — successful endpoint run output.
- `numerical_results_audit.py` — independent all-row and regression audit, with `# SCRIPT:` header.
- `numerical_results_audit.json` and `numerical_results_audit.log` — successful all-row/fit audit results.
- `family_fit_points_crosschecked.csv` — 57 exact raw fit points accompanying every reported fit.
- `fits_crosschecked.json` — fitted statistics checked independently against those raw points.
