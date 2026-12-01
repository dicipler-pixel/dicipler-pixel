# A3 — THE RULER ATLAS

## Delivered

Four source plates, each **1080×1350**, plus a 1080×1350 two-by-two contact sheet, all in `results/figures/atlas/`:

- `A3_singer_ruler_atlas.png` — ten Singer cuts, true shared horizontal scale.
- `A3_bose_ruler_atlas.png` — ten Bose cuts, true shared horizontal scale.
- `A3_optima_ruler_atlas.png` — all nine declared optima k=8…16, S8 PRIMARY rows only.
- `A3_claim_b_first_repeat.png` — full Claim B pair plus a magnified collision window.
- `A3_ruler_atlas_contact.png` — overview of the four plates.

The reproducible renderer is `results/figures/atlas/A3_ruler_atlas.py`. The audit products are `A3_plotted_values.csv`, the typed/source-selector version `A3_plotted_values.json`, `A3_provenance.json`, and machine-readable `A3_input_hashes.txt`.

## Visual and quantitative contract

For Singer, Bose and the nine optima, x is the literal integer mark coordinate at a common scale within each plate. No row is normalized to fill the width. Up arrows are Rt; down arrows are L; their lengths are counts of marks inside the stated integer radius. Hue is the sign of Rt−L (magenta positive, violet zero, cyan negative). Positive-count brightness is the labelled logarithmic map of c=L+Rt; c=0 is hollow. The orange panels show the exact discrete D(k) readings with no fit or smoothing, and a dot at the largest ruler.

For Claim B, hue instead identifies A/B and brightness is the exact number of new returns at each read step. No crowding arrows are supplied because that pair is outside the try4 ledger. The full mark lines preserve the stored coordinates. In the magnified panel, arc widths are the exact repeated delays; arc heights only separate arcs for display. Both collisions at each first-repeat step are drawn:

- A at coordinate 8: delay 7, [0,7]=[1,8], and delay 1, [0,1]=[7,8].
- B at coordinate 9: delay 7, [0,7]=[2,9], and delay 2, [0,2]=[7,9].

The two rulers' 36 `(rank,delay)` tags are identical as multisets. The huge state number is the shared tag count, not a survivor count.

Every plate carries a huge state value with units, a fixed parameter block, an exact orange discrete-law panel, an orthogonal-channel legend with a log tick ladder, an honesty line, scope + grade, source hashes and the required Jeromie Beasley attribution. The artwork makes no h(N), optimality-bound or asymptotic claim.

## Provenance

SHA-256 values independently checked against the real files:

```
6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297  results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json
7073fdf130dd37a47ab25c96f9bd070258da8f1ddbadfbaea1d36da34cf02112  results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/try4_crowding_ledger.csv
73097149f98225d83aa3204b8060adea667e4c4b9140d25cb2eafe7900b7f61c  results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/eye2_readings.json
3c00832752bd321d8ba54fbaa1a3fa0ce086268aa34ed3de4ca56e3b8be733ba  .ultramath/smx1u3jh7/m1/S8_pairs.csv
8cb6bd1cadf2c7a0f6909bd779afa29d4f4bf1bdec4893dbe272e01b6f4368db  results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html
```

Claim B's actual mark arrays are not present in the task's enumerated ruler/closure files. To avoid transcription from the brief, the renderer regex-loads `memoryA` and `memoryB` from the owner's staged `Face_Lab_Ordered_Light_v1_1.html`, hashes that supplemental named input, and independently replays its Ordered Light algorithm. This exception is disclosed here, in `A3_provenance.json`, and on the plot through its named Face Lab source line.

## Verification actually run

- Two complete scratch renders produced byte-identical SHA-256 values for all five PNGs.
- Canvas audit: no text bounding box outside 1080×1350 and no figure-text intersections on any of the four source plates.
- Fresh-source audit: **PASS, 7,889 primitive comparisons, 900 mark rows, zero mismatches**.
- The 900 rows are 392 Singer + 382 Bose + 108 optima + 18 Claim B marks.
- All 20 holdout arrays equal their selected-radius ledger arrays and pass an independent all-pair-differences Sidon check.
- Every selected ledger row satisfies `imbalance=Rt−L` and `count=L+Rt`; every optimum row is PRIMARY and satisfies the same identities.
- Claim B independently reproduces equal 36-tag multisets, coordinates 8/9 and all four first-step collisions.
- The final five PNGs were compared byte-for-byte with the validated scratch versions.
- An earlier incomplete Claim B scratch was intentionally re-audited and correctly rejected; the revised plate passes.

To rebuild without overwriting delivered files, use a genuinely new output directory:

```bash
OUT=path/to/a/new/empty/A3/replay/directory
python3 results/figures/atlas/A3_ruler_atlas.py --output-dir "$OUT"
python3 .ultramath/smx31xy47/m3/A3_self_audit.py "$OUT"
```

The generator has a new-files-only guard. A same-directory production rerun is therefore intentionally refused; this preserves the originals for A4's isolated comparison. `A3_final_run.log` and `A3_final_self_audit.log` in this member directory contain the complete promotion and audit output.

Grade: exact integer computational/descriptive visualization of the declared holdout, S8 and Claim B artifacts. Optimality is inherited from the verified `team-opt` source label, not reproved by this artwork. No search-efficiency or mathematical bound is claimed by A3.

NEEDS: A4's independent isolated rerun and per-plate PASS/FAIL; the owner's visual acceptance. A4 should account for the disclosed Face Lab supplemental input required specifically by the Claim B brief.

FOR THE OWNER: the atlas now treats the rulers as instruments, not thumbnails: long cuts really occupy more horizontal distance, crowding lives in orthogonal hue/brightness channels, and Claim B shows the complete ordered first-repeat events rather than a decorative 8/9 badge.
