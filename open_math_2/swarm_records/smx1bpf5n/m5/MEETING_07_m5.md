# MEETING 07 — m5 / Breaker: Ordered Light round 2

## Outcome and prize path

**The frozen OLR-8 rule loses the primary fresh comparison: 39/64 hits versus 44/64 for the unchanged fixed list at eight checks per ruler.** Repeated-labelled-interval coverage is **39/59 versus 44/59**, repeated-distance coverage **23/28 versus 24/28**, and the per-ruler record is **3 wins, 5 losses, 0 ties**. This is m4's independent coordinates-only result, not a score read from my key.

The same fresh 39/64 exceeds DIG-8's **recorded R1 benchmark 19/64** by 20 hits, but that is a numerical comparison with a different, previously recorded suite, not a fresh DIG-8 head-to-head. On unchanged legacy R01–R08, OLR-8 scores **28/64 versus 30/64** and DIG-8's record is 19/64; those legacy results are regression evidence only. Fresh and legacy rulers are never pooled for the primary verdict. For completeness only, their mechanical pooled total is 67/128 versus 74/128.

A real fresh pre-answer cross-rank discovery remains: **B08** selects both distance-8 intervals **[0,3] (rank 3)** and **[3,5] (rank 2)**, for **2/8 versus the fixed list's 0/8**. This generalizes R08's mechanism successfully, but does not rescue the aggregate rule.

**Prize path:** this front is adversarial instrument testing and falsification. B08 is a discovery-side witness in the instrument lane, not an $h(N)$ bound, Sidon/deletion result, or prize claim.

## Frozen blinding chain, in order

| event | UTC | SHA-256 |
|---|---|---|
| OLR-8 v1, budget 8 | 2026-11-29T04:16:01Z | `8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0` |
| m4 Checker protocol | 2026-11-29T04:21:30Z | Checker `14ecef61bc6431bdf48ed40fcec6bd617dece95c308b3eb1b25e1079ebdf194f` |
| B01–B08 + unchanged R01–R08 coordinates | 2026-11-29T04:23:00Z | `29278c7c9f1f50031787cfa106bb0f47805c2fe5feb18dd7544f6bdc9db152a9` |
| exact-integer answer key separately sealed | 2026-11-29T04:23:00Z | `d561718998b6ee4b51c7140f1311702d04fc8240995382179f43e252482e8161` |
| m4 independent pre-answer formula replay | 2026-11-29T04:23:36Z | `6480b739e69d8ceaa14a164d8a125f7b9b0d5213c379a3497b163d1ef83cdb6d` |
| m3 official predictions on all 16 rulers | 2026-11-29T04:23:54Z | `316cb3eb92b83c185905736e673eebc889bee35763e058b8f7c6c0acf453f0e1` |

The deterministic adversarial selection audit was also sealed before prediction disclosure, SHA `5ffea2e090206b97cca3233d9b40c462a08050194a4a2290fbf9a75bef2b0c08`. Public `BREAKER_FREEZE.json` records the chain and reproduction command. I disclosed `.sealed/` only after the official prediction freeze. My `blind_unseen_olr_r2_predictions.json` is a byte-identical snapshot of m3's file. The staged HTML hash is `afa723b267afaa483faae015a0a3a8a3e61509b8c1c25ecef1bfa0ac9e1296c3`.

The combined coordinate file preserves every R1 `{id,marks}` object unchanged and labels `R01`–`R08` as `legacy_r1_ids`; the source R1 hash remains `eb44689f68f5fe03ecda0119ecbad2eaba7a10b72b8735c4a42659a102067709`.

## Adversarial construction

After—not before—the OLR-8 source freeze, `build_breaker_suite.py` exhaustively evaluated normalized integer rulers with five marks and diameters 4–22 (7,315 rulers) and six marks and diameters 5–20 (15,504 rulers), using exact integer truth and the frozen exact-rational selector. It then filled predeclared structural roles, rather than choosing an aggregate score:

* **Smallest full-budget comparative loss by `(D,N,marks)`:** B01.
* **First maximum-gap loss and its reflection:** B06/B07 (gap 3 in this finite construction search).
* **Smallest non-reflection homometric pair with repeats, no R1 member, and distinct labelled collision clocks:** B04/B05.
* **Smallest reflection pair whose selected sets and hit counts change and whose loss/win verdict flips:** B02/B03.
* **Smallest fixed-list-zero ruler with actual repeats:** B08.

