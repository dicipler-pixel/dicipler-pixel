# G2 — THE DIFFERENCE STAR (m5)

## Delivered artwork and reproducible source

From the project root:

- `results/figures/geometry/G2_difference_star_m5.png` — delivered 3600×2400 black-ground artwork.
- `results/figures/geometry/G2_difference_star_m5.py` — deterministic matplotlib 3.11.2 generator.
- `results/figures/geometry/G2_difference_star_m5_audit.json` — full mark, pair, radius, angle, census and index-vertex record.
- `results/figures/geometry/G2_difference_star_m5.md` — caption, source, reproduction commands, scope and owner note.
- `results/figures/geometry/MANIFEST_G2_difference_star_m5.sha256` — hashes of PNG, audit and caption.

## Geometry and truth statements

The plate contains no axes, ticks, grids, ruled chart frame or keyed legend. Every unordered mark pair becomes one radial ray. In model coordinates the endpoint is `d*(cos(theta),sin(theta))`, with `d = right_mark-left_mark` in integer mark units; thus Euclidean radius is exactly the separation. `theta` is evenly assigned in lexicographic `(i,j)` pair order and carries no magnitude. Both panels use equal axes and common limits. Hue redundantly follows separation.

The outer circles have radius D and equally spaced **rank-index vertices**, explicitly not ruler coordinates. The brightest ray is the exact diameter pair. The shortest pair is named without enlarging its geometry. No sampled or substituted pairs exist.

Direct exhaustive enumeration of the named holdout file gives:

| family | marks k | span D | rays | distinct distances | maximum multiplicity | shortest pair |
|---|---:|---:|---:|---:|---:|---|
| Singer q=59 | 60 | 3540 | 1770 | 1770 | 1 | 1962→1964, d=2 |
| Bose q=59 | 59 | 3398 | 1711 | 1711 | 1 | 2560→2561, d=1 |

Source: `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json`  
SHA-256: `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297`

PNG SHA-256: `0a41ccdefbce24add7e26718cf835ba784632f38cddddd099542211613590b70`  
Audit SHA-256: `95c599babeb450b8da4330ac6a350640ab2151c674723f49b586448e031b5227`

The face states encoding, scope and grade, owner attribution, complete input path and SHA-256. It makes no h(N), optimality, asymptotic, construction-validity or comparative-performance claim. No post-hoc or erratum datum is used.

## Verification

- Replayed every audit ray against a fresh `itertools.combinations` enumeration and against original source marks; all indices, mark values, angles and Euclidean radii passed (absolute tolerance 2e-12 for floating trigonometry only).
- Verified every ring vertex has radius D and every census entry has multiplicity one.
- Installed-generator fresh rerun: all four generated files are byte-identical; manifest says OK for all three listed products.
- Renderer inspection: 3600×2400 RGBA; 22 text items, zero outside canvas and zero text/text bbox collisions.
- Generator refuses existing output filenames. The older `difference_star.py` and its PNG were left untouched.

NEEDS: Independent human/hall visual review of the PNG and an external fresh-directory rerun; no separate visual-review service was available to this member.
FOR THE OWNER: Two pure line-and-circle difference stars show all 3,481 source pairs at true radii. Radial length, not an axis or ruled baseline, carries every distance; uniqueness is stated exactly for these finite rulers only.
