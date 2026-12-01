# MEETING 01, ROUND 1 — optimal-ruler track ($k=17,\ldots,27$)

**Status: COMPUTATION, with source-based optimality provenance. No $h(N)$ claim and no prize claim.** The connection-energy companion paper, Beasley v15, Zenodo 23787997, is the owner's prior work, not a novelty claim of this measurement. No literature search was performed for this track.

## Outcome

- Genuine tabulated rulers were obtained for **all 11 orders**, with no exclusions. Every ruler passed an independent local check that its $k(k-1)/2$ positive differences are distinct and that its diameter matches OEIS A003022. Optimality itself is sourced to A003022 and, for order 27, the distributed.net exhaustive-search announcement; I did not redo those exhaustive optimality proofs.
- The exact maxima $\max_w X(w)$ lie between $20.5697$ and $48.1969$. Their log-log fitted exponent is
  $$\alpha=0.634330869,\qquad \operatorname{SE}(\alpha)=0.590494757,$$
  with residual-based 95% interval $[-0.701461075,1.970122813]$, $R^2=0.113648353$. Leave-one-out point estimates range from $0.327105394$ to $0.929854016$.
- At $w=\lfloor k^{3/2}\rfloor$, $w=\lfloor k^{3/2}/2\rfloor$, and $w=\lfloor D/2\rfloor$, $X$ is **negative for every one of the 11 rulers**. A real log-log power-law fit of positive $X$ is therefore undefined at each of these natural scalings.
- The normalized sequence $\max_wX/k^{3/2}$ is non-monotone and is not rising: it starts at $0.344046715$, ends at $0.231948789$, and its fitted log slope is $-0.865669131$ (95% interval $[-2.201461075,0.470122813]$). Thus the descriptive point trend is falling, while the regression is statistically compatible with flat.
- **Per-family verdict:** this track shows no clean $k^{3/2}$ law and supplies no positive ROUND-1 result. The point exponent and every leave-one-out exponent are below $3/2$, but the 95% interval crosses $3/2$ and the fit is weak. Under the pre-registered phrase “clearly below,” this regression alone does **not** certify that stronger statistical conclusion. It neither opens the door with a positive law nor, by itself, resolves the global kill condition.

## Fixed decision rule (recorded before fitting)

The kill condition was kept unchanged: if $X$ grows slower than $k^{3/2}$ on every family, close; the kill fires only if every family's fitted exponent is clearly below $3/2$. Any family with a clean exponent at least $3/2$ for $\max_wX$ or at a natural width scaling keeps the door open. Report fitted exponents, raw tables, uncertainty, and $X/k^{3/2}$ trends. This text also appears before the fits in `verification.log` and `optimal_fits.log`.

## Exact definitions and conventions (COMPUTATION)

For marks $a_1<\cdots<a_k$, $B_{ij}=1$ exactly when $i<j$ and $a_j-a_i<w$. I compute
$$Q(w)=\|BB^T-B^TB\|_F^2
=\sum_{i,j}\bigl(|out_i\cap out_j|-|in_i\cap in_j|\bigr)^2,$$
$$S(w)=\sum_{i<j}(j-i)\max(w-(a_j-a_i),0),\qquad
X(w)=Q(w)-\frac{12S(w)^2}{k(k^2-1)}.$$
The last expression is the literal reading specified for this round. Python integers and `Fraction` preserve every $X$ exactly; each profile stores reduced numerator/denominator as well as the unreduced numerator over $k(k^2-1)$. Floating point is used only for displayed decimals and regressions.

Every integer $w=1,\ldots,D+1$ is included. The main $D/2$ table uses $\lfloor D/2\rfloor$; for odd $D$, the JSON additionally includes $w=\lceil D/2\rceil$. Exact integer formulas are $w_k=\lfloor k^{3/2}\rfloor=\operatorname{isqrt}(k^3)$ and $\lfloor k^{3/2}/2\rfloor=w_k//2$.

For every ruler and every one of the **3,966 widths**, the bit-set $Q$ was checked against a separately constructed integer matrix $B$ and direct `B @ B.T - B.T @ B`. The matrix entries and sums use signed 64-bit integers; their small bounds make overflow impossible here. All 3,966 checks agreed.

### First-rank metric warning (PROOF by explicit counterexample)

The mandatory width-5 reproduction passes:
$$Q_{(0,1,4,10,12,17)}(5)=14,\qquad Q_{(0,1,8,11,13,17)}(5)=4.$$
But for the second ruler, direct summation gives $S(5)=10$, so the claimed floor is $12\cdot10^2/210=40/7>4$ and $X=4-40/7=-12/7$. Hence the asserted universal weighted floor is false for binary incidence $B$, and $X$ must be treated as a signed residual rather than a certified nonnegative excess. This affects interpretation throughout the report; it was not repaired or silently replaced.

## Acquisition and verification (SOURCES + COMPUTATION)

