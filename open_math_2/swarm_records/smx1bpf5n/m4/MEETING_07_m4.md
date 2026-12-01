# MEETING 07 — m4 independent Checker: Ordered Light round 2

## Outcome

**Frozen OLR-8 v1 loses the primary fresh equal-budget test.** On B01–B08 it
records **39 hits in 64 checks**, while the fixed list records **44/64**.
Repeated-labelled-interval coverage is **39/59 versus 44/59**, distinct
repeated-distance coverage is **23/28 versus 24/28**, and the per-ruler record
is **3 wins, 5 losses, 0 ties**. This is a negative result for the frozen
success bar, not a display-generated victory.

The same frozen rule improves the unchanged R01–R08 regression from DIG-8's
recorded **19/64** to **28/64**, but still trails the fixed **30/64**. The
transparent fresh-plus-legacy pool is **67/128 versus 74/128**; it is reported
for reconciliation only and is not the primary endpoint. DIG-8's historical
19/64 is never pooled into a new denominator.

**Prize path:** instrument-building and falsification only. Nothing here proves
an h(N) bound, a deletion coefficient, or any other prize-path claim. The
pre-test predictive formula was a **GUESS**; the selections, truth audits, and
comparisons below are **COMPUTATION** on the stated rulers.

## Blind and frozen provenance

| object | UTC | SHA-256 |
|---|---|---|
| OLR-8 v1 selector | rule freeze 2026-11-29T04:16:01Z | `8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0` |
| m4 Checker protocol/code | 2026-11-29T04:21:30Z | `14ecef61bc6431bdf48ed40fcec6bd617dece95c308b3eb1b25e1079ebdf194f` |
| public blind coordinates | 2026-11-29T04:23:00Z | `29278c7c9f1f50031787cfa106bb0f47805c2fe5feb18dd7544f6bdc9db152a9` |
| m4 independent pre-answer prediction replay | 2026-11-29T04:23:36Z | `6480b739e69d8ceaa14a164d8a125f7b9b0d5213c379a3497b163d1ef83cdb6d` |
| m3 official frozen predictions | 2026-11-29T04:23:54Z | `316cb3eb92b83c185905736e673eebc889bee35763e058b8f7c6c0acf453f0e1` |

The Breaker froze its answer key separately at 04:23:00Z. I did **not** read the
sealed directory or any answer-key file, including after unseal was authorized.
All truth below is recomputed directly from the public integer coordinates.
The official full coordinate and prediction files were copied byte-for-byte to
`r2_blind_coordinates.json` and `r2_official_predictions.json`; their hashes
still match the table. `split_fresh_r2.py` selects exactly the declared B01–B08
`fresh_ids` and preserves their coordinate/prediction values unchanged.

`selector_replay_r2.py` independently implements the frozen formula using all
ordered candidate/partner pairs and exact `Fraction` arithmetic, without
importing or executing m3's selector. `r2_selector_replay_verification.json`
records that every official rule/fixed selection **and every exported exact
score** matches on all 16 rulers. This includes agreement with m4's earlier
pre-answer prediction digest.

## Primary fresh scorecard (COMPUTATION)

| method | checks | hits | misses | exact hit rate | repeated intervals selected / total | repeated distances selected / total | rulers with any hit |
|---|---:|---:|---:|---:|---:|---:|---:|
| OLR-8 | 64 | 39 | 25 | 39/64 | 39/59 | 23/28 | 8/8 |
| fixed | 64 | 44 | 20 | 11/16 | 44/59 | 24/28 = 6/7 | 7/8 |
| OLR-8 − fixed | 0 | −5 | +5 | −5/64 | −5/59 | −1/28 | +1 ruler |

The budget is exactly eight distinct valid labelled intervals per ruler. The
fixed comparator was independently regenerated as the first eight intervals in
increasing `(j-i,i,j)` and the supplied comparator was required to match.
Repeated-labelled-interval coverage counts all distinct selected intervals of
multiplicity at least two, not just distinct delays; the latter is shown
separately.

