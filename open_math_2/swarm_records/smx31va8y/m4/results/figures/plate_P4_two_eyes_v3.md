# P4 — The Two Eyes

**Grade: COMPUTATION. Scope:** the 20 Singer/Bose holdout rulers in the named holdout file. No asymptotic, optimality, $h(N)$, or prize claim is made.

![P4 — The Two Eyes](plate_P4_two_eyes_v3.png)

## What is plotted

- **(a) Exact raw field.** All 10,547 near-collisions are drawn individually. For two mark pairs with $|\Delta\text{length}|=w=1$, $x=(L_1+L_2)/2$ coordinate units and $y=|\Delta(j-i)|$ marks. Points are not binned, aggregated, smoothed, or value-adjusted.
- **(b) Exact cut summaries plus one scoped comparator.** The 20 cut symbols are recomputed from the raw pair CSV and agree with `eye1_readings.json`. The grey horizontal band is their observed equal-span-fraction range. The only random-DFS symbol is the disclosed Singer q=19 checkpoint aggregating 6 matched-$k/D$ random rulers; its values are rounded in the meeting source. The cut symbol uses the exact CSV-derived reading. No random point field is available, and all other random fields in the eye JSON are null. **OPEN:** the full comparator set and raw random rulers.
- **(c,d) Recomputed crowding readings.** At $r=\lfloor k^{3/2}\rfloor$, capacity for mark-rank $a$ is $\min(a,r)+\min(k-1-a,r)$. Measured slack is $\operatorname{mean}_a(1-c_a/\text{capacity}_a)$. The archived density rule is $\operatorname{mean}_a[1-((k-1)2r/D)/\text{capacity}_a]$. Both formulas reproduce `eye2_readings.json` from `try4_crowding_ledger.csv` for every ruler. Residual $=$ measured $-$ predicted; the observed residual range is 0.016949152542 to 0.094971471231. Every residual is positive. Lines merely connect the exact readings.

The plate demonstrates these finite computations, not separation of algebraic cuts from random rulers in general. The coordinator-specified eye definitions remain scoped to this archive.

## Audit trail

`plate_P4_two_eyes_v3_data.json` contains every plotted raw point and summary in a documented schema. Run `sha256sum -c m4_v3.sha256` from this directory. For an isolated rerun, use `python3 plate_P4_two_eyes_v3.py --output-dir NEW_DIRECTORY`; existing outputs are never overwritten.

### Inputs consumed (project-root-relative paths and full SHA-256)

- `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json`  
  `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297`
- `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/try3_lengths_spans.csv`  
  `a2a1edf20f52b858de3301b0609f99841ef63a299903f1f6d9a3f69ceadce9b5`
- `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/try4_crowding_ledger.csv`  
  `7073fdf130dd37a47ab25c96f9bd070258da8f1ddbadfbaea1d36da34cf02112`
- `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/eye1_readings.json`  
  `d692f06e4da1095a8acbab46db0191768b3c9d25ae32b5c603b3499b0e2e2759`
- `results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/eye2_readings.json`  
  `73097149f98225d83aa3204b8060adea667e4c4b9140d25cb2eafe7900b7f61c`
- `results/meeting01/MEETING_01_OPENMATH.md`  
  `27835a859102c010a48e2257bd8a86eaa073483be5b630b708bc15c784c6611c`

**NEEDS:** Hall-monitor rerun and source-value audit; a full raw random-DFS comparator artifact before any broader comparator claim.

**FOR THE OWNER:** The raw geometry shows where equal-span and unequal-span near-collisions sit, and the residual panel shows the exact density shortfall instead of hiding it in prose.
