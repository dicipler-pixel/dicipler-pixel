# Singer raw-gap computation — m5 / d4

## Outcome

**COMPUTATION (finite exact scope):** all requested Singer raw maxima were computed, as were the supplementary rows $q=2,3,8,9,53,59,61,4096$. Every constructed set passed the complete $(v,k,1)$ ordered-difference check. Every claimed maximum has a saved unit, ordered point list, wraparound gap, and unit-coverage certificate. Different-primitive Python constructions replayed all 30 rows. Named external workers replayed every requested row and 29 of the 30 total rows; only the unrequested, trivial $q=2$ row lacks that external flag.

**OPEN (asymptotic scope):** these data neither prove $A_v\ge c(v/k)\log k$ for an infinite family nor find a bounded-ratio family. No universal constant is inferred from the fits below.

The numerical consequence, if an infinite family with an absolute $c>0$ were later proved, would be only $h(N)\ge\sqrt N+\Omega(\log N)$ along the cut lengths $N=v-A_v+1$: a lower-order improvement of the lower construction, not the prize. The finite table alone gives no such asymptotic assertion and makes no upper-bound statement about $h$.

## 1. PROOF — exact Frobenius reduction used for large scans

Let $q=p^e$, let $\alpha$ generate $E=\mathbb F_{q^3}^{\times}$, and put

$$D_\alpha=\{i\bmod v:\operatorname{Tr}_{E/\mathbb F_q}(\alpha^i)=0\},\qquad v=q^2+q+1.$$

Since $\alpha^v\in\mathbb F_q^\times$, trace zero is well defined on exponents modulo $v$. For every $x\in E$,

$$\operatorname{Tr}(x^p)=x^p+x^{pq}+x^{pq^2}=(x+x^q+x^{q^2})^p=\operatorname{Tr}(x)^p.$$

Thus $pD_\alpha=D_\alpha$, and therefore $(Up^j)D_\alpha=UD_\alpha$ and $G_{Up^j}=G_U$ for every unit $U$.

The reduction ratio is exact, not heuristic. First, $p^{3e}=q^3\equiv1\pmod v$. If $r=\operatorname{ord}_v(p)<3e$, then $r$ is a proper divisor of $3e$, so $r\le3e/2$. But $v\mid p^r-1$ would imply

$$v\le p^r-1\le q^{3/2}-1<q^2+q+1=v,$$

a contradiction. Hence $\operatorname{ord}_v(p)=3e$. Multiplication on units is free, so every orbit has exactly $3e$ units. Scanning one representative per orbit scans every possible gap exactly.

For a second primitive element $\beta=\alpha^s$ with $\gcd(s,q^3-1)=1$, one has $\gcd(s,v)=1$ and

$$D_\beta=s^{-1}D_\alpha\pmod v.$$

Consequently $G_U(D_\beta)=G_{s^{-1}U}(D_\alpha)$ and $A_v$ is unchanged. This identity is also the exact relation used by the independent construction.

**COMPUTATION (coverage):** for $q=1024$, $v=3\cdot7\cdot151\cdot331=1{,}049{,}601$, so $\varphi(v)=594{,}000$, not $297{,}000$. There are $594000/30=19{,}800$ Frobenius representatives. A separate brute scan nevertheless checked all $594{,}000$ units and agreed. For $q=4096$, all $279{,}936$ representatives cover all $10{,}077{,}696$ units.

## 2. COMPUTATION — methods and independent checks

* `singer_scan.cpp` (and the 64-bit-field variant `singer_scan64.cpp`) implements polynomial-basis finite-field arithmetic. It verifies that $\alpha$ has order $q^3-1$, constructs the trace-zero set, checks its size and every nonzero ordered difference, verifies $pD=D$, sorts every dilate, and includes the wraparound gap.
* The primitive polynomials are stored exactly in `results/field_polynomials.json`. The `galois` package was used only to supply those polynomials; both scanners independently verify primitivity and the difference-set identity.
* Every row through $q=256$ was scanned over every unit. The $q=1024$ result was computed both by $19{,}800$ representatives and by all $594{,}000$ units. The $q=4096$ scan used all $279{,}936$ representatives with complete orbit coverage.
* `independent_replay.py` uses separate dependency-free Python arithmetic and a different primitive element $\beta=\alpha^s$. It verifies $D_\beta=s^{-1}D_\alpha$ and recomputes gaps: all units through $q=256$, and all Frobenius representatives at $q=1024,4096$. Every per-unit comparison agrees after the proved unit-label permutation.
* Named external provenance is machine-indexed in `results/external_replay_index.json`: m7 independently matched the public-data exhaustive rows through $q=1024$, and m4 independently scanned every $q=4096$ coset from a separate public Singer base. My m5 named replays of m4's coset costs and m1's $q=5$ gaps/moments are in `results/replay_m4_cosets.json` and `results/replay_m1_q5.json`.
* `certify_outputs.py` rechecked all 30 saved sets and witnesses, all unit-file maxima, and full unit/orbit coverage. `results/certification.json` records 30 same-worker second-construction replays and 29 named external replays.

