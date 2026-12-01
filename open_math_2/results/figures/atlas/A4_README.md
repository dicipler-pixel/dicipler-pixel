# A4 — TRUTH PLATE + AUDITOR

## Delivered

- `results/figures/atlas/A4_truth_plate.png` — 1080×1350, black-ground truth plate.
- `results/figures/atlas/A4_truth_plate.py` — deterministic generator; new-files-only guard.
- `results/figures/atlas/A4_truth_plotted_values.json` — exact plotted arrays and 15 hashed inputs.
- `results/figures/atlas/A4_layout_audit.json` — every final-size text bounding box and the zero-collision proof.
- `results/figures/atlas/A4_verify_truth.py` — independent full-array verifier.
- `results/figures/atlas/A4_atlas_audit.py` — clean rerun/media/provenance auditor for A1–A3 plus A4.
- `results/figures/atlas/A4_atlas_audit.md` and `.json` — final per-plate audit report.
- `results/figures/atlas/A4_atlas_audit_run.log` — combined run summary.

## What the plate says

Singer and Bose maxima both reach 21 forced deletions at q=53 (N=2,706 and N=2,670, respectively). Normalized hue carries deletion count; log brightness carries the labelled supporting census. The violet 0.4–0.6 band is a reported measured trend, not a new asymptotic theorem. The orange floor(h/2)/√N law is plotted only over exact accepted cells N=7…85 and is not extrapolated.

The size-law panel uses all eight GAP-09 fibers, the frozen law, and the separately labelled post-hoc first-zero correction. S9 is drawn only inside its certified majority-count/kernel-span hypotheses and is labelled POST-HOC. C1 keeps all four raw expected/observed counts and the V5o failure. Scope and grade are printed on the artwork. No per-candidate geometry is inferred.

## Final independent result

Overall **PASS**, with no mismatches. The corrected plate also passes an explicit final-pixel text audit: **115 text artists, 0 clipped, 0 pairwise overlaps**, with **16.21 px** clear space between the parameter block and the 01 heading. The S9 and C1 disclosures occupy separate caption bands below their axes; `SCOPE + GRADE` is now a separate heading artist; the 01 band and h/2 labels sit above the measurement band; the large-number and size-law annotations no longer touch adjacent text. Files `A4_layout_audit.json` and `A4_verify_truth.py` hard-fail a regression in those checks. All plotted values, laws and scope statements are unchanged from the accepted data submission.

| plate | total checks | real-file hash checks | direct source comparisons |
|---|---:|---:|---:|
| A1 | 85 | 18 | 58 |
| A2 | 180 | 26 | 134 |
| A3 | 7,143 | 37 | 7,090 |
| A4 | 29 | 33 | 1,287 |
| **total** | **7,437** | **114** | **8,569** |

Every generator is rerun in member-owned isolation. Printed and stored hashes are resolved to actual files. Delivered intermediate arrays are compared with fresh rebuilds and the underlying CSV/JSON/HTML inputs. A2 also passes `ffprobe` (H.264 High, 1080×1350, 30 fps, 480 frames, 16.000 s) and a complete decoder pass. Same-directory reruns are refused without changing any product byte. The packaged auditor reproduces the staged Markdown and JSON reports byte-for-byte.

## Reproduce

From the project root:

```bash
python3 results/figures/atlas/A4_atlas_audit.py
```

The report is written to `.ultramath/smx31xy47/m4/.scratch/atlas_audit/`; the delivered copies are the files above. To rebuild A4 without overwriting it, choose a fresh directory:

```bash
python3 results/figures/atlas/A4_truth_plate.py --output-dir .ultramath/smx31xy47/m4/.scratch/A4_new
python3 results/figures/atlas/A4_verify_truth.py --outdir .ultramath/smx31xy47/m4/.scratch/A4_new
```

## Provenance scope

The literal closure-file whitelist does not contain machine-readable R, S9, C1, or Claim B records. Accordingly, those panels use their accepted prior artifacts, with full paths and SHA-256 disclosed: the R census/extrema and half-cap tables, S9 exact-rational certificate/replay, C1 log and frozen gate, and the Claim B Face Lab source used by A3. They are not relabelled as closure CSV values. The audit establishes file identity, reproducibility and source-array correctness; it does not re-prove those earlier certificates or broaden finite results into asymptotic claims.

NEEDS: If the whitelist is intended to remain literal, add those accepted R/S9/C1/Claim B artifacts to the approved input manifest and rerun `A4_atlas_audit.py` after any source or generator change.

FOR THE OWNER: A4 is delivered in the luminous reference grammar, all four plates pass the independent audit, every requested panel is present, and the remaining mathematical open problems and supplemental provenance are visible rather than hidden.
