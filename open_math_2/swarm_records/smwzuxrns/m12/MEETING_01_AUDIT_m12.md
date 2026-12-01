# MEETING-01 audit — m12 / Front 13: random-Sidon baseline generator

**Outcome (COMPUTATION, finite and algorithm-conditional).** I built two exact-output generators and a 220-ruler panel covering every $k=17,\dots,27$, with 20 distinct successful rulers per order at $D=\lceil 27D_{\mathrm{ref}}/20\rceil$ (the previous D+35% convention). The panel replaces the stalled greedy replay as a usable source of random-looking Sidon test instances. It also shows that the phrase “typical random Sidon ruler” is not distributionally defined: at the same $(k,D,w)$, two valid generators give materially different medians and can reverse the optimal-versus-median ordering.

This is **not** a uniform sampler over Sidon rulers, not a proof about any asymptotic statistic, and not a reassessment of the lead's fixed Q kill condition. It does not assert any $h(N)$ consequence.

## 1. Independent metric and verification protocol

For marks $a_0<\cdots<a_{k-1}$, I used the strict-width binary matrix
$$B_{ij}(w)=1\quad\Longleftrightarrow\quad i<j\ \text{and}\ a_j-a_i<w,$$
$$Q(w)=\|BB^T-B^TB\|_F^2,\qquad T(w)=\sum_{i<j:\ a_j-a_i<w}(j-i),$$
$$X'(w)=Q(w)-\frac{12T(w)^2}{k(k^2-1)},\qquad w=\operatorname{isqrt}(k^3)=\lfloor k^{3/2}\rfloor.$$
This follows the corrected binary-floor convention of the prior Open Math continuation; no old weighted-$S$ value is used. The even-sample median is the exact mean of the 10th and 11th sorted values.

`verify_and_tabulate.py` imports no generator code. For every emitted ruler it independently checks integer type, ordering, endpoints, diameter, and all $k(k-1)/2$ positive differences for distinctness. It computes Q twice, using bit sets and exact signed-`int64` dense matrix multiplication. Here $k\le27$, so no overflow is possible. At $w=D+1$ it also checks
$$T=\frac{k(k^2-1)}6,\qquad Q=\frac{k^2(k^2-1)}6,\qquad X'=\frac{k(k-2)(k^2-1)}6.$$
Result: **PASS, 220/220 distinct panel rulers plus 11 reference rulers**, at both natural and full widths. Every random ruler is present with coordinates and exact numerator/denominator in `raw_xprime_samples.csv`; failed search states are never treated as rulers.

Reference coordinates and lengths come from `smwzp2jg5/m3/rulers_optimal.json` (whose recorded sources are the Wikipedia stable revision, OEIS A003022, and the distributed.net OGR-27 announcement). I re-verified Sidonicity and length, **not historical global optimality**. “Optimal” below is consequently a benchmark label, not a new exhaustive-search certificate.

## 2. Generators (COMPUTATION; exact acceptance)

### A. Random-start min-conflicts, $k=17,\dots,22$

`q_generator.cpp` fixes 0 and D, starts from uniformly shuffled distinct internal coordinates, and changes one internal mark at a time. The exact objective is $\sum_d\binom{n_d}{2}$, where $n_d$ is the number of pairs at distance d. It exhaustively scores all vacant relocations for a conflicted mark, mixes random moves, and restarts. Only a fresh all-differences check permits success. The archived run selected the first 20 distinct successes by sample index from 24 independent starts per order.

| k | D | raw starts | successes | distinct successes |
|---:|---:|---:|---:|---:|
| 17 | 269 | 24 | 24 | 24 |
| 18 | 292 | 24 | 24 | 24 |
| 19 | 333 | 24 | 24 | 24 |
| 20 | 383 | 24 | 24 | 24 |
| 21 | 450 | 24 | 24 | 24 |
| 22 | 481 | 24 | 24 | 24 |

This is an optimization-conditioned ensemble: collision minimization may itself bias X'. Nothing here justifies calling its output uniform.

### B. Finite-field subset/cut/endpoint generator, $k=23,\dots,27$

`algebraic_seeds.py` independently constructs explicit finite fields, primitive polynomials and logarithm tables. It uses Singer difference sets for k=24,26, Bose–Chowla sets for k=23,25,27, and an independently derived Ruzsa CRT family as an alternative base at every order. Prime-power cases $q=25=5^2$ and $q=27=3^3$ are constructed, not copied from a table. Every base passes an ordered modular-difference test.

`materialize_samples.py` chooses a modular unit, translation and uniform $(k-1)$-subset, sorts and normalizes a cyclic cut, and tests a new left or right endpoint. Final coordinates are accepted only after ordinary integer Sidon verification. Duplicate final rulers are rejected inside generation. For the delivered panel:

| k | D | accepted distinct | total attempts | attempts/accept |
|---:|---:|---:|---:|---:|
| 23 | 503 | 20 | 25,606 | 1,280.30 |
| 24 | 574 | 20 | 528 | 26.40 |
| 25 | 648 | 20 | 271 | 13.55 |
| 26 | 665 | 20 | 318 | 15.90 |
| 27 | 747 | 20 | 603 | 30.15 |

These counts belong only to seed 1202026 and the recorded two-family algorithm. They are not nonexistence bounds or intrinsic hardness estimates. The direct random-start search was not claimed complete at k=23–27; the finite-field construction is what closes those sampling gaps.

## 3. Exact median table versus the reference ruler

