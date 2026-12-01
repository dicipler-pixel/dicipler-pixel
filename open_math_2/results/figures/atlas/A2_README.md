# A2 — The Closure Animation

## Delivered

- `A2_closure_animation.mp4` — H.264 High / yuv420p, 1080×1350, 30 fps, 480 frames, 16.000 s; SHA-256 `28b145821ddbf6bd829cd82fd1c459b4b7fe341399883e3a9eb633917afa46fd`.
- `A2_closure_poster.png` — lossless RGB poster, frame 330, pair 10; SHA-256 `90a6df840d83b4ad523cd379b730ba637b42461f3810f7ba227385d6c5c002b1`.
- `render_a2_closure.py` — deterministic frame generator and direct H.264 encoder; SHA-256 `682ca31505f8b46cf1f8ccf6da6f7d1e1b26d5b28d3a11d46b418b8746a3fa35`.
- `A2_closure_values.csv` — frame ranges, exact counts, removal deltas, arc endpoints, hue and value arrays.
- `A2_closure_manifest.json` — full source provenance, state vector, visual encoding, exact ffmpeg command and output hashes.
- `encode_a2_closure.sh` — PNG-sequence fallback with the exact ffmpeg invocation.
- `A2_validation.json` — independent final-artifact verification, PASS, 89 checks, no mismatches.

## Fact and coordination with A1

The same declared k=16, D=176 fiber as A1, `71-75-85`, is shown. Its raw census is 306,339,225 candidates, its window census is 306,138,011, and pair 13 is the first zero. Pair 14 remains at zero. The poster deliberately uses A1's selected instant: pair 10, 13,354 survivors, 25,125 removed at that event.

The 16 exact held states are:

| event | frames, zero-based half-open | candidates / survivors |
|---|---:|---:|
| C: raw census | [0, 30) | 306,339,225 |
| W: two windows | [30, 60) | 306,138,011 |
| pair 1 | [60, 90) | 98,804,071 |
| pair 2 | [90, 120) | 32,040,166 |
| pair 3 | [120, 150) | 11,638,725 |
| pair 4 | [150, 180) | 4,318,150 |
| pair 5 | [180, 210) | 1,492,761 |
| pair 6 | [210, 240) | 506,746 |
| pair 7 | [240, 270) | 223,675 |
| pair 8 | [270, 300) | 94,391 |
| pair 9 | [300, 330) | 38,479 |
| pair 10 | [330, 360) | 13,354 |
| pair 11 | [360, 390) | 6,240 |
| pair 12 | [390, 420) | 2,462 |
| pair 13 | [420, 450) | 0 |
| pair 14 | [450, 480) | 0 |

Every state receives exactly 30 identical source frames. Counts, arc endpoints and marker positions are never numerically interpolated. H.264 is lossy, so decoded pixels are not claimed to be bit-identical within a hold; the decoded validation measures compression drift separately.

## What the visual channels mean

- x: closure event, C / W / pair 1 through pair 14.
- y: log10 candidates remaining, with exact zero on a separate shelf rather than disguised as a positive logarithm.
- Hue: the closure event / kill stage named by the labelled discrete strip.
- Brightness: peak RGB value = log10(count)/9 on the separately labelled log tick ladder; zero is black.
- Orange: the exact discrete state law and its current-state dot.
- White outline: selection of the current exact state only, not another scientific measurement.
- Arcs: actual mark-index test endpoints parsed from the SHA-matched engine. Spacing is equal in index space, explicitly not ruler scale.

The ribbons and halos are fixed display rendering around exact aggregate states. No per-candidate positions were stored, inferred or invented. Scope and grade are printed in the artwork: one declared fiber, exact integer global two-scan computation, search-efficiency result, no ruler bound claimed. No post-hoc fit or D=150 skipped-draw value is used, so that file's separate first-zero+1 erratum does not enter this plate.

## Inputs printed with SHA-256 by the renderer

- `results/run_orders_v1_1/GAP_09_pairs_k16.csv` — all measured counts — `c845da9333ed8ab5428817075305d09e88309834b86184b35d1cd83dae13a331`.
- `results/run_orders_v1_1/GAP_09_PREDECLARATION.md` — fixed k, D, seed and scan metadata — `22bafb2bf53d66bbeb5eafaa6ca27fedbb9e58475befaaf77068cf3254ee9797`.
- `results/run_orders_v1_1/GAP_09_PACKAGE_FOR_THE_LEAD.md` — reported engine identity — `f8927a230086c8232ab7026c47542149f1475702ca1c3df47d0796a7f44ea7ab`.
- `results/run_orders_v1_1/staged/gap_disk_audit.cpp` — actual engine hash and mark-index event order — `18f85b3ceedc959558eb7b8218dc2c7e7a0febfa591f458bc44608651e0ac7b6`.

## Reproduce or rebuild for audit

From the project root, with a fresh output directory (the renderer refuses to overwrite any deliverable):

```bash
python3 results/figures/atlas/render_a2_closure.py \
  --output-dir results/figures/atlas/A2_rebuild
```

The script prints all four input paths and full hashes before rendering. It checks ffmpeg and libx264, streams RGB frames directly to libx264 when available, probes the resulting video, and verifies that the poster is exactly source frame 330. The tested build took about 7 seconds in this VM.

Force the PNG-sequence route in another fresh directory:

```bash
python3 results/figures/atlas/render_a2_closure.py \
  --output-dir results/figures/atlas/A2_png_rebuild \
  --no-encode \
  --frames-dir results/figures/atlas/A2_png_rebuild/A2_frames
bash results/figures/atlas/A2_png_rebuild/encode_a2_closure.sh
```

If libx264 is unavailable and `--no-encode` was not supplied, the renderer automatically takes the PNG-sequence fallback and writes the exact encoder script. `ffmpeg 9.0.2` and libx264 were present for the delivered MP4, so the delivered artifact did not need that fallback.

## Final-artifact validation

`A2_validation.json` is an independent read-back audit rather than a second invocation of the renderer's own assertions. It recomputes every input and listed output hash; reads the 16 counts and 15 removal deltas from the source CSV and intermediate ledger; checks every arc endpoint, frame range and peak-value array; probes codec, dimensions, pixel format, frame rate, frame count and duration; and decodes the video.

Result: **PASS**, 89 checks, no mismatches. Poster versus decoded frame 330: mean absolute RGB error 0.589702 on a 0–255 scale, PSNR 39.608 dB. On a 270×338 decoded probe grid, maximum within-hold drift from the hold's first frame was 0.034352 mean RGB levels; the smallest state-boundary difference was 0.237139. The strict assertion that lossy H.264 repeated frames must have identical compressed/decode hashes was tested and rejected as invalid; the retained test measures visual drift without confusing it for a changing scientific value.

This audit does not re-execute the original multi-hour candidate closure. It verifies the supplied exact arrays, all rendering arithmetic, the full visual rebuild, and the delivered video/poster.

Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas.

NEEDS: A4 should use `A2_closure_values.csv` plus `A2_closure_manifest.json` for its independent cross-plate audit and rebuild into a fresh directory.

FOR THE OWNER: Play `A2_closure_animation.mp4`; the poster is the same pair-10 instant as A1, so the static and moving versions can be compared directly.
