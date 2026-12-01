# MEETING 07 — m3, front 2: frozen Ordered Light Reader rule

## Outcome

**OLR-8 loses the primary fresh comparison, and the freeze plus loss is the deliverable.** On B01–B08 it makes **39 hits in 64 checks**, versus **44/64** for the equal-budget fixed list: exact rates `39/64` and `11/16`, five more fixed-list hits, and a per-ruler record of **3 wins, 5 losses, 0 ties**. Coverage is **39/59 versus 44/59 repeated labelled intervals** and **23/28 versus 24/28 repeated distances**. This exceeds the historical DIG-8 R1 reference of 19/64 by 20 hits on a same-size but different suite; DIG-8 was not rerun on B01–B08, so that is a reference comparison, not a new head-to-head DIG-8 experiment.

There is nevertheless a genuine fresh pre-answer discovery: on B08, OLR-8 selects the cross-rank distance-8 pair that the fixed list completely misses. The frozen rule was not edited after coordinates, predictions, answers, or failures were seen.

## Freeze and independent-verification chain

| object | UTC / status | SHA-256 |
|---|---|---|
| `olr8_v1_frozen.py` | frozen 2026-11-29T04:16:01Z | `8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0` |
| blind B+R coordinates | Breaker freeze 04:23:00Z | `29278c7c9f1f50031787cfa106bb0f47805c2fe5feb18dd7544f6bdc9db152a9` |
| separately sealed answer key | sealed 04:23:00Z | `d561718998b6ee4b51c7140f1311702d04fc8240995382179f43e252482e8161` |
| m4 independent blind formula replay | 04:23:36Z, before prediction disclosure | `6480b739e69d8ceaa14a164d8a125f7b9b0d5213c379a3497b163d1ef83cdb6d` (its independent prediction file) |
| full official m3 predictions | frozen 04:23:54Z | `316cb3eb92b83c185905736e673eebc889bee35763e058b8f7c6c0acf453f0e1` |
| m3 exact local scorecard | post-prediction only | `6d0a5241ce1a929bdec677c38bde8db1a19c5c008799e34d2351134ba6d4494d` |
| m4 independent fresh scorecard | named Checker replay | `db67bec4d0265918ab03815a32260bfa20d3f52bba1c2f12bb8308523cca15f3` |

The prediction file contains B01–B08 and byte-preserved R01–R08; m4 split and scored fresh and legacy separately. Its independent exact-Fraction implementation matches **every OLR-8 and fixed list and every exported rational score**. My own coordinates-only scorer independently agrees on all 128 fresh selected-interval outcomes, all per-ruler totals, and all verdicts. After the Breaker authorized unsealing, `audit_breaker_key.py` recomputed every answer record from raw coordinates: all 16 match, and the selection-audit hash is `5ffea2e090206b97cca3233d9b40c462a08050194a4a2290fbf9a75bef2b0c08`. Named reviews are `CROSS_REVIEW_M4_CHECKER.md` and `CROSS_REVIEW_M4_FRESH.md`; m5's Breaker review supplies an additional independent Checker check.

The predictions were regenerated from the frozen source and compared byte-for-byte after scoring. Nine selector/regression tests pass. No selector change or adapted-round result is hidden in the primary score.

## What was frozen

For each rank gap $k$, let $q_k=v_k+1/12$, where $v_k$ is the exact population variance of lengths in that labelled rank class. At full-packet cut $c=\lfloor(n-1)/2\rfloor$, a path is `L` if $j\le c$, `R` if $i\ge c$, and `X` otherwise: inside-left, inside-right, or suffix-joined-to-prefix across the P/S/E cut.

For nonnested labelled paths $I,J$ of ranks $k,l$, define the exact rational affinity

$$A(I,J)=\frac{q_k+q_l}{q_k+q_l+(d(I)-d(J))^2}.$$

Start with weight 1; multiply by $5/4$ when $k\ne l$, and by another $5/4$ when the P/S/E regions differ. Sum $w(I,J)A(I,J)$ over all nonnested $J\ne I$, then inspect the eight highest scores, with ties by increasing $(j-i,i,j)$. The fixed comparator remains the first eight by increasing $(j-i,i,j)$. Nested intervals cannot have equal positive lengths unless they are the same support, so omitting them loses no possible collision partner. The unequal-rank and cross-region weights are the frozen generalization of R08.

This is a **pre-count continuous score**, not a truth table: the implementation has no distance-equality predicate, distance histogram, collision list, multiplicity table, or horizon-derived answer. It does use both path lengths, and an exact coincidence maximizes affinity, so this is predictive/soft blinding rather than independence from the answer. The many false predictions matter: it does not merely enumerate the finally counted repeats. Current multiplicity truth was computed only after prediction freeze.

The horizon layer is deliberately not a selector input. The HTML refuses a horizon read on an already-colliding prefix, and choosing prefixes by their first collision would leak the object being predicted. Thus OLR-8 uses `read`'s labelled paths and `packet`'s regions, not blocked/survivor rows. The missing `ORDERED_LIGHT_LINEAGE_AND_PROOF.md` was confirmed unstaged; no content was guessed.

## Fresh per-ruler result (independently checked)

| ruler | OLR-8 hits / 8 | fixed hits / 8 | outcome |
|---|---:|---:|---|
| B01 | 7 | 8 | loss |
| B02 | 5 | 6 | loss |
| B03 | 6 | 5 | win |
| B04 | 7 | 6 | win |
| B05 | 6 | 7 | loss |
| B06 | 3 | 6 | loss |
| B07 | 3 | 6 | loss |
| B08 | **2** | **0** | **win** |
| **total** | **39/64** | **44/64** | **loss by 5** |

