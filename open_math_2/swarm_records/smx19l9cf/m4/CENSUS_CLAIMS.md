# Small-failure census behind R1 (Breaker computation)

**Scope/status.** These are exact-integer, exhaustive COMPUTATION results against m3's frozen DIG-8 v1, SHA-256 `85d53294474e0c5782fbb4424884029f9756b43f4042c1e55e1afc8f514788e8`. They are case-selection results, not the independent Checker scorecard. m5 must replay any minimality claim before it is promoted to verified.

## Universe and exact counts

Every integer ruler was translated to `0=x_0<...<x_(m-1)=D`. At eight labelled inspections the rule requires at least eight intervals, hence at least five marks (ten intervals). For each exact diameter `D`, every subset of the `D-1` interior integer positions having at least three elements was enumerated, for every mark count `5<=m<=D+1`. Thus there is no sampling or restriction to a preferred mark count.

The number at exact `D` is

`2^(D-1) - C(D-1,0) - C(D-1,1) - C(D-1,2)`.

The independent strata used for construction were:

| diameters | rulers | full-8 comparison losses (rule hits < fixed hits) | zero-yield comparative failures |
|---|---:|---:|---:|
| 4..9 | 382 | 8 | 0 |
| 10..14 | 15,532 | 854 | 0 |
| 15 | 16,278 | 936 | 2 |
| **4..15** | **32,192** | **1,798** | **2** |

A zero-yield comparative failure means the rule has zero hits while the fixed eight have at least one. These counts do not claim anything about rulers of diameter greater than 15, circular geometry, runtime-error cases, or statistical performance on a random population.

## Minima supplied by the enumeration

1. **Smallest-diameter full-budget comparison failure: `D=9`.** There are no such failures for `D<=8`, and exactly eight at `D=9`. The five-mark mirror pair is `(0,1,3,7,9)` and `(0,2,6,8,9)`, each with private-search outcome 3 rule hits versus 4 fixed hits. These are R02/R06.
2. **Smallest-diameter zero-yield comparative failure: `D=15`.** No such failure occurs below 15. Exactly two occur at 15: `(0,2,3,10,11,15)` and its reflection `(0,4,5,12,13,15)`. Each has private-search outcome 0 rule hits versus 4 fixed hits. These are R01/R05.
3. **Smallest-diameter prefix comparison failure: `D=7`, already at one inspection.** The exhaustive prefix scan has no failure for `D<=6`. On `(0,1,4,5,7)`, the first rule inspection is `[3,4]` (private outcome MISS), while the first fixed inspection `[0,1]` is a HIT: 0 versus 1 at budget one. At full budget eight the same ruler ties 6 versus 6, so the eight-check aggregate conceals the one-check failure. This case is reserved for a separately labelled budget-one round, not silently inserted into R1.

## Reproduce (from this directory)

```bash
python3 adversarial_search.py --mark-counts 5 6 7 8 9 10 \
  --max-diameter 9 --output private_small_all_k.json
python3 adversarial_search.py --mark-counts 5 6 7 8 9 10 11 12 13 14 15 \
  --min-diameter 10 --max-diameter 14 --skip-homometric \
  --output private_mid_all_k.json
python3 adversarial_search.py --mark-counts 5 6 7 8 9 10 11 12 13 14 15 16 \
  --min-diameter 15 --max-diameter 15 --skip-homometric \
  --output private_d15_all_k.json
```

The script rejects any changed frozen-rule hash. `truth()` in `breaker_tools.py` independently recomputes linear multiplicities after the selector produces its order; the selector is never given this truth table. These files preserve full per-case output for audit. The m4/m5 implementations agreed on full incidence for 1,000 seeded random rulers before R1, but the required named replay of these exact census minima remains a separate task.
