# G1 — THE RULER WALL

![The ruler wall](G1_ruler_wall.png)

**Drawing:** 29 physical rulers on one shared integer-mark scale: nine archived team `opt` rulers, ten Singer holdout rulers, and ten Bose holdout rulers. Exact enumeration covers **16,714 unordered mark pairs** and finds **16,714 distinct positive separations**. Consequently there are **zero collision arcs** on the wall. The Claim B inset has 21 arcs on each ruler; the first left-to-right repeat lands at **x=8** for A and **x=9** for B.

**Encoding:** ruler length is the source `D` in true integer units, with no per-row normalization; a tick is a source mark. For every unordered pair of distinct spans with exactly equal length, the inset draws one upper semicircle joining their midpoints. Its radius is exactly half the midpoint separation, with equal horizontal and vertical display scales, so a one-mark increase in midpoint separation adds exactly half a unit of radius. White arcs are the collisions attained at the first ordered landing. No arc is drawn merely for a near-equality.

**Scope and grade: COMPUTATION.** The generator re-parses every mark and exhaustively enumerates all finite differences and collision pairs. It also checks the Claim B equality of `(rank gap, distance)` multisets, non-congruence by translation/reflection, and ordered first landings. The archived team lengths' optimality is a source label and is **not independently re-proved**. No h(N), asymptotic, or global optimality claim is made.

**Data audit:** [G1_ruler_wall_audit.json](G1_ruler_wall_audit.json) records every source mark, wall-row coordinate, unique-distance count, collision span pair, midpoint, centre, radius, and first-landing flag. [G1_ruler_wall_SHA256SUMS.txt](G1_ruler_wall_SHA256SUMS.txt) covers the four principal outputs. The PNG is 6400×6800 px; full input paths and full SHA-256 values are printed both by the script and on the face of the artwork.

**Sources consumed:**

- `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json` — SHA-256 `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297`
- `results/run_orders_v1_1/S8/S8_inputs.json` — SHA-256 `b8387531de1013eeb8eea2f64df625510e98392396a864e1d4bd7bd68c6f7fa6`
- `results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html` — SHA-256 `8cb6bd1cadf2c7a0f6909bd779afa29d4f4bf1bdec4893dbe272e01b6f4368db`

**PNG SHA-256:** `b94962c17a50cb5be59051b6b3d7297903f9a3902a1d63e79aaac6cdc8828aaa`

**Deterministic reproduction (fresh output directory):**

```sh
python3 results/figures/geometry/G1_ruler_wall.py --output-dir .scratch/G1-rerun
sha256sum results/figures/geometry/G1_ruler_wall.png .scratch/G1-rerun/G1_ruler_wall.png
cmp results/figures/geometry/G1_ruler_wall.png .scratch/G1-rerun/G1_ruler_wall.png
```

The script writes new files only and refuses to overwrite an existing plate. Matplotlib uses Agg, fixed fonts, fixed figure geometry, fixed metadata, and no timestamps.

NEEDS: independent source/hash verification and visual inspection at full resolution; archive the wall as exact finite geometry, not as an optimality certificate.

FOR THE OWNER: the empty arc fields are the statement; the only arcs are the exhaustive Claim B collisions, and the 8-versus-9 landing is geometry rather than a plotted series.
