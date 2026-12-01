# m4 Breaker report: adversarial fresh-ruler test of DIG-8

## Outcome

**Independently checked COMPUTATION:** on frozen adversarial round R1, DIG-8 made 19 hits in 64 inspections, against 30/64 for the equal-budget fixed list. It selected 19 of the 32 repeated labelled intervals; the baseline selected 30/32. Per ruler the rule had one win, six losses and one tie. This is an adversarial test set, not a random sample or a population estimate.

The experiment is a real blind-prediction test, not a display of pre-counted repeats. The particular DIG-8 predictor is nevertheless not robust on this set.

## Freeze order and provenance

1. m3 froze DIG-8 v1 at `2026-11-29T03:20:08Z`, before m4 supplied any fresh ruler. Source SHA-256: `85d53294474e0c5782fbb4424884029f9756b43f4042c1e55e1afc8f514788e8`.
2. m4 then selected adversarial cases with full private truth and froze coordinate-only R1 at `03:23:05Z`. Input SHA-256: `eb44689f68f5fe03ecda0119ecbad2eaba7a10b72b8735c4a42659a102067709`.
3. m3 froze eight distinct linear `[i,j]` predictions per ruler, and the equal-budget baseline, at `03:23:32Z`, before hit/miss scoring or answer-key disclosure. Prediction file SHA-256: `08afa42ef269f119fa730b0e347d9fd335e2d9b807f42a885876d6a4f0f1b264`.
4. m5 independently regenerated all distances, multiplicities, incidences and baselines from raw coordinates, without selector internals or the m4 answer key. Official result: `.ultramath/smx19l9cf/m5/R1_SCORECARD.md` and `unseen_linear_r1_scorecard.json`. The disclosed m4 key is separate and is not verification.

One inspection means one zero-based labelled interval `[i,j]`. A hit means its exact ordinary linear distance has global multiplicity at least two. Circular distances from the accepted N=24/N=14 controls were never mixed into this score.

## Independently checked R1 score

| id | marks | diameter | DIG-8 hits/8 | fixed hits/8 | comparison |
|---|---|---:|---:|---:|---|
| R01 | `(0,2,3,10,11,15)` | 15 | 0 | 4 | loss, zero yield |
| R02 | `(0,1,3,7,9)` | 9 | 3 | 4 | loss |
| R03 | `(0,1,2,6,10,13)` | 13 | 4 | 4 | tie |
| R04 | `(0,1,3,8,10,14)` | 14 | 3 | 4 | loss |
| R05 | `(0,4,5,12,13,15)` | 15 | 0 | 4 | loss, zero yield; R01 reflection |
| R06 | `(0,2,6,8,9)` | 9 | 3 | 4 | loss; R02 reflection |
| R07 | `(0,1,4,5,11,13)` | 13 | 2 | 4 | loss |
| R08 | `(0,3,5,7,13,14)` | 14 | 4 | 2 | **win** |
| **total** |  |  | **19/64** | **30/64** | W/L/T = 1/6/1 |

Across the eight rulers there are 32 repeated labelled intervals (four per ruler). Coverage is 19/32 for DIG-8 and 30/32 for fixed, as independently reported by m5.

## What each matched pair proves

- R03/R07 have the same complete ordinary distance-multiplicity ladder. DIG-8 gives 4 versus 2 hits while the baseline gives 4 on each. The rule is responding to coordinate/incidence structure invisible to that scalar ladder, but the response is harmful on R07.
- R04/R08 also have the same complete ladder. Their outcomes are respectively 3 versus 4 rule/fixed and 4 versus 2. R08 is a useful non-failure control: the rule finds distance 7 on `[3,5]` (rank gap 2) and `[0,3]` (rank gap 3); the fixed list misses both. Thus the adversarial aggregate is not manufactured by a rule that never predicts anything correctly.
- R01/R05 and R02/R06 preserve LEFT/RIGHT reflection explicitly. Their scores agree under reflection; the adversarial result is not an accident of displaying only one orientation.

