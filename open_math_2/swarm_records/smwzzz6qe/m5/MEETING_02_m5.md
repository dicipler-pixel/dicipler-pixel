# MEETING-02 m5 — uniform certificate-margin normalization

## Outcome

**The Rule R upward break at $k=10$ survives normalization over every actual dual row. Pair-slot is strictly decreasing through $k=9$, and the expanded model-3 certificates are strictly decreasing through $k=10$.** These are exact facts about the finite certificates below, not fitted trends or exact max–min LP optima. No inference to untested $k$ or to a zero limit is made.

Seventeen certificate rows were rebuilt with Python integers/Fractions and freshly replayed exhaustively: nine Rule R rows (including alternate integerizations), five pair-slot rows and three model-3 rows. Every listed argmin was independently rescored from the raw price definitions. Coverage is every cell named in the Meeting-02 frontier plus the finer $k=6,7,8$ Rule R integerizations; this is not a census of every rejected or intermediate trial file in the archive.

## 1. One convention (PROOF: exact algebra)

For a nonnegative integer dual vector $q$ over a fixed row family, let

$$S_q(A)=\sum_r q_r f_r(A),\qquad T(q)=\sum_r q_r.$$

If exhaustive verification gives $\min_A S_q(A)=m>0$, the displayed normalized margin is exactly

$$\mu(q)=\frac{m}{T(q)}.$$

Dividing $q$ by $T(q)$ makes its total price one. Every actual row is included after expansion, with multiplicity when the construction uses a row twice. The reduced Fraction, not its decimal display, is authoritative.

Two expansion details matter:

* At Rule R $(10,54)$, unconditioned prices occur once and every canonical conditioned price occurs at both $(i,a,d)$ and $(k-1-i,D-a,d)$. Thus $T=U+2C=1{,}649{,}215{,}216{,}220$, where $U=350{,}784{,}783{,}798$ and $C=649{,}215{,}216{,}211$.
* For model 3, the original half-mark prices expand to total $2W$. The dirty penalty is identically

$$\beta P(A)=\beta\sum_{i=1}^{k-2}\sum_{a=i}^{D-k+1+i}\mathbf1\{x_i=a\}\big[(R_a-1)+(R_{D-a}-1)\big].$$

It therefore uses rows $(i,a,a)$ and $(i,a,D-a)$. A fixed dual vector carries those prices at **every possible site** $a=i,\ldots,D-k+1+i$, of which there are $D-k+2$, even though a particular atom activates only one site per rank. Consequently

$$T=2W+2(k-2)(D-k+2)\beta,\qquad \beta=2W+1.$$

The normalizer constructs this entire expanded model-3 vector, checks its exact weight sum, and independently evaluates it at the global argmin; it does not merely apply the formula.

## 2. Primary normalized ladders (exact finite COMPUTATION + algebra)

The Rule R ladder uses the finer archived $Q=10^6$ integerizations newly replayed at $k=6,7,8$, m15's stronger named certificate at $k=9$, and the full mirrored certificate at $k=10$. This avoids mistaking coarse early integerization for a margin collapse. Ratios multiply each margin by the reciprocal of the preceding one.

### Rule R

| $k$ | $D$ | minimum $m$ | total actual price $T$ | exact reduced $m/T$ | decimal | ratio to previous |
|---:|---:|---:|---:|---:|---:|---:|
|6|16|35,389|1,000,002|$35389/1000002$|0.03538892922214|—|
|7|24|3,909|1,000,011|$1303/333337$|0.003908957001473|0.11045705782551|
|8|33|693|1,000,000|$693/1000000$|0.000693|0.17728514274751|
|9|43|167,863|999,999,992|$167863/999999992$|0.0001678630013429|0.24222655316436|
|10|54|3,121,321,501|1,649,215,216,220|$3121321501/1649215216220$|0.001892610176223|**11.2747309477505**|

