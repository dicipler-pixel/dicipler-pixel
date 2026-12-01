# MEETING-01: conditioned budgets — price extraction and transfer (m4)

## Verdict and scope

**STAYS OPEN, by the preregistered k=9 criterion.** **PROOF:** model 3 has minimum diameter 44 at k=9. m3/d3 discovered the (9,43) integer price certificate; I independently replayed its costs with separate enumeration code. The D=44 feasible atom was also checked directly. This is the only basis for the verdict: none of my transferred (8,33) families succeeds at k=9.

My assigned fronts were price extraction/generalization and the two mandatory breaker tests. I did not run the k=10/11 progression or the SA-depth audit. No claim about $h(N)$, an exponent, a prize, or priority is made. The models and original certificates are GPT/Codex's; the coordinator's independent verifications are background. m3 supplied the new (9,43) certificate, and m2 independently tested the raw zero extension on additional breaker cells.

### Verified ladder within this report

| k | Model 1 minimum | Model 2 minimum | Model 3 minimum | True Sidon minimum |
|---|---:|---:|---:|---:|
| 8 | 32 (team calibration) | 33 (**PROOF**, independently replayed here) | 34 (**PROOF**, independently replayed here) | 34 |
| 9 | 43 (team calibration) | not computed on this front | 44 (**PROOF**, m3 discovery plus independent replay here) | 44 |

The k=9, D=43 exclusion and D=44 atom prove the displayed model-3 value for the two candidates in question. k=10/11 and the model-2 value at k=9 remain outside this report's scope.

## 1. Exact certificate mechanism

For an ordered ruler $A=(0,x_1,\ldots,x_{k-2},D)$, let $R_d(A)$ be its number of spans of length $d$. Define

$$
P(A)=\sum_{i=1}^{k-2}\bigl(R_{x_i}+R_{D-x_i}-2\bigr).
$$

Every summand is nonnegative because the two endpoint spans pin those lengths. Call $A$ **clean** when $P(A)=0$. Any law satisfying model 3 has zero expectation for every such pinned excess, hence is supported on clean rulers. Conversely, every dirty ruler has $P(A)\ge1$.

The certificates use prices for marks $1\le i\le h$, $h=\lfloor(k-1)/2\rfloor$, and score a ruler together with its reflection $A'$. Reflection only reindexes admissible tests; it does not assume that the law is symmetric. For a table $v_{a,d}$, the score tested here is

