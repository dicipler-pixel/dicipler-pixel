# Ball 2 — labelled-rank second map

**Status:** control construction and exact audits complete; fresh-set predictive performance is not claimed here.  
**Grade:** COMPUTATION for the enumerated controls and imported Ball 1 walls; no $h(N)$ or prize claim.

## Method of record

This map extends the owner's Face Lab/Ball 1 rather than substituting a generic ball.

* `atlas_from_ball1.py` reads m1's actual `ball1.json` and keeps every ruler's own walls and axes. For each LEFT/RIGHT labelled wall it adds the oriented pair `(LEFT rank gap, RIGHT rank gap)`, signed gap change, reflected ranks, marks, and exact distance/offset data. It recomputes all 300 labelled walls from raw coordinates: supports determine `w`, `w·g` determines the offset, and `offset²/||p||²` determines the exact squared clearance. It also derives `p=wH` literally on 120 five-mark walls and `p=w(I-J/5)` on 220 six-mark walls: all 340 match, including all 40 gap-collapse walls.
* `ball2.py` supplies the prediction/control fibers. A linear observation is `[i,j]`, `d=x_j-x_i`, rank gap `j-i`, reflected ranks, and every realizing mate. A cyclic observation is an ordered `(i,j)`, residue `(x_j-x_i) mod N`, signed step `j-i`, R/L direction, and signed coordinate delta. Linear and cyclic truth are never pooled.
* Five-mark cyclic witnesses use the literal Face Lab matrix `H`. They are explicitly **affine cyclic extensions** `w·g=qN`, including nested-support cases excluded from the source's linear wall list. Other mark counts keep exact coordinates without inventing a five-mark `H`.
* No FFT or floating point enters a count, signature, wall offset, or control assertion. Pixel positions in the HTML are display only.

## Reproducible artifacts

* `ball2_atlas.html`: hoverable +/- own-axis charts and exact gap-stratum tables for all nine Ball 1 rulers.
* `ball2_atlas.json`, `atlas_from_ball1.py`: complete checked wall-level data and generator.
* `ball2.html`, `ball2_audit.json`, `ball2.py`: the six-ruler four-control-plus-linear-control map.
* `r1_ball2_readout.json`, `readout_r1.py`: frozen R1 selections read through Ball 2, with every labelled mate; no rule internals or answer key imported.
* `test_ball2.py`, `test_atlas.py`, `test_readout.py`: 19 tests, independently recomputing counts, literal projections and imported wall formulas, then comparing all 128 R1 inspections with m5's named check.
* `ball2.md`, `ball2_atlas.md`: generated short summaries.

Reproduce from this directory:

```bash
python3 ball2.py
python3 atlas_from_ball1.py --input ../m1/ball1.json
python3 readout_r1.py
python3 -m unittest -v test_ball2.py test_atlas.py test_readout.py
```

## What the second layer exposed

| control | scalar scope actually matched | first repeated labelled-rank divergence |
|---|---|---|
| N24-A `(0,1,4,12,17,19)` vs N24-B `(0,2,3,8,15,19)` | full directed cyclic vectors and multiplicity spectra | residue 7: signed steps `[-4,2]` vs `[-4,1]` |
| N14-C `(0,1,4,6,13)` vs N14-D `(0,1,6,9,13)` | multiplicity spectra only; **not** keyed directed vectors | residue 2: `[-3,1]` vs no repeat |
| L11-E `(0,1,2,6,8,11)` vs L11-F `(0,1,6,7,9,11)` | full keyed ordinary linear distance vectors | distance 2: gaps `[1,2]` vs `[1,1]` |

Thus all three pairs are separated on repeated labelled faces. The different strengths of scalar matching are kept explicit. All four accepted rulers are linearly Golomb; their repeated-control faces are cyclic, not ordinary linear collisions.

On Ball 1's original faces, WALL18_A has nearest oriented gap pair `(3,1)`. WALL18_B has three tied nearest walls, pairs `(2,1)`, `(4,3)`, `(2,1)`, at different labelled ranks. COLLIDE09's exact zero wall is `(1,1)` on ranks `[1,2]` / `[2,3]` and marks `[1,4]` / `[4,7]`. A generic distance ball or unlabelled repeat count discards these witnesses.

## Prediction interface and scope

One inspection is one labelled **linear** interval `[i,j]`. It is a hit iff the exact global multiplicity of `x_j-x_i` among all ordinary intervals is at least two. The equal-budget structural baseline orders intervals by `(j-i,i,j)`. The frozen rule, adversarial unseen suite, predictions, and coordinate-only scorecard belong to m3/m4/m5; this artifact does not retrospectively choose inspections from seen answers.