**Conclusion:** not monotone: the $k=10$ certificate is $11.2747309477505$ times the $k=9$ certificate and also exceeds the $k=8$ value. The earlier canonical-price quotient at $k=10$ was $3121321501/1000000000009\approx0.003121321500972$; that alternative denominator omits the second copy of mirrored conditioned rows and is not used in any primary cross-family table.

### Pair-slot

| $k$ | $D$ | minimum $m$ | total price $T$ | exact reduced $m/T$ | decimal | ratio to previous |
|---:|---:|---:|---:|---:|---:|---:|
|5|10|978|9,998|$489/4999$|0.09781956391278|—|
|6|16|531|9,998|$531/9998$|0.05311062212442|0.54294478527607|
|7|24|195|10,007|$195/10007$|0.01948635954832|0.36690136113760|
|8|33|94|10,002|$47/5001$|0.009398120375925|0.48229225949682|
|9|43|803|100,006|$803/100006$|0.008029518228906|0.85437490771830|

**Conclusion:** strictly decreasing at all five tested cells. The final ratio is closer to one than the preceding ratio, but five finite values neither establish a limit nor settle behavior at $k=10$.

### Model 3, including every dirty-penalty price

| $k$ | $D$ | $(W,\beta,D-k+2)$ | minimum $m$ | total actual price $T$ | exact reduced $m/T$ | ratio to previous |
|---:|---:|---:|---:|---:|---:|---:|
|8|33|(10004, 20009, 27)|30|6,502,924|$15/3251462$|—|
|9|43|(9988, 19977, 36)|13|10,088,384|$13/10088384$|0.27932459086939|
|10|54|(9992, 19985, 46)|2|14,728,944|$1/7364472$|0.10537476936046|

Decimals are respectively $4.6133093359233\times10^{-6}$, $1.2886107428107\times10^{-6}$ and $1.3578705981909\times10^{-7}$.

**Conclusion:** strictly decreasing through the three tested cells. These are margins of certificates containing a large safety penalty; they are not comparable as objective-strength values with the unconditioned pair rows, and they are not claimed to be model-3 max–min optima.

## 3. Conservative Rule R integerizations retained separately

These are the four certificates displayed in the prior m3 audit, also freshly replayed here. They are not mixed into the primary ladder above.

| $k$ | $D$ | $m$ | $T$ | exact reduced $m/T$ | decimal |
|---:|---:|---:|---:|---:|---:|
|6|16|34|1,003|$2/59$|0.03389830508475|
|7|24|34|9,997|$34/9997$|0.003401020306091|
|8|33|2|9,996|$1/4998$|0.000200080032013|
|9|43|8|100,010|$4/50005$|0.000079992000800|

Changing integerizations changes a certificate margin even within one cell. Exact normalized values are therefore not interchangeable with the floating column-generation estimates, and “optimal margin” is not claimed. Using the conservative $k=9$ row instead of m15 only makes the subsequent Rule R increase larger; it does not affect its direction.

## 4. Fresh exact verification (COMPUTATION, finite exhaustive)

* Rule R's four conservative rows, three finer rows and m15's $(9,43)$ row were replayed with the separate recursive `independent_verify.cpp` implementation and m15's iterative verifier as appropriate. Counts range from $1{,}365$ to $26{,}978{,}328$; all minima and totals agree.
* The five pair-slot certificates were replayed by direct evaluation of $R_d$ and $R_d+R_e-R_dR_e-1$ on every atom. Their minima and totals agree exactly.
* The new `model3_full_scan.cpp` evaluates $S+\beta P$ on the **full, unreduced domain**, without pruning. It obtains clean/dirty/global data:

| $(k,D)$ | all configurations | clean | minimum clean score | minimum dirty score | global minimum |
|---|---:|---:|---:|---:|---:|
|(8,33)|906,192|8,238|30|19,561|30|
|(9,43)|26,978,328|108,114|13|19,733|13|
|(10,54)|886,322,710|1,776,060|2|19,744|2|

  The clean minima agree with the earlier m3 scans. At $k=10$ the argmin supplied by the earlier certificate is directly rescored by the Python normalizer as well. The large scan is exact signed-integer arithmetic; wide score and total-price products use `__int128`, with checked `int64` storage bounds. Small unreduced cells were checked before the large unreduced run. There is no reflection-reduction claim in this new scanner.