## 3. COMPUTATION — exact raw-gap table

Here $c_q=A_vk/(v\ln k)$. Fractions are exact; logarithmic decimals are 60-digit `Decimal` evaluations rounded to 12 places for display. “Cosets” means complete Frobenius-orbit coverage, not sampling. Full per-row integers, 20–30 decimal diagnostics, witnesses, and hashes are in `results/raw_gap_summary.csv` and the row JSON files.

| $q$ | $A_v$ | average $v/k$ (exact) | $A_vk/v$ (exact) | $c_q$ (approx.) | units scanned / total | external replay |
|---:|---:|---:|---:|---:|---:|:---|
| 2 | 4 | $7/3$ | $12/7$ | 1.560410102789 | 6/6 full | — (supplement) |
| 3 | 7 | $13/4$ | $28/13$ | 1.553671582496 | 12/12 full | m7 |
| 4 | 10 | $21/5$ | $50/21$ | 1.479368891809 | 12/12 full | m7 |
| 5 | 14 | $31/6$ | $84/31$ | 1.512299762268 | 30/30 full | m7 |
| 7 | 22 | $57/8$ | $176/57$ | 1.484879106412 | 36/36 full | m7 |
| 8 | 28 | $73/9$ | $252/73$ | 1.571097843219 | 72/72 full | m7 |
| 9 | 36 | $91/10$ | $360/91$ | 1.718088060277 | 72/72 full | m7 |
| 11 | 48 | $133/12$ | $576/133$ | 1.742853023488 | 108/108 full | m7 |
| 13 | 56 | $183/14$ | $784/183$ | 1.623364887677 | 120/120 full | m7 |
| 16 | 72 | $273/17$ | $408/91$ | 1.582484599306 | 144/144 full | m7 |
| 17 | 91 | $307/18$ | $1638/307$ | 1.845958005719 | 306/306 full | m7 |
| 19 | 98 | $381/20$ | $1960/381$ | 1.717228539010 | 252/252 full | m7 |
| 23 | 128 | $553/24$ | $3072/553$ | 1.747973446518 | 468/468 full | m7 |
| 25 | 159 | $651/26$ | $1378/217$ | 1.949061465994 | 360/360 full | m7 |
| 27 | 172 | $757/28$ | $4816/757$ | 1.909233081715 | 756/756 full | m7 |
| 29 | 191 | $871/30$ | $5730/871$ | 1.934214483061 | 792/792 full | m7 |
| 31 | 209 | $993/32$ | $6688/993$ | 1.943352353165 | 660/660 full | m7 |
| 32 | 198 | $1057/33$ | $6534/1057$ | 1.767948748782 | 900/900 full | m7 |
| 37 | 261 | $1407/38$ | $3306/469$ | 1.937834652488 | 792/792 full | m7 |
| 41 | 326 | $1723/42$ | $13692/1723$ | 2.126085387609 | 1,722/1,722 full | m7 |
| 43 | 297 | $1893/44$ | $4356/631$ | 1.824255314490 | 1,260/1,260 full | m7 |
| 47 | 342 | $2257/48$ | $16416/2257$ | 1.878841143070 | 2,160/2,160 full | m7 |
| 49 | 357 | $2451/50$ | $5950/817$ | 1.861630600833 | 1,512/1,512 full | m7 |
| 53 | 490 | $2863/54$ | $3780/409$ | 2.316894146942 | 2,448/2,448 full | m7 |
| 59 | 522 | $3541/60$ | $31320/3541$ | 2.160286931571 | 3,540/3,540 full | m7 |
| 61 | 568 | $3783/62$ | $35216/3783$ | 2.255563580332 | 2,304/2,304 full | m7 |
| 64 | 568 | $4161/65$ | $36920/4161$ | 2.125549577837 | 2,592/2,592 full | m7 |
| 256 | 3454 | $65793/257$ | $887678/65793$ | 2.431392581995 | 34,560/34,560 full | m7 |
| 1024 | 22134 | $1049601/1025$ | $1080350/49981$ | 3.117977101207 | 594,000/594,000 full; 19,800 cosets also | m7 |
| 4096 | 112664 | $16781313/4097$ | $461584408/16781313$ | 3.306783331366 | 279,936/10,077,696 cosets | m4 |

The seven coordinator values $q=5,7,11,13,17,19,23$ reproduce exactly as $14,22,48,56,91,98,128$, and $q=4$ gives 10. The new requested values are

$$159,172,191,209,198,261,326,297,342,357$$

for $q=25,27,29,31,32,37,41,43,47,49$, followed by $568,3454,22134$ at $q=64,256,1024$. The supplementary $q=4096$ row gives $112664$.

## 4. COMPUTATION — fit, spread, and exact limits of the fit

Set $x_q=(v/k)\ln k$ and $c_q=A_v/x_q$. The reported fit is the descriptive least-squares line through the origin,

$$c_{\rm LS}=\frac{\sum_q A_vx_q}{\sum_qx_q^2}.$$

