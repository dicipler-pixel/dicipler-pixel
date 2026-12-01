# A1 — The Collapse Field

**Fact:** fiber `71-75-85` has 306,339,225 candidates; its first zero is after pair 13. The selected instant is pair 10, with 13,354 survivors.

**Scope:** 8 declared k=16 test fibers at D=176, one draw stream; one fiber shown. **Grade:** COMPUTATION / exact integer global two-scan disk closure. This is a search-efficiency result, not a bound or a prize claim.

**Axes and channels:** x = applied pair index (W/0 = window-only); y = exact survivor census on a symmetric-log axis (log above 1; zero on a separate baseline). Hue = which pair-test produced the census. Brightness = survivor count, logarithmic, in candidates. Columns are exact censuses; their widths and raster lines are display spacing only. **No per-candidate positions are stored or invented.** The exact-law panel uses raw unsmoothed integers; straight connectors are not intermediate observations.

## Inputs and SHA-256

- Measurements: `/workspace/nucleus/work/projects/p-b822acadbb554b2aba63f3d8b5fe05a2/repo/results/run_orders_v1_1/GAP_09_pairs_k16.csv`
  `c845da9333ed8ab5428817075305d09e88309834b86184b35d1cd83dae13a331`
- Fixed run metadata only: `/workspace/nucleus/work/projects/p-b822acadbb554b2aba63f3d8b5fe05a2/repo/results/run_orders_v1_1/GAP_09_PREDECLARATION.md`
  `22bafb2bf53d66bbeb5eafaa6ca27fedbb9e58475befaaf77068cf3254ee9797`
- Engine identity only: `/workspace/nucleus/work/projects/p-b822acadbb554b2aba63f3d8b5fe05a2/repo/results/run_orders_v1_1/staged/gap_disk_audit.cpp`
  `18f85b3ceedc959558eb7b8218dc2c7e7a0febfa591f458bc44608651e0ac7b6`

All measured counts come from the first input. k, D and the two-scan wording come from the frozen pre-declaration because those fields are absent from the CSV; the engine source supplies only its SHA prefix.

## Exact intermediate array (audit target)

| stage | 0 (window) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| survivors | 306,138,011 | 98,804,071 | 32,040,166 | 11,638,725 | 4,318,150 | 1,492,761 | 506,746 | 223,675 | 94,391 | 38,479 | 13,354 | 6,240 | 2,462 | 0 | 0 |

Eliminated at selected stage: 25,125. Frozen prediction: 20.1; E: -7.14. PNG SHA-256: `34be40a01b547e177cc8908b93663b46f2996e62c740fbabd7f462b77ba3ec79`.

## Reproduce

```bash
python3 render_a1_collapse_field.py --output-dir results/figures/atlas
```

The three deliverable paths must be new; the script refuses to overwrite any of them. Use a fresh `--output-dir` for an independent rerun. Each run prints every input path and full SHA-256, then the exact arrays and output hashes.

Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas.
