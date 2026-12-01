# P5 — The prime ladder and the eyes on primes

**Grade: COMPUTATION.** The figure script checks only source parsing, archived arithmetic identities and exact rendering; it does **not** re-run the underlying parity enumerations or regenerate the eye CSV from raw primes.

**Revision v3:** The archived values and plotting definitions are unchanged from v2. v3 responds to a layout-only rejection by giving B1/B2 short headings in a separate band, replacing the cramped zero-axis labels with an internal row-key table strip, shortening and padding the count-axis title, and hard-failing on any pairwise text-artist overlap at final size. Earlier drafts are failure records only and must not enter the master INDEX.

## What is true in the plotted scope

- All 4 archived ladders ($k=7, 8, 9, 10$) report `alive = []`; the sum of per-prime kills equals the archived positive-list total for every $k$.
- The common displayed prime range is $p=2$ through $p=23$. Positive counts are drawn as steps on a logarithmic count axis. Every exact zero is an × on the separate categorical rail; no zero is shifted to a positive pseudo-value.
- For $k=10$, the JSON records zero kills for every subsequent tested prime through $p=97$; those later zeros are stated on the figure and here rather than squeezed into the common $x$-range.
- The eye CSV contributes all 45 unique windows in its archived ascending-$z$ order: 29 negative differences, 16 positive differences and 0 exact-zero differences. Each segment is the archived $\Delta\pm\mathrm{SE}$ interval and each dot is $\Delta$ itself.
- The 3 labelled negative extremes have window 004008012018 at $z=-4.969627$, window 004006012014 at $z=-3.961916$, window 002006012018 at $z=-3.343472$. The labelled positive extreme(s): window 002004006008 at $z=4.255909$. These are archived standardized differences, not multiplicity-adjusted significance claims.

## Definitions and scope limits

$\Delta=$ `next_gap_plus` $-$ `next_gap_minus`; `diff_in_se` is checked against $\Delta/$`se` for every row, and `diff` is checked against the two archived next-gap means. A negative $\Delta$ therefore means that the minus-turn next-gap mean is larger. Window labels preserve the CSV's four three-digit `count_key` fields. Horizontal segments show one archived SE on each side, not a newly fitted confidence interval. There is no smoothing and no omitted window.

The $k=7,8,9$ kill maps are parsed directly from the frozen **Recorded output** comments in `SCOUT_FP_PARITY.py`; they are not fresh calculations in this plate. The $k=10$ map is parsed from its result JSON. Consequently, the plate grades the archived computational results and rendering, not an independent proof or replay.

## Inputs consumed (each is read and its full SHA-256 printed by the script)

- `results/run_orders_v1_1/SCOUT_FP_PARITY_k10_OPENMATH.json` — SHA-256 `8904a7b271a5458e26b31638b8b8d50ec4f6b5c8f03ce1683c6132e631cc059a`
- `results/run_orders_v1_1/staged/SCOUT_FP_PARITY.py` — SHA-256 `85e068628979092ba50993a79f19c544ae0a5538ecc128167041da42aeb520a7`
- `attachments/so-i-do-a-60bb/eyes_same_counts_opposite_turn_v2.csv` — SHA-256 `38d5820e0810dec5b47ddd066885a85015a0f52501b3b266ca5731eeb0cff5fb`

## Reproduce and audit

From the project root, generate into a NEW directory (existing files are never overwritten); the second command verifies the current delivered files:

```bash
python3 .ultramath/smx31va8y/m5/results/figures/plate_P5_prime_ladder_and_eyes_v3.py --output-dir .ultramath/smx31va8y/m5/.scratch/p5-audit-v3
cd .ultramath/smx31va8y/m5/results/figures && sha256sum -c SHA256SUMS.m5.v3
```

`plate_P5_prime_ladder_and_eyes_v3_data.json` records every plotted ladder coordinate, zero-rail value and eye segment endpoint, plus source CSV line numbers and input hashes. The three source SHAs above, the same full plot-data object and the source manifest are also embedded in the PNG metadata.

Delivered manifest: `.ultramath/smx31va8y/m5/results/figures/SHA256SUMS.m5.v3`. Its entries are local basenames, so it verifies from its own directory.

NEEDS: Hall-monitor re-run and source-value audit; independent replay of the $k=7,8,9$ parity runs if fresh-computation status is required.
FOR THE OWNER: The log staircase includes the interspersed zero at $p=5$ for $k=7$, the late $p=23$ kill for $k=9$, and both signs among the prime-window effects; the drawing does not hide either complication.
