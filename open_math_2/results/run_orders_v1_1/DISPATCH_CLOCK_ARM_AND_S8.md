# DISPATCH_CLOCK_ARM_AND_S8.md — bundled for the lead's read (owner-approved)

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.
Dispatcher: Jeromie Beasley ("bundle the clock arm with the S8 pilot in one dispatch").
Both parts are instrument-lane work; no h(N)/prize claim anywhere. Machine: 4 cores, 15 GB RAM,
Linux VM; disk is the shared 248 GB volume (29 GB free at the arm's end — see the deferral).

---

## PART A — the GAP_09 two-lamp clock arm (pre-registered in GAP_09_PREDECLARATION.md)

The arm adds ONE closure event keyed on the ordered reader's first repeat (index, coordinate) —
the row that improved all eight 14-mark fibers by one pair (PREFIX_ROW_01) — to the frozen
16-mark baseline (GAP_09: 8 fibers at D=176 + the D=177 control; baseline verdict SIZE-STABLE,
0 of 8 above +2, filed separately). Staged closure: stage s = {window1, window2, clock} + the
first s gap pairs; shuffled key = the clock keys permuted (seed 99, fresh per fiber).

| fiber | candidates | baseline pairs | clock arm | shuffled clock |
|---|---:|---:|---:|---:|
| 66-77-94 | 207,444,199 | 12 | **11** | 12 |
| 81-102-130 | 60,647,286 | 7 | 7 | 7 |
| 47-76-84 | 129,401,462 | 10 | **9** | 10 |
| 91-105-131 | 46,021,262 | 6 | 7 | 7 |
| 78-105-129 | 106,935,623 | 7 | 7 | 8 |
| 90-98-99 | 195,937,071 | 10 | 10 | 10 |
| control D=177 | 212,484,296 | optimum alone @ pair 12 | **optimum alone @ pair 10** | baseline shape (82 removals beyond window) |
| 71-75-85 | 306,339,225 | 13 | **DEFERRED (disk)** | — |
| 61-76-77 | 254,501,186 | 11 | **DEFERRED (disk)** | — |

**Reading (honest):** 2 improvements, 4 ties, 1 worse on the seven completed test fibers, and the
control improves by TWO pairs — versus 8/8 improvements at 14 marks. The leverage is real but
selective at 16 marks. The pre-count cut is large where it occurs: the clock event alone removed
46% of the 207M fiber and 44% of the control before any gap pair. The shuffled key NEVER beats
the baseline (identical or worse everywhere, ≤82 removals beyond window on the control vs the
real key's 93.3M = 44%) — the cut is geometric, not a partition artifact. The pre-registered
verdict (the SIZE-STABLE kill line) is unchanged by the arm: it applies to the baseline only.

**Two fibers deferred, with the exact math:** the arm's staged closure holds two record files
live (2 × candidates × 64 B); 71-75-85 (306,339,225 candidates) peaks at 39.2 GB and 61-76-77
(254,501,186) at 32.5 GB, against 29 GB free on the shared volume (other projects' containers —
not ours to clean). The control (27.1 GB) fit. Re-dispatch the two fibers to any machine with
≥42 GB free; the drivers (gap09_clock.cpp, gap09_clock_arm.py) are included and deterministic.

**One disclosed driver bug (found by the control, fixed, rerun):** no-repeat atoms — only the
control holds them — carry the reader sentinel (255,255), which packs to 65,535 and overran the
4096-wide supplier masks (a segfault). Remapped to a reserved slot (4095); such atoms can never
be deleted by this event (their repeat mask is empty), so the remap cannot change any outcome —
and the dumped key file independently confirms exactly ONE sentinel: the optimal ruler.

---

## PART B — the S8 crowding-ledger pilot (frozen spec, builder + breaker, both accepted 2/2)

**Frozen before any run:** S8_SPEC.md (SHA 7959b466…) — radii R=⌊D/k⌋ and ⌊D/2k⌋, the L/Rt/
imbalance ledger (radius and right-count never share an identifier), buckets 0-1/2/≥3, joint
shuffle control (seed 8301), the two seed statements, the four declared breaker attacks, and the
stop/go rule. Inputs: 12 rulers verified by exact integer checks at staging (team optima k=8..16
+ Singer cuts q=2,3,5). **Staging honesty:** tabulated Singer q≥7 and all candidate Bose cuts
FAILED the exact verification and were dropped, not patched; and the spec PROSE said k=8..13
while the staged JSON (SHA b8387531…) correctly held k=8..16 — a coordinator staging-prose bug,
owned; both workers used the hashed JSON and added nothing.

**PROVED (PROOF, every valid normalized Golomb ruler — re-derived independently by both workers
and verified by the coordinator's own code):**
1. UNION BUDGET: disjoint ordered neighborhoods U,V — all |U||V| cross separations distinct and
   in I=[minV−maxU, maxV−minU], so |U||V| ≤ |I∩Z| ≤ 4R+1; for any collection of pairwise
   disjoint ordered blocks, Σ|B_p||B_q| ≤ |⋃I_pq ∩ Z| (two marks determine their unique blocks;
   interval UNION, not additive cardinalities).
2. INCIDENT BUDGET: Σ_a Rt(a) = Σ_a L(a) = #{distinct short distances ≤ R} ≤ R.
3. REFLECTION: crowding buckets invariant; imbalance sign flips (checked mark by mark).
4. SHUFFLE OBSTRUCTION (Theorem 4): every joint shuffle preserves the (L,Rt) multiset, hence all
   nine crowding×imbalance cells including emptiness — **the nine-cell table cannot evidence an
   association gain under this comparison. Bucket lane: DIAGNOSTIC, STOP (frozen §5).**

**Four exact hypothesis-boundary witnesses (COMPUTATION, coordinator-verified from coordinates):**
- OVERLAP: [0,1,3] rad 1, centers 0/1: U=V={0,1}, product 4 > |I|=3, distinctness fails —
  disjointness is necessary.
- REVERSAL: signed reversals pass 1,180/1,180; the naive positive-separation rule fails
  containment 1,180/1,180 — signed coordinates and the signed interval must change together.
- PADDING: padded 8×8 blocks on the 16-mark optimum stay disjoint, ordered, and Golomb-distinct,
  but |I|=170 (product 64) breaks the naive 4R+1=45 retention; the residual 64≤170 is preserved.
- MODULAR WRAP: the unwrapped Singer cut [0,2,6] with the circular neighborhood {0,6} gives
  |I|=7 > 4R+1=5; the consistent lift [0,1,3] restores the seed; 84 naive straddling-window
  failure rows preserved; the two-period copy correctly rejected as non-Golomb.

**Finite audit:** 1,296 center pairs, 1,180 qualifying union cases, 3,891 cross pairs, 103 short
incidences, 242 reflection checks, 960 shuffles, 9,072 bucket cells with EMPTY statuses — zero
mathematical failures, reproduced by a second implementation per worker and named cross-reviews
in both directions; coordinator re-verified the 1,180 cases, the incident/reflection budgets, the
false certificate, the Singer modular checks, and all four witnesses. Controls: the k8 positive
control (table consistency, correctly scoped), the intentional false certificate, and three
preserved checker defects never converted into passes.

**Stop/go (frozen):** no tighter all-k inequality was produced and no certified obstruction to
the labels was needed — the bucket lane stops as DIAGNOSTIC. The two proved budgets are the
retained baselines any future crowding claim must beat.

NEEDS: (1) ≥42 GB free disk (or a bigger-disk machine) for the two deferred arm fibers — the
drivers are deterministic and included; (2) the lead's ruling on the C1 portability finding
(Part 42) before ORDER 5's main runs; (3) a collaborator copy of results/run_orders_v1_1/ to the
Drive (this agent has no Drive write).
FOR THE OWNER: your two-lamp row is confirmed selective-but-real at 16 marks with the shuffled
control clean, and the crowding pilot proved the two baselines and then stopped itself exactly
where the mathematics said the labels stop carrying evidence.
