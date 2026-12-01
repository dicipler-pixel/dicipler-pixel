# A2 completion report

Delivered under `results/figures/atlas/` as new files:

- `A2_closure_animation.mp4`: H.264 High/yuv420p, 1080×1350, 30 fps, 480 frames, 16.000 s. SHA-256 `28b145821ddbf6bd829cd82fd1c459b4b7fe341399883e3a9eb633917afa46fd`.
- `A2_closure_poster.png`: frame 330, pair 10, 13,354 survivors. SHA-256 `90a6df840d83b4ad523cd379b730ba637b42461f3810f7ba227385d6c5c002b1`.
- `render_a2_closure.py`: deterministic generator with input SHA printing, codec check, new-file refusal and automatic PNG fallback. SHA-256 `682ca31505f8b46cf1f8ccf6da6f7d1e1b26d5b28d3a11d46b418b8746a3fa35`.
- `A2_closure_values.csv`: exact intermediate array and frame ranges.
- `A2_closure_manifest.json`: full four-input provenance, vector, arcs, encoding and output hashes.
- `encode_a2_closure.sh`: exact ffmpeg fallback command.
- `A2_validation.json`: independent final-artifact audit, PASS, 89 checks, no mismatches.
- `A2_README.md`: full reproduction, validation and scope notes.

The animation uses A1's fiber `71-75-85`, begins at 306,339,225 candidates, passes through the exact window and 14 pair counts, and reaches first zero at pair 13. The poster uses A1's pair-10 instant (13,354 survivors; 25,125 removed there). Hue is labelled kill event; brightness is log survivor value with a log tick ladder and zero shelf; orange is the exact state law; white outlines only current state. Arc endpoints were parsed from SHA-verified `gap_disk_audit.cpp` and are explicitly equal-spaced mark-index geometry, not ruler coordinates. No per-candidate geometry was invented.

Independent read-back checked all 16 counts, 15 removal deltas, all arc endpoints and frame ranges, input/output SHA-256s, video codec/dimensions/rate/frames/duration, and poster dimensions. Decoded frame 330 versus poster: MAE 0.589702/255, PSNR 39.608 dB. On the decoded 270×338 probe grid, maximum within-hold drift was 0.034352 mean RGB levels versus minimum state-boundary difference 0.237139. The original closure engine was not rerun; the full visual build was rerun and all supplied arrays were verified.

Register `d4` is the A2 temporal renderer; A1 remains m1's static field.

NEEDS: A4 should rebuild `render_a2_closure.py` into a fresh directory and use the ledger/manifest plus `A2_validation.json` for cross-plate auditing.

FOR THE OWNER: `A2_closure_animation.mp4` is the direct deliverable; `A2_closure_poster.png` aligns exactly with A1's chosen instant.
