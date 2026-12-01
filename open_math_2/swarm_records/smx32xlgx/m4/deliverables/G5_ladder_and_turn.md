# G5 — The Ladder and the Turn

**Grade: ARCHIVED COMPUTATION.** This plate parses and checks the two named result files and draws their exact values. It does not re-run the parity enumeration or rebuild the eye CSV from raw primes.

## Pure-geometry encoding

- A is one connected staircase solid for the archived $k=10$, $L=54$ ladder. Every prime in the JSON is one tread: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]. Riser height is strictly linear in the kill count; omitted keys in the JSON kill map mean exactly zero.
- The positive counts are [(2, 9880), (3, 1010), (5, 124), (7, 14), (11, 3), (13, 2)]. They sum to 11,033, the recorded positive census. The exact-zero landing contains 19 consecutive primes and continues through p=97; `alive=[]`.
- A1 and A2 are connected magnified details, not rescaled data: their maxima are respectively 1,010 and 124 kills. Heights are linear within each detail and explicitly not cross-panel comparable. No logarithmic height is used.
- B draws all 45 windows. Negative Δ spokes occupy the left, positive Δ spokes the right; angle increases in archived CSV order within each sign. Bright radius is exactly |Δ| drawing units (one unit per prime-gap unit). A faint radial whisker runs from |Δ|−SE to |Δ|+SE, clipped at zero if needed.
- There are 29 negative and 16 positive windows. Spoke numbers 01–45 are source CSV data-row numbers; every full `count_key`, source line, angle and endpoint is in `G5_ladder_and_turn_data.json`.
- Requested extreme labels are **standardized effects z=Δ/SE**, not raw spoke lengths: window 01, z=-4.969627, Δ=-3.061228; window 45, z=+4.255909, Δ=+2.781377.

## Scope and honesty

No h(N), optimality or asymptotic claim. No smoothing, omitted window, multiplicity adjustment or newly fitted confidence interval. The two details are present only for visual magnification and are labelled on the face. The scope and grade are also printed on the artwork itself.

**Text-layer safeguard:** every numeric token in the actual figure Text artists is registered from parsed data, a derived count/aggregate, or the structural zero. Provenance lines and both extreme annotations are also checked as exact whole strings. The canonical positive-extreme callout is Δ=+2.781377, SE=0.653533, z=+4.26. The audit and that exact annotation are embedded in the PNG metadata.

## Inputs consumed / full SHA-256

- `results/run_orders_v1_1/SCOUT_FP_PARITY_k10_OPENMATH.json` — `8904a7b271a5458e26b31638b8b8d50ec4f6b5c8f03ce1683c6132e631cc059a`
- `attachments/so-i-do-a-60bb/eyes_same_counts_opposite_turn_v2.csv` — `38d5820e0810dec5b47ddd066885a85015a0f52501b3b266ca5731eeb0cff5fb`

## Reproduce byte-for-byte

From the project root, with the generator installed at `results/figures/geometry/G5_ladder_and_turn.py`:

```bash
python3 results/figures/geometry/G5_ladder_and_turn.py --output-dir .scratch/g5-independent
cmp results/figures/geometry/G5_ladder_and_turn.png .scratch/g5-independent/G5_ladder_and_turn.png
cmp results/figures/geometry/G5_ladder_and_turn_data.json .scratch/g5-independent/G5_ladder_and_turn_data.json
```

The renderer used matplotlib 3.11.2 / numpy 2.5.3, Agg, 3600×2400 pixels. PNG metadata is deterministic and contains the complete plotted geometry, source hashes and numeric-text audit. All output writes use exclusive creation; existing files are never overwritten. The delivered `SHA256SUMS` uses local basenames.

NEEDS: independent byte-re-run and source-value audit; fresh parity enumeration/raw-prime aggregation only if a higher computation grade is required.
FOR THE OWNER: the long violet landing is exactly zero kills through p=97, and the turn keeps all 45 windows: 29 left/negative, 16 right/positive. The labelled −4.97 and +4.26 are z values; the spokes themselves use raw |Δ|.
