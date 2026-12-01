# P5 v1 packaging failure — preserved, superseded by v2

The unversioned `plate_P5_prime_ladder_and_eyes.*` draft is retained without alteration and must not enter the master INDEX. Its independent numerical audit passed (36/36 ladder points, 17/17 zero markers and 45/45 eye segments), but its packaging did not satisfy the hall monitor's generic audit interface:

1. Its manifest entries were project-root-relative, so verification worked only from the project root, not from the manifest directory.
2. Its caption embedded the current output and manifest location, preventing byte-identical captions in an isolated rerun.
3. Its PNG did not embed the exact plot-data object in metadata.

The corrected `plate_P5_prime_ladder_and_eyes_v2.*` files have local-basename manifest entries, output-independent reproduction text, and PNG `PlotData` / `SourceManifest` metadata equal to the sidecar JSON. A clean rerun reproduces the generator, PNG, caption, data JSON and manifest byte-for-byte. The source values and plotted sign convention are unchanged.

NEEDS: Audit and index v2 only; keep this note with v1 as the failure record.
FOR THE OWNER: No numerical correction was needed between v1 and v2; v2 corrects reproducibility packaging and makes the underlying plotted values directly readable from the PNG.
