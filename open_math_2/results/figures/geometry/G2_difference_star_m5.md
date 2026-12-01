# G2 — The Difference Star

![The Difference Star](G2_difference_star_m5.png)

Two unframed radial fields show every unordered pair of the supplied Singer and Bose q=59 rulers. **The drawing is the datum:** each ray starts at the common centre and its Euclidean radius is the exact positive difference between two marks in integer mark units. Rotation separates pairs in lexicographic `(i,j)` order and carries no magnitude. The two panels share one radius scale.

- **Singer q=59:** 60 marks, span D=3,540, 1,770 rays and 1,770 distinct positive distances.
- **Bose q=59:** 59 marks, span D=3,398, 1,711 rays and 1,711 distinct positive distances.
- Exhaustive integer re-enumeration gives maximum distance multiplicity **1** in each ruler. No repeated-distance ray exists.
- The equally spaced dots on each outer circle are **rank-index vertices**, not ruler coordinates and not angular measurements. The circle radius is D; exact vertex and ray coordinates are in `G2_difference_star_m5_audit.json`.
- The brightest ray is the diameter pair `(0,D)`. The shortest pair is named beside each shape without altering its true, tiny radius. Hue redundantly follows separation; it is not a second numerical scale.

**Input (full digest, also printed by the generator and on the artwork):**

`results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json`  
SHA-256 `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297`

**Scope and grade: exact finite integer COMPUTATION.** The generator validates normalisation and strictly increasing integer marks, enumerates all pairs and checks the distance census. It does not independently prove the Singer/Bose constructions, global optimality, an asymptotic statement, or any h(N) statement. Angle is merely an ordered register; the index ring is not a wrapped ruler.

**Deterministic outputs:** PNG (0a41ccdefbce24add7e26718cf835ba784632f38cddddd099542211613590b70); audit JSON (95c599babeb450b8da4330ac6a350640ab2151c674723f49b586448e031b5227). No timestamps, hand-copied mark arrays, random layout or adaptive sampling are used. Existing destination outputs are refused rather than overwritten.

**Independent byte reproduction (from the repository root, using a fresh directory):**

```sh
python3 results/figures/geometry/G2_difference_star_m5.py --output-dir .scratch/G2_difference_star_m5_rerun
sha256sum results/figures/geometry/G2_difference_star_m5.png .scratch/G2_difference_star_m5_rerun/G2_difference_star_m5.png
sha256sum results/figures/geometry/G2_difference_star_m5_audit.json .scratch/G2_difference_star_m5_rerun/G2_difference_star_m5_audit.json
cmp results/figures/geometry/G2_difference_star_m5.png .scratch/G2_difference_star_m5_rerun/G2_difference_star_m5.png
cmp results/figures/geometry/G2_difference_star_m5_audit.json .scratch/G2_difference_star_m5_rerun/G2_difference_star_m5_audit.json
```

The caption and manifest are deterministic as well. `MANIFEST_G2_difference_star_m5.sha256` covers all three generated data products; the generator is delivered separately beside them.

NEEDS: Independent hall review of the rendered image and a fresh-directory byte comparison; this agent checked the integer enumeration and local rerun.
FOR THE OWNER: Singer and Bose now stand side by side as pure geometry—one true-radius ray per pair, with no frame, axes or chart. The absent repeated radii state the finite Golomb property directly, with no optimality or asymptotic claim.
