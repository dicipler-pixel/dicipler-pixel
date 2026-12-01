# P1 — The rulers themselves

![P1 ruler geometry](plate_P1_rulers.png)

**Title truth:** 29 displayed valid rulers have no repeated positive distance, while the 2 Claim B rulers have the same 36 `(rank gap, distance)` tags but are non-congruent and have different first-arrival clocks.

**Scope and grade: COMPUTATION.** This plate is an exact integer rendering and independent enumeration of the finite displayed rulers. It verifies normalized marks, `D=max(marks)`, within-ruler Golomb distinctness for panels (a,b), equality of the Claim B tag multisets, non-congruence by translation/reflection, and the arrival clocks. It does **not** independently prove that the archived team-table lengths are globally optimal, and it makes no asymptotic, h(N), or prize claim.

- **(a)** The 9 archived `team-opt-k8` through `team-opt-k16` rulers are drawn at a common true coordinate scale. Each vertical tick is one source mark. Exact enumeration finds zero repeated-distance pairs, hence zero collision arcs.
- **(b)** All 20 holdout rulers (10 Singer, 10 Bose) are ordered by k and drawn on one common true scale; Singer is blue and Bose is red. Exact enumeration again finds zero repeated-distance pairs. Small rulers are intentionally not stretched: their compressed appearance is the scale comparison.
- **(c)** A and B are parsed directly from the Face Lab's `memoryA`/`memoryB` declaration. Every unordered pair of distinct spans whose lengths are exactly equal receives one quadratic Bezier arc between the two span midpoints. A distance with three spans therefore contributes three arcs; there are 21 arcs for each ruler. Coloured underlays show the participating spans, and black arcs mark the pairs attaining the first left arrival. The first left/right clock pairs are A `(8, 13)` and B `(9, 12)`. No smoothing or interpolation of data is used.

**About “near-equal”:** no numerical near-equality tolerance is supplied by the source files. This plate does not invent one or portray a one-unit difference as a collision. The arcs are exhaustive for **exactly equal** distances; panels (a,b) consequently have none. Near-collision measurements belong to their separately sourced eye/crowding analyses, not to an arbitrary tolerance introduced here.

**Reading the audit:** `plate_P1_rulers_audit.json` records every source mark, plotted y coordinate, unique-distance count, clock, arc endpoint pair, arc midpoint, and display geometry. It is the machine-readable data behind the PNG and can be checked without relying on this caption.

**Sources consumed (the script prints full paths and full SHA-256 values):**

- `results/run_orders_v1_1/S8/S8_inputs.json` — SHA-256 `b8387531de1013eeb8eea2f64df625510e98392396a864e1d4bd7bd68c6f7fa6`
- `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json` — SHA-256 `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297`
- `results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html` — SHA-256 `8cb6bd1cadf2c7a0f6909bd779afa29d4f4bf1bdec4893dbe272e01b6f4368db`

**Output:** `plate_P1_rulers.png`, 8×5 in at 200 dpi (1600×1000 px), white background, black axes, no gridlines, no smoothing. The generator refuses to overwrite an existing PNG/caption/audit file.

**Reproduction (fresh directory required):**

```sh
python3 plate_P1_rulers.py --output-dir rerun_P1
```

The script prints every project-relative input path with its full SHA-256. `MANIFEST_m1.sha256` covers this plate's delivered files; check it from its own directory with `sha256sum -c MANIFEST_m1.sha256`.

NEEDS: Hall-monitor rerun, SHA verification, and independent comparison of the plotted marks/arcs against the three named sources before aggregate acceptance.

FOR THE OWNER: This is exact finite ruler geometry, not an optimality proof or a near-collision analysis; no h(N), asymptotic, or prize claim is made.
