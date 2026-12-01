# P3 — Distance lattice and crowding arrows

![P3 distance lattice](plate_P3_distance_lattice.png)

**What is true.** Every q=59 mark-pair distance occurs once; the crowding ledger gives exact left/right counts at every mark.

**Scope and grade: COMPUTATION.** This is an exhaustive finite replot of the two archived q=59 rulers: 3,481 pair rows and 238 crowding-ledger rows. It is not a claim or proof about other q values, other rulers, or asymptotic behaviour.

- Panels (a1)–(a2) plot every raw pair at x=`length` = marks[j]−marks[i] and y=`span` = j−i. Marker area is proportional to the exact multiplicity at an identical (distance, rank-gap) coordinate. There is no binning.
- **singer-cut-q59**: q=59, k=60, D=3540 mark units; 1,770 raw mark-pair rows and 1,770 distinct nonzero distances. Both distance multiplicity and (distance, rank-gap) cell multiplicity are exactly 1. Crowding radii: 59, 464 mark units (file-checked against floor(k^(3/2)) and floor(D/k)).
- **bose-cut-q59**: q=59, k=59, D=3398 mark units; 1,711 raw mark-pair rows and 1,711 distinct nonzero distances. Both distance multiplicity and (distance, rank-gap) cell multiplicity are exactly 1. Crowding radii: 57, 453 mark units (file-checked against floor(k^(3/2)) and floor(D/k)).
- Panels (b1)–(b4) draw every ledger row on its ruler. An upward arrow ends at +`Rt`; a downward arrow ends at −`L`. Therefore the vertical arrow-length asymmetry is exactly `Rt−L = imbalance`. Zero-length arrows are omitted, while every mark remains visible as a black tick. The horizontal zero line carries data meaning; there are no gridlines.
- All `count = L + Rt` and `imbalance = Rt − L` identities are checked before plotting. All pair rows are independently reconstructed from the archived mark lists and compared exactly, including i, j, length, and span. Any mismatch aborts the script.
- Raw values only: no smoothing, interpolation, jitter, or value-changing aggregation. The sole multiplicity operation is an exact count of identical coordinates.

**Source files and SHA-256 (prefixes also appear on the figure face):**

| Project-relative input | SHA-256 |
|---|---|
| `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json` | `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297` |
| `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/try3_lengths_spans.csv` | `a2a1edf20f52b858de3301b0609f99841ef63a299903f1f6d9a3f69ceadce9b5` |
| `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/try4_crowding_ledger.csv` | `7073fdf130dd37a47ab25c96f9bd070258da8f1ddbadfbaea1d36da34cf02112` |

**Files.** [plate_P3_distance_lattice.png](plate_P3_distance_lattice.png) is rendered at 200 dpi from [plate_P3_distance_lattice.py](plate_P3_distance_lattice.py). [plate_P3_distance_lattice_plotdata.json](plate_P3_distance_lattice_plotdata.json) contains every coordinate, multiplicity, and arrow endpoint underlying the PNG for hall-monitor comparison with the source CSVs. [INDEX.md](INDEX.md) and [MANIFEST_m3.sha256](MANIFEST_m3.sha256) carry hashes of the deliverables.

**Reproduction (fresh directory required).** From the plate directory:

```sh
python3 plate_P3_distance_lattice.py --output-dir rerun_P3
cd rerun_P3 && sha256sum -c MANIFEST_m3.sha256
```

The script prints the absolute path and full SHA-256 of every source input it consumes and refuses to overwrite existing deliverables. No erratum or post-hoc value is plotted.

NEEDS: Hall-monitor rerun and independent comparison of the plot-data JSON against the named source files.

FOR THE OWNER: These panels establish only the exact finite q=59 geometry shown; no h(N), prize, or unrestricted optimality claim is made.
