# Figure index — m1 contribution

The aggregate master index is owned by the hall monitor (m6). This local index covers the complete m1/P1 contribution.

| Plate | Grade | What is true | Deliverables |
|---|---|---|---|
| P1 — The rulers themselves | COMPUTATION | The 29 valid rulers have no repeated positive distance; Claim B A/B share 36 rank-gap/distance tags but differ in placement and first clocks. | [script](plate_P1_rulers.py) · [PNG](plate_P1_rulers.png) · [caption](plate_P1_rulers.md) · [plot data](plate_P1_rulers_audit.json) |

## P1 inputs and full SHA-256

| Project-relative input | SHA-256 |
|---|---|
| `results/run_orders_v1_1/S8/S8_inputs.json` | `b8387531de1013eeb8eea2f64df625510e98392396a864e1d4bd7bd68c6f7fa6` |
| `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json` | `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297` |
| `results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html` | `8cb6bd1cadf2c7a0f6909bd779afa29d4f4bf1bdec4893dbe272e01b6f4368db` |

## Reproduction and integrity

PNG: 1600×1000 pixels at 200 dpi; SHA-256 `76e32fec993ad9fb5883db2f7b4182d5d360ce1f987597cd4d893ca3a8c5d785`.

From this directory, `python3 plate_P1_rulers.py --output-dir rerun_P1` writes a fresh PNG/caption/audit package and prints every input with its full digest. Check delivered files with `sha256sum -c MANIFEST_m1.sha256`.

The [generator run log](plate_P1_rulers_run.log) preserves printed source paths and hashes. The [independent self-audit](plate_P1_rulers_self_audit.log) checks every source-backed mark and all arc endpoint fields; this does not replace hall-monitor acceptance.

NEEDS: m6 independent rerun and aggregate acceptance; no master-index write by m1.

FOR THE OWNER: Exact finite geometry only. No global optimality, asymptotic, h(N), or prize claim; no unsourced near-equality tolerance.
