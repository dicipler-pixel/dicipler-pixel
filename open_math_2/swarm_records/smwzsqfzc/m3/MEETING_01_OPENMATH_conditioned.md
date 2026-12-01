# MEETING-01 / Open Math: conditioned distance budgets through ten marks

**Member:** m3 (direction d3, direct progression and exact dual search).  
**Outcome:** **PROOF** that model 3 has minimum diameter **44 at k=9** and **55 at k=10**, matching the true minima. Thus the pre-fixed verdict is **STAYS OPEN**. The (11,71) computation is unresolved and is labelled partial. No asymptotic, h(N), prize, or priority claim is made.

Credits: the three models and the original (8,33) certificate mechanism are GPT/Codex's; the coordinator's independent k=8 verifications and the supplied model-1 calibration are used as stated in the task. The new k=9 and k=10 integer certificates were computed here. Separately authored exhaustive scanner code from m4 was compiled locally and replayed both new scans, agreeing exactly.

## 1. Exact finite results

| k | model 1 min-D | model 2 | model 3 | true min-D | status of model 3 |
|---:|---:|---:|---:|---:|---|
| 8 | 32 | 33 | 34 | 34 | calibrated/team PROOF; original certificate independently re-enumerated here |
| 9 | 43 | 43 or 44 | **44** | 44 | **new PROOF** |
| 10 | 54 | 54 or 55 | **55** | 55 | **new PROOF** |
| 11 | 67 | 67..72 | 67..72 | 72 | partial only; no decision at 71 |

The model-1 entries and true minima are the calibration in the problem statement, not values recomputed from scratch in this direction. Model 2 was not separately optimized at k=9,10 here; its brackets follow from model 1 <= model 2 <= model 3 and the feasible true-ruler atoms. Writing these as exact model-2 minima would be unjustified.

For k=9, model 1 rules out D<43, and the new certificate rules out D=43. For k=10, model 1 rules out D<54, and the new certificate rules out D=54. The following explicitly checked Golomb rulers give one-atom model-3 feasibility at the next diameter, so no unproved monotonicity of the conditioned model is being used:

```text
k=9,  D=44: 0 1 5 12 25 27 35 41 44   (36 spans, maximum load 1)
k=10, D=55: 0 1 6 10 23 26 34 41 53 55  (45 spans, maximum load 1)
k=11, D=72: 0 1 4 13 28 33 47 54 64 70 72 (55 spans, maximum load 1; upper endpoint only)
```

The k=11 ruler check is only a feasibility check, not a new optimality proof.

## 2. The exact certificate argument

For a ruler A=(0,x_1,...,x_{k-2},D), put h=floor((k-1)/2). Integer prices w_(i,a,d)>=0 are stored only for i=1..h. Define

S(A) = sum_{B in {A,reverse(D-A)}} sum_{i=1}^h sum_d w_(i,B_i,d) (R_d(A)-1).

Reflection merely reindexes valid model-3 tests; it does not assume that the law is reflection-symmetric. Let W=sum w and

P(A) = sum_{i=1}^{k-2} [(R_(x_i)(A)-1)+(R_(D-x_i)(A)-1)],   beta=2W+1.

Every P summand is nonnegative because the two pairs from an interior mark to the endpoints already force one occurrence of each displayed length. Call A clean when P(A)=0. Since every load term in S is nonnegative except for its explicit -1 constants, S(A)>=-2W for every ruler. Therefore:

* on a clean ruler, S+beta P=S;
* on a dirty ruler, P>=1 and S+beta P >= S+2W+1 >= 1.

Consequently, an exhaustive integer check S>=m>0 on clean rulers proves S+beta P>=min(m,1)>0 on **every** ruler. But S+beta P is a nonnegative combination of the model-3 rows E[1{x_i=a}(R_d-1)]<=0 (including their reflected reindexings), so its expectation under any feasible law is <=0. Contradiction. This is the supplied (8,33) dirty-penalty mechanism, here re-derived and extended.

The separator enumerates reflection representatives because S is reflection-invariant. Its early DFS prune is exact: once a placed interior mark has a repeated endpoint-pinned length, every descendant remains dirty and cannot affect the clean minimum. Independent unpruned scans by m4's implementation remove reliance on that prune for the final k=9,10 claims.

## 3. Certificate data (all integers)

| (k,D) | all ordered rulers | clean | clean reflection classes | nonzero prices | W | beta | min clean S | a minimizer |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| (8,33), fresh replay certificate | 906,192 | 8,238 | 4,119 | 299 | 10,004 | 20,009 | 30 | 0 8 9 10 12 13 14 33 |
| (9,43) | 26,978,328 | 108,114 | 54,057 | 572 | 9,988 | 19,977 | **13** | 0 2 3 10 18 24 32 38 43 |
| (10,54) | 886,322,710 | 1,776,060 | 888,030 | 805 | 9,992 | 19,985 | **2** | 0 3 13 21 22 31 39 49 50 54 |

