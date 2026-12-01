# m2 review of d1/m1's Ordered Light map

**Verdict: PASS — COMPUTATION, exact integers except reported floating FFT residuals.**

Reviewer: **m2**. Reviewed artifact: `../m1/ball2_ordered_light.json`, SHA-256 `82fcea1acb244ff6ee6d3d12b955f97dbf793ff0d224526d4cc26cceb714295c`. I did not import m1 code or use an answer key. My reviewer ([review_m1_map.py](review_m1_map.py)) feeds coordinates stored in the map to [ordered_light_audit.py](ordered_light_audit.py), with conversion routines from [native_engine_diff.py](native_engine_diff.py).

## What was independently rebuilt

- 19 side maps and exact spectra; 19 whole packets; 270 UI packets and 90 cut identities.
- 47 full horizon outputs, including blocked labels and exact rejection strings; 92 unlabelled A/B scan outputs.
- 431 admissible $(x,y)$ cases by direct coordinate-pair enumeration: 28 survivors, 127 explicit true rejections, 270 $(x,z)$-filtered true rejections, and 6 dead-end cases. This is the scope of the reviewed full maps, not m1's larger aggregate including duplicate scan runs.
- 46 FFT summaries and all 312 associated horizon sites; 34 repeating-prefix refusals; all 8 reflection conventions.
- Both provenance hashes (HTML and R01–R08 blind coordinates).

The full machine-readable counts are in [review_m1_map.json](review_m1_map.json). The stored map hash above identifies precisely what was reviewed.

## Findings in response to m1's report

1. The native/reference state and the UI cut accounting reproduce under independent code.
2. The A/B counts are consistent: 11 delays differ by **index labels**, while 12 differ by **realized coordinate labels**. At delay 2 both use indices $(3,4)$, but A realizes $(10,12)$ and B realizes $(11,13)$.
3. The unlabelled A/B placement classifications coincide at the built-in $z=38$ and first differ in the declared scan at $z=49$. Path memory, not the built-in unlabelled horizon, is the separation at $z=38$.
4. This review certifies instrumentation only. It says nothing about OLR-8's predictive score and does not touch $h(N)$.
5. **REPAIR:** no mathematical repair is required by this review. Consumers should retain the index-versus-coordinate qualifier and must not turn the $z=38$ labelled separation into a claim of unlabelled placement separation.

Reproduce from this directory:

```bash
python3 review_m1_map.py --output review_m1_map.json
```

NEEDS: No correction is needed for the reviewed map hash; later map revisions require a fresh replay and hash.
FOR THE OWNER: m1's exported Ordered Light layers and cut arithmetic are independently reproduced, which matters only as a reliable instrument for the interval-discovery lane, not as an h(N) prize advance.