| id | marks | N | D | OLR-8 hits | fixed hits | repeated intervals total | comparison |
|---|---|---:|---:|---:|---:|---:|---|
| B01 | (0,1,2,4,7,9) | 6 | 9 | 7/8 | 8/8 | 11 | loss |
| B02 | (0,1,3,6,9,10) | 6 | 10 | 5/8 | 6/8 | 9 | loss |
| B03 | (0,1,4,7,9,10) | 6 | 10 | 6/8 | 5/8 | 9 | **win** |
| B04 | (0,1,2,6,8,11) | 6 | 11 | 7/8 | 6/8 | 8 | **win** |
| B05 | (0,1,6,7,9,11) | 6 | 11 | 6/8 | 7/8 | 8 | loss |
| B06 | (0,1,2,5,8,14) | 6 | 14 | 3/8 | 6/8 | 6 | loss |
| B07 | (0,6,9,12,13,14) | 6 | 14 | 3/8 | 6/8 | 6 | loss |
| B08 | (0,1,5,8,14,16) | 6 | 16 | 2/8 | 0/8 | 2 | **win** |

Every selected interval, exact distance, global multiplicity, realizing
intervals, collision mates, rank gap, reflection, and hit/miss flag appears in
`r2_fresh_scorecard.json`. `r2_fresh_tables.md` lists all 128 inspections in
frozen order in compact `[i,j]:distance/multiplicity/H-or-M` notation.
`r2_fresh_truth_audit.json` independently enumerates every collision, including
unselected ones. The analogous complete 16-ruler artifacts are
`r2_combined_scorecard.json` and `r2_combined_truth_audit.json`.

### Direct legacy comparison

| suite | DIG-8 | OLR-8 | fixed | OLR-8 per-ruler record |
|---|---:|---:|---:|---|
| unchanged R01–R08, 8 checks each | 19/64 | 28/64 | 30/64 | 1 win, 2 losses, 5 ties |

OLR-8's legacy coverage is 28/32 versus fixed 30/32. R02 and R06 improve from
DIG-8's 3 hits to 4, though neither is all-hit. R08 remains a win (3 versus 2),
and R03/R07 are the two losses. The fresh 39/64 is numerically above DIG-8's
19/64 at the same total check count but on different rulers; only the unchanged
R1 row is a direct same-suite improvement measurement.

## What the ordered layers found—and what they missed

**B08 is a genuine pre-answer cross-rank discovery.** Its only repeated distance
is 8, with exactly two realizations:

* `[0,3]`: `a[3]-a[0] = 8-0 = 8`, rank gap 3;
* `[3,5]`: `a[5]-a[3] = 16-8 = 8`, rank gap 2.

These are the same labelled cross-rank pattern as round 1's R08 discovery, now
at distance 8. The frozen selector chose them second and third, before any
multiplicity was supplied, while all eight fixed-list intervals have
multiplicity one. Thus the ordered labelled layer has real discovery content
even though its aggregate score loses.

`r2_structure_analysis.json` checks structural relations directly from the
coordinates:

* **B02/B03 are normalized reflections.** Reflecting B02's selected set into
  B03 differs from B03's actual selection by one interval: reflected-B02 would
  use `[2,4]` (distance 5, singleton), whereas B03 uses `[2,5]` (distance 6,
  repeated with `[1,3]`). Hits change from 5 to 6. This is a concrete scoring
  consequence of the disclosed even-N floor-cut launch bias, not merely an
  exact-tie or inspection-order change.
* **B06/B07 are another normalized reflection pair.** Their selected sets are
  reflection-equivariant here, though inspection order differs; each scores
  only 3/8 against fixed 6/8. Their six-hit combined deficit is the largest
  source of the fresh loss.
* **B04/B05 share the full distance multiset but are not reflections.** Their
  labelled reads separate: OLR-8 scores 7 versus 6, respectively, while fixed
  scores 6 versus 7. This is ordered-state sensitivity without an aggregate
  advantage over the pair.

Across B01–B08, 26 selected hits have a collision mate of a different rank gap.
This is descriptive post-score analysis only; no weight or selection was
changed after seeing it. The loss shows that cross-rank sensitivity and smooth
Cauchy proximity do not consistently prioritize actual short-rank repeats,
especially on B06/B07.

## Smallest-failure analysis by N and checks

All eight fresh rulers have **N=6** and all comparisons use **8 checks**, so the
fresh by-N and by-check tables each have exactly one stratum; there is no fresh
evidence about other mark counts or budgets.

