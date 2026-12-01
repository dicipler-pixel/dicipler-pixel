# G4 — THE NO-GO REGION: completion record

## Deliverables (project-root paths)

- `results/figures/geometry/G4_no_go_region.png` — 2880×1920 primary artwork, black ground, luminous geometry.
- `results/figures/geometry/G4_no_go_region.svg` — matching vector artwork.
- `results/figures/geometry/G4_no_go_region.py` — deterministic generator; identical to `.ultramath/smx32xlgx/m2/G4_no_go_region.py`.
- `results/figures/geometry/G4_no_go_region_values.json` — all 48 source-derived finite rows, both gates, groups, and provenance.
- `results/figures/geometry/G4_no_go_region_README.md` — encoding, lit-case list, scope, and reproduction.
- `results/figures/geometry/G4_no_go_region.sha256` — checksum manifest for generator and four generated artifacts.

All were new G4-prefixed files. No other member's artifact was edited.

## Source identity

1. `.ultramath/smx1zmf8u/m1/S9_certificate.json`  
   SHA-256 `b55113f99b2ad69e210280e851c6d803edc91991905aa2f7457e613f6851774c`
2. `.ultramath/smx1zmf8u/m1/S9_replay.json`  
   SHA-256 `2789688baf70c85e2d82959675aa44d77f3c86ddede486080aec7b930b11a1d6`
3. `.ultramath/smx1zmf8u/m1/MEETING_S9_deriver.md`  
   SHA-256 `b94bc40d7afb69324c08aad80b74d2290eac50c4f981057d13e32f4b7c53c075`

The generator checks the canonical report's exact hypothesis fragment, post-hoc declaration, pair-channel relaxation wording, and finite-count statement before rendering. The source certificate/replay is the accepted S9 result; this plate does not claim a fresh formal re-proof of that earlier certificate.

## Finite arithmetic and geometry

The certificate gives m=32, L=4, h=1, hence H=mh=32 and H−1=31. For each of the 48 replay variants, the script reads r=`majority_count`, checks r=max(G_count,L_count), reads rad and checks it against `incident_budget_rad`, then computes exactly

C(r,2) = r(r−1)/2, gate 1 = [C(r,2) ≥ 31], gate 2 = [rad ≤ 31].

Both gates together reproduce every stored `constructed` flag. Exactly 10/48 instantiate, all also satisfying rad≤31: r=9 has 2 cases (rad=8), r=10 has 6 cases (rad=9,10,11), and r=11 has 2 cases (rad=11). The other 38 fail gate 1 and remain dark-side, not silently counted.

One actual Matplotlib point artist is emitted per source variant at its exact (r,H); there are 48 case artists. There is no jitter. Nine supplementary summary rings make coincident cases legible, with ring line weight exactly 0.30 points per case. The luminous curve is H=C(r,2)+1; the hatch is a display crop of C(r,2)≥H−1. The second hypothesis is printed by exact rad values and checked at every point. A single closed organic Bezier contour carries the POST-HOC adversary allocation and the words “PAIR-CHANNEL ALLOCATION / NOT A RULER”. The face carries literal 10/48, H=32, H−1=31, both hypotheses, encoding, provenance paths/hashes, scope/grade, Jeromie Beasley attribution, NEEDS, and FOR THE OWNER.

## Outputs / SHA-256

- generator: `a7bca830d4fe4d12f0597042f05d577ce16c17b451ecef500a8b6dbdc5173e3a`
- PNG: `e5599fa027849b94adc32c9c257fb144318be37d9195088bc90261ca28eed93d`
- SVG: `7a12499c8aa01d9cb9a8190af3350d17329607c87200a51c9c4173fa290ec9fc`
- values JSON: `f0f0560cbdb88183a0158a4b5c5e59082c7218c5c1da776199716a02382c8067`
- README: `b11a76e467febf35224c94cf8b54a6af329bdfedaa6d5c5d3766c0563321e350`
- checksum manifest: `146d50632ce659da4997dc6c0e9d577d34267c7132f1f3fbaf74d19f93f81a2c`

## Checks actually run

- The default generator completed and printed all three input paths and hashes and every output path/hash.
- An isolated second process with `TMPDIR` and `MPLCONFIGDIR` redirected and `--output-dir .ultramath/smx32xlgx/m2/.scratch/g4_replay` reproduced the PNG, SVG, JSON, README, and checksum manifest **byte-for-byte** (5/5 `cmp` passes).
- `(cd results/figures/geometry && sha256sum -c G4_no_go_region.sha256)` passed all five entries.
- Renderer audit: 48 point artists at exactly the 48 replay coordinates, 10 lit case points, nine summary rings; all 48 two-gate classifications agree with the replay.
- Layout audit: 38 text artists, zero clipped text boxes, zero pairwise collisions exceeding 1% of the smaller box. Both axes have `axison=False`, zero ticks, and no legends. PNG border pixels are uniformly RGB (5,7,11).
- PNG is 2880×1920 with no creation timestamp; SVG has no date and retains required semantic text. No axes, frames, tick marks/labels, grids, bars, or boxed legends are drawn.
- Tesseract is not installed, so OCR was not run; raster inspection here was programmatic (geometry, pixels, metadata, extents), with SVG/text-artist checks rather than a separate human visual review.

Reproduce from the project root: `python3 results/figures/geometry/G4_no_go_region.py` then `(cd results/figures/geometry && sha256sum -c G4_no_go_region.sha256)`.

NEEDS: a position–label–separation lemma before reopening this adaptive common-boundary route.

FOR THE OWNER: the plate is pure geometry; ten lit pair-channel allocations sit inside the stated boundary, thirty-eight exclusions remain outside, and no lit shape is represented as a new ruler.
