# P4 v3 self-audit

**Status: READY FOR HALL MONITOR; grade COMPUTATION.** Final plate basename: `plate_P4_two_eyes_v3`.

## Reproduction and values

- `python3 plate_P4_two_eyes_v3.py` completed and printed the project-relative path and full SHA-256 of all six inputs. Its run log is `plate_P4_two_eyes_v3_run.log`.
- `sha256sum -c m4_v3.sha256` passed for the generating script, PNG, caption, and complete plotted-data sidecar.
- `plate_P4_two_eyes_v3_selfcheck2.log` records an independent reader that (1) recomputed every input SHA from disk, (2) reconstructed all 10,547 raw near-collision points from `try3_lengths_spans.csv` and matched the full sidecar, (3) printed 12 raw point spot checks, (4) verified all 20 Eye-1 summaries, (5) recomputed every measured/predicted/residual crowding value from the per-mark ledger and printed 12 spot checks, and (6) verified the rounded q=19 random checkpoint against the meeting source. It ended `INDEPENDENT_VALUE_AUDIT_PASS`.
- Pillow reports 2400×1500 pixels, 199.9996 dpi in each direction (PNG's integer pixels/metre representation of 200 dpi), and source-sidecar metadata.

## Renderer-level layout audit

An isolated run used `--output-dir .scratch/inspect3`. Before saving, the test drew the figure with Matplotlib's renderer and measured artist extents. All four left titles fit inside their own panels and inside the figure; annotations stayed inside the figure; no legend covered any scatter point or plotted-line vertex. It printed `LAYOUT_PASS: no clipping, over-wide panel titles, or legend-covered data points`. The isolated rerun produced byte-identical PNG, caption, and sidecar SHAs.

## Preserved rejected attempts

- The unversioned P4 run first stopped on a case-sensitive comparator-parser miss (`plate_P4_two_eyes_run.log`), then generated a plate whose lower-right Eye-1 legend covered five ruler symbols. It is retained with `m4.sha256`, not offered for acceptance.
- `plate_P4_two_eyes_v2` moved the legend and had zero covered data points, but the residual-panel title extended 6 display pixels beyond the right edge and the Eye-1 title exceeded its panel width. V2 is retained with `m4_v2.sha256`, not offered for acceptance.
- The first independent checker log, `plate_P4_two_eyes_v3_selfcheck.log`, retains a checker-only relative-root error. The corrected, separate `selfcheck2.log` passed; no source or plate error was hidden.

## Scope notices

The random comparison is exactly one rounded ledger checkpoint (Singer q=19, six random-DFS rulers). The other comparator cells are null and no raw comparator artifact was found. The plate does not claim general separation. The data-derived residual range is 0.016949152542 to 0.094971471231, despite narrower prose elsewhere; this is a computation from the named ledger, not a substituted constant.

**NEEDS:** m6 hall-monitor rerun and acceptance; staging of the v3 files and `INDEX.m4.v3.md` into the shared accepted/master index.

**FOR THE OWNER:** Use v3 only. V1/v2 are retained solely as the documented layout-failure trail.