* Rule R $(10,54)$ was independently rerun in this direction using the prior m5 direct-$R_d$, full-domain `__int128` verifier: all $886{,}322{,}710$ configurations, minimum $3{,}121{,}321{,}501$, argmin $(0,1,6,17,28,31,35,44,53,54)$. It uses no reduced enumeration.
* `normalize_certificates.py` then rereads all raw prices and logs, recomputes every total with unbounded integers, recomputes every listed argmin score and exports exact Fractions. It completed with `WROTE 17 certificate rows; all raw totals and listed argmin scores agree exactly.`

The scan timings are incidental and are not used in a mathematical statement. Floating LP values are not used anywhere in the tables above.

## 5. What the normalization does—and does not—decide

1. The monotone-collapse pattern is **refuted for the displayed Rule R sequence**: the increase remains after full-row normalization.
2. Pair-slot and expanded model 3 are **strictly decreasing on their tested ranges**. That is a finite observation, not evidence of an eventual zero margin and not a basis for an asymptotic fit.
3. Certificate choice matters. The primary Rule R ladder is a documented, strong archived choice per cell, not a theorem that no better certificate exists. No exact max–min optimum is inferred from rounding scale or decimal convergence.

## Artifacts and reproduction

- [normalized_certificates.csv](.ultramath/smwzzz6qe/m5/normalized_certificates.csv): all 17 raw normalized rows.
- [normalized_certificates.json](.ultramath/smwzzz6qe/m5/normalized_certificates.json): raw values, exact primary ladders, ratios, provenance paths and SHA-256 hashes of each price and scan input.
- [normalize_certificates.py](.ultramath/smwzzz6qe/m5/normalize_certificates.py): exact reconstruction and independent argmin scoring.
- [model3_full_scan.cpp](.ultramath/smwzzz6qe/m5/model3_full_scan.cpp), [export_model3_prices.py](.ultramath/smwzzz6qe/m5/export_model3_prices.py): model-3 full-domain scorer and exact input exporter.
- [model3_full_scan_10_54.out](.ultramath/smwzzz6qe/m5/logs/model3_full_scan_10_54.out) and [ruleR_m5_full_10_54.out](.ultramath/smwzzz6qe/m5/logs/ruleR_m5_full_10_54.out): the two full $886{,}322{,}710$-configuration outputs.
- [reproduce.sh](.ultramath/smwzzz6qe/m5/reproduce.sh) (`bash reproduce.sh` from this member directory): rebuilds all checkers, repeats every scan, and regenerates both tables. It reads, but never modifies, the cited prior artifacts. The two large Rule R/model-3 scans dominate runtime.
- [SHA256SUMS](.ultramath/smwzzz6qe/m5/SHA256SUMS): hashes of this report, scripts, exact inputs, outputs and tables.

## Credit and scope

Rule R is the tree worker/coordinator construction; the conservative and fine price tables and their separate recursive verifier are prior smwzuxrns m3 work; the stronger $(9,43)$ certificate and iterative verifier are prior m15 work; the mirrored $(10,54)$ certificate and direct full verifier are prior smwzuxrns m5 work. Pair-slot constraints, prices and direct checker are prior smwzuxrns m4 work. Model 3 and its certificates are GPT/Codex and smwzsqfzc m3 work, independently replayed there by m4. This direction's new work is the full-row normalization, exact model-3 expansion, fresh exhaustive replay of all 17 selected rows, and the raw comparison tables.

No 13-mark/$D=105$ enumeration was run or duplicated. All claims are finite and scoped to the listed cells; there are no $h(N)$, prize or priority claims.