The separate replay of GPT/Codex's original 185-price (8,33) certificate also gave minimum 1 and minimizer (0,1,3,13,19,24,29,33), exactly matching its JSON.

Independent m4-scanner replay output, compiled and run locally:

```text
k 9 D 43 all 26978328 clean 108114 min_clean_score 13 minimizer_count 2 total_price 9988 minimizer 0 2 3 10 18 24 32 38 43
k 10 D 54 all 886322710 clean 1776060 min_clean_score 2 minimizer_count 2 total_price 9992 minimizer 0 3 13 21 22 31 39 49 50 54
```

Certificate SHA-256 values:

```text
c5a706acd0b9b039de5acfc3429b8305c16914b7bf1e77f04c48768dd1f8f636  m3_certificate_9_43.json
6134feb2a7c206546d05f730bbadea3e98d9140fc62c37d16419242b689baadf  m3_certificate_10_54.json
```

These exhaustive exact scans, not a floating LP infeasibility status, are the proof step.

## 4. How the prices were found (COMPUTATION discovery only)

The discovery LP uses sum w=1 to remove scaling and a variable g with g<=S(A) for each generated clean ruler. A compiled exact-support separator returns the lowest-scoring rulers; up to 256 (k<=10) or 128 (k=11) columns are added per round. Floating-point HiGHS is used only in this discovery loop. Final prices are nearest-integer roundings Q*w for Q=10^3,10^4,...; each rounding is subjected to a fresh complete integer scan. The first positive scan is saved.

* At (9,43), Q=1000 gave minimum -11; Q=10000 gave **+13**. This followed 15 master rounds; an exact scan of the Q=100000000 rounded prices also gave +123580, i.e. +0.00123580 in normalized units.
* At (10,54), Q=1000 gave minimum -10; Q=10000 gave **+2**. This followed 26 master rounds; the next full separation was positive (0.0005491270332525).

Every master/separation record and every rounding outcome is in `raw_log_k9D43.json`, `raw_log_k10D54.json`, `rounding_trials_k9D43.json`, `rounding_trials_k10D54.json`, and the two `k*D*.stdout` files. There is no fitted parametric family in this direction, hence no fitted curve or hidden fit residual table. CSV cost tables accompany the JSON certificates.

## 5. Partial (11,71) computation — NOT a verdict

The safe-pruned exhaustive scope has 65,033,528,560 ordered rulers, 102,237,100 clean rulers and 51,118,550 clean reflection classes. Two wall-clock stages reached iteration 52. Representative normalized restricted-master values are:

| iteration | restricted master g | full separation minimum after that price vector |
|---:|---:|---:|
| 31 | 0.002388873546697152 | -0.023965154074652537 (iteration 32) |
| 41 | 0.0009220740733853655 | -0.015366978574028687 (iteration 42) |
| 51 | 0.0003608039274047939 | -0.012894607638430063 (iteration 52) |

The last separation minimizer was (0,3,9,14,20,25,31,42,53,59,71). A positive **restricted** master does not prove infeasibility, while a negative full separation of one price vector does not prove feasibility. The second stage timed out during the iteration-52 master re-solve. No model-3 claim at k=11 is made. Checkpoints and all raw logs are preserved for continuation; the 6,785-column checkpoint is not a certificate.

## 6. Breakers and generalization scope

This direction produced fresh finite certificates, not a proposed scale- or rank-invariant sparse price family. Therefore it does not claim to have passed the moving-parallelogram or near-dense multiple-copy family tests, and none of these finite prices is promoted to an asymptotic formula. Direct generalization of the optimization remains computationally open at k=11. The fixed pre-run criterion is already met independently of that issue by the verified model-3 equality at k=9: **STAYS OPEN**.

## 7. Reproduction and artifact map

Build and check (from this directory):

```bash
g++ -O3 -std=c++17 -pthread m3_separator.cpp -o m3_separator
python3 m3_validate_certificates.py
```

`m3_validate_certificates.py` uses only the Python standard library and exact integers. It checks cost types/ranges/nonnegativity, W and beta, clean status and exact score of every minimizer, the total configuration counts by binomial coefficients, all true-ruler distance multiplicities, certificate hashes, and the independent k=9,10 replay outputs. Its machine-readable output is `m3_validation_summary.json`.

Main artifacts:

* `m3_separator.cpp`: multithreaded exact/float enumerator with safe dirty-branch pruning.
* `m3_colgen.py`: discovery LP, checkpoint/resume, common-denominator rounding, exact rescanning.
* `m3_certificate_9_43.json`, `m3_certificate_10_54.json`: complete integer certificates and float discovery records.
* `m3_costs_9_43.csv`, `m3_costs_10_54.csv`: direct four-column raw price tables.
* `m4_style_replay_9_43.out`, `m4_style_replay_10_54.out`: independently authored scanner's exact output.
* `m3_validate_certificates.py`, `m3_validate.out`, `m3_validation_summary.json`: exact structural validation.
* `checkpoint_k11D71.json`, `k11D71.stdout`, `k11D71_resume.stdout`: scoped unresolved k=11 computation.