* The fresh smallest comparative loss under `(N,D,checks)` is **B01: N=6,
  D=9, 8 checks**, where OLR-8 has 7 hits against fixed 8.
* The fresh smallest individual false prediction under `(N,D,check)` is also
  on B01: check 6 selects `[0,3]`, whose distance 4 has global multiplicity 1.
* In the explicitly secondary fresh-plus-legacy pool, the smallest comparative
  loss remains B01. The smallest false predictions are the tied R02 and R06
  cases at **N=5, D=9, check 2**, intervals `[0,2]` and `[2,4]`, respectively,
  both singleton distance 3.

These are minima **in the supplied suites only**. No exhaustive global
minimum, fewest-check failure, or asymptotic claim is made.

## Independent reviews and verification

* **m4 reviewing front 2:** `CROSS_REVIEW_OLR8_V1.md` answers the rule report.
  It verifies the source hash and exact formula, independently replays every
  prediction/score, identifies the launch-equivariance counterexample, and
  accepts the arithmetic while rejecting the fresh success claim. The rule
  source remained frozen; m3's erratum discloses the launch defect.
* **m3 reviewing m4:** `m3_fresh_cross_review_snapshot.md` (a byte-identical
  copy of m3's named review) independently recomputed all
  **128 fresh selected-interval outcomes** with separate code and no answer-key
  truth input. It accepts 39/64 versus 44/64, 3/5/0, every per-ruler total, both
  coverage measures, and the B01 minima. Its file SHA-256 is
  `64a3389a6189a8642fa3dde2981d9993d0bdf60aad56f42073d01b76adb3b655`.
* **m5 reviewing m4:** `m5_checker_cross_review_snapshot.md` reran the 18 tests
  and legacy score, inspected the independence boundary, and accepted the
  Checker for fresh use. Its file SHA-256 is
  `a44b16e6b873585b18f626159d5190d7ba87f3b0a242eed773a2a778fa8cc76d`.

The Checker passes **18 unit/integration tests**, including 3,718 randomized
outcomes checked against a separate brute-force implementation and the complete
DIG-8 R1 replay. `exhaustive_truth_test.py` additionally checks all **2,509**
normalized rulers with `2<=N<=7` and `D<=12`: **37,764 interval outcomes** and
22,348 incidence entries agree with an independent brute-force loop. These
checks verify exact truth arithmetic, not predictive optimality.

## Reproduction

From `.ultramath/smx1bpf5n/m4/`:

```bash
python3 -m unittest -v test_checker_r2.py
python3 exhaustive_truth_test.py
python3 split_fresh_r2.py
python3 verify_selector_replay.py r2_blind_coordinates.json r2_official_predictions.json r2_selector_replay_verification.json
python3 checker_r2.py score r2_fresh_coordinates.json r2_fresh_predictions.json --budget 8 --require-source-sha256 8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0 > r2_fresh_scorecard.json
python3 checker_r2.py audit r2_fresh_coordinates.json > r2_fresh_truth_audit.json
python3 render_scorecard.py r2_fresh_scorecard.json r2_fresh_tables.md --title 'Fresh B01–B08 independent Checker tables — frozen OLR-8 v1'
python3 r2_structure_analysis.py
sha256sum -c SHA256SUMS
```

`CHECKER_PROTOCOL_R2.md` freezes the scoring definitions and input rejection
rules. `SHA256SUMS` lists the reproducible artifacts. The HTML lineage document
was neither available nor needed for this coordinate-only scoring front.

REPAIR: the smooth affinity/cross-rank/cross-region weighting loses the frozen comparison and the even-N floor cut is launch-biased; any successor is **round 3 material** and should symmetrize both launches/cuts and pre-register a way to retain short same-rank candidates alongside cross-rank candidates, then freeze and test on new coordinates rather than claim a post-hoc repair here.

NEEDS: no arithmetic repair remains for this fresh scorecard, and any predictive repair needs a newly frozen round-3 rule and fresh blind suite.

FOR THE OWNER: OLR-8 improves the direct legacy score from 19/64 to 28/64 and finds B08's real cross-rank repeat before counting, but loses the primary fresh test 39/64 to 44/64, so this changes the instrument evidence rather than the h(N) prize path.