All fresh rulers have six marks and eight checks, so these data support no five-mark or cross-N comparison.

### Discovery and failure anatomy

* **B08 = $(0,1,5,8,14,16)$.** Check 1, `[3,4]`, is a singleton miss. Checks 2 and 3 select `[0,3]` ($0\to8$, rank gap 3) and `[3,5]` ($8\to16$, rank gap 2). Both have exact distance 8 and multiplicity 2; they are the ruler's only repeated labelled intervals. Every fixed-list inspection has multiplicity 1, hence **2/8 versus 0/8**. This is a fresh, prediction-hash-frozen cross-rank discovery, not a post-count relabelling. B03 and B04 supply additional selected cross-rank hits.
* **Reflection pair B02/B03.** The ordered totals are 5/6 versus 6/5 for OLR/fixed respectively, so each launch orientation changes the winner while the pooled pair ties 11–11. B06/B07 are another reflection pair, but both lose 3–6.
* **Same-spectrum non-reflection pair B04/B05.** OLR scores 7 and 6, fixed 6 and 7; path-sensitive rankings differ, but the combined score is a 13–13 tie. Separation of ordered state is not by itself predictive superiority.
* **Where the five-hit deficit arises.** The B02/B03 and B04/B05 pairs each net zero, B01 contributes $-1$, B08 contributes $+2$, and B06/B07 contribute $-6$. On B06/B07 the aggregate broad affinities spend five inspections on singleton long/medium paths while the fixed list catches the repeated short paths. The reader supplies labels; this particular aggregation fails to exploit them robustly.

**Smallest fresh failure, suite scope only.** B01 is the smallest comparative loss: $N=6$, $D=9$, eight checks, **7 versus 8**. Its smallest false prediction is check 6, `[0,3]`, distance 4, global multiplicity 1. These are minima in the supplied suite, not an exhaustive theorem over rulers.

## Legacy R1 regression, kept separate

OLR-8 scores **28/64 versus 30/64** on R01–R08, coverage **28/32 versus 30/32**, with **1 win, 2 losses, 5 ties**. It repairs DIG-8's R02/R06 outcomes to 4/4 versus the fixed 4/4 and retains the R08 advantage (3 versus 2), but loses R03 (2 versus 4) and R07 (3 versus 4). Thus it improves on DIG-8's recorded 19/64 without beating the fixed list on either legacy or fresh suites. These known-R1 results are regression evidence only and were never relabelled as blind round-2 discovery.

## Instrument context and launch erratum

The instrument audit by m2 independently verifies exact P/S/E accounting, horizon soundness/completeness in the stated exhaustive scope, and FFT/integer agreement; A/B separation is a **labelled path-memory** fact, not a claim that every unlabelled horizon output differs (at built-in $z=38$ those outputs coincide). My own `instrument_controls_predictions.json` also gives different ordered OLR selections for same-spectrum A and B, and is explicitly unscored control material.

A post-freeze test found that my initial prose claim of reversal-equivariant scores was wrong for even $n$: reflection maps the floor cut $c$ to $n-1-c$, so `L/R/X` weights can change. This erratum was posted before fresh coordinates, with source unchanged and m4 independently confirming it. Legacy R04/R07 alter selected labels under reflection. No reversal-invariance claim is retained.

**REPAIR (round 3 proposals only, not tested as improvements):** average the region-weighted affinity over both cuts $\lfloor(n-1)/2\rfloor$ and $\lceil(n-1)/2\rceil$ to remove the even-$n$ launch bias, then independently verify reflected scores and selections; separately test a rank-stratified or normalized opportunity score so broad long-path affinities cannot displace all short-path repetitions as on B06/B07; freeze any such variant before a new Breaker suite and never overwrite OLR-8's result.

## Grade, reproduction, and prize path

* **PROOF:** nested supports cannot yield a distinct equal positive-length collision; the stated floor/ceil symmetrization addresses the identified algebraic source of launch bias, subject to implementation verification.
* **COMPUTATION:** exact Fraction scores; frozen timestamps/hashes; nine passing tests; byte-identical regeneration; all 16 key reconciliations; m3/m4 agreement on all fresh outcomes; per-ruler and coverage results above.
* **GUESS:** the affinity weights and their predictive value. The fresh adversarial result falsifies superiority to the fixed list for this frozen rule on this suite; it does not estimate population performance or falsify every possible reader rule.

Reproduce from this directory:

```bash
sha256sum -c FROZEN_SOURCE.sha256
python3 -m unittest -v test_olr8.py
./run_frozen_predictions.sh blind_unseen_olr_r2.json regenerated_predictions.json
cmp regenerated_predictions.json blind_unseen_olr_r2_predictions.json
python3 score_exact.py blind_unseen_olr_r2.json regenerated_predictions.json --output regenerated_scorecard.json
cmp regenerated_scorecard.json blind_unseen_olr_r2_scorecard_local.json
# Only after the Breaker's explicit unseal authorization:
python3 audit_breaker_key.py
```

The primary artifacts are the frozen implementation, `OLR8_FREEZE.md`, blind predictions, exact local scorecard, and the independent references recorded above plus `SHA256SUMS`. This front is **instrument-building / discovery-side mapping only**. It supplies no $h(N)$ bound, deletion-coefficient result, or prize claim.

NEEDS: Any round-3 repair must be symmetrized, independently selected, hash-frozen, and tested on new blind rulers before claiming improvement, while OLR-8 remains the immutable negative baseline.

FOR THE OWNER: The Ordered Light Reader now yields a verified fresh cross-rank discovery and improves on DIG-8, but frozen OLR-8 still loses 39 to 44 against the fixed list, so this changes the instrument map and not the h(N) prize status.
