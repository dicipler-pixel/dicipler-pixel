# REPLAYS_OPENMATH_v1.md — ORDER 4 (second-worker replays), RUN ORDERS v1.1

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

Machine: Linux VM, 4 cores, 15 GB RAM. Node.js is NOT installed in this VM; the two JavaScript
replays were executed under QuickJS 1.19.4 (pip) with the runtime shims disclosed below. The team
scripts themselves were downloaded from the Drive folder, verified against the SHA-256s the team
posted, and executed byte-for-byte — no team file was edited (house rule).

Script SHAs (all equal to the team's posted values):
- CAPACITY_GAP_07.py 6e802e59800270df3bd5585ecd943eaf282f89f4758c1e60fb08a2d81e5ec4c9
- CAPACITY_GAP_08.py 1249a23ccf768e7dc717399a626d5091ce0b217d2ce81482c16b2f77ab42cf0a
- third_read.js ae6a270ebc4900c6a8151c56141f88da141685827a8c7fdff1df633d35a91667
- verify_ordered_light_v1_1.js b328ee92579e312f126170f926080a7f523ca9f4f5f565aa8e827fe5f29c2467
- gap_disk_audit.cpp 18f85b3ceedc959558eb7b8218dc2c7e7a0febfa591f458bc44608651e0ac7b6
- run_gap07_counts.py acb35bdb64f19964eb730f2107028156e43ff7d113017bffe0db71549ec3da45
- run_gap08_sample.py 0aa7b8687fa5b141bf6461e017ee60e70ad2d6b8676652759e8aa97af3c295ca
- run_gap_shuffle.py 115a98126a82109f9823b4c7e33a8243a4f612a209952b10cd042fb32924d341

## 4.1 CAPACITY_GAP_07.py — expected: reproduce both CSVs exactly. GOT: PASS.

| object | expected | got | verdict |
|---|---|---|---|
| CAPACITY_GAP_07_pairs_k14.csv | byte-identical to Drive original | sha256 5ef73ec5…92354, identical | PASS |
| CAPACITY_GAP_07_shuffled_k14.csv | byte-identical to Drive original | sha256 972fcead…4d0d, identical | PASS |
| 144 count cells via Dot's C++ engine vs archived CSV | 144/144 | 144/144 MATCH, control survival asserted at every step | PASS |
| calibration row (37,69,80) | 111,555 / 110,133 / 4,427 | 111555 / 110133 / 4427 | PASS |
Wall time: 5m26s (Python, whole 9-row run), 4s (C++ 144-cell audit).

## 4.2 third_read.js — expected vs got (BALL_LOOP_PLACEMENT_READS.md numbers)

Runtime substitution, disclosed: executed under QuickJS; the only shims are `process.argv`
(shaped `[node, script, ...args]` exactly as node provides), `console.log`, and the
`Array.prototype.at` shim this QuickJS build needs. The team script is byte-for-byte.

Run `third_read.js` (default 18 ≤ D ≤ 24):

| field | expected (team doc) | got | verdict |
|---|---:|---:|---|
| total seeds | 1,462 | 1462 | MATCH |
| third beats second (diff) | 7 | 7 | MATCH |
| second-reading continuations (base) | 35 | 35 | MATCH |
| third-reading continuations (step) | 42 | 42 | MATCH |
| oracle trial triples agreeing | 21,057 | 21057 | MATCH |

Run `third_read.js 25 31`:

| field | expected | got | verdict |
|---|---:|---:|---|
| oriented seeds | 16,366 | 16366 | MATCH |
| third-reading supported x (some) | 3,840 | 3840 | MATCH |
| second-reading supported x (baseSome) | 2,548 | 2548 | MATCH |
| summed continuations, third (step) | 4,681 | 4681 | MATCH |
| summed continuations, second (base) | 3,083 | 3083 | MATCH |
| strict gains (diff) | 1,428 | 1428 | MATCH |
| legal trial triples, labelled rule vs direct enumeration (oracle) | 572,444 | 572444 | MATCH (no n≠m throw fired) |

Wall time: 0.6s and 8.4s (QuickJS). Independent cross-check: a from-scratch Python enumeration of
the seed sets gives 1,462 and 16,366 — agreeing with both the doc and the JS run.

## 4.3 verify_ordered_light_v1_1.js (next to Face_Lab_Ordered_Light_v1_1.html) — GOT: PASS

Runtime substitution, disclosed: `require('fs')` reads the staged v1_1 HTML; `require('vm')`
injects the harness context's entries as globals and evals in global scope; `require('node:assert/strict')`
is a callable assert shim with match/equal/deepEqual; `clearTimeout`/`setTimeout` are no-ops;
`Array.prototype.at` shimmed. The harness and the v1_1 HTML run byte-for-byte.

| field | expected | got | verdict |
|---|---|---|---|
| DOM harness | printed as passed | `"DOMHarness": "passed"` — every assertion passed | PASS |
| horizon sweep | (not pinned by the order; reported as computed) | horizons 8,822 | computed |
| oracle trial triples | (not pinned; reported) | **291,126** | computed — this independently reproduces, from the staged v1_1 files, the 291,126-triple figure previously known only from the unstaged lineage document |
| translated witness strings | (not pinned; reported) | 80,848 checks across offsets 0/19/100/496 | computed |

The harness's own assertions verify, among others: the prefix row `10 → 12, 15` and its +100
shift; the parallelogram and AP rejection reasons with translated labels; the empty-prefix
disabling; the memory-result row **"36 matching entries … clock 8 for A, 9 for B"** (the two
9-mark rulers that share all 36 tags and first repeat at clocks 8 vs 9 — the lead's Claim B and
the row Dot's chat message proposed testing against the gap rows); and the right-launch reading.
Wall time: 4.9s (QuickJS).

## Notes
- All three replays are COMPUTATION on the staged team files; no claim beyond the reproduced numbers.
- Open Math's independent referee implementations (a from-scratch Python re-implementation of the
  GAP-07/08 model semantics and brute-force Golomb truth) were used to validate the disk engine's
  semantics and the seed counts; they are new files in results/run_orders_v1_1/openmath/.

Ask: if the lead's hourly check needs these on the Drive, a collaborator must copy
results/run_orders_v1_1/ — this agent has no Drive write path.

For Jeromie: every number your team published on the three replay lanes reproduces exactly here,
including the two-ruler prefix row your light reader exposes — the instrument's arithmetic is
confirmed by a second worker end to end.
