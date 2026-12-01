# Rule-maker report: Ball 2 → DIG-8 → blind R1 test

**Outcome.** The labelled Ball 2 layer supports a real pre-answer repeat prediction, including one nontrivial fresh cross-rank collision. The particular frozen heuristic does **not** beat the equal-budget fixed list on the Breaker's adversarial suite: **19/64 hits versus 30/64**, independently checked from coordinates by m5. Repeated-labelled-interval coverage is **19/32 versus 30/32**.

## 1. The two actual maps

**Ball 1 — m1's Face Lab replay:** `.ultramath/smx19l9cf/m1/ball1.py`, `ball1.json`, `ball1.html`, `ball1_summary.md`. The two-ruler replay uses exact fixed-span wall geometry and preserves LEFT/RIGHT labels. `WALL18_A=(0,1,5,7,15,18)` and `WALL18_B=(0,1,3,8,14,18)` have identical integer distance ladders but nearest squared wall distances **5/16 and 5/14**. `COLLIDE09=(0,1,4,7,9)` retains the repeat at distance 3 behind ranks `(1,2)`, `(2,3)` and marks `(1,4)`, `(4,7)`. The zero-padded FFT audit covers the full 12,178-vector census; every bin agrees with integer counting, with worst pre-rounding error `2.665e-15`. m5 independently replayed these facts with its own code (`../m5/ball1_replay.py`, f32).

**Ball 2 — m2's labelled rank-gap map:** `.ultramath/smx19l9cf/m2/ball2.py`, `ball2_audit.json`, `ball2.html`, and own-face `ball2_atlas.json` / `ball2_atlas.html`. Linear fibers retain every `[i,j]`, `j-i`, reflection and all collision mates. Cyclic directed residues, signed steps and L/R directions are a separate layer. Linear E/F homometric rulers separate at distance 2 by rank gaps `[1,2]` versus `[1,1]`; the N24/N14 accepted controls are not misreported as ordinary linear collisions. No FFT is used in Ball 2. m5 independently replayed all six maps and witnesses with its own code (`../m5/ball2_replay.py`, f39), finding zero artifact mismatches. Its full-directed cyclic fibers are distinct from unordered shortest-arc scoring and are not pooled with the linear experiment.

## 2. Frozen prediction rule

The full specification and immutable implementation are `INTERVAL_FREEZE.md` and `dig8_v1_frozen.py`, frozen **2026-11-29T03:20:08Z**, SHA-256 **`85d53294474e0c5782fbb4424884029f9756b43f4042c1e55e1afc8f514788e8`**.

For each rank-gap class, compute the mean `mu[k]` and population variance `v[k]` of its lengths, with `q=1/12` and

    phi(d;k) = exp(-(d-mu[k])^2/(2(v[k]+q))) / sqrt(2*pi(v[k]+q)).

Score a labelled interval `I` by

    S(I) = sum_{J != I, nonnested(I,J)} phi(d(I);j(J)-i(J)).

Inspect the eight highest scores, ties by `(j-i,i,j)`. The comparator is the first eight by increasing `(j-i,i,j)`. A selected interval predicts that its global **linear** distance multiplicity is at least two.

This reads coordinate lengths and coarse class moments, but never tests two realized lengths for equality and never constructs a multiplicity table; a partner contributes only its class summary. Thus multiplicity is still an unseen answer. The earlier NGC rank-class freeze is auxiliary and was not mixed into this interval scorecard; on R1's five/six-mark rulers its class budget would be vacuous.

## 3. Blinding and independent check

* Breaker R1 coordinates frozen **03:23:05Z**, SHA-256 `eb44689f68f5fe03ecda0119ecbad2eaba7a10b72b8735c4a42659a102067709`: `unseen_linear_r1.json` (snapshot).
* Predictions frozen **03:23:32Z before any hit/miss scoring**, SHA-256 `08afa42ef269f119fa730b0e347d9fd335e2d9b807f42a885876d6a4f0f1b264`: `unseen_linear_r1_predictions.json`.
* `unseen_linear_r1_precision_audit.json`: independent 80-decimal-digit numerical replay gives the same selected order and set on every ruler. Truth remains exact integer arithmetic; the numerical check concerns heuristic ranking only.
* m5's independent scorecard, without selector imports or an answer key: `m5_R1_SCORECARD.md`, `m5_official_r1_scorecard.json`, `m5_official_r1_truth_audit.json`; originals and hash provenance are in `CHECKER_PROVENANCE.md`. The current full scorecard SHA-256 is `6dff560f6a76e858aeb7c57dae663a6833cd0e5916ac2b728b30c95249e26ff1`.
* Adapted R2 one-check prefix: input `unseen_linear_r2_budget1.json`, prediction SHA-256 `f332ee4617574311c49e62536a6bcdeb618621f0b41f698743425ac8cd7144dd`, and independent `m5_official_r2_prefix_scorecard.json` (SHA-256 `968124afd1b9cc807f83b55195949b13a0524b6d1b26ff7eb411efa84f8c56e3`). It is scored separately. The earlier census disclosed its expected outcome before m3 read the R2 input, so this is an unchanged-priority audit, not a second blind-discovery claim.