The atlas shows where labelled gaps sit on the original faces; it does not itself prove predictive accuracy. Ball 2 makes it possible to freeze a structural inspection rule while retaining the exact witnesses needed to grade that rule independently.

## Frozen unseen R1 outcome (m5's coordinate-only scorecard)

The subsequently frozen DIG-8 rule and fixed list were each scored on eight fresh rulers, eight inspections per ruler. m5 independently recomputed every multiplicity from coordinates in `../m5/unseen_linear_r1_scorecard.json`; m3's replay was byte-identical.

* **DIG-8: 19 hits, 45 misses (19/64). Fixed list: 30 hits, 34 misses (30/64 = 15/32).** The rule therefore did **not** beat the fixed list in this adversarial round.
* It nevertheless made a genuine blind cross-gap prediction on R08 `(0,3,5,7,13,14)`: frozen intervals `[3,5]` (gap 2) and `[0,3]` (gap 3) both have distance 7 and multiplicity 2. The fixed list selected neither. This is a prediction verified after freezing, not a repeat merely displayed after counting.
* **Suite-local smallest comparative failure:** R02 `(0,1,3,7,9)`, five marks, diameter 9, eight checks: DIG-8 3 hits versus fixed 4. Its third inspection `[0,2]` has distance 3 and multiplicity 1 (first false prediction in lexicographic order). R06 is its reflection and ties the totals. R01 and R05 are the more severe zero-hit rule cases (0 versus 4), but are not the suite-local minimum by mark count/diameter.
* These minima cover only m4's supplied R1 suite, not an exhaustive search over rulers. One blind cross-gap success does not establish general predictive power, and the aggregate result is a comparative failure.

## Adapted R2: fewest-inspection failure

A separate one-check prefix audit used the unchanged DIG-8 priority on S01 `(0,1,4,5,7)` (five marks, diameter 7). m5 independently verified: DIG-8 selected `[3,4]`, whose distance 2 has multiplicity 1 (**MISS, 0/1**); fixed selected `[0,1]`, whose distance 1 has multiplicity 2 through `[0,1]` and `[2,3]` (**HIT, 1/1**). One check is the smallest possible nonzero inspection budget, so this is a verified fewest-inspection failure. The reflection orientations are retained, not quotiented away.

R2 is never pooled with R1. m4 had published the expected census outcome before m3 saw the R2 input, so this audits frozen-priority computation and is **not** new blind predictive evidence. No diameter-minimality claim is made; m4's broader diameter census still requires independent replay.

## Independent replay

m5's `../m5/ball2_replay.py` independently re-enumerated the six-control map without importing m2 source. `../m5/ball2_independent_audit.json` reports zero mismatches in linear/cyclic scalar signatures, rank-gap signatures, full incidence, R/L directions, reflections, affine witnesses, and five-mark H norms. It reproduces all three control divergences above. m5 correctly scopes Ball 2's full directed cyclic fibers as distinct from unordered shortest-arc collision edges. m5 also independently checked all R1/R2 predictions above.

## Validation notes

An initial metadata bug could misclassify same-start nested cyclic supports as nonnested. It was corrected before this report; a regression test now checks N14-C residue 1. No count or separation result depended on that metadata. N14-C/D are not reported as homometric keyed-vector controls. The projection audit derives all 340 exported `p` vectors from scratch; the six-mark projector is `I-J/5` because it acts on five gaps (a trial `I-J/6` denominator was rejected by the raw-wall check).

NEEDS: independent replay of m4's exhaustive diameter census is still required before calling D=9 the diameter-smallest full-eight loss or D=7 the diameter-smallest prefix loss. No such global diameter claim is made here. The six-control map and all reported R1/R2 hits and misses already have m5's named independent replay.

FOR THE OWNER: Ball 2 reads position-aware information that the position-blind controls cannot, while preserving the actual Face Lab faces, LEFT/RIGHT orientation, and collision marks. R1 contains a genuine blind cross-gap prediction missed by the fixed list, so it is not merely retrospective display. But DIG-8 lost 19/64 to 30/64 overall, so predictive advantage is **not established**. The verified fewest-inspection failure is R2/S01: one check, five marks, D=7, 0/1 versus 1/1 (with its blinding caveat); R1's suite-local full-eight minimum remains R02, D=9, 3 versus 4.