It is not a maximum-likelihood estimate, a confidence interval, or an asymptotic theorem. Full-precision fits and residual RMSEs are in `results/raw_gap_fits.json`.

| finite row set | $c_{\rm LS}$ | observed per-row $c_q$ spread | location of extrema |
|:---|---:|---:|:---|
| coordinator seven, $q=5,\ldots,23$ | 1.741048116496 | [1.484879106412, 1.845958005719] | min $q=7$, max $q=17$ |
| ten requested new rows, $q=25,\ldots,49$ | 1.907832460986 | [1.767948748782, 2.126085387609] | min $q=32$, max $q=41$ |
| all 23 computed rows through $q=49$ | 1.892497058547 | [1.479368891809, 2.126085387609] | min $q=4$, max $q=41$ |

On the $4^m$ chain the normalized values are

| $q$ | 4 | 16 | 64 | 256 | 1024 | 4096 |
|---|---:|---:|---:|---:|---:|---:|
| $c_q$ | 1.479368891809 | 1.582484599306 | 2.125549577837 | 2.431392581995 | 3.117977101207 | 3.306783331366 |

**COMPUTATION (correction):** the prompt's claimed seven-row range $[1.6,1.9]$ is false: $c_5=1.512299762268$ and $c_7=1.484879106412$. The chain does not support one constant across these six rows. No growth rate beyond the observed values is asserted.

## 5. PROOF / OPEN — what this does and does not imply

**PROOF (conditional transfer only):** if a cyclic Sidon set has a forward gap $G$ from $a$ to $b$, deleting that open arc and cutting there places all $k$ marks in $N=v-G+1$ consecutive integer positions. Translation and reflection do not create an equal positive difference; hence the cut set is an integer Sidon set and $h(N)\ge k$. If an infinite prime-power sequence had $G=A_v\ge c(v/k)\ln k$ with absolute $c>0$, then

$$\sqrt{v-G+1}\le q+\frac12-\frac c2\ln q+o(1),\qquad
h(N)-\sqrt N\ge\frac12+\frac c2\ln q+o(1),$$

which is $\Omega(\log N)$ on that sequence. This is precisely the lower-order lower-construction consequence, not the prize.

**OPEN:** the general raw-gap lower bound remains unproved. These finite maxima do not establish pseudorandomness, do not rule out a different bounded-gap $(v,k,1)$ family, and do not supply any upper-bound assertion for $h$.

## 6. Repairs and negative control

REPAIR: the first field loop incorrectly asserted $\alpha^v=1$. In fact $\alpha^v$ has order $q-1$; the check now verifies $\alpha^v\in\mathbb F_q^\times$ via $(\alpha^v)^{q-1}=1$, while primitivity of $\alpha$ is checked separately.

REPAIR: the first different-primitive gap comparison used the same unit label on both sides and failed at $q=3$. The correct comparison is $G_U(D_\beta)=G_{s^{-1}U}(D_\alpha)$; after this permutation, every saved comparison passed.

REPAIR: an interim narrative typed $c_{16}=1.5484$. The exact JSON value is $1.582484599306$; all final decimals are generated directly from the row JSON, not transcribed.

**COMPUTATION (deliberate false certificate caught):** `results/deliberate_false_q5.json` deliberately claims gap 15 for a genuine $q=5$ point list. The real checker independently recomputed gap 14 and rejected it. `results/deliberate_false_q5_rejection.json` records the violation and also shows that the legitimate certificate has no errors.

## 7. Reproduction and artifact map

* Main table: `results/raw_gap_summary.csv`, `results/raw_gap_summary.json`; fits: `results/raw_gap_fits.json`.
* Code: `singer_scan.cpp`, `singer_scan64.cpp`, `run_batch.py`, `independent_replay.py`, `summarize.py`, `certify_outputs.py`.
* Exact field data and per-row certificates: `results/field_polynomials.json`, `results/q*_scan.json`, `results/q*_units.csv`, `results/q*_replay.json`.
* Full large-unit audit: `results/q1024full_scan.json`, `results/q1024full_units.csv`.
* Verification and provenance: `results/certification.json`, `results/independent_replay.json`, `results/external_replay_index.json`, `results/replay_m4_cosets.json`, `results/replay_m1_q5.json`.
* Commands and dependency note: `REPRODUCE.md`, `reproduce.sh`; hashes: `SHA256SUMS`.

The q=4096 maximum is independently closed by m5's finite-field scan and m4's separate public-base exhaustive scan. Repeating a larger $A_v$ row is therefore less informative than testing whether higher window moments reach the logarithmic scale.

NEEDS: no named replay is outstanding for any requested row; supplemental q=2 remains same-worker-only. The asymptotic raw-gap assertion and bounded-gap counterexample search remain OPEN.
FOR THE OWNER: the best next computation is the full q=64 (U,t) occupancy-histogram experiment at L=267,320,400,481,534 through factorial moments r=19 identified in m4/f36, not another larger maximum; this report gives finite lower-construction data only and no h upper-bound statement.