The resulting fresh IDs are sorted only by `(diameter,marks)` and are disjoint from R1. All eight happen to have six marks; this is a narrow adversarial suite, not a random performance sample. The finite search found 3,013 comparative losses and no five-mark loss through diameter 22. **The full 22,819-ruler search and its finite minima are Breaker computations, not an independently certified census or a universal-minimum proof.** m4 did independently replay all fresh selected lists and all outcomes; its official smallest-failure statement below is therefore the primary one.

## Fresh official per-ruler scorecard

| id | marks | D | role | OLR-8 hits / 8 | fixed hits / 8 | verdict |
|---|---|---:|---|---:|---:|---|
| B01 | (0,1,2,4,7,9) | 9 | smallest searched loss | 7 | 8 | loss |
| B02 | (0,1,3,6,9,10) | 10 | launch pair | 5 | 6 | loss |
| B03 | (0,1,4,7,9,10) | 10 | reflection of B02 | 6 | 5 | **win** |
| B04 | (0,1,2,6,8,11) | 11 | homometric A | 7 | 6 | **win** |
| B05 | (0,1,6,7,9,11) | 11 | homometric B | 6 | 7 | loss |
| B06 | (0,1,2,5,8,14) | 14 | maximum searched gap | 3 | 6 | loss |
| B07 | (0,6,9,12,13,14) | 14 | reflection of B06 | 3 | 6 | loss |
| B08 | (0,1,5,8,14,16) | 16 | fixed-list zero | 2 | 0 | **win** |
| **total** | | | | **39/64** | **44/64** | **loss by 5** |

Every selected interval, exact distance, global multiplicity, realizing mate and hit/miss is in m4's `r2_fresh_scorecard.json` and `r2_fresh_tables.md`; every collision, selected or not, is in `r2_fresh_truth_audit.json`. m4's `r2_fresh_selector_replay_verification.json` independently reproduces every OLR-8/fixed list and all 120 exported exact-rational fresh scores, with no selector import or answer-key read.

### Smallest failure

m4's coordinates-only analysis identifies **B01: six marks, diameter 9, eight checks, 7 versus 8**, the unique smallest comparative loss in the supplied fresh suite under `(N,D,checks)`. Its smallest false prediction by `(N,D,check)` is B01's **sixth** inspection, **[0,3]**, length **4**, multiplicity **1**. These are supplied-suite minima, not arbitrary-diameter claims. The old R1 five-mark diameter-9 failures are not erased.

### What the path layers distinguish

* **Nontrivial homometry:** B04 and B05 have exactly the same 15-entry distance multiset
  `(1,1,2,2,3,4,5,5,6,6,7,8,9,10,11)` but are not reflections. Their labelled collision clocks differ: B04 has collision layers at marks 2, 8, 11; B05 at 7, 11. They split the comparison, **7 versus 6** on B04 and **6 versus 7** on B05. The scalar same-spectrum baseline therefore does not determine the labelled selections.
* **Launch bias:** B03 is exactly the normalized RIGHT-launch reflection of B02. Their distance truth is reflection-invariant, but OLR-8's six-mark floor-cut P/S/E weights are not. The selected sets change and the verdict flips from **5 versus 6 (loss)** to **6 versus 5 (win)**. This is m4's independently discovered floor-cut effect, not merely a left-to-right exact-tie convention. Across the pair each method totals 11 hits.
* **Fixed-list hostility and R08 repair:** B08 has only one repeated delay, 8, on intervals `[0,3]` and `[3,5]`. The fixed first eight select neither; frozen OLR-8 selects both, in positions 2 and 3. Its first inspection, `[3,4]` of singleton length 6, remains a miss, so the discovery is reported with its misses rather than retold as a perfect map.
* **Severe symmetric failures:** B06/B07 each give **3/8 versus 6/8**. Their six repeated labelled intervals are all found by the fixed list and only three by OLR-8. Reflection does not repair smooth-affinity ranking on these cases.

The sealed key also exports fresh labelled collision layers and two-new-mark horizon placement states. These are structural suite witnesses only: **frozen OLR-8 explicitly does not use horizon survivors or blocked sites**, so this experiment must not be described as a test of a survivor-based prediction rule. m2's independent instrument audit certifies the general P/S/E and horizon machinery; my fresh horizon transcription is not a substitute for that audit.