$$
S_v(A)=\sum_{B\in\{A,A'\}}\sum_{i=1}^{h}\sum_{a,d}v_{a,d}
 \mathbf 1\{B_i=a\}\bigl(R_d(A)-1\bigr).
$$

Let $W$ be the total price. Then $S_v\ge-2W$ on every ruler, so

$$
S_v(A)+(2W+1)P(A)\ge1
$$

whenever either its clean score is at least 1 or it is dirty. Model 3 requires the expectation of both terms to be nonpositive, whereas a positive combined score on every ruler forces a positive expectation. This is the dirty-reduction mechanism used by the original certificate and by m3 at k=9.

For k=8, h=3. For k=9, h=4; the central mark consequently occurs in both orientations of this particular symmetric scoring convention, which is a legitimate choice of nonnegative prices.

## 2. k=8 replay and a simpler exact dual

**PROOF by exact integer enumeration.** `m4_verify_certificates.py` checked the *combined* inequality on all 906,192 ordered configurations, not just the clean support.

| Certificate | Nonzero prices | Total W | Dirty multiplier | Minimum clean score | Minimum combined score, all rulers |
|---|---:|---:|---:|---:|---:|
| Supplied GPT/Codex short certificate | 185 | 8,391 | 16,783 | 1 | 1 |
| New shared-table certificate | 561, from 187 table entries | 9,999 | 19,999 | 9 | 9 |
| New offset-additive variant | 576 | 10,020 | 20,041 | 8 | 8 |

The clean population is 8,238 ordered rulers (4,119 reflection representatives). The shared-table minimizer is $(0,3,8,13,19,24,29,33)$. Its exact minimizer count is two when both orientations are enumerated.

The new simplification is significant structurally: a **mark-independent table**

$$w_{i,a,d}=v_{a,d}$$

suffices, rather than a separate arbitrary length profile for every mark-position event. It uses positions $1\le a\le20$ and lengths $1\le d\le16$, with zero entries elsewhere. Files:

- `m4_exact_conditioned_8_33_shared_profile.json` — all integer prices and source parameters;
- `m4_shared_profile_integer_table.csv` — complete raw 32-by-16 table, including zeros;
- `m4_exact_scores_shared_profile.csv` — exact scores for every clean representative;
- `m4_verification_summary.json` — hashes and full-enumeration replay results.

The global D=32 certificate was also replayed independently: 736,281 tuples, minimum score 94,608, total price 94,579, gap 29, and exactly two reflected minimizers. The supplied 21-atom D=33 global law has exact mass 1 and maximum load 1.

Floating LPs were used only to discover coefficients. Rounded integer coefficients were subsequently scored in exact arithmetic; no floating margin is being promoted to PROOF.

## 3. k=9: independent replay of m3's certificate

**PROOF.** The file `m4_replayed_certificate_9_43.json` contains m3's 572 integer costs and my replay metadata; the source SHA-256 is recorded. My separate C++ recursion obtained:

- all ordered rulers: 26,978,328;
- clean ordered rulers: 108,114;
- total price $W=9,988$;
- dirty multiplier $2W+1=19,977$;
- minimum clean score: **13**, attained twice including reflection;
- one minimizer: $(0,2,3,10,18,24,32,38,43)$.

Thus model 3 is infeasible at D=43. At D=44, the single atom

$$A=(0,1,5,12,25,27,35,41,44)$$

has all 36 positive spans distinct, so it satisfies every global and one-mark-conditioned load row. Model 3 is therefore feasible at 44, and its minimum between the two candidates is exactly 44. Raw output is in `m4_replay_k9_scan.out`, with the summary in `m4_replay_k9_summary.json`.

## 4. What the prices do—and do not—look like

### Global D=32 prices

The exact support is $d=1,\ldots,19,30,31$. Lengths 1–19 carry mass $93,011/94,579$ of the total price, but the two large-length terms prevent a pure-decay description. The raw vector is in `m4_global_8_32_price_table.csv`.

### Conditioned D=33 prices

The supplied short dual occupies 38 mark-position events: 58/62/65 nonzero entries on mark indices 1/2/3, with lengths only through 15 and irregular position windows. Its raw configuration scores are in `m4_supplied_certificate_scores.csv`.

The new shared table has exact rational column rank 16 on its 20 nonzero-position rows. This was checked by Gaussian elimination modulo $1,000,000,007$; full modular column rank proves full rational column rank. Its numerical singular-value energy is **COMPUTATION**, not a certificate:

| Components | Cumulative squared energy |
|---:|---:|
| 1 | 0.7081918559 |
| 2 | 0.7843590282 |
| 4 | 0.8744953406 |
| 8 | 0.9616865714 |

Raw singular values and normalization are in `m4_profile_singular_values.csv`; row/column masses are in `m4_shared_profile_marginals.csv`. Position mass is not monotone in $|a-D/2|$. The shared table is more regular in its *dependencies*, but is not a low-rank exponential or a simple decay law.

### Exact rank-one obstruction

**PROOF.** Consider any event-rank-one family

$$w_{i,a,d}=c_{i,a}q_d,\qquad c_{i,a},q_d\ge0.$$

Write $Q(A)=\sum_dq_dR_d(A)$ and $q_0=\sum_dq_d$. On a clean ruler its score is a nonnegative-coefficient sum of copies of $Q(A)-q_0$. If $Q(A)\le q_0$ on even one clean ruler, that ruler's score is nonpositive, so the family cannot be a strict certificate.

`m4_clean_global_8_33.json` gives an exact rational law on 21 **clean reflection orbits** with mass 1 and $E[R_d]\le1$ for every $d$. Hence $E[Q-q_0]\le0$, and at least one clean atom has $Q\le q_0$. Therefore no event-rank-one family can certify (8,33). This argument deliberately uses a clean-supported global law; an arbitrary global D=33 mixture contains dirty atoms and would not justify the claim.

The same exact clean law has conditional load

$$E[R_{10}\mid x_1=5]=4$$

(zero-based mark index), directly demonstrating that clean support plus global budgets does not imply the one-mark model.

The normalized discovery-LP margins are recorded as **COMPUTATION** in `m4_structured_lp_summary.json`, with complete parameter tables beside them. Shared position-length prices have margin about 0.0014631, and the unrestricted D=33 model about 0.0058182; these numbers were not used in the exact verdict.

## 5. Transfer tests at (9,43): all proposed direct transfers fail

I tested the zero extension and 15 normalized-diameter transfers. Independently for position and length, the source coordinate is mapped from D=33 to D=43 by one of raw, floor, ceiling, or nearest-integer scaling. The same integer table and reflection scoring convention are then used at k=9.

**Exact negative result:** all 16 tables have negative minimum clean score at (9,43), ranging from -741 to -203. None certifies that cell. In particular, the raw zero extension has minimum -203 at

$$(0,1,5,17,19,21,33,35,43).$$

These are exhaustive integer scans of 26,978,328 configurations per cell/table. The results are in `m4_transfer_sweep_9_43.csv` and `.json`; every transferred raw table is beside the sweep. Negative witnesses alone suffice to reject strict separation, while the exhaustive scans also determine the displayed minima.

This kills the proposed direct **families**, not the conditioned-budget route: m3's newly optimized k=9 prices give the positive exact certificate above.

## 6. Mandatory breaker stress tests

### Moving parallelogram

The exact planted instance used for all 16 transfer maps has b=2 separation, q=4, k=8, D=7,400 and 44 atoms. `m4_breaker_tests.py` independently checked:

- every atom has exactly two doubled lengths, at the prescribed rank separation;
- every atom passes both pointwise subset-tail systems;
- every one-mark conditional expected slot load is at most 1.

Thus the uniform atom law is genuinely model-3 feasible. A strict price separator cannot be positive on every atom.

For every one of the 16 transfers, **every atom score is nonpositive**. The raw position maps give score 0; the diameter-scaled position maps give strictly negative constant/rational-mean scores. Therefore all 16 are **DEAD as universal support-exclusion families**. This does not invalidate their separate finite (8,33) certificates. The full integer scores and means are in `m4_breaker_family_scores.csv`, and all exact atoms are in `m4_breaker_instances.json`.

m2/d4 independently tested the raw shared-table zero extension on additional q and rank-band cells and obtained zero scores; that independent replay is consistent with this result.

### Near-dense multiple-copy examples

I reconstructed the three reflected-mixture witnesses from the supplied prime-251 affine records and directly checked their exact doubled-mean tails:

| Parent | K | D | Signed gain $K^2-D$ | Load at copy modulus | Minimum doubled lower/upper tail slack |
|---|---:|---:|---:|---:|---:|
| Singer | 268 | 69,657 | 2,167 | 16 | 11 / 0 |
| Bose | 267 | 69,210 | 2,079 | 16 | 35 / 0 |
| Ruzsa | 266 | 69,867 | 889 | 16 | 15 / 0 |

All 16 transferred profiles have nonpositive scores on all three atoms; raw/raw assigns zero and scaled variants assign the negative integers recorded in the raw CSV. No positive separator is smuggled through these tests.

Crucially, these are **not model-2/model-3 counterlaws**: each already has unconditional load 16 at its fixed copy modulus. They test naive signed-gain/rank-window reasoning, not the feasibility of a conditioned Farkas certificate. Codex's separate construction-specific ceiling is $\limsup (K^2-D)/K^{3/2}\le2/\sqrt{b(b+2)}$; I cite that result with credit and do not claim an independent asymptotic audit from these three finite replays.

## 7. Status labels and unresolved work

- **PROOF:** the exact k=8 global/conditioned replays; the new integer (8,33) certificates; the clean-supported global law and rank-one obstruction; the independently replayed model-3 minimum 44 at k=9; the exact finite negative transfer witnesses and planted-instance properties.
- **COMPUTATION:** LP discovery margins and floating spectra. Exact integer scoring, not these numbers, carries every positive certificate claim.
- **GUESS:** none.
- **Dead proposed families:** event-rank-one families at (8,33); all 16 direct diameter transfers at (9,43); all 16 as universal support separators on the moving-parallelogram instance.
- **Open beyond scope:** transferable sparse families that actually succeed at a new near-minimum cell; k=10/11 model-3 thresholds; asymptotic conclusions.

### Main reproducibility scripts

- `m4_verify_certificates.py` — independent all-configuration exact k=8 verification.
- `m4_price_lab.py`, `m4_shared_profile_extract.py`, `m4_exactify_rounded.py` — discovery and exact integer reconstruction.
- `m4_clean_global_law.py` — exact clean-orbit law and conditional overload.
- `m4_fixed_table_scan.cpp`, `m4_transfer_sweep.py` — exact direct-transfer scans.
- `m4_breaker_tests.py` — both breaker classes and all 16 score maps.
- `m4_generic_exact_scan.cpp`, `m4_replay_k9.py` — independent k=9 replay.
- `m4_pattern_analysis.py` — raw pattern tables, spectra and modular rank.
