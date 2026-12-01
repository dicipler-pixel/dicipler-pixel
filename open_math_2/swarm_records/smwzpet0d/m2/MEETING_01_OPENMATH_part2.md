# MEETING 01, ROUND 1 continuation — corrected excess recomputation and fits

## Verdict

**The door STAYS OPEN under the fixed kill condition, without revising it.** The corrected excess has a mark-independent full-window value

$$X'(D+1)=\frac{k(k-2)(k^2-1)}6.$$

Since this width is included in every saved profile, every unbounded-$k$ family has $\max_wX'(w)=\Theta(k^4)$, hence grows faster than $k^{3/2}$. Moreover, **COMPUTATION:** all 546 recomputed rulers have their unique maximum precisely at $w=D+1$, so on these tables the displayed formula is $\max_wX'(w)$ itself, not merely a lower bound.

The maximum-over-width fits below agree with that exact growth law. The six-mark census has fixed $k$ and cannot supply an exponent, but the algebraic and optimal tracks each have fitted maximum exponent above $4$ and strictly rising $X'/k^{3/2}$. No $h(N)$ assertion is made.

## 1. Definitions, sources, and exact verification

For $0=a_0<\cdots<a_{k-1}=D$, the actual binary entries are

$$B_{ij}(w)=\mathbf1\{i<j\text{ and }a_j-a_i<w\},\qquad
Q(w)=\|BB^T-B^TB\|_F^2.$$

This report uses only the saved integer $Q$ values and recomputes

$$T(w)=\sum_{i<j,\ a_j-a_i<w}(j-i),\qquad
F(w)=\frac{12T(w)^2}{k(k^2-1)},\qquad X'(w)=Q(w)-F(w).$$

The old weighted $S=M_2+M_3$ is never used. Every integer $w=1,\ldots,D+1$ is included. For the requested half-diameter samples, integer width means $w=\lfloor D/2\rfloor$; the other sample is $w_k=\lfloor k^{3/2}\rfloor=\operatorname{isqrt}(k^3)$.

**COMPUTATION — coverage and checks.**

| item | result |
|---|---|
| RULERS_01.txt | 61/61 normalized increasing rulers; declared $k,D$ and all positive differences verified distinct |
| six-mark homometric profiles | 62 |
| control profiles | 5 |
| algebraic Ruzsa-cut profiles | 468; $k=6,10,12,16,18,22,30,42$ |
| optimal-ruler profiles | 11; $k=17,\ldots,27$ |
| total rulers / width entries | 546 / 380,143 |
| corrected-floor violations $X'<0$ | 0 / 380,143 |
| fresh direct binary $Q,N_2,T$ cross-checks | 3,780 widths on all 546 rulers; 0 mismatches |
| unique maximum at $w=D+1$ | 546 / 546 rulers |

The fresh cross-check constructs new out/in incidence bitsets directly from the marks; it does not call either first-pass implementation. It includes $w=D+1$, both auxiliary widths, the new maximizer, deterministic interior samples, and a digest-selected width. The saved old weighted $S$ fields are ignored. Per-width compact JSON stores $[w,Q,T,N_2,n]$, where the exact excess is $n/[k(k^2-1)]$. Only exact integers and `Fraction` enter comparisons and maxima; floating point is used for displayed decimals and regressions after tabulation.

The input files are `../../smwzp2jg5/m2/results_m2/` (62+5 profiles), `../../smwzp2jg5/m4/algebraic_profiles.jsonl.gz` (the saved first-pass algebraic track), `../../smwzp2jg5/m3/optimal_profiles.json`, and `../../smwzp2jg5/shared/RULERS_01.txt`. SHA-256 values and detailed counts are in `results_part2/verification.json`. The optimal labels and their supplied lengths were checked internally; external optimality itself was not reproved.

As a corrected-floor sanity check, the width-5 counterexample now gives:

| ruler | $Q(5)$ | $T(5)$ | $F(5)$ | $X'(5)$ |
|---|---|---|---|---|
| classic_A | 14 | 5 | 10/7 | 88/7 |
| classic_B | 4 | 4 | 32/35 | 108/35 |

In particular, classic B has $Q=4$ and corrected excess $108/35>0$; the false old floor $40/7$ is not involved.

## 2. PROOF — full-window identity and two-sided maximum bounds

At $w=D+1$, all pairs are present. In zero-based indices,

$$(BB^T)_{ij}=k-1-\max(i,j),\qquad (B^TB)_{ij}=\min(i,j),$$

so $C_{ij}=k-1-i-j$. Therefore