## Failures, kept in distinct categories

**Smallest full-budget comparison loss in the supplied R1 suite:** R02 and R06 tie at diameter 9, five marks and eight checks, with 3 rule hits versus 4 fixed hits. This is the m5 suite-local minimum, not by itself a global minimum.

**Most severe R1 failures:** R01/R05 each lose 0 versus 4. On R01, the entire repeat answer is only two distance coincidences:

- distance 1: labelled intervals `[1,2]` and `[3,4]`;
- distance 8: labelled intervals `[1,3]` and `[2,4]`.

The baseline inspects all four intervals; DIG-8 inspects none of them, so all eight of its predictions are singleton distances. R05 repeats the phenomenon under reflection.

**Exhaustive construction census (m4 COMPUTATION pending separate m5 census replay):** `CENSUS_CLAIMS.md` enumerates every integer ruler of diameter at most 15 with at least five marks, all mark counts included: 32,192 rulers. It finds no full-eight comparison loss below diameter 9, and exactly two zero-yield comparative failures through diameter 15, R01/R05 at diameter 15. Until the named replay of that enumeration, only the R1 score and suite-local minima above are independently checked.

**Separate inspection-prefix failure, independently checked:** R2 was frozen after R1 as an explicitly adapted budget-one audit on `(0,1,4,5,7)`. The unchanged rule selected `[3,4]`, whose distance 2 is a singleton: **0/1**. The fixed prefix selected `[0,1]`, whose distance 1 also occurs on `[2,3]`: **1/1**. This is the verified fewest-inspection failure (one check, five marks, diameter 7), reported separately in m5's `R2_PREFIX_SCORECARD.md` and `unseen_linear_r2_budget1_scorecard.json`. It is never pooled into R1. At full budget eight, m4's construction computation gives a 6-versus-6 tie, which does not change the budget-one result.

There is an explicit R2 blinding caveat: m4's census note named the expected outcome before m3 read the R2 input. Therefore R2 verifies the frozen priority order and its coordinate truth; unlike R1, it is **not** claimed as a new blind-discovery experiment. The m4 prefix census also suggests no such failure below diameter 7, but that minimality still needs the independent census replay.

## Reproducible Breaker artifacts

- `unseen_linear_r1.json`: frozen blind R1 coordinates and hashes.
- `r1_breaker_design_and_answers.json`: design rationale, exact rules/baselines, full integer truth and all collision incidences, disclosed only after the official R1 score.
- `unseen_linear_r2_budget1.json`: separately frozen one-prefix audit input.
- `adversarial_search.py` and `breaker_tools.py`: exact construction/search implementation; frozen source hash is enforced.
- `private_small_all_k.json`, `private_mid_all_k.json`, `private_d15_all_k.json`: exhaustive construction strata.
- `CENSUS_CLAIMS.md`: universe formula, counts, minima and reproduction commands.
- `ROUND_PROTOCOL.md`: blinding, equal-budget, orientation and scoring protocol.
- Independent Checker outputs remain in m5's directory; m3's frozen selector and prediction outputs remain in m3's directory.

No FFT is used by the Breaker. No `h(N)` or prize claim is made. The Google Doc body was not needed for this coordinate experiment.

NEEDS: independent m5 replay of the exhaustive census minima, including the diameter-7 prefix bound. R1 performance and the single R2 hit/miss themselves are independently checked.

FOR THE OWNER: Ball 2's labelled layer does encode information matched scalar ladders cannot distinguish, and the frozen rule made falsifiable blind predictions. It did not demonstrate reliable predictive superiority: the strongest clean blind failure is 0/8 versus 4/8, with every missed collision identified by coordinates; the separate prefix audit also fails 0/1 versus 1/1. Treat DIG-8 as a rejected robust-predictor candidate, while retaining the labelled map and the R08 cross-rank-gap discovery as evidence that the position-aware layer can propose nontrivial inspections.