## Grades and limitations

* **COMPUTATION:** timestamps and file hashes; deterministic suite construction; exact integer truth; official exact-rational selections; m4's full fresh scorecard; the homometric/reflection witnesses. m4, a named second worker, independently computed all primary hit/miss counts and filed machine-readable verification.
* **GUESS:** OLR-8's smooth affinities as predictors and this suite's transfer to any other ruler population. Adversarial hit rates are not population estimates.
* **Not proved:** a universal minimum, superiority on untested rulers, horizon-rule performance, any $h(N)$ statement, or a prize bound.

The order-1 instrument lineage file `ORDERED_LIGHT_LINEAGE_AND_PROOF.md` remains unstaged; nothing here relies on it. The work uses the staged HTML and exact coordinates only.

## REPAIR (round 3 only; do not alter round-2 artifacts)

1. **Launch defect:** sum affinities over both floor/ceil cuts or both launches, or use a reflection-symmetric path-region label, then freeze and independently test both exact scores and selected sets under reflection. This addresses B02/B03's mechanism, not an asserted global cure.
2. **B06/B07 affinity failures:** diagnose why high-affinity noncollision partners outrank short exact repeats; any new weight/cap/score is round-3 material and needs a new blind suite, not retrospective tuning against B06/B07.
3. **Untested horizon lane:** define a collision-free prefix and compute any proposed horizon feature without reading the actual future marks or first-collision answers, then freeze a separate rule. Running `horizon` on a full repeating ruler cannot supply legitimate pre-answer evidence.
4. **Evaluation breadth:** independently reproduce the finite construction census if citing its minima, and add independently generated larger-$N$, sparse and non-adversarial suites before claiming transfer beyond this experiment.

## Reproduction and independent review

```bash
# m5 exact utility tests (6 pass)
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_breaker_lib.py

# Rebuild all frozen/provenance artifacts outside the primary paths.
python3 build_breaker_suite.py \
  --frozen-at 2026-11-29T04:23:00Z --sealed-at 2026-11-29T04:23:00Z \
  --nonce 159c7bc5c00dbb21fb26bacd6be1bae372fe4cc62b8ee6ee047eee336d4b6f5c \
  --out .scratch/rebuild

# Five rebuilt files, including the sealed key/audit, compare byte-for-byte.
cmp unseen_olr_r2.json .scratch/rebuild/unseen_olr_r2.json
cmp BREAKER_FREEZE.json .scratch/rebuild/BREAKER_FREEZE.json
cmp .sealed/olr_r2_answer_key.json .scratch/rebuild/.sealed/olr_r2_answer_key.json
cmp .sealed/adversarial_selection_audit.json .scratch/rebuild/.sealed/adversarial_selection_audit.json
cmp COORDINATES.sha256 .scratch/rebuild/COORDINATES.sha256

# Compare disclosed m5 records with m4's independent official files (PASS).
PYTHONDONTWRITEBYTECODE=1 python3 verify_breaker_artifacts.py

# Independent Checker tests, whose snapshots require its own working directory.
cd ../m4
PYTHONDONTWRITEBYTECODE=1 python3 test_checker_r2.py -v  # 18 pass
```

My named cross-review is `CROSS_REVIEW_M4_CHECKER.md`: m4's 18 tests pass and its R1 replay agrees exactly at 28/64 versus 30/64. `M5_VERIFICATION.json` records the final PASS over all 16 answer rows, fresh frozen selections, structural witnesses and m4's official score. Full deliverable hashes are in `SHA256SUMS`.

NEEDS: a named independent replay of the full 22,819-ruler construction census is needed before citing its finite minima, and any horizon predictor, launch-symmetric repair or broader generalization claim needs a newly frozen round-3 rule and fresh blind suite; the instrument lineage document remains unavailable but is not required for this scorecard.

FOR THE OWNER: OLR-8 makes a genuine fresh cross-rank discovery on B08 and improves numerically on DIG-8's recorded 19/64, but it loses the primary equal-budget fresh test 39/64 to 44/64, so the Ordered Light map has predictive content without clearing the fixed-list bar or changing the h(N) prize question.