$$Q(D+1)=\sum_{i,j=0}^{k-1}(k-1-i-j)^2=\frac{k^2(k^2-1)}6.$$

Also

$$T(D+1)=\sum_{r=1}^{k-1}r(k-r)=\frac{k(k^2-1)}6,
\qquad F(D+1)=\frac{k(k^2-1)}3,$$

which yields the boxed endpoint formula above. For arbitrary binary $B$, every commutator entry is the difference of two integers in $[0,k]$, so $Q(w)\le k^4$ and $X'(w)\le Q(w)\le k^4$. Thus **for every ruler**, not just these data,

$$\frac{k(k-2)(k^2-1)}6\le\max_{1\le w\le D+1}X'(w)\le k^4.$$

For $k\ge3$, the lower bound is $\sim k^4/6$, proving $\max_wX'=\Theta(k^4)$ on every unbounded family. The normalized lower bound is

$$\frac{\max_wX'}{k^{3/2}}\ge
\frac{(k-2)(k^2-1)}{6\sqrt k}
=\frac{k^{5/2}-2k^{3/2}-k^{1/2}+2k^{-1/2}}6,$$

and is therefore $\Theta(k^{5/2})$ as a lower envelope. This proof alone fixes the verdict. It does **not** assert for unmeasured rulers that no earlier width exceeds the endpoint; uniqueness here is a computation over the 546 profiles.

## 3. Regression method and fit summary

**COMPUTATION.** For each auxiliary measure and each $k$ in the 468-ruler algebraic census, the table takes the best exact value among all cuts/multipliers; `ties` records the number attaining it. The optimal track has one ruler per $k$. For $\max_wX'$, all algebraic rulers with the same $k$ tie because their unique maximum is the endpoint law. Ordinary least squares fits $\log y=c+\alpha\log k$ with an intercept. Intervals use the residual standard error and the two-sided 95% Student $t$ value with $n-2$ degrees of freedom. These are finite-range descriptive fits, not substitutes for the exact asymptotic bound.

The `floor exponent` column fits the exact floor on those same selected points; it is not used in the kill condition. `trend` refers to $X'/k^{3/2}$. “non-monotone; endpoint rising” means the endpoints rise but some successive steps fall; all raw values are printed below.

| family | measure | n | $X'$ exponent | 95% CI | $R^2$ | leave-one-out range | floor exponent | normalized trend |
|---|---|---|---|---|---|---|---|---|
| algebraic_ruzsa_468 | max_w | 8 | 4.185741464 | [4.113755, 4.257728] | 0.999704 | [4.125642, 4.220123] | 3.012654651 | rising |
| algebraic_ruzsa_468 | natural_floor_k_3_over_2 | 8 | 2.456585638 | [2.078840, 2.834331] | 0.976854 | [2.165835, 2.523005] | 1.493392601 | non-monotone; endpoint rising |
| algebraic_ruzsa_468 | floor_D_over_2 | 8 | 3.712596067 | [3.551297, 3.873895] | 0.998112 | [3.669659, 3.768603] | 3.059508438 | rising |
| optimal_17_27 | max_w | 11 | 4.107892380 | [4.101867, 4.113918] | 0.999996 | [4.104352, 4.110206] | 3.004449068 | rising |
| optimal_17_27 | natural_floor_k_3_over_2 | 11 | 1.941274397 | [0.839888, 3.042661] | 0.638524 | [1.767361, 2.144027] | 0.828215314 | non-monotone; endpoint rising |
| optimal_17_27 | floor_D_over_2 | 11 | 4.377622096 | [3.757639, 4.997605] | 0.965926 | [4.237742, 4.551915] | 3.418940430 | non-monotone; endpoint rising |

**Fixed-k family:** all 62 homometric rulers have $\max_wX'=140$ and $\max_wX'/6^{3/2}=9.525793444$. There is only one $k$, so a log-log exponent and a growth trend are not identifiable. The values are constant across rulers, which must not be misreported as a flat asymptotic $k$-trend. The five controls are tabulated for reproduction, not treated as an additional growth family.

### 3.1 Raw maximum-over-width fit points

#### Algebraic Ruzsa cuts (468 rulers)

| $k$ | n | representative (tie count) | $D$ | $w$ | $Q$ | $T$ | floor $F$ | $X'$ | $X'/k^{3/2}$ |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 18 | p7_g3_u1_cut0_b36 (ties 18) | 37 | 38 | 210 | 35 | 70 | 140 | 9.525793444 |
| 10 | 30 | p11_g2_u109_cut0_b100 (ties 30) | 109 | 110 | 1650 | 165 | 330 | 1320 | 41.742065114 |
| 12 | 36 | p13_g2_u155_cut0_b144 (ties 36) | 155 | 156 | 3432 | 286 | 572 | 2860 | 68.800907078 |
| 16 | 48 | p17_g3_u1_cut0_b256 (ties 48) | 257 | 258 | 10880 | 680 | 1360 | 9520 | 148.750000000 |
| 18 | 54 | p19_g2_u1_cut0_b324 (ties 54) | 326 | 327 | 17442 | 969 | 1938 | 15504 | 203.018213621 |
| 22 | 66 | p23_g5_u1_cut0_b484 (ties 66) | 493 | 494 | 38962 | 1771 | 3542 | 35420 | 343.253153333 |
| 30 | 90 | p31_g3_u1_cut0_b900 (ties 90) | 911 | 912 | 134850 | 4495 | 8990 | 125860 | 765.959567640 |
| 42 | 126 | p43_g3_u1805_cut0_b1764 (ties 126) | 1754 | 1755 | 518322 | 12341 | 24682 | 493640 | 1813.578706554 |

The representative is only a lexical tie-break among rulers with identical maximum; `ties = n` reflects the endpoint formula. The complete 468-row table is `results_part2/algebraic_raw.csv`.

#### Optimal rulers (11 rulers)

| $k$ | n | representative (tie count) | $D$ | $w$ | $Q$ | $T$ | floor $F$ | $X'$ | $X'/k^{3/2}$ |
|---|---|---|---|---|---|---|---|---|---|
| 17 | 1 | optimal_Golomb_k17 (ties 1) | 199 | 200 | 13872 | 816 | 1632 | 12240 | 174.625650026 |
| 18 | 1 | optimal_Golomb_k18 (ties 1) | 216 | 217 | 17442 | 969 | 1938 | 15504 | 203.018213621 |
| 19 | 1 | optimal_Golomb_k19 (ties 1) | 246 | 247 | 21660 | 1140 | 2280 | 19380 | 234.004048548 |
| 20 | 1 | optimal_Golomb_k20 (ties 1) | 283 | 284 | 26600 | 1330 | 2660 | 23940 | 267.657336907 |
| 21 | 1 | optimal_Golomb_k21 (ties 1) | 333 | 334 | 32340 | 1540 | 3080 | 29260 | 304.050260395 |
| 22 | 1 | optimal_Golomb_k22 (ties 1) | 356 | 357 | 38962 | 1771 | 3542 | 35420 | 343.253153333 |
| 23 | 1 | optimal_Golomb_k23 (ties 1) | 372 | 373 | 46552 | 2024 | 4048 | 42504 | 385.334637177 |
| 24 | 1 | optimal_Golomb_k24 (ties 1) | 425 | 426 | 55200 | 2300 | 4600 | 50600 | 430.361739531 |
| 25 | 1 | optimal_Golomb_k25 (ties 1) | 480 | 481 | 65000 | 2600 | 5200 | 59800 | 478.400000000 |
| 26 | 1 | optimal_Golomb_k26 (ties 1) | 492 | 493 | 76050 | 2925 | 5850 | 70200 | 529.513564873 |
| 27 | 1 | optimal_Golomb_k27 (ties 1) | 553 | 554 | 88452 | 3276 | 6552 | 81900 | 583.765272181 |

Both normalized columns rise at every successive $k$. The fitted exponents slightly exceed $4$ because the exact factor $k(k-2)(k^2-1)/6$ is not a pure power over a finite interval; the proved asymptotic exponent is $4$.

### 3.2 Raw $X'(\lfloor k^{3/2}\rfloor)$ fit points

#### Algebraic Ruzsa cuts

| $k$ | n | representative (tie count) | $D$ | $w$ | $Q$ | $T$ | floor $F$ | $X'$ | $X'/k^{3/2}$ |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 18 | p7_g3_u1_cut0_b36 (ties 3) | 37 | 14 | 42 | 11 | 242/35 | 1228/35 | 2.387280479 |
| 10 | 30 | p11_g2_u3_cut2_b92 (ties 1) | 92 | 31 | 262 | 53 | 5618/165 | 37612/165 | 7.208459840 |
| 12 | 36 | p13_g2_u155_cut7_b115 (ties 2) | 137 | 41 | 406 | 66 | 396/13 | 4882/13 | 9.034051328 |
| 16 | 48 | p17_g3_u3_cut1_b241 (ties 1) | 241 | 64 | 578 | 118 | 3481/85 | 45649/85 | 8.391360294 |
| 18 | 54 | p19_g2_u5_cut15_b69 (ties 1) | 328 | 76 | 854 | 158 | 49928/969 | 777598/969 | 10.508061362 |
| 22 | 66 | p23_g5_u3_cut12_b386 (ties 1) | 468 | 103 | 1588 | 272 | 147968/1771 | 2664380/1771 | 14.579531971 |
| 30 | 90 | p31_g3_u1_cut18_b438 (ties 2) | 875 | 164 | 2250 | 496 | 15872/145 | 310378/145 | 13.026899000 |
| 42 | 126 | p43_g3_u1805_cut36_b666 (ties 2) | 1760 | 272 | 5638 | 973 | 270494/1763 | 9669300/1763 | 20.149709394 |

Algebraic normalized values: 2.387280, 7.208460, 9.034051, 8.391360, 10.508061, 14.579532, 13.026899, 20.149709.

#### Optimal rulers

| $k$ | n | representative (tie count) | $D$ | $w$ | $Q$ | $T$ | floor $F$ | $X'$ | $X'/k^{3/2}$ |
|---|---|---|---|---|---|---|---|---|---|
| 17 | 1 | optimal_Golomb_k17 (ties 1) | 199 | 70 | 450 | 182 | 8281/102 | 37619/102 | 5.261792202 |
| 18 | 1 | optimal_Golomb_k18 (ties 1) | 216 | 76 | 480 | 218 | 95048/969 | 370072/969 | 5.000963588 |
| 19 | 1 | optimal_Golomb_k19 (ties 1) | 246 | 82 | 630 | 223 | 49729/570 | 309371/570 | 6.553515697 |
| 20 | 1 | optimal_Golomb_k20 (ties 1) | 283 | 89 | 656 | 270 | 14580/133 | 72668/133 | 6.108668714 |
| 21 | 1 | optimal_Golomb_k21 (ties 1) | 333 | 96 | 1070 | 248 | 30752/385 | 381198/385 | 10.288710368 |
| 22 | 1 | optimal_Golomb_k22 (ties 1) | 356 | 103 | 576 | 265 | 140450/1771 | 879646/1771 | 4.813437640 |
| 23 | 1 | optimal_Golomb_k23 (ties 1) | 372 | 110 | 768 | 324 | 26244/253 | 168060/253 | 6.022157145 |
| 24 | 1 | optimal_Golomb_k24 (ties 1) | 425 | 117 | 1032 | 382 | 72962/575 | 520438/575 | 7.698113181 |
| 25 | 1 | optimal_Golomb_k25 (ties 1) | 480 | 125 | 1174 | 378 | 35721/325 | 345829/325 | 8.512713846 |
| 26 | 1 | optimal_Golomb_k26 (ties 1) | 492 | 132 | 874 | 434 | 376712/2925 | 2179738/2925 | 5.621062356 |
| 27 | 1 | optimal_Golomb_k27 (ties 1) | 553 | 140 | 1002 | 443 | 196249/1638 | 1445027/1638 | 6.288056252 |

Optimal normalized values: 5.261792, 5.000964, 6.553516, 6.108669, 10.288710, 4.813438, 6.022157, 7.698113, 8.512714, 5.621062, 6.288056.

These sequences are non-monotone. Their point-estimate exponents are $2.456585638$ (algebraic) and $1.941274397$ (optimal), but the latter has a wide interval $[0.839887680,3.042661114]$. Neither noisy auxiliary fit is needed for the open verdict.

### 3.3 Raw $X'(\lfloor D/2\rfloor)$ fit points

#### Algebraic Ruzsa cuts

| $k$ | n | representative (tie count) | $D$ | $w$ | $Q$ | $T$ | floor $F$ | $X'$ | $X'/k^{3/2}$ |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 18 | p7_g3_u1_cut1_b31 (ties 6) | 38 | 19 | 100 | 20 | 160/7 | 540/7 | 5.248906592 |
| 10 | 30 | p11_g2_u109_cut4_b104 (ties 2) | 97 | 48 | 598 | 95 | 3610/33 | 16124/33 | 15.451080301 |
| 12 | 36 | p13_g2_u155_cut9_b57 (ties 2) | 154 | 77 | 1158 | 187 | 3179/13 | 11875/13 | 21.974469380 |
| 16 | 48 | p17_g3_u3_cut7_b215 (ties 1) | 258 | 129 | 2862 | 351 | 123201/340 | 849879/340 | 39.056939338 |
| 18 | 54 | p19_g2_u5_cut7_b223 (ties 1) | 297 | 148 | 4020 | 466 | 434312/969 | 3461068/969 | 46.771101421 |
| 22 | 66 | p23_g5_u1_cut5_b181 (ties 2) | 500 | 250 | 11040 | 1144 | 237952/161 | 1539488/161 | 92.665145235 |
| 30 | 90 | p31_g3_u1_cut14_b134 (ties 2) | 928 | 464 | 36248 | 2844 | 16176672/4495 | 146758088/4495 | 198.696614248 |
| 42 | 126 | p43_g3_u5_cut38_b920 (ties 1) | 1777 | 888 | 104962 | 7253 | 105212018/12341 | 1190124024/12341 | 354.297374554 |

The algebraic normalized sequence rises strictly; the fitted excess exponent is $3.712596067$.

#### Optimal rulers

| $k$ | n | representative (tie count) | $D$ | $w$ | $Q$ | $T$ | floor $F$ | $X'$ | $X'/k^{3/2}$ |
|---|---|---|---|---|---|---|---|---|---|
| 17 | 1 | optimal_Golomb_k17 (ties 1) | 199 | 99 | 1164 | 324 | 4374/17 | 15414/17 | 12.935792818 |
| 18 | 1 | optimal_Golomb_k18 (ties 1) | 216 | 108 | 1588 | 398 | 316808/969 | 1221964/969 | 16.512996040 |
| 19 | 1 | optimal_Golomb_k19 (ties 1) | 246 | 123 | 1928 | 437 | 10051/30 | 47789/30 | 19.234295624 |
| 20 | 1 | optimal_Golomb_k20 (ties 1) | 283 | 141 | 3070 | 565 | 63845/133 | 344465/133 | 28.956659995 |
| 21 | 1 | optimal_Golomb_k21 (ties 1) | 333 | 166 | 2860 | 569 | 323761/770 | 1878439/770 | 25.349968801 |
| 22 | 1 | optimal_Golomb_k22 (ties 1) | 356 | 178 | 3168 | 700 | 140000/253 | 661504/253 | 25.338326747 |
| 23 | 1 | optimal_Golomb_k23 (ties 1) | 372 | 186 | 3962 | 814 | 15059/23 | 76067/23 | 29.983111407 |
| 24 | 1 | optimal_Golomb_k24 (ties 1) | 425 | 212 | 5968 | 1020 | 20808/23 | 116456/23 | 43.064278002 |
| 25 | 1 | optimal_Golomb_k25 (ties 1) | 480 | 240 | 7068 | 1159 | 1343281/1300 | 7845119/1300 | 48.277655385 |
| 26 | 1 | optimal_Golomb_k26 (ties 1) | 492 | 246 | 7626 | 1267 | 3210578/2925 | 19095472/2925 | 49.243000227 |
| 27 | 1 | optimal_Golomb_k27 (ties 1) | 553 | 276 | 7680 | 1365 | 2275/2 | 13085/2 | 46.633507854 |

The optimal normalized sequence is non-monotone but rises overall from $12.935792802$ to $46.633507854$; the fitted exponent is $4.377622096$.

## 4. Complete 62-ruler and five-control summary tables

All 62 homometric rulers have $k=6$, $Q(D+1)=210$, $T(D+1)=35$, $F(D+1)=70$, $\max X'=140$, and unique $w^*=D+1$. Consequently the compact table below prints each ruler's diameter, maximizing width, and the two requested auxiliary corrected excesses. Exact $Q,T,F$ at those auxiliary widths are in `results_part2/homometric_raw.csv` and the full every-width profiles are in the JSONL artifact.

| ruler | $D$ | $w^*$ | $w_k$ | $X'(w_k)$ | $\lfloor D/2\rfloor$ | $X'(\lfloor D/2\rfloor)$ | $\max X'$ |
|---|---|---|---|---|---|---|---|
| homometric_f01_r1 | 17 | 18 | 14 | 1868/35 | 8 | 468/35 | 140 |
| homometric_f01_r2 | 17 | 18 | 14 | 1868/35 | 8 | 258/35 | 140 |
| homometric_f02_r1 | 18 | 19 | 14 | 748/35 | 9 | 972/35 | 140 |
| homometric_f02_r2 | 18 | 19 | 14 | 888/35 | 9 | 972/35 | 140 |
| homometric_f03_r1 | 19 | 20 | 14 | 748/35 | 9 | 258/35 | 140 |
| homometric_f03_r2 | 19 | 20 | 14 | 888/35 | 9 | 1228/35 | 140 |
| homometric_f04_r1 | 21 | 22 | 14 | 608/35 | 10 | 258/35 | 140 |
| homometric_f04_r2 | 21 | 22 | 14 | 608/35 | 10 | 1228/35 | 140 |
| homometric_f05_r1 | 20 | 21 | 14 | 748/35 | 10 | 388/35 | 140 |
| homometric_f05_r2 | 20 | 21 | 14 | 888/35 | 10 | 388/35 | 140 |
| homometric_f06_r1 | 23 | 24 | 14 | 152/35 | 11 | 388/35 | 140 |
| homometric_f06_r2 | 23 | 24 | 14 | 144/5 | 11 | 388/35 | 140 |
| homometric_f07_r1 | 26 | 27 | 14 | 388/35 | 13 | 388/35 | 140 |
| homometric_f07_r2 | 26 | 27 | 14 | 388/35 | 13 | 388/35 | 140 |
| homometric_f08_r1 | 29 | 30 | 14 | 388/35 | 14 | 388/35 | 140 |
| homometric_f08_r2 | 29 | 30 | 14 | 388/35 | 14 | 388/35 | 140 |
| homometric_f09_r1 | 32 | 33 | 14 | 388/35 | 16 | 388/35 | 140 |
| homometric_f09_r2 | 32 | 33 | 14 | 388/35 | 16 | 388/35 | 140 |
| homometric_f10_r1 | 35 | 36 | 14 | 468/35 | 17 | 388/35 | 140 |
| homometric_f10_r2 | 35 | 36 | 14 | 258/35 | 17 | 388/35 | 140 |
| homometric_f11_r1 | 38 | 39 | 14 | 36/5 | 19 | 388/35 | 140 |
| homometric_f11_r2 | 38 | 39 | 14 | 432/35 | 19 | 388/35 | 140 |
| homometric_f12_r1 | 23 | 24 | 14 | 144/5 | 11 | 972/35 | 140 |
| homometric_f12_r2 | 23 | 24 | 14 | 104/5 | 11 | 972/35 | 140 |
| homometric_f13_r1 | 27 | 28 | 14 | 388/35 | 13 | 258/35 | 140 |
| homometric_f13_r2 | 27 | 28 | 14 | 972/35 | 13 | 1228/35 | 140 |
| homometric_f14_r1 | 29 | 30 | 14 | 258/35 | 14 | 258/35 | 140 |
| homometric_f14_r2 | 29 | 30 | 14 | 1228/35 | 14 | 1228/35 | 140 |
| homometric_f15_r1 | 28 | 29 | 14 | 972/35 | 14 | 972/35 | 140 |
| homometric_f15_r2 | 28 | 29 | 14 | 972/35 | 14 | 972/35 | 140 |
| homometric_f16_r1 | 35 | 36 | 14 | 36/5 | 17 | 258/35 | 140 |
| homometric_f16_r2 | 35 | 36 | 14 | 432/35 | 17 | 1228/35 | 140 |
| homometric_f17_r1 | 37 | 38 | 14 | 36/5 | 18 | 258/35 | 140 |
| homometric_f17_r2 | 37 | 38 | 14 | 432/35 | 18 | 1228/35 | 140 |
| homometric_f18_r1 | 33 | 34 | 14 | 258/35 | 16 | 972/35 | 140 |
| homometric_f18_r2 | 33 | 34 | 14 | 1228/35 | 16 | 972/35 | 140 |
| homometric_f19_r1 | 38 | 39 | 14 | 348/35 | 19 | 972/35 | 140 |
| homometric_f19_r2 | 38 | 39 | 14 | 348/35 | 19 | 972/35 | 140 |
| homometric_f20_r1 | 25 | 26 | 14 | 152/35 | 12 | 468/35 | 140 |
| homometric_f20_r2 | 25 | 26 | 14 | 144/5 | 12 | 258/35 | 140 |
| homometric_f21_r1 | 30 | 31 | 14 | 258/35 | 15 | 388/35 | 140 |
| homometric_f21_r2 | 30 | 31 | 14 | 1228/35 | 15 | 972/35 | 140 |
| homometric_f22_r1 | 31 | 32 | 14 | 258/35 | 15 | 972/35 | 140 |
| homometric_f22_r2 | 31 | 32 | 14 | 1228/35 | 15 | 972/35 | 140 |
| homometric_f23_r1 | 34 | 35 | 14 | 258/35 | 17 | 972/35 | 140 |
| homometric_f23_r2 | 34 | 35 | 14 | 1228/35 | 17 | 972/35 | 140 |
| homometric_f24_r1 | 31 | 32 | 14 | 468/35 | 15 | 468/35 | 140 |
| homometric_f24_r2 | 31 | 32 | 14 | 258/35 | 15 | 258/35 | 140 |
| homometric_f25_r1 | 34 | 35 | 14 | 36/5 | 17 | 388/35 | 140 |
| homometric_f25_r2 | 34 | 35 | 14 | 432/35 | 17 | 388/35 | 140 |
| homometric_f26_r1 | 36 | 37 | 14 | 36/5 | 18 | 972/35 | 140 |
| homometric_f26_r2 | 36 | 37 | 14 | 432/35 | 18 | 972/35 | 140 |
| homometric_f27_r1 | 38 | 39 | 14 | 418/35 | 19 | 388/35 | 140 |
| homometric_f27_r2 | 38 | 39 | 14 | 348/35 | 19 | 972/35 | 140 |
| homometric_f28_r1 | 37 | 38 | 14 | 36/5 | 18 | 388/35 | 140 |
| homometric_f28_r2 | 37 | 38 | 14 | 432/35 | 18 | 388/35 | 140 |
| homometric_f29_r1 | 40 | 41 | 14 | 418/35 | 20 | 388/35 | 140 |
| homometric_f29_r2 | 40 | 41 | 14 | 348/35 | 20 | 388/35 | 140 |
| homometric_f30_r1 | 36 | 37 | 14 | 36/5 | 18 | 388/35 | 140 |
| homometric_f30_r2 | 36 | 37 | 14 | 432/35 | 18 | 972/35 | 140 |
| homometric_f31_r1 | 39 | 40 | 14 | 418/35 | 19 | 468/35 | 140 |
| homometric_f31_r2 | 39 | 40 | 14 | 348/35 | 19 | 258/35 | 140 |

No fit is possible at fixed $k=6$. The normalized maximum is the same $9.525793444$ for every row.

| control | $k$ | $D$ | $w^*$ | $\max X'$ | normalized | $w_k$ | $X'(w_k)$ | $\lfloor D/2\rfloor$ | half-diameter $X'$ |
|---|---|---|---|---|---|---|---|---|---|
| classic_A | 6 | 17 | 18 | 140 | 9.525793444 | 14 | 1868/35 | 8 | 468/35 |
| classic_B | 6 | 17 | 18 | 140 | 9.525793444 | 14 | 1868/35 | 8 | 258/35 |
| control_A | 6 | 31 | 32 | 140 | 9.525793444 | 14 | 468/35 | 15 | 468/35 |
| control_B | 6 | 31 | 32 | 140 | 9.525793444 | 14 | 258/35 | 15 | 258/35 |
| transport_314_witness | 16 | 312 | 313 | 9520 | 148.750000000 | 64 | 133679/340 | 156 | 332431/340 |

The transport witness is exactly the supplied literal diameter-312 set; no diameter-205 substitution or rescaling was invented.

## 5. PROOF — scaling of the corrected floor itself

Because $T(w)$ is nondecreasing and $T(D+1)=k(k^2-1)/6$,

$$\boxed{\max_wF(w)=F(D+1)=\frac{k(k^2-1)}3\sim k^3/3.}$$

So the floor's **global maximum grows as $k^3$**, exactly, not $k^{3/2}$ or $k^2$. Its fitted finite-range exponents at the maximizing endpoints are $3.012654651$ (algebraic) and $3.004449068$ (optimal), consistent with that identity.

A sharper Sidon-specific bound answers the narrow-width question. There are $N_2(w)\le w-1$ close pairs, because their physical differences are distinct integers in $\{1,\ldots,w-1\}$. If an occurring pair has index gap $r$, its $r+1$-mark block contains $r(r+1)/2$ distinct positive integer differences, so its span is at least $r(r+1)/2$. Presence below $w$ forces $r(r+1)/2<w$ and hence $r<\sqrt{2w}$. Therefore, when no smaller trivial cap applies,

$$T(w)=\sum_{\text{close pairs}}r\le(w-1)\sqrt{2w},
\qquad 0\le F(w)\le\frac{24w(w-1)^2}{k(k^2-1)}.$$

(One may replace $w-1$ by $\min\{\binom k2,w-1\}$ and the gap bound by $\min\{k-1,\sqrt{2w}\}$.) Along $w_k=\lfloor k^{3/2}\rfloor$ this gives the exact-asymptotic upper bound

$$F(w_k)=O(k^{3/2}),\qquad \limsup_{k\to\infty}F(w_k)/k^{3/2}\le24.$$

There is no universal matching lower bound at that fixed width: sparse rulers can have no close pairs there. Thus it would be unjustified to assert a universal $k^{3/2}$ **or** $k^2$ law at $w_k$. The actual same-point floor fits are $1.493392601$ (algebraic) and $0.828215314$ (optimal), with raw $T,F$ values printed above. At $\lfloor D/2\rfloor$ the corresponding fits are $3.059508438$ and $3.418940430$. These are empirical family responses, whereas $\max_wF=\Theta(k^3)$ is exact. The heuristic “about $kw$ pairs with index gap up to $w$” ignores Sidonicity and is not a valid universal scaling argument.

The cubic floor does **not** cap the excess at cubic order: $X'=Q-F$, and $Q$ itself is quartic at the full window.

## 6. Positive result: certifying widths and top rulers

**PROOF + COMPUTATION.** The certifying width is $w=D+1$, the full binary incidence matrix. For all 546 measured rulers it is the unique maximizer. For every ruler it supplies the exact quartic lower bound whether or not an unmeasured earlier width could be larger.

- **Algebraic:** the largest table entry is at $k=42$, where all 126 cuts/multipliers tie with $\max X'=493640$. The printed representative is `p43_g3_u1805_cut0_b1764`, with $D=1754$, $w^*=1755$, $Q=518322$, $T=12341$, and $F=24682$. All 126 are valid top rulers; there is no mark-dependent tie-break at the endpoint.
- **Optimal:** the largest supplied entry is `optimal_Golomb_k27`, $D=553$, $w^*=554$, $\max X'=81900$, $Q=88452$, $T=3276$, $F=6552$. Its verified marks are `(0,3,15,41,66,95,97,106,142,152,220,221,225,242,295,330,338,354,382,388,402,415,486,504,523,546,553)`.
- **Six-mark census:** all 62 tie at $\max X'=140$, each at its own $D+1$. The transport control has $k=16$ and $\max X'=9520$ at $w=313$.

For the algebraic cuts, $D$ is $\Theta(k^2)$: Sidonicity gives $D\ge k(k-1)/2$, while the constructed cuts lie in a modulus of size $p(p-1)$ with $k=p-1$. Thus their maximizing width $D+1$ is in the order-$k^2$ large-window regime, not the $k^{3/2}$ regime. For the finite optimal list, the raw $D$ values are printed; no asymptotic optimal-length claim is needed or made.

Applying the condition verbatim — close only if $\max_wX'$ grows slower than $k^{3/2}$ on **every** family, one family at least $3/2$ keeps it open — both unbounded tracks qualify, rigorously at exponent $4$. **FINAL VERDICT: OPEN.**

## 7. Reproduction and artifact guide

Run from `.ultramath/smwzpet0d/m2/`:

```bash
python3 recompute_corrected.py > recompute_run.log 2>&1
python3 validate_corrected.py > validation_run.log 2>&1
python3 make_report.py
```

- `recompute_corrected.py` — exact recomputation, independent ruler/fresh-$Q$ checks, raw CSVs, compact full JSON profiles, and regressions; `# SCRIPT:` header included.
- `validate_corrected.py` — independent artifact audit (explicit-matrix samples and summary/profile consistency); `# SCRIPT:` header included.
- `MEETING_01_OPENMATH_part2.md` — this report.
- `results_part2/corrected_profiles.jsonl.gz` — every recomputed width for every profile ruler, exact compact representation.
- `results_part2/ruler_summaries.json` — exact maxima, argmax lists, auxiliary $Q,T,F,X'$, and fresh-check widths for all 546 rulers.
- `results_part2/all_ruler_raw.csv`, `homometric_raw.csv`, `controls_raw.csv`, `algebraic_raw.csv`, `optimal_raw.csv` — complete raw summary tables.
- `results_part2/family_fit_points.{csv,json}` and `fits.json` — every regression input, exact values, intervals, residual statistics, and normalized sequences.
- `results_part2/RULERS_01_reverification.csv` and `verification.json` — per-ruler checks, source hashes, and totals.
- `results_part2/independent_validation.json` — PASS audit: 1,092 dense-matrix samples, all maxima/profile summaries, Sidon bounds, and six fits.

**Scope:** the full fresh-$Q$ recomputation was sampled at 3,780 widths as requested; the 380,143 stored first-pass $Q$ values themselves were reused. Every ruler, every corrected $T/F/X'$, every maximum, and every reported fit input were recomputed exactly. No literature or $h(N)$ conclusion is inferred from these matrix-metric results.
