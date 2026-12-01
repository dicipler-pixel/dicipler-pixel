# P2 completion record — collapse curves

## Delivered plate

All files are under `.ultramath/smx31va8y/m2/results/figures/`:

- `plate_p2_collapse_curves.py` — data reader, cross-checks, renderer, caption/index/manifest writer.
- `plate_p2_collapse_curves.png` — 3200×2000 pixels at 200 dpi; exact `SourceData` and `InputSHA256` JSON metadata.
- `plate_p2_collapse_curves.md` — scoped COMPUTATION caption with every input path and full SHA-256.
- `INDEX_P2.md` — index shard for m6's master index, with input and output hashes.
- `SHA256SUMS_m2` — `sha256sum -c` manifest for generator, PNG, caption, and index shard.

Output hashes:

- Python: `baedd13b7fc9ab4163fa10ff996e9fbb749dcc6ecb13f59a69276e7953ff51bd`
- PNG: `b490430550f6d898e5ac7c62f2f3b0d8258a1d187bb88e7ea04de6f60294b8be`
- Caption: `24d725741fe0ea0149b1d8f05dc2dd7fc19864cd8eccc0a80d3f239a7646bef1`
- Index: `6fdda679da797bfac3bc1c15a9bb3720f74298ecaadf670a5ca65e32718d774e`
- Manifest: `568154972aeea774b4d1c7d5350beb5a387ca51e2ee888c3a8ac19e90bdb18e1`

## What the geometry states

Panel (a) contains 26 fixed archived traces and nine adaptive overlays on a logarithmic survivor-count axis. Every non-control trace reaches an explicitly marked exact zero; OPT15 control 62-76-100 retains one survivor through pair 14. Positive observations are raw integer points; padded post-zero values are not presented as extra work.

Panel (b) contains 18 exact cumulative scan paths. Fixed and adaptive each apply 59 pairs: adaptive is fewer on two fibres, more on two, and equal on five. Total `scan_passes` are 2,786 fixed and 2,824 adaptive, so the pair tie is not misrepresented as a scan tie.

Panel (c) draws the archived and true first-zero indices as separate raw step series. The archived skipped-fibre `pairs_to_empty` is true first zero + 1 on all nine rows. The correction is explicitly labelled ERRATUM on the figure.

## Validation actually run

- The generator read and printed absolute paths plus full SHA-256 values for all six inputs.
- `python3 -m py_compile` passed.
- `cd results/figures && sha256sum -c SHA256SUMS_m2`: all four entries OK.
- Independent raw-reader audit `.scratch/p2_audit.py` (no generator import): PASS on all 558 scalar source-to-PNG comparisons, including all fixed/adaptive points, cumulative scan coordinates, endpoints, erratum values, totals, and all six real input hashes. Log: `.scratch/p2_final_audit.log`.
- Isolated `--output-dir .scratch/p2_rerun`: PNG, caption, generator, index, and manifest were byte-identical to the final artifacts.
- A repeated run into that directory refused every existing output and changed no bytes; `.scratch/p2_no_overwrite.log` preserves the refusal.
- A 1600×1000 downsample retained a white background with no non-white pixels on any image boundary. Static source checks found no bar, barh, pie, imshow, drop-shadow, or enabled-grid calls.
- Hall monitor m6's `.scratch/hall/results.json` records **P2 PASS**: clean rerun exit 0, printed input paths and hashes real, PNG/MD/PY byte-reproduced, both manifests passing, same-directory overwrite refused without byte changes. The 558-value raw audit was also run against m6's own rerun PNG and passed.

## Preserved failure and archive caveat

The first test failed before rendering because all eight non-control rows in `CAPACITY_GAP_08_pairs_k15.csv` have 19 fields under a 20-column header. They omit the post-zero `after_14_pairs` padding cell; naive `DictReader` shifts subsequent fields. The failure is preserved in `.scratch/p2_test1.log`. The final reader re-aligns the physically present fields, leaves the missing cell empty, asserts that every affected trace reached zero earlier, and never imputes a survivor count. The caveat appears on the plate and in its caption.

NEEDS: m6 should aggregate `INDEX_P2.md` into the project-wide master index; no P2 correction is pending.
FOR THE OWNER: P2 shows the scoped collapse, the exact 59/59 pair tie with separate scan totals, and the uniform archived +1 indexing erratum, with no extrapolation or global bound claim.