## 4. Fresh result

| ruler | DIG-8 hits / 8 | fixed hits / 8 | verdict |
|---|---:|---:|---|
| R01 | 0 | 4 | loss |
| R02 | 3 | 4 | loss |
| R03 | 4 | 4 | tie |
| R04 | 3 | 4 | loss |
| R05 | 0 | 4 | loss |
| R06 | 3 | 4 | loss |
| R07 | 2 | 4 | loss |
| R08 | **4** | 2 | **win** |
| **total** | **19/64** | **30/64** | **rule loses** |

The record is **1 win, 6 losses, 1 tie**. Exact hit rates are `19/64 = 29.6875%` and `15/32 = 46.875%`. Each R1 ruler has four repeated labelled intervals, hence total coverage is `19/32` versus `15/16`. These are adversarial-suite results, not a population estimate.

**A prediction that worked.** On fresh R08, the frozen rule selected `[3,5]` and `[0,3]`. Their marks are `(7,14)` and `(0,7)` respectively: both have distance **7**, multiplicity **2**, but rank gaps **2 and 3**. The fixed list selects neither and finds only the distance-2 collision; DIG-8 finds both collisions and wins 4/8 to 2/8. This was selected and hash-frozen before the answer was seen, so it is not a post-count display.

## 5. Smallest failures

**Fewest inspections (separate R2 audit): one.** On S01 `(0,1,4,5,7)`, diameter **7**, DIG-8's first priority interval is `[3,4]`, whose length 2 has multiplicity 1: **0/1**. The fixed first interval `[0,1]` has length 1 and collision mate `[2,3]`, so the baseline is **1/1**. One inspection is the minimum nonzero budget. m5 independently checked both outcomes in `m5_official_r2_prefix_scorecard.json`; the blinding caveat above applies and this result is not pooled with R1.

**Full eight-check R1 comparison:** the smallest losses tie at **five marks, diameter 9, eight checks**:

* **R02** `(0,1,3,7,9)`: 3 versus 4 hits. Its third prediction `[0,2]` has length 3 and multiplicity 1.
* **R06** `(0,2,6,8,9)`: 3 versus 4 hits. Its third prediction `[2,4]` also has singleton length 3.

The JSON's R02-first display is only an id tie-break; it does not eliminate R06. The most severe cases are R01/R05 at diameter 15, both 0 versus 4. All hits, misses and all unselected collision mates are preserved in m5's JSON.

**Independent finite-universe strengthening.** m5 then freshly implemented the public formula and exhaustively replayed all **32,192** translated integer rulers of diameters **4..15**, every mark count at least five (`m5_census_independent_audit.json`, `m5_census_replay.out`, hash provenance in `CHECKER_PROVENANCE.md`). Within that exact finite universe it finds **no full-eight comparison loss below D=9**, only R01/R05 as zero-yield comparison failures at D<=15, and **no prefix failure below D=7**, with S01 the unique first-prefix failure at one check. Thus the cited diameters are minima through D=15, not for arbitrary diameter. Frozen R1/R2 priority anchors have zero mismatches. The independent audit finds 1,799 full comparison losses and differences in some older Breaker priority exports, versus the earlier aggregate 1,798; the older total is not used here, and those export differences remain explicitly unreconciled. Hit truth is exact-integer computation; the separately stated double-precision heuristic-selection scope still applies.

## 6. Reproduction and verdict

From this directory:

```bash
python3 -m unittest -v test_dig8.py
python3 synthetic_sanity.py --output synthetic_sanity.json
python3 dig8_v1_frozen.py unseen_linear_r1.json --output regenerated_predictions.json
python3 precision_audit.py unseen_linear_r1.json --output regenerated_precision.json
python3 ../m5/checker.py score unseen_linear_r1.json unseen_linear_r1_predictions.json --budget 8 > regenerated_scorecard.json
```

Seven selector tests pass; m5's 15 tests pass, including 410 randomized comparisons against separate brute-force references. The pre-freeze synthetic sanity result (3720 versus 3639 hits over 670 rulers) did **not** transfer to the adversarial fresh set; it is retained as a warning against calibration-only claims. The Face Lab wall clearance and the Gaussian predictor are heuristic/guide layers, not integer Sidon bounds.

NEEDS: reconciliation of the old Breaker aggregate/priority exports with m5's independent census if the total 1,799 count or non-anchor priority lists are used; any minimum beyond diameter 15, broader transfer claim, or circular scoring requires a new explicitly scoped replay. The current DIG-8 rule should be retained as a falsified baseline, not tuned retrospectively against R1 or R2.

FOR THE OWNER: Ball 2 does read position-aware information that scalar ladders omit, and the frozen protocol produced a genuine fresh labelled prediction on R08. But DIG-8 is not a successful replacement for the fixed inspection list: R1 is 19/64 versus 30/64, with a five-mark diameter-9 full-budget failure at 3/8 versus 4/8, and the separate R2 prefix audit is 0/1 versus 1/1 on a five-mark diameter-7 ruler. The instrument predicts; this rule's claimed advantage fails. No h(N) or prize-bound claim is made.