All entries are $X'(\lfloor k^{3/2}\rfloor)$ with exact Fractions. The last column counts samples **strictly below** the reference value; it is not a probability estimate.

| k | generator | optimal/reference X' | sampled median X' | reference strictly above samples |
|---:|:---|---:|---:|---:|
| 17 | MC | $37619/102=368.81373$ | $15503/48=322.97917$ | 15/20 |
| 18 | MC | $370072/969=381.91125$ | $411109/969=424.26109$ | 3/20 |
| 19 | MC | $309371/570=542.75614$ | $118451/285=415.61754$ | 15/20 |
| 20 | MC | $72668/133=546.37594$ | $361927/665=544.25113$ | 10/20 |
| 21 | MC | $381198/385=990.12468$ | $205938/385=534.90390$ | 20/20 |
| 22 | MC | $879646/1771=496.69452$ | $1052190/1771=594.12196$ | 3/20 |
| 23 | FF | $168060/253=664.26877$ | $49177/44=1117.65909$ | 2/20 |
| 24 | FF | $520438/575=905.10957$ | $429631/460=933.98043$ | 8/20 |
| 25 | FF | $345829/325=1064.08923$ | $2766583/2600=1064.07038$ | 10/20 |
| 26 | FF | $2179738/2925=745.20957$ | $663908/585=1134.88547$ | 1/20 |
| 27 | FF | $1445027/1638=882.18987$ | $4365043/3276=1332.43071$ | 6/20 |

``MC`` = random-start min-conflicts; ``FF`` = finite-field subset/cut/endpoint. Full $w,Q,T$, empirical q10/q25/q75/q90, min/max and exact differences are in `median_summary.csv`, `median_summary.json`, and `median_table.md`. No trend line is fitted across the generator switch.

## 4. Decisive bias control: same k, D and w

To separate generator effects from diameter effects, I drew an independent finite-field control panel at k=17–22 and compared it directly with the MC panel. Here $n=20$ except the FF k=19 panel ($n=10$); coordinate overlap is zero at every order. The exact source table is `ensemble_sensitivity.csv` / `.json`.

| k | reference X' | MC median | FF median | MC−FF | reference > MC median? | reference > FF median? |
|---:|---:|---:|---:|---:|:---:|:---:|
| 17 | 368.81373 | 322.97917 | 553.87010 | -230.89093 | yes | no |
| 18 | 381.91125 | 424.26109 | 546.80805 | -122.54696 | no | no |
| 19 | 542.75614 | 415.61754 | 603.28947 | -187.67193 | yes | no |
| 20 | 546.37594 | 544.25113 | 660.99699 | -116.74586 | yes | no |
| 21 | 990.12468 | 534.90390 | 689.72208 | -154.81818 | yes | yes |
| 22 | 496.69452 | 594.12196 | 924.08413 | -329.96217 | no | no |

The comparison **flips at k=17,19,20**. In particular, the new k=17 MC median differs from the previously recorded 10-ruler greedy median of 383.29, and the k=18 MC median differs from the previously recorded three-ruler value 318.18. Those two old random numbers were not inputs to my computation; my independently recomputed reference values are 368.81373 and 381.91125.

**Scope of the conclusion (COMPUTATION):** random-greedy, min-conflicts, and algebraic-cut baselines cannot be interchanged as if they estimated one universal “typical Sidon” expectation. This weakens the evidentiary interpretation of a baseline only; it does not contradict the corrected-floor theorem, the arrangement-independent full-width maximum, or the exhaustive 70-ruler measurements made by the lead. No new Q route and no prize-route reopening is claimed.

## 5. Negative search results and limitations (COMPUTATION, no completeness claim)

- Plain random-start min-conflicts was fast through k=22 but unreliable at k=23–27 at D+35%; failed states were never counted as samples. This motivated the independent finite-field generator, rather than inflated diameters or duplicated witnesses.
- A distinctness check inside `materialize_samples.py` is essential: different modular parameters can terminate at the same ruler. The first independently verified attempt was stopped by exactly such a duplicate; the delivered generation code rejects it before measurement.
- Single-mark Sidon-preserving random walks did not establish mixing and are not part of the generator. The two panels measure their own algorithms only.
- Twenty observations per order (ten in one control cell) describe the sampled distributions; they do not identify a universal typical law. There is no extrapolation to large k and no exponent estimate.

## 6. Grades and deliverables

- **PROOF (generic acceptance logic):** an ordered integer point set in $[0,D]$ with all positive pair differences distinct is precisely a tested Sidon ruler; exact rational median arithmetic preserves the certificate values. The full-width formulas are elementary finite identities checked independently above.
- **COMPUTATION (verified artifacts):** all constructions, primitive-field instances, Sidon checks, Q/T values, medians, counts and generator-comparison statements in this report, solely at the stated cells and seeds.
- **GUESS:** none used. Any interpretation of either algorithm as sampling a universal “typical” distribution would be a guess and is explicitly not made.

Primary artifacts: `panel_samples.jsonl`, `panel_generation_manifest.json`, `raw_xprime_samples.csv`, `median_summary.csv`, `median_table.md`, `ensemble_sensitivity.csv`, `verification.log`, `ensemble_sensitivity.log`, and `REPRODUCE.md`. Prior-work credit: Singer, Bose–Chowla and Ruzsa constructions; the Open Math smwzp2jg5 metric audit and smwzpet0d corrected-floor continuation; the recorded optimal-coordinate sources above. No GPT/Codex, tree-worker or ball-worker certificate is relied upon here.