The required skill was used:
```sh
python3 .skill/oeis-query/scripts/oeis.py terms A003022 --count 40
```
A003022 has offset $2,2$. In the saved b-file output, order 17 is output line 16 and order 27 is output line 26. The lengths below match those lines exactly. Sources for marks:

1. [Wikipedia, “Golomb ruler,” known-optimal table, permanent revision 1372745434](https://en.wikipedia.org/w/index.php?title=Golomb_ruler&oldid=1372745434), orders 17–27. Its citations include Shearer and distributed.net.
2. [Nick Berry, DataGenetics, “Inefficient Rulers” (24 February 2013)](https://datagenetics.com/blog/february22013/index.html), orders 17–26.
3. [distributed.net, “The OGR-27 project has been completed” (25 February 2014)](https://blogs.distributed.net/2014/02/25/16/09/mikereed/), order 27; it states exhaustive-search optimality, length 553, and the marks below.
4. [OEIS A003022](https://oeis.org/A003022) and its [b-file](https://oeis.org/A003022/b003022.txt), for optimal diameters. OEIS data are CC BY-SA 4.0.

`source_crosscheck.log` records a fresh automated comparison: 11/11 Wikipedia lists, 10/10 DataGenetics lists, and the primary OGR-27 marks match `rulers_optimal.json` exactly.

| $k$ | $D$ | b-file line | distinct positive differences | local Sidon/diameter | marks |
|---:|---:|---:|---:|:---|:---|
|17|199|16|136 = $\binom{17}2$|PASS|0 5 7 17 52 56 67 80 81 100 122 138 159 165 168 191 199|
|18|216|17|153 = $\binom{18}2$|PASS|0 2 10 22 53 56 82 83 89 98 130 148 153 167 188 192 205 216|
|19|246|18|171 = $\binom{19}2$|PASS|0 1 6 25 32 72 100 108 120 130 153 169 187 190 204 231 233 242 246|
|20|283|19|190 = $\binom{20}2$|PASS|0 1 8 11 68 77 94 116 121 156 158 179 194 208 212 228 240 253 259 283|
|21|333|20|210 = $\binom{21}2$|PASS|0 2 24 56 77 82 83 95 129 144 179 186 195 255 265 285 293 296 310 329 333|
|22|356|21|231 = $\binom{22}2$|PASS|0 1 9 14 43 70 106 122 124 128 159 179 204 223 253 263 270 291 330 341 353 356|
|23|372|22|253 = $\binom{23}2$|PASS|0 3 7 17 61 66 91 99 114 159 171 199 200 226 235 246 277 316 329 348 350 366 372|
|24|425|23|276 = $\binom{24}2$|PASS|0 9 33 37 38 97 122 129 140 142 152 191 205 208 252 278 286 326 332 353 368 384 403 425|
|25|480|24|300 = $\binom{25}2$|PASS|0 12 29 39 72 91 146 157 160 161 166 191 207 214 258 290 316 354 372 394 396 431 459 467 480|
|26|492|25|325 = $\binom{26}2$|PASS|0 1 33 83 104 110 124 163 185 200 203 249 251 258 314 318 343 356 386 430 440 456 464 475 487 492|
|27|553|26|351 = $\binom{27}2$|PASS|0 3 15 41 66 95 97 106 142 152 220 221 225 242 295 330 338 354 382 388 402 415 486 504 523 546 553|

## Raw maximum and normalized table (COMPUTATION)

No fit is supplied without this underlying table. “Normalized” means $(\max_wX)/k^{3/2}$.

| $k$ | $\max_wX$ exact | decimal | argmax $w$ (all ties) | normalized |
|---:|---:|---:|---:|---:|
|17|9839/408|24.115196078|10|0.344046715|
|18|6644/323|20.569659443|11|0.269350846|
|19|1346/57|23.614035088|16|0.285127957|
|20|27774/665|41.765413534|12|0.466951519|
|21|19311/770|25.079220779|12|0.260606412|
|22|71294/1771|40.256352343|16|0.390121962|
|23|6437/253|25.442687747|18|0.230659440|
|24|26931/1150|23.418260870|13|0.199176353|
|25|15664/325|48.196923077|21|0.385575385|
|26|7728/325|23.778461538|11|0.179359230|
|27|53303/1638|32.541514042|16|0.231948789|

There are no argmax ties in these 11 rulers. The maximizing windows are small ($10\le w\le21$), not the much larger $w_k=70,\ldots,140$ windows.

## Natural-width raw table (COMPUTATION)

The entries below are decimal renderings for readability; `optimal_raw_table.csv` and `optimal_fits.log` print the exact fractions, and every rational numerator/denominator is in the JSON. Every entry is strictly negative.

| $k$ | $\lfloor D/2\rfloor$ | $X(\lfloor D/2\rfloor)$ | $w_k$ | $X(w_k)$ exact | decimal | $w_k//2$ | $X(w_k//2)$ decimal |
|---:|---:|---:|---:|---:|---:|---:|---:|
|17|99|-371758.120098|70|-7609203/136|-55950.022059|35|-1609.355392|
|18|108|-541689.969040|76|-4014008/51|-78706.039216|38|-2094.998968|
|19|123|-714711.510526|82|-48682909/570|-85408.612281|41|-2532.252632|
|20|141|-1425773.045110|89|-80401841/665|-120905.024060|44|-2927.381955|
|21|166|-1975504.805190|96|-95942669/770|-124600.868831|48|-3764.592208|
|22|178|-2491573.954830|103|-213597666/1771|-120608.507058|51|-3544.494636|
|23|186|-3053269.352770|110|-707605/4|-176901.250000|55|-5252.229249|
|24|212|-5884708.205220|117|-5394896/23|-234560.695652|58|-6069.461739|
|25|240|-8637965.956920|125|-88411379/325|-272035.012308|62|-7915.662308|
|26|246|-9163417.397610|132|-916962278/2925|-313491.377094|66|-8514.273504|
|27|276|-13030541.807700|140|-523089373/1638|-319346.381563|70|-8524.681929|

## Fits and uncertainty (COMPUTATION)

Ordinary least squares fits $\log y=c+\alpha\log k$, with intercept. Intervals are $\alpha\pm t_{0.975,n-2}\operatorname{SE}(\alpha)$ with $n=11$, df $=9$. They quantify residual scatter conditional on these selected rulers, **not** exhaustive-family uncertainty, uncertainty in sourced optimality, or asymptotic model error. The short order ratio $27/17\approx1.59$ and one ruler per order are important limitations.

| requested statistic | real log-log fit? | fitted exponent | SE | 95% interval | interpretation |
|:---|:---|---:|---:|---:|:---|
|$\max_wX$|yes, all positive|0.634330869|0.590494757|[-0.701461075, 1.970122813]|weak/nonmonotone; $R^2=0.113648353$; no clean 3/2 law|
|$X(w_k)$|**no: negative at all 11 $k$**|—|—|—|no positive power law|
|$X(w_k//2)$|**no: negative at all 11 $k$**|—|—|—|no positive power law|
|$X(\lfloor D/2\rfloor)$|**no: negative at all 11 $k$**|—|—|—|no positive power law|

For diagnostic purposes only, fitting the positive magnitudes $-X$ gives exponents $3.822432960$ at $w_k$ (95% interval [3.305984386, 4.338881534]), $3.781525751$ at $w_k//2$ ([3.368821131, 4.194230371]), and $7.866368075$ at $\lfloor D/2\rfloor$ ([7.267597351, 8.465138799]). These describe growth of negative deficits' magnitudes, **not growth of $X$**, and cannot satisfy the positive kill-condition exception.

### Full-window sanity identity (PROOF + COMPUTATION)

At $w=D+1$, every pair is present. Zero-indexing marks in the incidence matrix, the commutator entries are
$$C_{ij}=(BB^T-B^TB)_{ij}=k-1-i-j.$$
Consequently
$$Q(D+1)=\sum_{i,j=0}^{k-1}(k-1-i-j)^2=\frac{k^2(k^2-1)}6.$$
The computations find that $w=D+1$ is the unique $\arg\max Q$ for each of these 11 rulers. The resulting exact values, from 13,872 at $k=17$ to 88,452 at $k=27$, give diagnostic fitted exponent $4.004449068$ (95% interval [4.004013151, 4.004884985]). This is a check on $Q$, not a claim about $X$. At the same full windows the subtracted term is much larger, explaining why large-window $X$ can be negative despite growing $Q$.

## Files and reproduction

- `measure_optimal.py` — exact measurement, Sidon/length assertions, mandatory reproduction, direct-matrix cross-checks, and all profile generation.
- `fit_optimal.py` — raw-table printing, regressions, uncertainty, normalized trends, and verdict fields.
- `source_crosscheck.py` — independent source re-download and exact mark comparison.
- `rulers_optimal.json` — source metadata and the 11 rulers.
- `a003022_bfile.txt`, `a003022_entry.txt` — required skill outputs.
- `verification.log`, `source_crosscheck.log` — verification logs.
- `optimal_raw_table.csv`, `optimal_summary.json` — exact raw summaries.
- `profiles/optimal_k17.json` through `profiles/optimal_k27.json` — one complete exact JSON profile per ruler, each with all $D+1$ widths and natural-width records.
- `optimal_profiles.json` — all 11 complete profiles combined.
- `optimal_fits.json`, `optimal_fits.log` — fit parameters, raw fit tables, intervals, diagnostics, and verdict.
- `validate_optimal.py`, `validation.log` — independent exact-output consistency audit and SciPy regression cross-check.

From this directory:
```sh
python3 measure_optimal.py
python3 fit_optimal.py | tee optimal_fits.log
python3 source_crosscheck.py | tee source_crosscheck.log  # network provenance recheck
python3 validate_optimal.py | tee validation.log
```
All four scripts begin with the required `# SCRIPT: NAME` line, compile successfully, and were run to completion. The final run of `fit_optimal.py` and all JSON-validity/profile-contiguity checks exited with status zero.
