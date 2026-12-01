# P2 — The collapse curves

![P2 collapse curves](plate_p2_collapse_curves.png)

**Grade: COMPUTATION.** Scope is only the 26 fixed archived traces in panel (a)
(9 at k=15 from the capacity file, 9 skipped k=15 fibres,
and 8 at k=16), the 9 adaptive overlays on the skipped fibres,
and their fixed/adaptive scan accounting. No theorem, extrapolation, h(N), or prize claim is made.

**Archive-format caveat:** 8 already-empty capacity rows omit after_14_pairs post-zero padding. Their remaining fields are re-aligned by header position and the missing cell is never imputed; every plotted trace reaches zero before it.

## What is true

- **Panel (a):** every non-control trace reaches an exact zero; the control 62-76-100
  retains 1 survivor through pair 14. All positive observations are plotted
  at integer pair indices as raw points on a logarithmic axis. Padding after termination is not
  drawn as extra applied work. The x-marks and open triangles below the log data are exact-zero
  rails, not invented logarithmic ordinates. Fixed skipped-fibre and adaptive curves share colour.
- **Panel (b):** adaptive and fixed both apply 59 pairs in total; per fibre,
  adaptive is fewer on 2, more on 2, and equal
  on 5. This is the pair-count TIE. Their terminal scan_passes totals are
  2786 fixed and 2824 adaptive, so scan cost is not called a tie.
  Curves are cumulative sums of per-stage `scan_passes`. Initial per-fibre window charges are recovered individually and asserted equal between arms. Every recovered
  cumulative endpoint is asserted equal to `adaptive_per_fiber.csv`.
- **Panel (c), ERRATUM:** for all 9 skipped rows, the archived `pairs_to_empty`
  is the true first-zero pair index + 1. The true index is computed from the first zero
  in `after_1_pairs` through `after_14_pairs`; the erroneous archived
  field is drawn separately in red. The survivor cells themselves are cross-checked against the
  fixed adaptive-comparator arm.

No smoothing, fitted curve, interpolated observation, or hand-entered data array is used.
Step lines in panel (c) merely connect discrete records and carry raw point markers.
The PNG embeds all plotted coordinates in its `SourceData` JSON metadata and all input hashes
in `InputSHA256`.

## Inputs and SHA-256

| Project-relative input | SHA-256 |
|---|---|
| `results/run_orders_v1_1/GAP_09_pairs_k16.csv` | `c845da9333ed8ab5428817075305d09e88309834b86184b35d1cd83dae13a331` |
| `results/run_orders_v1_1/GAP_09_OPENMATH.json` | `68c65014ee74b7c1ef099844ad2203bd6e8ecc84f3ce745a2b4c9e12ce2b9afa` |
| `results/run_orders_v1_1/CAPACITY_GAP_08_pairs_k15.csv` | `03cd22c83d99594f75ad018be7672bbec6cd7bf9b942c4bc439d1599f2fa90f1` |
| `results/run_orders_v1_1/GAP_08_SKIPPED_DRAWS_OPENMATH.csv` | `955a4fc0092796db9821002d442f8185301e931880d723b523ff6cfb2bc27c63` |
| `.ultramath/smx2zpw44/m1/adaptive_per_fiber.csv` | `9ab8829712edfc2202537eecbc2c9e4f040864527befda984c76efccd91294bf` |
| `.ultramath/smx2zpw44/m1/adaptive_scan_stages.csv` | `35e8e7a6ada5955ad031a7a120a7be512ca66955334c78fe1ac64b2472710558` |

The generator prints each absolute input path and full SHA-256 when run. Source CSV row numbers
are included in the embedded panel (a) data. The script asserts the k=16 CSV/JSON equality,
all fixed/archive survivor identities, adaptive/fixed first-zero totals, pair outcome labels,
scan-stage continuity, and terminal scan arithmetic before rendering.

## Reproduction and integrity

Run `python3 plate_p2_collapse_curves.py --output-dir NEW_DIRECTORY`. Outputs are created with a strict
no-overwrite guard. From that new directory, run `sha256sum -c SHA256SUMS_m2`.
The default output is `results/figures/` beneath this member's directory. The generated PNG is
200 dpi; its geometry remains legible when reduced to 1600×1000.

NEEDS: Hall-monitor isolated rerun, source-hash verification, and at least ten direct PNG-metadata/source spot-checks before acceptance.
FOR THE OWNER: The visible findings are scoped collapse, an exact 59/59 applied-pair tie with separate scan totals, and a uniform archived +1 indexing erratum—not a general bound.
