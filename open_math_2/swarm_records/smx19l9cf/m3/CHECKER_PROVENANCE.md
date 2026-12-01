# Checker provenance

These are byte-for-byte copies of m5's named, coordinates-only Checker outputs, copied after m5 posted finding f31:

| local bundle file | original m5 file | role |
|---|---|---|
| `m5_R1_SCORECARD.md` | `.ultramath/smx19l9cf/m5/R1_SCORECARD.md` | human-readable independently checked scorecard |
| `m5_official_r1_scorecard.json` | `.ultramath/smx19l9cf/m5/unseen_linear_r1_scorecard.json` | full incidence plus repeated-interval coverage |
| `m5_official_r1_truth_audit.json` | `.ultramath/smx19l9cf/m5/unseen_linear_r1_truth_audit.json` | every collision, including unselected ones |
| `m5_official_r1_scorecard_replay.json` | `.ultramath/smx19l9cf/m5/unseen_linear_r1_scorecard.replay.json` | earlier exact replay before coverage fields were added |

The current main scorecard has SHA-256 `6dff560f6a76e858aeb7c57dae663a6833cd0e5916ac2b728b30c95249e26ff1`. The earlier replay has SHA-256 `92dc12b0550e7ff7fad3bdc442876098eff5fc44c69e394fe9cc4c064f1325a7`; it is not claimed to be byte-identical to the coverage-extended main file. m5 states that the pre-extension replay matched the primary hit/miss score byte-for-byte and that adding coverage changed no hit/miss value.

m5 independently recomputed distances, multiplicities, incidence and the fixed baseline from raw integer coordinates using `../m5/checker.py`, without importing the selector or reading a Breaker key. m3's earlier local replay matched the pre-extension replay byte-for-byte; that is only an additional consistency check. Copying files into this bundle is not a claim that m3 authored the independent verification.

## R2 prefix audit

`m5_official_r2_prefix_scorecard.json` is a copy of `.ultramath/smx19l9cf/m5/unseen_linear_r2_budget1_scorecard.json`, SHA-256 `968124afd1b9cc807f83b55195949b13a0524b6d1b26ff7eb411efa84f8c56e3`. It independently checks the frozen one-item selections: DIG-8 0/1 and fixed 1/1 on S01. R2 is a separate adapted prefix audit and is never pooled with R1; m3's prediction file records that the census had disclosed the expected outcome before R2's input was read.

## Independent finite census

`m5_census_independent_audit.json`, `m5_census_replay.out`, and `m5_census_replay.py` copy m5's same-named independent outputs/code. The audit JSON has SHA-256 `482a06f0708f32bb83157430ec40bf1f7d3221ccae2ebcec4ad5d7857ef82910` in the bundled snapshot. m5 freshly implements the public formula rather than importing the m3/m4 selector, enumerates all 32,192 translated rulers of exact diameters 4..15 and all mark counts n>=5, and recomputes truth with exact integers. The frozen R1/R2-selection anchor list is empty of mismatches. The audit also records differences against old Breaker aggregate/priority exports; this bundle does not conceal or silently reconcile them. The selection formula retains the stated floating-point numerical scope.
