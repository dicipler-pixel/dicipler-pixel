# results/figures/INDEX.md — every plate, its source data, and its verification state

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

Two waves run in parallel:
- `smx31va8y` — the VERIFIED DATA LAYER: plain-style geometry plates, each checked by the
  coordinator's own recomputation from source data (not from the caption), plus a hall monitor.
- `smx31xy47` — ATLAS-GRADE RENDER: the owner's visual grammar staged at
  `reference/GRAMMAR.md` (black ground, luminous data, two orthogonal channels, log colourbar,
  one huge state number, exact-law curve with a marker at the current instant, honesty line).

## Accepted (coordinator-verified)

| plate | what it states | grade | verified by | file |
|---|---|---|---|---|
| P1 rulers | Distinct distances make valid rulers; identical tags do not make identical rulers. All 9 team rulers and all 20 holdout cuts carry zero collision arcs; the Claim B pair shares 36 tags yet first repeats at x=8 (clocks 8/13) vs x=9 (clocks 9/12) | COMPUTATION | my recomputation: 21 arcs per ruler; first repeat at index 4 both; landing 8 vs 9; runs 13 vs 12 | `accepted/plate_P1_rulers.png` |
| P3 lattice | Every q=59 mark-pair distance occurs once (1,770/1,770 Singer, 1,711/1,711 Bose); the crowding ledger gives exact L/Rt at every mark | COMPUTATION | my recomputation of all pairs and every L/Rt row; max\|imbalance\| 11/3/8/4; ΣL=ΣRt on all four panels; byte-identical rerun | `accepted/plate_P3_distance_lattice.png` |
| P4 two eyes | 10,547 raw near-collisions across 20 cuts; measured crowding slack exceeds the density prediction on all 20 (residual 0.0169–0.0950) | COMPUTATION (partial) | my summation (10,547) and residual recomputation (exact match); comparator set is ONE ledger-derived checkpoint — flagged open | `accepted/plate_P4_two_eyes_v3.png` |

## Named defects filed, not smoothed
- P1: the provenance line labels `Face_Lab_Ordered_Light_v1.html` but quotes v1_1's SHA
  (8cb6bd1cadf2…; v1's real SHA is afa723b267af…). Numbers unaffected; caption must name v1_1.
- P4: the random comparator is a single ledger-derived, rounded checkpoint. `eye1_readings.json`
  holds no comparator values (an earlier randomized-DFS attempt returned None at k≥20).
  `eye1_comparators.py` is now computing and STORING matched random rulers so a v4 can replace it.

## Open / in flight
- P2 collapse curves (fixed vs adaptive + the +1 erratum drawn), P5 prime ladder, P6 synthesis
  with hall-monitor audit — data-layer swarm.
- A1 collapse field, A2 closure animation (mp4), A3 ruler atlas, A4 truth plate + auditor —
  atlas swarm.

## Why plates are checked this way
Every number must come from a named file whose path and SHA the generating script prints. A plate
is accepted only after I recompute its central values from the source data myself. Where the data
cannot support a visual claim, the plate says so on its face rather than inventing geometry.
