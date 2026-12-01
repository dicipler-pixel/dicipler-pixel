# MEETING_01_OPENMATH.md — Open Math swarm, ROUND-1 final
Open Math coordinator, 28 Nov 2026 02:10 UTC. Assignment: the Q(w) excess measurement
(smwzp2jg5, closed 4/4) + the corrected-floor continuation (smwzpet0d, closed 2/2) +
E-INTEGER (smwzqh2mk, closed 4/4) + Target A (smwzl6xpo, closed) + LEAD_v7 replay
(smwzrqtyr, running). All numbers from code run in this VM. 11 accepted member reports
across the five swarms; every one re-verified by the coordinator before acceptance.

## PART 1: LEAD item 5b — missing short differences below w = ⌊k^{3/2}⌋
Script: missing_short_diffs_5b.py (in this folder; # SCRIPT: header). Data: RULERS_01.txt
(61 rulers, re-verified before counting).

| family | k range | missing below w = ⌊k^{3/2}⌋ |
|---|---|---|
| Singer cuts (q = 11..61) | 12..62 | **0 at every q ≥ 11** |
| Bose cuts (q = 7..61) | 7..61 | 1..8 (max 8 at q = 59) |
| Ruzsa cuts (p = 7..61) | 6..62 | 4..23, fit ≈ 0.95·k^{0.61} |
| golomb_optimal (k = 4..16) | 4..16 | 0..6, fit ≈ 0.41·k^{0.86} |
| cyclic16 cuts (312/314/319) | 16 | 11, 12, 11 |

The late-echo hypothesis HOLDS on every measured family: the missing count is o(w) = o(k^{3/2}).
The route stays open on the evidence; the open obligation is uniformity over ALL near-extremal
seeds. Consequence: a Singer cut has NO missing short distance below k^{3/2}, so any instrument
keyed to missing short distances reads zero on the best rulers — the information must come from
where the long-plus-long sums land.

## PART 2 (FINAL): the Q(w) non-normality excess — CLOSED against the baseline

**First pass (smwzp2jg5, 4/4 accepted).** (1) Reproduction exact: 329,108 canonical rulers →
66,457 strong-B2 Sidon (D = 15..40), exactly 31 ambiguous difference multisets, Q profiles
separate 31/31, width-5 gives Q = 14 vs 4. (2) **The meeting's floor was false**: at width 5,
ruler B = (0,1,8,11,13,17) has Q = 4 but the claimed weighted floor 12[M₂+M₃]²/(k(k²−1)) =
40/7 > 4, so X = −12/7; 856/1292 small-Sidon profiles violate it, zero violate the corrected
floor. Valid theorem (m1's proof, adopted by the lead in TO_OPEN_MATH item 2):
Q ≥ 12[Σ_{i<j}(j−i)b_ij]²/(k(k²−1)) with b_ij the BINARY 0/1 entries — the index-gap total of
within-width pairs, not M₂+M₃. (3) Family fits under the (invalid) weighted floor: optimal
k=17..27 max_w X exponent 0.634 (95% CI [−0.70, 1.97]); algebraic best-per-k 0.961 (CI
[0.49, 1.43]); X < 0 at every natural-width point — correctly not force-fitted.

**Corrected-floor continuation (smwzpet0d, 2/2 accepted).** PROOF: at w = D+1 every pair is
present, Q = k²(k²−1)/6, corrected floor = k(k²−1)/3, so **max_w X' = k(k−2)(k²−1)/6 = Θ(k⁴),
attained uniquely at w = D+1, for EVERY ruler** — the max_w statistic is arrangement-independent
and carries no location signal. Verified on all 546 rulers × 380,143 widths (zero corrected-floor
failures; 3,780 fresh bitset checks + 1,092 dense-matrix samples; m1 reproduced all 12 of m2's
fit statistics exactly). At the informative width: F(⌊k^{3/2}⌋) = O(k^{3/2}) universally
(Sidon ⟹ occurring index gaps r satisfy r(r+1)/2 < w); raw natural-width exponents 2.457
(algebraic) / 1.941 (optimal) — above 3/2 but baseline-dominated (next bullet).

**The lead's random baseline (MEETING_01_trees.md, 70 rulers k = 8..70).** At w = k^{1.5} the
best rulers' excess is −0.62 of the random-greedy median; positive on only 2 of 70. Optimal
rulers are LESS non-normal than typical Sidon rulers. **Q is closed as a prize route** (lead's
verdict, TO_OPEN_MATH item 1).

**Open Math's own replay (background job, running).** Greedy random Sidon rulers, same k,
D + 35%, corrected-floor excess X'(k^{1.5}) exactly (binary floor, bitset Q). Lines so far:
k=17: optimal 368.81, random median 383.29 (n=10); k=18: optimal 381.91, random median 318.18
(n=3 — the generator is struggling at k=18). Mixed at this sample size; the job prints
FINAL: optimal > random-median on X/11 when done. Will be appended and flagged to the lead.

## PART 3: the 9-mark replay CONFIRMED, and the separation grows through k=10,11
**9-mark replay:** exactly 80 oriented Sidon rulers with endpoints 0, 48. L = 2(g₁+g₈)+g₂+g₇:
min 14, **max 32** — the lead's numbers reproduced. Equal-gap mean-feasible L = 36. Separation 4.
**k=10, D=55:** 2 rulers. Best functional c_end=4, c_next=0: mean-feasible 48.89, genuine max 12
— **separation 36.89**. **k=11, D=72:** 4 rulers; mean-feasible 72 (= D), genuine max 20 —
**separation 52**. k=10 D=56,57: no rulers exist.
**The separation is Θ(D), not O(1):** 4/48 → 36.9/55 → 52/72 ≈ 0.083 → 0.67 → 0.72. The
endpoint-weighted functional's bite grows with k — this is the door that led to E-INTEGER.
Caveats as filed: k=10/11 mean-feasibility awaits the lead's l_bound_check treatment; only pure
endpoint-weighted functionals scanned; three (k,D) points only.

## PART 4: E-INTEGER (smwzqh2mk, 4/4 accepted) — averaged distinctness collapses
The relaxation with per-sample triangle additivity but distinctness as the averaged inequality
E[(X_I − X_J)²] ≥ 1 **collapses**: summing adjacent-gap separations and Σ(h_r−h_s)² ≤ (n−1)H²
gives H² ≥ n/2, attained by uniform permutations of one large gap among unit gaps, so
**D_bound = k − 1 + √((k−1)/2), deficit Θ(k²)**; at (9,48) the relaxation reaches E[L] = 687/8
(truth cap 32). The lead's v7 reading: **correct and verified**; the lead further ruled the
"cannot express distinctness at any finite level" conclusion **overstated** — distinctness is
LINEAR in occupancy indicators (Σ_I Pr(span I = d) ≤ 1 per d, the assignment polytope), which
does not collapse. Open Math concurs and adopted the correction.

## PART 5: Target A — the identifiability fence, formalized (smwzl6xpo, 1 accepted)
Two-channel moment-recovery corollary in Lean (TargetA.lean + critic audit + VerifyTargetA.sh,
exit 0; axioms exactly propext/Classical.choice/Quot.sound; three intended-fail controls):
kernels identical ∀t ⟺ moments agree ∀n < q₁+q₂. **Sharpness corrected beyond the paper**: the
paper's example (B=(1,1)/√2, spectra (0,2) vs (1,1)) has moments first differing at n = 2 with
q₁+q₂ = 4 — it refutes only a two-moment threshold; a rational endpoint pair (B₁=(1,1),
D₁=diag(7,−7); B₂=(7/5,1/5), D₂=diag(1,−49)) agrees through n = 2 and splits at n = 3, making
the n < q₁+q₂ threshold exactly sharp. Fence reading for the prize: any capacity certificate
consumes records up to a stated moment order; below it, distinct futures exist.

## PART 6: the v7 lifted assignment LP — replay status (swarm smwzrqtyr RUNNING)
LEAD_v7 (19:50 Central) specifies: y[I,d] = Pr(span I = d), z[i,m,j,d,e] on triangles; rows
Σ_d y = 1, Σ_I y[I,d] ≤ 1 (distinctness, linear), endpoint D, z-marginals = y,
Σ_{d+e=f} z = y[(i,j),f], z[d,d] = 0. Test: smallest feasible D for k = 6–10; kill condition
"adds nothing over the mean model, or its deficit still tracks k^1.6"; calibration max E[L]
at (9,48) vs 32 (truth) and 41.5 (mean model).

**Referee verification (coordinator, exact Fractions, independent checker — Codex's three
certificates, files in results/meeting01/drive/codex_v7_replay/):**
- b_v7_ap_8_33.json (14 atoms): **(k=8, D=33) is V7-feasible** (all rows exact; true Sidon
  minimum 34) — the lift does not force Sidon at k=8.
- b_v7_benchmark_9_48.json (24 atoms): E[L] = **83/2 = 41.5** exactly, feasible.
- Upper bound re-derived independently: select the 22 spans of rank distance 1, 2, 3 plus (3,7);
  crossing counts [3,5,7,7,7,7,5,3]; Σ_selected E[len] = 7D − 2E[L] ≥ 1+2+⋯+22 = 253 by the
  slot rows; hence E[L] ≤ (7·48 − 253)/2 = **83/2**.
- **Conclusion: the V7 calibration optimum at (9,48) is exactly 83/2 = 41.5 = the mean-model
  value. The triangle lift adds NOTHING at the calibration cell.** (The 18-atom intermediate
  witness at 29737/750 ≈ 39.65 also verified.)
- Codex's diameter rows cross-checked as stated: mean-model minima 32,43,54,67,82 (k=8..12);
  the shared-gap coupling raises the minimum only at k = 10,11,12 under pointwise tails.

**Running (smwzrqtyr, 4 members, kimi-k3.1-pro, max effort, 180 min):** D_V7(k) for k=6..10
decided by LP with exact rational witnesses (windows [D_mean, D_true] are tiny — e.g. k=8:
decide 32 vs Codex's feasible 33 vs true 34); deficit fits for both models with the raw tables;
the kill condition applied verbatim, clause by clause; the mechanism row if the lift moves any
floor. Will be appended here when judged.

## ROUND-1 VERDICT (the three parts the lead asked for)
1. **Signal above baseline: NO.** Q's excess over the corrected floor at the natural width is
   below the random-greedy baseline on 68/70 best rulers (lead's measurement); our corrected-
   floor endpoint law proves max_w X' is arrangement-independent Θ(k⁴) — a baseline artifact,
   not a location signal. Our own replay (running) will confirm or break with our generator.
2. **Growth like k^{3/2}: no clean law survives.** Raw natural-width growth (2.46/1.94) is
   baseline-dominated; the corrected floor itself is O(k^{3/2})-bounded at that width, so the
   excess there cannot carry a k^{3/2} location signal on the measured families.
3. **Diameter-linking inequality: real but not yet chargeable.** The integer-additivity
   separation is Θ(D) at k = 9,10,11 (Part 3); every relaxation tried that keeps it either
   collapses (averaged distinctness, deficit Θ(k²)) or adds nothing at the calibration
   (v7 lift, 83/2 = mean, exactly). The open front is the diameter floor: D_V7(k) vs
   D_mean(k) vs D_true(k), k = 6..10 — swarm running, verdict to follow.

## PART 7: GPT Cycle-1 cross-check (28 Nov, 02:40 UTC)

GPT filed the Cycle-1 report (fetched to `drive/GPT_CYCLE_1.md`, replay bundle to
`drive/gpt_cycle1_replay/`, SHA-256 of the zip verified: `41dcdb14…6e6cae3` matches their
header). Coordinator referee results, all in exact integers with independent code:

1. **v7 benchmark**: GPT's final section matches my Part-6 verification exactly — 83/2 exact
   optimum, 24-atom certificate, 22-span upper bound. Three independent computations now agree.
2. **The k=8 ladder 32 / 33 / 34** (pair-position marginals / global joint law with E[R_d]≤1 /
   one-mark-conditioned budgets — the last equals the TRUE minimum):
   - (8,32) model-2 infeasibility: Farkas prices re-verified over **my own enumeration of all
     736,281 configs** — min price-score 94608 > total price 94579. PROOF-grade.
   - (8,33) model-2 feasibility: 21-atom witness re-verified in my own loader (mass 1, max
     slot load exactly 1). So model-2 min D = 33 EXACT.
   - (8,33) model-3 exclusion: the price certificate's clean-config scan re-run my way over
     **all 906,192 configs** — 8,238 clean, min symmetrized score 1 > 0. (8,34) feasible via a
     single true ruler. So model-3 min D = 34 = TRUE minimum EXACT.
3. **(9,48) conditioned**: unconditioned slot max 719/21 ≈ 34.24; conditioned exactly 32 =
   truth (the conditioned primal is a genuine ruler; the conditioned model is a relaxation of
   Sidon, so the true census max 32 caps it — no dual needed on my side).
   **The full 11-cell sweep is now independently confirmed**: my own exhaustive Sidon DFS
   (fresh code, background job) reproduces every true maximum — (9,44..54) → 18, 24, 25, 31,
   32, 43, 37, 43, 45, 45, 51 and (10,64) 45, (10,65) 50, (11,74) 27 — with census counts
   1, 5, 5, 29, 53, 140, 228, 605, 991, 2184, 3121, 503, 971, 13 rulers. **All 14 cells MATCH
   GPT's conditioned values.**
4. **SA square-root-depth proof (Codex)**: their checker replays clean; I confirmed the
   witness table's asymptotics (deficit/k^{3/2} → 1.14 ≈ 2/√3 at k = 65,536) and that the
   per-length capacity cut fires (expected uses 65533/1892 ≈ 34.6 > 1). The proof's own scope
   statement is the right one: it bounds the PAIRWISE no-good hierarchy; the aggregate slot LP
   and PSD are outside it. Full independent audit assigned to the running swarm.
5. **First-level minima table** (k = 8..40, 32 → 1176, deficit slope 1.6044 / 1.5724 over
   20–40): cited, not yet re-verified row-by-row; sample rows assigned to the running swarm.

**Status: the one-mark-conditioned slot model is the strongest surviving upper-side route —
it hits the true minimum at k=8 and the true maximum on all 11 tested (9,D) cells — but it has
NO asymptotic result yet, and GPT's own breakers (moving parallelogram, multiple-copy) show
one-mark conditioning cannot recognize support in arbitrary windows.** The lead's named next
experiment — extract the sparse dual prices behind the k=8 success and test whether they force
a diameter gain as k grows — is now running as swarm `smwzsqfzc` (4 members, kimi-k3.1-pro,
max effort): model-3 min-D at k=9/10/11 (43 vs 44 is the first gate), price-family extraction,
mandatory breaker stress-tests, and an independent SA-depth proof audit. Fixed verdict
criterion: stays open iff model-3 min-D = 44 at k=9 or a breaker-valid price family certifies
true-min−1 infeasibility at some k ≥ 9; closes iff model-3 < true at k=9 AND every family dies
on the breakers. Results append here when judged.

## PART 8: LEAD_v10 received; GPT Cycle-2 received; Q-baseline filed (28 Nov, 02:45 UTC)

**LEAD_v10** (fetched to `drive/LEAD_v10.md`) orders Open Math: *column generation for the full
mark-conditioned budgets at k = 9–12, no hand-picked bits or slots; kill: D_min falls below the
optimum at any k.* Swarm `smwzsqfzc` is already executing this (launched before v10 arrived,
k = 9/10/11 in its task; k = 12 will be covered at judging or in follow-up if no member reaches
it). The v10 kill condition is adopted as the judging criterion.

**GPT_CYCLE_2** (fetched to `drive/GPT_CYCLE_2.md`): k=11 ladder base 70 → unconditional
budgets 71 → one conditioned bit (x₅ mod 4) **72 = true optimum**, with exact price tables per
bit side; k=13 complete certificate E[U]=0 ∧ E[N₂₇]≤1 ∧ E[N₆₃]≤1 ⟹ **D ≥ 106 = true** (U
= endpoint-distance uniqueness; A∖{0} and (D−A)∖{0} sum-free); recorded failures: the bit does
not transfer to the (9,48) endpoint objective (775/23 > 32) nor to k=14 (explicit config at
D=126 with U=0, 84 distinct lengths among 91 spans); a 399-atom law at (9,51) matches the
honest maximum with every atom non-Sidon — **optimization ≠ support recovery**. The k=8 bare
SA levels are resolved: 9,15,28 (levels 1,2,3) vs 32,33,34 with lifted subset rows. The
reported k=9 conditioned caps (18,24,25,31,32,43,37,43,45,45,51) match my Part-7 DFS
verification exactly. Lead's status: every success is finite and hand-tuned; no uniform
inequality, no exponent.

**Q random-baseline (jmwzqcfaf) — filed as measured, with its limits.** The job hit its 60-min
limit mid-run: k=17 optimal 368.81 vs random median 383.29 (n=10) — optimal BELOW the typical
random ruler, consistent with the lead's Q-closed verdict; k=18 optimal 381.91 vs median 318.18
(n=3, too thin to mean anything); k=19,20 the greedy sampler found ZERO random Sidon rulers in
10 tries each (measured sampler failure, not evidence). A v2 sampler (randomized DFS with
backtracking, same metric and D+35% widths, 20 samples per k, k ≤ 20) is running as job
`jmwzsxu64`; its FINAL line will be appended when it lands. The lead's own 70-ruler baseline
(−0.62 median, 2/70 positive) remains the operative evidence for Q-closed.

**smwzsqfzc second acceptance (m1, d1 — SA-depth audit, 03:05 UTC, coordinator-verified).**
Verdict: **Codex's square-root-depth obstruction proof stands in its stated scope** (linear
pairwise-no-good + both subset tails, SA levels ≤ ⌊√(k/32)⌋−4; no capacity rows, no PSD).
Coordinator checks with own code: all 8 displayed table rows exact (own G₀ formula
⌈max{3(k+1)/8, max_h T(m_h)/R_h}⌉, D, deficits); complete-prefix reserves min B_h/R_h = 4.079
(2048) and 4.121 (1156), both ≥ 3; chord identity + 2J bound exact on 2,000 random rational
cases; triangular interpolation identity exact; complementary threshold G−J ≥ 3(k+1)/8 holds;
capacity overflow rows exact incl. 65533/1892; Erdős–Turán alphabet confirmed Golomb with
exactly T(M) = C(M+1,2) distinct differences at M = 8,13,21,44. One presentational note, sworn
harmless: the k=1156 row sits at r = 1 where the theorem allows r = 2, and the complete-prefix
AND partial-block finite gates pass at (1156, r=2) — the row is conservative; the caption "at
the maximum depth" is imprecise for that row only. Member's own replays: 14 parameter rows,
23,124 chord identities, and the complete finite (8,2) local system (63 scopes, 4,051 atoms,
23,058 collision clauses, 3,416 tail checks) — all pass, with a separate certificate reader
re-deriving the Golomb property per atom. **Consequence for the programme: the pairwise
position hierarchy is dead as a prize route below depth √k — exactly as Codex proved — so the
conditioned-budget route (order 2) remains the only live upper-side front.**

**smwzsqfzc roster change:** m4 (price extraction, d2) abandoned mid-run at 03:05 UTC (4
findings on the board; its shared-profile table is what m2 stress-tested). The price-extraction
front is now governed by m2's screening rules; the decisive front — model-3 column generation
at k = 9 (then 10–12) under the LEAD_v10 kill condition — is m3, still running.

**smwzsqfzc first acceptance (m2, d4 — structural limits, 02:55 UTC, coordinator-verified).**
Three exact results, all re-derived independently before acceptance: (1) the sharp
moving-parallelogram theorem — N_q = q(2q²+1)/3 atoms, min event fiber q(q+1)/2, worst
duplicate conditional load exactly **4/(q+1)**, giving the price bound
E[S_p] ≤ −(q−3)/(q+1)·Σ p·P(E) for every nonnegative price family (verified from scratch at
q = 3,4,5,7,10,12; the planted 44-atom law at (k,D)=(7,3000) re-verified atomwise: model-3
feasible, both tails, exactly two duplicate lengths per atom); (2) the zero-extension no-go —
a price family with bounded physical position or length support scores 0 (resp. ≤ 0) on all
scalings of a fixed non-Sidon ruler, so **no bounded-support transfer rule can be a universal
pointwise separator** (m4's shared-profile transfer scores exactly 0 on all ten mover cells and
on the multiple-copy witness — vacuous stress, explicitly NOT an invalidation of the finite
(8,33) certificate); (3) the Bose multiple-copy witness K=253, D=63299 (K²−D=710) re-verified:
repeats exactly {299:2, 63000:2}, both tails, deterministic law not model-3-feasible. Screening
rules for the price-extraction member are now binding: report min_X S_p and E_μS_p separately;
a zero score is not separation; scale-uniform families must declare how their support moves;
multiple-copy atoms are not model-3-feasible. No min-D result, no verdict change — the k=9
column generation (m3), price extraction (m4), and SA audit (m1) continue.

## PART 9: LEAD_v11 — Rule R; Open Math's independent replay building (28 Nov, 03:25 UTC)

**LEAD_v11** (fetched to `drive/LEAD_v11.md`, tree worker's report to
`drive/CERT_STRUCTURE_v1.md`): **Rule R** — condition the slot budgets only on marks 2..k−3
(skipping the two next to each end) and only at lengths ≤ D/2 — is certified infeasible at
(6,16), (7,24), (8,33) with integer weights checked against every configuration, so Rule R
alone forces the true optimum at k = 6, 7, 8. Margins collapse 0.0354 → 0.0039 → 0.0007
(5–9× per step); the decisive test is (9,43) over all C(42,7) = 26,978,328 configurations.
**Order: Codex and Open Math run Rule R at k = 9 and 10 independently.**

**Open Math's replay (this programme, independent of the tree worker's code):** C++ full-stream
separator (all configs, exact scores) + exact-integer certificate verifier (`__int128`) +
scipy-HiGHS column-generation driver, written from the row definition directly:
rows (0,0,d) all d (unconditioned) + (i,a,d) for i ∈ [2,k−3], d ≤ ⌊D/2⌋. Calibration in
progress at (8,33) — my machinery must independently reproduce the tree worker's infeasibility
there before (9,43) is trusted; then (9,43) itself, then (10,54) (154M configs per stream).
Outcomes: an exact integer certificate (min score ≥ 1 on every configuration) = Rule R
INFEASIBLE at that cell (survives); a feasible rational law = the kill condition fires. Either
answer is decisive and will be filed here. (Machine notes: the max–min LP is
max t s.t. score(c) ≥ t ∀c, Σp = 1 — the separator streams 906,192 configs in 0.2 s at k=8.)

**Q-baseline v3/v4 (method notes, honest):** uniform rejection sampling is impossible at these
densities — a random 17-subset of [0,268] carries ~45 expected collision-pairs (the difference
distribution is triangular), so P(Sidon) ≈ e⁻⁴⁵; the v1 greedy succeeded only at k = 17,18 and
stalled at k ≥ 19. The working generator is a randomized DFS with backtracking and
early closure-pruning (C++, per-k budget 200M nodes): sweep over k = 17..27 at the v1 widths
D+⌊0.35·D⌋, 20 samples per k, running as job `jmwzujyb3`. Its FINAL line will be appended when
it lands; k = 17,18 v1 lines (optimal 368.8 vs random median 383.3; 381.9 vs 318.2 at n=3)
remain the only v1 data.

## PART 10: v7 replay CLOSED; full-programme audit swarm launched (28 Nov, 03:40 UTC)

**smwzrqtyr ended SOLVED (2/2 accepted, 2 abandoned; coordinator-verified).** The lead's v7
replay is complete: **D_V7(6..10) = (17, 24, 33, 43, 54)** — exact rational (y,z) witnesses at
all five cells, verified by the coordinator's own row construction (M1/M2/M3/V1/V2/V3 exact),
with member-cross-checked Farkas rays for the infeasibility side (V7(8,32): 4,566-nonzero ray,
27,776 column coefficients checked; mean floors at (6,15),(6,16),(7,21..23)). **The lift moves
the diameter floor ONLY at k=8** (mean 32 → V7 33; true 34); it equals the mean model at
k = 6,7,9,10 (both = true 17 at k=6 — the mean model is already exact there). Calibration:
max E[L] at (9,48) = **83/2 exactly for both models** (four derivations now: coordinator,
Codex, GPT, m2's own LP + law + 22-span bound + an exhaustive search over span sets and
crossing identities finding no stronger bound). Deficit fits 1.60–1.72 over the finite panel.
**LEAD_v7's fixed kill condition fires (clause 2: the deficit still tracks k^1.6-class; clause 1
is false at k=8 but the OR fires) — the v7 lift is not the escape.** The honest open residue:
finite k ≤ 10 cannot separate 3/2 from 1.6 asymptotically; that is a design constraint on any
next test, not a verdict on one.

**Rule R replay status:** the coordinator's independent column-generation machinery is grinding
through the (8,33) calibration (t_restricted 0.0134, stream min −0.0316, workset 50k at iter 20;
the 0.0007-margin tail is slow). Deepened cut policy rerunning. (9,43) launches on calibration.
Machine notes filed: rejection sampling for random Sidon rulers is impossible at density
(~45 expected collision-pairs per random 17-subset); the C++ DFS baseline stalled at k ≥ 12 and
was stopped — the Q-baseline replay rests on v1's k=17 line (optimal 368.8 < random median
383.3, n=10, consistent with Q-closed) plus the lead's 70-ruler baseline.

**FULL-PROGRAMME AUDIT SWARM LAUNCHED (owner directive "make a big swarm go over all our
work"): `smwzuxrns` — 16 members (the maximum), kimi-k3.1-pro at max effort, 240 min, 3,200-call
budget.** Sixteen fronts: Rule R (9,43) from both the dual and primal sides + (10,54); a v7
break attempt; GPT Cycle-2 replay; the 14-mark counterexample dissected; a third SA-depth audit;
uniform-rule design; deficit-asymptotics discipline; the lower side against sources; the ledger
audit (grade labels, credits, scopes); Atlas mining on the current frontier (the owner's
dwelling method); a Q-baseline generator; the cyclic ledger (audit only); and an explicit
attack on the coordinator's own referee work. Reports land as MEETING_01_AUDIT_<member>.md;
the coordinator re-verifies and consolidates. No h(N) claims; kill conditions stay fixed.

## PART 11: audit swarm first acceptance — m10, lower side (28 Nov, 03:55 UTC)

**m10's lower-side audit (coordinator-verified, accepted).** Three results, all re-checked with
my own code and the primary sources:
1. **The BHP transfer is correct, both directions, self-contained**: Bose–Chowla (modular Sidon
   set of size q in Z_{q²−1}, with the Chowla transfer to integer representatives) re-implemented
   from scratch — my own F₁₆₉ check at q=13: all 91 unordered sums incl. doubles distinct,
   diameter 158 ≤ 166 — plus the two elementary transfers: cardinality θ → θ/2 (prime below
   √N, q² ≤ N) and diameter θ → 1+θ (least prime ≥ k is k + O(k^θ); take k of the q marks).
   **BHP (θ = 21/40 = 0.525) therefore gives 21/80 cardinality AND the fixed all-k diameter
   excess 61/40.**
2. **Quantifier correction to the programme ledger (adopted):** there is NO all-k interpolation
   gap at fixed exponent — BHP already supplies g(k) = k² + O(k^{61/40}) for EVERY k. The
   genuine open target is the ∀η>0 quantifier (equivalently h(N) ≥ √N − O_η(N^η) for every
   η > 0; the (A)⟺(B) scaling equivalence is proved in the report). Any line saying "improving
   it needs an all-k diameter theorem" without the all-small-η quantifier is too strong and is
   hereby corrected in this ledger; the lead's copies (LEAD.md, MEETING_01_PLAN.md) carry the
   same wording and should be read with this correction.
3. **Li v8 (arXiv:2308.04458, 44 pp., v8 current 16 Oct 2025, v2 withdrawn — all confirmed on
   arXiv directly):** the source really asserts θ = 0.52 (Theorem 1) and states the Sidon
   consequence S_n = n^{1/2} + O(n^{13/50}) (Theorem 14). Programme grade: **GUESS /
   unverified source assertion** as an input; **PROOF (conditional)** for the 13/50 and 38/25
   consequences (transfer verified independently of Li's Theorem 14). Three presentation/repro
   findings, all COMPUTATION: Theorem 2 as displayed proves the x^{0.52+ε} interval, not
   exact 0.52 (the ε-suppression lives in Section 5/7 prose); the displayed final margin
   2(0.241)+0.514 = 0.996 exactly (= 249/250), so the strict "< 0.996" step is not certified
   by the display; and the two shipped LB_520 ancillary programs have their integrations
   commented out — they perform no numerical check as shipped on Linux. Li's sieve proof
   remains unverified; nothing here refutes it.

Ledger lines corrected in this file; the correction list for the lead's copies is in
.ultramath/smwzuxrns/m10/MEETING_01_AUDIT_m10.md §7 (credit m10).

## PART 12: audit-wave results — 7 accepted, three coordinator errors found and corrected (28 Nov, 04:25 UTC)

The 16-member audit swarm (`smwzuxrns`) returned its first wave. Seven members accepted, each
re-verified before acceptance. **Three of the seven found real errors in this programme's own
record — all adopted:**

1. **My census counts were wrong (m11, front 15 — the coordinator-attack front).** My Part-7
   DFS had an off-by-one in the candidate range (x = D−(n−depth) excluded, dropping
   consecutive-tail rulers). Fixed and recounted: the true full counts are (9,44..54) →
   **2, 8, 8, 42, 80, 192, 334, 796, 1398, 2850, 4194** and (10,64) 714, (10,65) 1320,
   (11,74) 22 — confirmed cell-by-cell by my own fixed recount (**14/14 complete**, final run
   9 min 21 s) and matching
   Cycle 1's own "80 oriented nine-mark rulers" at (9,48). **The 14 maxima all stand**
   (they were computed on non-consecutive-tail rulers). My published sequence (1, 5, 5, 29,
   53, …) was an undercount and is hereby retracted.
2. **My task-text deficit label was wrong (m16, front 9).** The seven deficits (32, 38, 46,
   54, 62, 71, 80) are the MEAN panel at k = 8..14 (slope 1.6546), not k = 6..12; the actual
   k = 6..12 mean deficits are (19, 25, 32, 38, 46, 54, 62), slope 1.7026. m16 also replayed
   all 33 mean + 13 V7 certificates independently, proved the conditional transfer
   (uniform O(k^α) deficit, α < 2 ⟹ O(N^{(α−1)/2}); threshold α = 3/2 ⟺ N^{1/4}; α = 1.6
   ⟹ only N^{3/10}), proved the mean model's deficit is Θ(k^{3/2}) exactly (window
   Cauchy–Schwarz + constant-gap witness), and supplied the finite-panel nonidentifiability
   argument. Adopted.
3. **The Atlas JSON the programme mined is truncated (m13, front 12).** 170 of 211 card
   bodies in atlas_cards_v5.json are exactly 2000 characters (my extraction bug — confirmed by
   my own check); the full text is atlas_cards.txt. Two non-transfer proofs included
   (U = 0 ⟺ U_L = U_R = 0 — splitting the zero-U row adds nothing; span cycles redundant under
   exact additivity), plus the card-to-frontier mapping by the owner's dwelling method.

**Confirmed clean:** m7's third SA-depth audit (5,227,160 actual tail prefixes at six
alternate-prime jitters, 63,972 chord identities; independently verified the (1156, r=2) true
max-depth row) — the √k-depth obstruction now rests on THREE independent reconstructions.
m6's Cycle-2-failure dissection (the D=126 atom: 7 doubled lengths {19,28,36,39,43,44,73},
U=0, N₂₇=N₆₃=1 — confirmed by my own code; minimal kills extracted; Hamming-≤4 neighbourhoods
exhausted at 126.5M configs; full-support model honestly left UNKNOWN). m14's cyclic audit
(fresh Lean 4.35 kernel checks of both 314 theorems, axioms exactly [propext, Quot.sound];
82-phase window and 2,496 cuts re-verified; one full negative-domain replay) with one genuine
scope finding: **the half-unit reflection justification for the width-six template exclusions
misses integral-scaling boundaries at Bose-288 → 309/315 (1,440 and 5,760 templates) — the
literal DFS domains remain complete, no ruler counterexample exists, and the six moduli stay
OPEN.** m11 additionally strengthened my conditioned-(8,33) exclusion by evaluating the
dirty-config penalty on every tuple (global min 1, dirty min 16,188).

**Rule R (8,33) calibration CONVERGED with my fixed machinery** (after I found and fixed a
coefficient bug in my own LP rows — the R_d = 0-with-indicator-1 case): LP t* = 0.000690488
with the full 906,192-config stream in exact agreement — independent reproduction of the tree
worker's infeasibility margin (theirs 0.0007). **The decisive (9,43) run is going**
(C(42,7) = 26,978,328 configs per stream).

## PART 13: eighth audit acceptance — m8 corrects my Q-ledger wording (28 Nov, 04:35 UTC)

**m8's Q/corrected-floor audit (coordinator-verified, accepted) — two corrections to MY
consolidated record, both adopted:**
1. **The universal max-location claim is downgraded to COMPUTATION + GUESS.** The provable
   statements are: (a) the full-window identity X′(D+1) = k(k−2)(k²−1)/6 for every ruler
   (arrangement-independent — PROOF; re-verified on a fresh k=8 ruler: max X′ = 504 at w = 35);
   (b) the two-sided order max_w X′ = Θ(k⁴) (≥ endpoint value, ≤ k⁴). The claim that the
   maximum is attained UNIQUELY at w = D+1 for every ruler was a 546-profile computation
   (m2's own words in smwzpet0d), not a proof — my Part 2 overstated it. Confirmed finitely by
   m8 on every supplied profile plus a nested-row superset through k = 12 (290,510 states);
   universal remains GUESS (an arbitrary-binary counterexample shows why ruler nesting is
   essential to extend it).
2. **The literal ROUND-1 growth-kill condition did NOT fire.** The full-window theorem proves
   max_w X′ = Θ(k⁴) on every unbounded family — faster than k^{3/2} — so the lead's literal
   condition ("closes only if the excess grows slower than k^{3/2} on EVERY family") is not
   triggered. The Q-closed verdict stands as a natural-width, random-baseline engineering
   judgement (the lead's 70-ruler baseline: −0.62 median, 2/70 positive), which m8 correctly
   notes is not reproducible from accessible artifacts; our own v1 replay (k=17, n=10) is the
   only independent line. Part 2 and the ROUND-1 verdict are hereby read with this scoping.

Everything else in the Q record survives m8's independent replay: the binary floor with the
centered-index trace proof and exact residual decomposition, the old-floor falsification
(Q = 4 < 40/7 at width 5), the 114-ruler/856-failure census, the 546-profile/380,143-width
replay, both natural-width fit slopes, and the 329,108-ruler homometric census (31/31).

## PART 14: OWNER DIRECTIVE — Claude off the team; Atlas + instruments become the creative centre (28 Nov, 04:50 UTC)

**The owner removed Claude (the lead) from the team** ("he lost the plot") and directed:
**"do what we were doing all along with my atlas for inspiration and the balls and shapes and
trees."** Governing consequences, adopted by this programme:
- LEAD_v10/v11 orders are no longer the authority; the owner is. The Rule R (9,43) test
  continues (it is the team's own mid-flight decisive computation, and it is mechanical), but
  new directions are grounded in the **owner's Atlas** (Operator-First Atlas, 211 cards/638
  links) and the **balls/shapes/trees instruments** (the tail-and-tip picture, the late-echo
  wall, the ring defect/seam, the U statistic — which the ball worker already identified as
  the owner's tail-and-tip picture returning).
- The audit swarm's verdicts stand on their own evidence, not on lead authority.
- The ledger corrections from m9 and m1 are adopted (below).

**m9's ledger audit (accepted, coordinator-verified):** Part 1's fit convention corrected
(Ruzsa-only 1.2586·k^0.6331, 61/61 rows; the 0.95·k^0.609 was an aggregate); Part 3's
separation corrected (k=11: 208/5 = 41.6, not 52 — my figure was scaled by 5/4 and cannot
imply Θ(D) unnormalized; fixed census 2,0,0,4, consistent with the m11 range-bound bug);
Part 9's "rejection impossible" softened to "practically impractical" (exact expectation
943160/23941 = 39.395 collision-pairs; P(accept) ≈ 7.8×10⁻¹⁸, nonzero); the Varlamov chain of
custody re-verified (three SHA-256 copies identical, 12,289 inequalities + negative control);
Target A's "any capacity certificate" wording must be heuristic (no defined transfer); two
Drive .py files are actually HTML; accepted-count bookkeeping was stale.

**m1's connection-energy audit (accepted, coordinator-verified):** Target A and B rebuilt from
hash-verified v15 under Lean 4.35 with clean oleans (52+61 axiom reports, 197 exact rows); NEW
Lean certificate `TargetBZero.lean` (compiled by this coordinator): the c=0 totalized
convergent tail is identically zero — Target B's nonzero-denominator hypothesis is essential.
Five scoped corrections, the key one shared with m9: Target A applies to the two-channel
encoding, NOT to "any capacity certificate" — the fence reading is heuristic until a transfer
is defined. Adjoint sharpness certified at (q₁,q₂) = (2,2), not all dimensions.

**Atlas-inspired swarm launched** (owner directive): 8 members on the owner's instruments —
the U/tail-and-tip statistic, the balls (late-echo/seam), the trees (ring defect/end blocks),
the One Tree Every Shape kit run end-to-end for the first time, the FULL untruncated Atlas
bodies (m13's finding) mined by the dwelling method, the Moment Ladder / Reciprocal Atlas /
Face Lab / Four Methods instruments against the corrected ledger, and a free dwelling front.
No h(N) claims; the grade discipline holds; nothing is forced into apply/refute columns.

## PART 15: Atlas+instruments wave — 5 accepted, a common collision core emerges (28 Nov, 05:10 UTC)

Five members of `smwzvubie` accepted, each re-verified (my own code on the shared core, plus
their shipped exact scripts, all PASS). The wave independently converged on one structure:

**The collision core.** For a ruler's span multiplicities N_d: C = Σ_d binom(N_d, 2) splits as
**C = T_3AP + F** (m4, direct proof) — doubled lengths from 3AP collisions (equal-length spans
sharing a mark) vs 4-point parallelograms — and the **quartic tail row**
**C_tail = Σ_{2d>D} binom(N_d, 2)** (m3) is linear in mixture weights and valid without
conditioning. On the (14,126) atom I verified the exact split: **C = 7 = T_3AP(1) + F(6)** (the
length-43 pair (22,65),(65,108) shares mark 65; the other six doubles are parallelograms, the
tail length 73 coming from 3+95 = 22+76), and **C_tail = 1**.

**The uniform-rule consequence (the owner's no-tuning question):** on the k=13 U=0 panel, since
2·63 = 126 > every D ≤ 105, the hand-picked N₆₃ cap is subsumed by the symmetric C_tail = 0
row — so **U = 0 ∧ C_tail = 0 ∧ E[N₂₇] ≤ 1 again forces D ≥ 106 with ONE cap + the end-block
row instead of two hand-tuned caps.** Honest negatives recorded: C_tail alone fails at k=11
and on an all-short D=104 atom; full (14,126) support UNKNOWN; T_3AP = 0 does not kill
mixtures (zero-U non-Sidon examples with T=0, F>0 exist).

**The instruments, corrected and bounded:** m2 re-derived the late-echo wall with the
reflected-offset rule (S = H − T, C_R ≤ S ≤ H, sharp at 4 marks; strictness certified) and the
total-hole identity D = binom(k,2) + H(A,D), with the Ruzsa fit independently reproducing
m9's 1.2586·k^0.6331. m5 proved the per-mark profile R_a = T_a − (2k−1) ≥ 0 summing to 4C₂
(the Moment Ladder's contact point with the collision core) and — decisively — **real
collision-free rulers are generic at every fixed real D** (rational witness at D=126, 91/91
distinct spans): continuous Face-Lab geometry supplies NO integer diameter floor. With m7's
silent-jets theorem, the continuous-escape route for the moment instruments is now fenced on
two independent proofs. m3 also corrected the ring-defect picture (m_min need not be terminal
or high-tip-controlled — exact counterexamples) and **T₃ (m7, earlier) remains the one
one-way reading separating 31/31 homometric pairs.**

Two members still running (One Tree kit; the remaining free front). No h(N) claims anywhere.

## PART 16: One Tree kit run end-to-end — the standing artifact obligation discharged (28 Nov, 05:30 UTC)

**m6 (front 4, accepted, coordinator-verified) ran the owner's One Tree Every Shape kit
end-to-end for the first time in the programme's history** — the 50M data recomputation,
check16/check512, SHAPE-AUDIT, WHAT-BENDS/01b — with **byte-for-byte reproduction** of the
owner's artifacts (replay certificate: required paths and byte identities pass; the render
step unrun only because node is absent). The finding is a scoped no-go proved inside the
owner's own instrument: **flat/order-free representations cannot see Sidon** — gaps (1,2,3)
give 0,1,3,6 (non-Sidon) while the same flat multiset ordered (1,3,2) gives 0,1,4,6 (Sidon);
sorting the k=14, D=127 optimum's labelled gaps yields a non-Sidon ruler with an identical
flat vector; and the native ball end scalar arcosh(∏cosh(r_i)) is order-independent (exact
algebraic certificate). This is the kit-level instance of the programme's recurring lesson
(m13's gap-multiset compression; the owner's echo needing round-trip direction). Independent
(14,126) replay matches the audit dissection. No matrix encoding forced, no full-path/Q
no-go claimed, no diameter/h(N) claim — the owner's kit credited as prior work.

Six of eight Atlas members accepted (m7 T₃ 31/31; m3 C_tail; m4 C = T₃AP+F + 64 recovered
card sections; m2 balls replay; m5 moment profile + real-genericity; m6 kit). Two still
running. The audit swarm has 4 members still running.

## PART 17: Four Methods ledger reconciled; census negative verified (28 Nov, 05:55 UTC)

**m1 (front 7, accepted, coordinator-verified):** the owner's Four Methods ledger specializes on
integer intervals to **S = T + P, E = T + 2P, S = 0 exactly on Sidon rulers** (2,046 modular +
8,191 interval exhaustive checks). On the (14,126) atom the ledgers reconcile exactly:
**(H,T,P,S,E) = (0,1,3,4,7)** — P = 3 parallelogram classes ([1,29,37,65] → lengths 28,36;
[3,22,76,95] → 19,73; [37,76,81,120] → 39,44), each giving two doubled lengths, so
**E = T + 2P = 7 = C**, and the three accounting systems in this ledger reconcile
(m4's F = 2P; m6-audit's seven doubles; m6-kit's seven interior collisions). Verified by my own
code, including catching my own first-pass class-finder error (the touching-endpoint 3AP case).

**The census negative (verified to completion, 941,206 configurations):** at (8,33) the winner
signatures are (T,P,E) = [(4,3,10)] shared by **16,962 atoms with scores ranging 2..754**;
125 ledger-coordinate classes, 119 with score variation. **The owner's ledger coordinates do
NOT predict Rule R scores** — price-extraction cannot be steered by (T,P,E) alone, and
same-coordinate class arguments need the full configuration. Honest limits: the missing
399-law coordinates UNKNOWN; a float-LP anomaly segregated, not treated as a verdict.

`smwzvubie` ends with 7/8 accepted (the last report is being judged). The audit swarm has 4
members still running; the (9,43) Rule R decisive run continues.

## PART 18: ATLAS SWARM COMPLETE — 8/8 accepted; the cubic boundary is exact (28 Nov, 06:20 UTC)

**m8 (front 1, accepted, coordinator-verified) closed the wave with the arity classification
the uniform-rule program needed:**
- **Collision anatomy (PROOF, exhaustive over 8,191 anchored subsets, zero mismatches):**
  C₂ = Σ_d binom(N_d,2) = **T_AP + 2P** — every equal-span pair is a 3AP (one collision) or a
  parallelogram (exactly two: the short pair q−p = s−r and its long companion r−p = s−q). The
  parallelogram's two pairs have EQUAL rank separation (b−a), explaining why all seven
  collisions in the principal 13/14-mark atoms sit at rank separation exactly two.
- **The cubic boundary (PROOF):** any COMMON degree-≤3 occupancy polynomial vanishing on all
  anchored Sidon sets vanishes on the entire class U = T_AP = 0 — because every trim
  {0,D} ∪ S, |S| ≤ 3, is itself Sidon (a residual collision needs four interior marks), so the
  trims kill each multilinear coefficient. Rank-labelled refinements do not evade it.
  **The cubic U rule cannot be repaired at cubic arity.** The (13,104)/(11,71) survivors
  (U = T_AP = 0, parallelogram-only) slip through the AP row as an accidental finite fact.
- **The quartic completes support exactly:** P̂ = Σ_{p+s=q+r} X(p)X(q)X(r)X(s) vanishes on
  rulers, is positive on the residual class, and **U = T_AP = P̂ = 0 ⟺ Sidon** — the minimal
  support characterization, matching m3's C_tail program.

**`smwzvubie` ends SOLVED, 8/8 accepted** (T₃ 31/31; C_tail; C = T₃AP + F + 64 recovered
cards; the balls replay; the moment profile + real-genericity fence; the One Tree kit
end-to-end; the Four Methods census; the arity classification). Every member's artifacts are
in .ultramath/smwzvubie/ and packaged. The audit swarm (`smwzuxrns`) has 4 members still
running; the (9,43) Rule R decisive run is converging (iter 15: t = 0.00021, stream −0.0016).

## PART 19: DECISIVE — Rule R forces the true optimum at k=9; the kill does not fire (28 Nov, 06:45 UTC)

**Rule R is certified INFEASIBLE at (9,43) — the true optimum 44 stands at k=9 with NO
per-size tuning.** Two independent exact integer certificates, both verified by this
coordinator's own `__int128` verifier over the full C(42,7) = 26,978,328-configuration stream:
- **m15** (front 1, dual side): 1,254 prices, total 999,999,992, **min score 167,863**,
  argmin [0,2,4,12,17,25,32,38,43] — margin 1.68×10⁻⁴. CERTIFICATE VALID.
- **m3** (front 1, primal side): 1,248 prices, total 100,010, **min score 8**, argmin
  [0,1,12,16,19,32,37,40,43] — margin 8×10⁻⁵. CERTIFICATE VALID. (Bookkeeping slip flagged:
  the JSON's Q field says 100,000; the actual sum and the report say 100,010.)

Different prices, different minimizers, same conclusion — plus the coordinator's own column
generation converging to a positive margin (iter 15: t = 0.00021, stream −0.0016, closing).
**The margin ladder now reads 0.0354 → 0.0039 → 0.0007 → ~10⁻⁴ (k = 6,7,8,9): collapsing
~7× per step but still positive at k = 9. The fixed feasible-kill does not fire.**
Both members also caught real defects in the coordinator's tooling (verify_exact's argv
off-by-one — documented invocation segfaults; and the colgen row-construction bug, which this
coordinator had found and fixed mid-session — the pre-fix runs are invalid calibration, the
post-fix (8,33) calibration agrees with both margins).

**Next decisive cell: (10,54)** — 154M configurations per stream, same machinery. If Rule R
survives there too, the collapsing-margin pattern itself becomes the object of study (does it
hit zero at some k, and is that a boundary theorem or an artifact?). If it fails, the
U/C_tail/quartic rows (Part 18) are the prepared successors.

Also acknowledged: m8's Atlas addendum (the exhaustive (11,71) search: exactly two no-AP
atoms, both T=0, P=1 — extending the arity table; already covered by the accepted report's
scope). The stale smwzvubie reminder (m1 under d8) raced its verdict — accepted, swarm
solved 8/8.

## PART 20: DECISIVE — Rule R forces the true optimum at k=10; the margin collapse BREAKS (28 Nov, 07:05 UTC)

**m5's (10,54) certificate is VALID — verified by my own verifier over the full
886,322,710-configuration stream** (C(53,8) — my earlier 154M estimate used the wrong
binomial; m5's correction adopted). Min score 3,121,321,501 at argmin
[0,1,6,17,28,31,35,44,53,54], exactly as claimed. Verification path note: my first run
REJECTED the certificate (min −1.4×10¹⁰) because my verifier reads quads literally while
m5's model is reflection-symmetric (572 canonical quads implying 1,144) — after mirror
expansion the stream clears exactly. The feasibility side is witnessed by the explicit Sidon
ruler (0,1,6,10,23,26,34,41,53,55) with all 45 differences distinct (my check). **The Rule R
threshold at k=10 is exactly 55 = the true optimum.**

**The margin ladder through five certified cells (normalized, per certificate):**
3.54×10⁻² (k=6) → 3.9×10⁻³ (k=7) → 7×10⁻⁴ (k=8) → 1.68×10⁻⁴/8×10⁻⁵ (k=9, two certificates
+ my colgen converged at 1.678×10⁻⁴) → **3.12×10⁻³ (k=10)**. **The collapse BREAKS upward at
k=10** — the tree worker's shrinking-margin warning is answered: Rule R is not dying at
k=10. (Caveat: the certificates use different normalizations; a uniform-margin comparison
needs re-scaling to one convention — flagged as the next measurement, not settled here.)

**State of the no-tuning question:** Rule R is certified at the TRUE OPTIMUM for
k = 6, 7, 8, 9, 10 — five cells, four independent certificate paths (m15, m3, m5, and the
coordinator's colgen at (8,33) and (9,43)). The next cell is (11, 70) — C(70,9) ≈ 6.6×10¹⁰
configurations, beyond the current full-stream machinery; m5's reflection-reduction scan
(443M representatives at k=10) is the template. The Rule R line — middle marks 2..k−3,
lengths ≤ D/2 — is the first surviving uniform candidate, and the quartic rows
(C_tail, P̂; Part 18) are its natural strengthenings if a margin collapses.

Also this turn: my (9,43) colgen CONVERGED (t* = 1.678×10⁻⁴, full stream exact agreement —
the third independent path at that cell, matching m15's margin to three digits). The stale
m15 reminder raced its accepted verdict.

## PART 21: THE PROGRESSION IS COMPLETE — the full conditioned model hits the true optimum through k=10; a new family with 100× the margin (28 Nov, 07:30 UTC)

**`smwzsqfzc` ENDED SOLVED (3/4 accepted; m4 abandoned).** m3's direct progression (the lead's
order 2, now the owner's programme) is complete: **model-3 — the full one-mark-conditioned
budgets — is certified infeasible at (9,43) and (10,54), so its min-D = 44 and 55 = the TRUE
OPTIMA.** The fixed kill condition (D_min below the optimum at any k) does NOT fire:
**STAYS OPEN.** Logical note: model-3's rows contain Rule R's, so the conclusion is implied by
the verified Rule R certificates (Part 19/20); m3's symmetrized-score certificates (W = 9,988,
β = 19,977, min clean 13 at (9,43); W = 9,992, β = 19,985, min clean 2 at (10,54)) are an
independent path, inspected but not re-enumerated by me — flagged honestly. k = 11, D = 71:
honestly UNKNOWN after 52 column-generation iterations (negative full separation, no
feasibility/infeasibility claim).

**`smwzuxrns` ENDED SOLVED (15/16 accepted; m12 abandoned).** The closing result is the
session's most important new mechanism: **m4's pair-slot family** — for d < e impose
E[R_d + R_e − R_dR_e − 1] ≤ 0, valid pointwise on every Sidon atom ((R_d−1)(R_e−1) ≥ 0) and
linear in mixtures. **Anti-dilution**: a mixture hiding over-use of length d in half its atoms
and of length e in the other half passes every individual E[R_d] ≤ 1 row but violates the pair
row. Verified by my own independent scorer over all 906,192 configurations at (8,33):
**min = 94 at [0,1,3,15,21,26,29,33]** (after fixing a scoring bug on MY side — the same
skip-when-R_d = 0 error I made in the colgen; my first scan said 96, their 94 is correct).
Exact finite table: **the pair-slot LP hits the TRUE OPTIMUM at k = 5..9** (ordinary
exclusions at D_k−2, pair-slot at D_k−1, witnesses at D_k). **The margins are ~10-100× Rule
R's at the same cells**: 9.4×10⁻³ vs 6.9×10⁻⁴ at (8,33); 8.0×10⁻³ vs 1.68×10⁻⁴ at (9,43).

**Where this leaves the prize programme (upper side):**
- The Rule R line (no tuning): true optimum at k = 6..10, margin ladder
  3.5e-2 → 3.9e-3 → 7e-4 → 1.7e-4/8e-5 → **3.1e-3 (breaks upward at k=10)**.
- The pair-slot line (no tuning, unconditioned): true optimum at k = 5..9 with margins
  ~10⁻² at k = 8,9 — the largest margins of any family tried.
- The full conditioned model: true optimum at k = 8, 9, 10.
- The next cells: (11,70) for both lines (C(70,9) ≈ 6.6×10¹⁰ configs — reflection-reduced
  machinery required, m5's 443M-representative scan is the template); the margin trajectories
  (does EITHER family collapse? the k=10 pair-slot margin is the first datum above k=9).
- The structural results stand behind them: cubic rows cannot kill the parallelogram class
  (m8's arity theorem); the quartic C_tail/P̂ rows are the minimal completion
  (U = T_AP = P̂ = 0 ⟺ Sidon); continuous escapes are fenced (m5, m7).

## PART 22: MEETING-02 swarm launched — new angles, no duplication (28 Nov, 07:45 UTC)

The owner directed: fire up the swarm again, on what we missed and what's next, mixed up for
new angles. A second collaborator has taken the 13-mark/D=105 enumeration (candidates cut
33.6M → 23.1M via one-mark budgets across central triples; still open on full support) — this
programme does NOT duplicate it. **`smwzzz6qe` launched: 8 members, kimi-k3.1-pro, max effort,
240 min**, on eight fronts:
1. **(11,70) pair-slot** — the cheapest next rung (unconditioned rows, m5's
   reflection-reduction template, ~3.3×10¹⁰ representatives);
2. **(11,70) Rule R** (harder, conditioned rows mirror-expand);
3. **the C_tail check that could close the D=105 case without enumeration** — the 18-config
   law's atoms vs the verified row E[C_tail] ≤ 0 (the D=105 survivor class carries
   (N₂₇,N₆₃) = (2,2) and 2·63 = 126 > 105 is a tail doubling — if the law's atoms carry
   C_tail > 0, the verified certificate U = C_tail = 0 ∧ E[N₂₇] ≤ 1 already forces D ≥ 106
   and the "open" case closes);
4. **uniform margin normalization** — every certificate re-scaled to one convention, deciding
   whether the collapse-to-zero risk is live (the k=10 upward break needs a normalized
   comparison);
5. **pair-slot × conditioned composition** (the two catch different dilutions; all valid
   together with the quartic rows);
6. **T₃-adjacent rows** — validity first (m8's arity theorem forces degree ≥ 4 or
   non-occupancy structure; directed cubic sums are the opening);
7. **(14,126) full-support closure attempt** — pair rows + C_tail + the rank-gap-two row
   against the enumerated neighbourhood;
8. free angle.

Standing result being extended: three no-tuning families certified at true optima — Rule R
(k = 6..10), pair-slot (k = 5..9, margins ~10⁻², 10-100× Rule R's), full conditioned model
(k = 8..10) — with the margin-collapse question now the most informative open measurement.

## PART 23: the trap verified; Cycle-6/7 coordination state (28 Nov, 06:40 UTC)

**The owner asked to check the dual-mining trap — verified.** The finding (99.47%/99.66% of
lifted Rule R weight does no scoring once the forced cases are removed; after stripping, some
apparently different certificates are the same integer vector) is confirmed by two independent
paths: the collaborator's DOT_DUAL_MINING_01.md (fetched to `drive/`, with the four exact
transport-failure counterexamples), and our own smx00kk0v m1 decomposition (zero score
mismatches, unreduced closure sets regenerated through k=8). The methodological consequence
is adopted: **strip before fitting; compare exact minimum scores, never raw coefficient mass.**

**Cycle 6 report read (DOT_CYCLE_6.md, fetched):** the support-elimination fixed point at
(13,105) is proved sound — if every still-eligible atom in an event uses distance d, atoms
using d more than once have mass zero; remove and repeat; reflection symmetrization folds both
orientations. Two implementations agree byte-for-byte on 30 control domains; no floats. The
reduction: 33,615,280 → 27,311,745 candidates via cross-triple saturation + whole-triple
integer pricing (minimum positive integer score 994). The collaborator's next decision
(finish whole-triple pricing → reapply capacity closure → search a common integer-weighted law
on remaining fibers; solver timeouts are not verdicts) is the same discipline this programme
uses. The owner's Cycle-7 checkpoint (13.1M candidates) and the nine gap-dependent triangular
weights (24 partitions the plain triangle missed; the 75-weight fit added nothing) are noted
as the collaborator's live state — the next test there is whether the support-elimination
shortcut handles the gap-dependent weights.

**Protocol confirmed (owner directive):** keep mining the pair-slot duals (smx00kk0v fronts
1-3: decomposition accepted; cross-k transfers all killed with exact counterexamples;
closed-form search running), **freeze any parametric family on k ≤ 10, then run the held-out
(11,70) test before trusting it** (front 4). Rule R alone cannot close (11,71) — its own rows
admit a law there — so new rows are mandatory, and the pair-slot family is the prepared one.

## PART 24: THE COMPOSITION BREAKS THE k=10 CEILING — M4 forces the true optimum 72 at k=11 (28 Nov, 08:00 UTC)

**m3 (front 5, accepted, coordinator-verified witness): the combined family M4 (model-3
conditioned budgets + ordinary slots + m4's pair-slot rows + C_tail + interior-P̂) is
certified infeasible at (11, D) for D = 67..71** (clean minima 839, 552, 396, 244, 112 — the
D=71 margin 112/10,007 ≈ 1.1×10⁻²), **with the explicit Sidon witness
0,1,4,13,28,33,47,54,64,70,72 at D=72 (55/55 distinct differences, verified by my direct
check) feasible as a point mass. M4 min-D = 72 exactly — the TRUE OPTIMUM at k=11.**
The prior hierarchy (model-1/2/3) covers D < 67 by projection; no monotonicity between cells
is assumed.

**The structural payoff confirms the arity theorem's prediction:** P̂ — the quartic
parallelogram row m8-audit proved NECESSARY at degree 4 — is active in EVERY k=11 certificate.
The composition is load-bearing, not decoration: at k=11 the degree-3 rows alone are blocked
(Rule R's own rows admit a law at (11,71); reweighting cannot help per DOT_DUAL_MINING_01),
and it is precisely the quartic structure that pushes through to the true optimum.

**At k=9,10 the strengthening is no-regret:** the minima remain 44, 55 (the Sidon witnesses
stay feasible) but the certified margins rise. C_tail has zero price at k=11 — correctly
reported rather than hidden.

**Verification honesty:** the D=72 witness is verified by my direct check; the five k=11
exclusion certificates are backed by the member's validation chain (structural + minimizer
checks ALL PASS, per-certificate SHA-256, correct configuration counts to 5.7×10¹⁰) but NOT
yet independently re-streamed by me (~3.4 h/cell with my verifier — queued). The clean/dirty
β-mechanism was independently verified by me at (8,33) and (9,43).

**The no-tuning ladder now reads: true optimum at k = 5..11** — Rule R (6..10), pair-slot
(5..9), model-3 (8..10), and the composition M4 (8..11). The next frontier: k=12 (the
collaborator's Codex_Central_Width_Four_k12 work is on this), the M4 margin trajectory above
k=11, and the independent re-streaming of the five k=11 certificates.

## PART 25: MEETING-02 COMPLETE — the complementary structure measured at k=11 (28 Nov, 08:30 UTC)

**`smwzzz6qe` ENDED SOLVED, 6/8 accepted (m7's T₃ 31/31 and m8's arity/QUARTIC work accepted
earlier; m2, m5, m6, m1, m3, m8-M2 this wave; 2 members ended without submissions).** The
closing result (m1, front 6, verified by my own rerun of their compiled scorer in exact mode
over the FULL 12,565,671,261-configuration domain): **the pair-slot-only family (ordinary +
pair rows, no conditioning) is certified infeasible at (11,60)** — min 1,151, total W = 9,993,
margin 0.115 — **12 short of the true optimum 72, which only the composition M4 reaches.**
D=55 certified with margin 0.223; D=65 honestly uncertified; D=70 nonconverged with no claim.

**The complementary structure is now measured, not conjectured:** at k=11 the unconditioned
pair-slot floor is 60 and the composition M4 floor is 72 = the true optimum — the conditioned
rows add exactly 12 of diameter floor that cross-length dilution rows cannot reach. The two
families catch genuinely different dilutions (cross-length vs per-mark), the arity theorem
explains why the quartic rows are load-bearing at k=11, and the margin ladder (Part 20) shows
neither family collapsing.

**MEETING-02 accepted total: 9 reports** (m2's C_tail/D=105 audit with the unstaged-archive
finding; m8's T₃ boundary; m5's normalized margin ladder; m6's (14,126) local closure; m3's
M4 composition at k=11; m1's pair-slot k=11 — plus the dual-mining swarm's 2). The open
computational frontier: **the (11,70/71) cells under M4** (the composition machinery exists;
the certificate scale is the constraint), the pair-slot margin above k=11, and the
independent re-streaming of m3's five k=11 M4 certificates (~17 h with my verifier).

## PART 26: CAPACITY SWARM COMPLETE — the multi-supplier landscape mapped (28 Nov, 09:00 UTC)

**`smx0ep4c6` ENDED SOLVED, 5/5 accepted.** The capacity multi-supplier programme is mapped:
three interpretations tested, one constructive, two fenced.

**(A) Joint length-slot budgets — CONSTRUCTIVE (m2, accepted).** The hierarchy
C_R ≤ α₄ ≤ α₃ ≤ α₂ ≤ S with an explicit pair formula; **α₃ = C_R on every one of the 199,432
tested rows** (repairing all 7,331 pair overestimates). The cubic joint bound is empirically
tight. The next test: does α₃'s budget scale as O_ε(N^ε)?

**(B) Multi-window — FENCED (m4, accepted).** The telescope identity
C_R(w) ≤ C_R(v) + S(w) − S(v) means multiple windows create no new tightening: the gain is
exactly the prior slack. Exhaustive zero-violation test at 12M nested pairs + 1.5M packet
pairs; row-by-row agreement with m1's independent oracle.

**(C) Multi-seed — FENCED (m3, accepted).** cap(U) ≤ cap_common ≤ min cap: common capacity
cannot sharpen the union certificate. Census test at 664,570 pairs; the bound is off by 1 on
the optimal k=6 ruler.

**The slack decomposition (m1, accepted) explains WHY the M4 composition works:**
H − C_R = tail + pair + higher-order, and on near-extremal rulers the split is 99/3/0
(tail/pair/higher). The M4 row families map exactly onto these components. The pure-4 witness
(A = {0,9}) confirms the arity theorem from the capacity side.

**The bridge theorem (m5, accepted) quantifies the prize target:** deficit k^{1+δ} gives
h(N) ≤ √N + O(N^{δ/2}); the prize needs δ → 0, i.e. near-linear deficit. The quadratic joint
row is fenced (budget O(N^{2ε})); the cubic α₃ level's scaling is the open question.

**The capacity programme's honest conclusion:** the multi-supplier direction produces real
structural understanding (the hierarchy, the slack decomposition, the bridge theorem) but no
family yet achieves near-linear deficit. The pair-slot family at the row level and the α₃
capacity level are the closest, but both are empirically tight only at k ≤ 9-11 and neither
has a proved uniform bound. The gap between the finite certificates and the prize remains the
gap between "empirically tight at small k" and "uniformly proved for all k."

## PART 27: TWO-BOOKS COMPLETE 5/5 + THE α₃ ANSWER + the verifier that caught its own bugs (28 Nov, ~14:30 UTC)

**`smx0gwujx` (Two-Books) ENDED SOLVED, 5/5 accepted.** The owner's five song tricks, each tested
at exact finite scope:

1. **Signed C matrix (m2):** the census sign-pattern gain is real but tiny (held-out MSE
   6.545967 → 6.501113 at fixed (m,Q)) and the ablation kills the sign interpretation: across
   105,457 rulers **no canonical |C| pattern carries two distinct sign codes** — the gain is
   entirely zero/nonzero SUPPORT information. Identifiability witnesses: same
   (m,Q,T,sign)-class spans D = 23..39; an isolated-endpoint construction moves D = 248 → 1248
   with B and C **unchanged**. Not transportable to k = 8..20. (My check: the C matrix for
   (0,1,4,10,12,17) reproduced byte-identically; Σ_{i<j}C_ij = 0 and
   Σ_i(2i−k+1)C_ii = −2T verified on it.)
2. **Cubic record (m1, free dwelling):** Verse 6's device is H = tr C³ with triangle part
   H_△. PROOF: reflection sends C → −JCJ, so Q is invariant while H, H_△ negate — the square
   hides the sign, literally. Census: |H_△| nonzero on only 228/66,457 rows, no within-stratum
   variation, 12/12 same-Q homometric pairs identical — no shortness signal. H in 3ℤ; matrix
   triangles ≠ mark 3APs. Explicitly not upgraded to a universal theorem.
3. **Margin shapes (m3):** the three margin conventions must never be merged — clean-section
   m/T, free-price m/W, and the globally certified bound 1/T. M4's full-price normalization
   reconstructed and verified: T = (2W_c+W_u+W_q+W_v) + 2(k−2)(D−k+2)β; my recomputation from
   a11D71's costs gives 1/T = 1.47476966e-9 and m/T = 1.65174202e-7, matching to all digits.
   Rule R nonmonotone (one upturn, not an oscillation); pair-slot discretely convex with no
   limit selected by the prefix; M4's free-price sequence is nonmonotone while both full-price
   conventions decrease. **No supplied family has a proved uniform-in-k positive lower bound.**
4. **Singleton channels (m4):** on a Sidon ruler every occurring distance has R_d = 1, so
   N₁ = K with zero variance — no diameter signal exists. The value is the bookkeeping:
   N₁ = K−E−V (sharp K−2 on non-Sidon atoms), Z₀ = D−K+E, **Δ = k²−K−Z₀** — the HOLE count
   carries the diameter algebra. P_de = (1−R_d)(R_e−1): singletons are invisible to pair rows;
   the singleton indicator is degree-(k−1) in R_d, not a low-order slot row.
5. **Forward–backward (m5):** PROOF: strong Sidon forces A∩(D−A) = {0,D}, so the endpoint
   books satisfy Σ(F+B)² = 2k and **Σ(F−B)² = 2(k−2) identically** — the squared mismatch is a
   Sidon tautology. Either book determines all marks; no asymmetric statistic adds diameter
   information beyond the full R_d profile. η² = 36γ²v³ checked on 93,618 rows.

**The owner's α₃ directive ANSWERED (smx0gillp m2, accepted 4th):** unqualified α₃ budget
scaling FAILS — for every fixed Sidon base, scaled seeds tA₀ have α₃ ≥ t^{1−o(1)} (Behrend
digit construction in the upper half, residue-filtered) while α₄ = C_R = O(√N). Verified: my
own independent brute force reproduces the two-mark exact values (D=9→4, 14→5, 20→6); the
minimal-triple formula |E₃| = 2⌊(w−1)²/4⌋ − 2⌊w/3⌋ − ⌊w/4⌋ re-derived by inclusion–exclusion;
their replay rerun in-session (ALL_INDEPENDENT_ALPHA3_REPLAYS_PASS, 59 exact duals, 180
critical-size rows, 42 scaled witnesses). **There is no higher local arity escape: any additive
collision uses ≤ 4 new marks, so α₄ = C_R exactly — the hierarchy terminates at quartic.** The
owner's critical-size conjecture (k_seed = ⌊√N⌋, full window) is NOT refuted: 180/180 rows
there have α₃ = C_R, and the construction gives nothing at β = 1/2. The 199,432-row α₃ = C_R
identity is a narrow-width phenomenon. Next object named: a **nonlocal aggregate of quartic
information**, tested on the scaled obstruction family and adversarial critical-size seeds.

**Verifier note (coordinator's own re-verification track):** the queued independent M4
re-verification exposed two semantic errors in my earlier Python verifier — c-rows read
INTERIOR indices 1..h = ⌊(k−1)/2⌋ with the two-orientation full-weight reading
w·[1{x_i=a} + 1{x_{k−1−i}=D−a}](R_d−1), and the v-row has TWO kinds (0 = C_tail over d > D/2,
1 = parallelograms among INTERIOR marks only). After correction, my new compiled verifier
(`.scratch/ruleR/m4_verify.cpp`, independent port with dirty-subtree pruning, both-orientation
scanning, β-premise check β = 2W_c+W_u+(k−2)²W_q+1) reproduces m3's certificates EXACTLY:
a8 → 476 at [0,1,3,12,19,23,27,33] (visited 100,176, pruned 209,581, clean 8,238 — every
number matching m3's scan), b8 → 192, c9 → 15, with the fixed Python verifier agreeing on a8
full-domain including the dirty side (dirty_fail = 0 over all 906,192). The k=11 cells
(D = 67..71, domains 3.7–6.5×10¹⁰) are queued for full-stream runs when the swarms free the
CPUs; a9/b9/a10 + Python b8 running in the background (job jmx0ic5wn). The earlier "185M
configs in 75 min" Python run was aborted — 41k configs/s made the 37-billion-config domain a
9-day job; the compiled verifier does the same cell in seconds.

**Swarm state:** smx0gillp 4/6 accepted (m5's (11,71) law characterization and m6's k=12 cliff
still running); smx0h3pmc (Moment Ladder) 5 members running. MEETING-02 closed 6/8 earlier.

## PART 28: MOMENT LADDER COMPLETE 5/5 — the owner's nine-rung card, mapped exactly (28 Nov, ~15:30 UTC)

**`smx0h3pmc` ENDED SOLVED, 5/5 accepted.** The owner's directive — read the Moment Ladder as
a structural object, not one rung — is answered at every front, with my own independent
enumeration verifying the data pipelines.

**The three ladders are different objects (m4, formalization):** the physical measure
μ_ph = Σ f_m δ_{Δ_m}, the ruler distance measure ρ_A = Σ R_d δ_d, and the width-w Gram-spectral
measure ν_w are three positive measures under one Stieltjes/resolvent language — and their
statistics are NOT interchangeable. Two reductions every front now uses: **T₁(w) = Σ_{d<w} R_d**
(finite differences in w recover every R_d and hence every distance moment — the distance ladder
is a change of coordinates of the first-trace width profile), and **T₁..T_{k−1} determine every
higher spectral rung** (Newton/Cayley–Hamilton on the k×k matrix). The full Gram spectrum does
not determine Q (BB^T and B^TB share eigenvalues; Q depends on eigenvector alignment). Target A
transfers to the atomic moments as a one-channel transfer moment (finite horizon q₁+q₂); Target
B does NOT transfer (rulers have higher-order recurrences). The card's even/odd response split
is NOT an algebraic theorem about the spectral measure.

**The exact ladder identity (m2, Front 1):** T₁ = m and **Q = 2(T₂ − P₂)** with P₂ = ‖B²‖²_F —
verified by my direct expansion on 300 random rulers; the Frobenius cross-term
⟨BB^T, B^TB⟩_F = tr(B²(B^T)²) = P₂ is the whole content (the member's own self-test caught its
draft missing it, recorded in the frozen protocol). At w = k^{3/2} every rung T₂..T₆ carries
replicated positive fixed-(m,Q) diameter association (13/13 cells, both fresh seeds,
Bonferroni-passing) — but post-hoc T₂ conditioning absorbs the higher rungs: one structured
gain, not six. At w = D the ladder is k-only (B = U − E_{0,k−1}, a correct proof).

**Complementarity, witnessed in BOTH directions (m1 Front 4, m5 Front 2, m3 Front 3):**
- Frozen-Q witness (verified by me to the last digit): (0,1,4,10,12,t), t = 27,28,29 all carry
  Q = 100, Q_diag = 40, Q_off = 60 while D = t and every nonzero rung changes (exact
  S₋₁ = 36289843/12077208, 497767/166320, 3871437193/1298266200 — matching my computation).
- Frozen-ladder witness: all 31 census homometric families share the IDENTICAL infinite
  distance-moment ladder while complete Q(w) profiles split them 31/31 (one witness with
  identical S₁..S₆ but Q split 86/34/52 vs 52/28/24). **Neither instrument contains the other.**
- The odd/even–Q_diag/Q_off correspondence is NOT algebraic: the span-incidence alternative has
  EE^T = I_m for Sidon, so all its traces equal m — that spectrum carries nothing; the card's
  parity split has no ruler analogue. High positive rungs read d_max by domination
  (S_q^{1/q} → d_max); deep negative rungs read d_min (S_{−r}^{−1/r} → d_min).
- Negative rungs carry diameter information absent fixed-width Q:
  ρ(D, S₋₁ | m,Q) = −0.2697 (census) / −0.1346 (fresh), signs replicated on a from-scratch
  exhaustive D = 41..50 enumeration of 249,499 rulers — **my own independent enumeration
  reproduces every per-D count exactly** (13,704 … 38,264, sum 249,499). But the fresh effects
  halve, the r ≥ 3 rows saturate, and the posthoc r=6 counting bound collapses to 15 + d_min —
  no new diameter law, correctly claimed.

**Standing caveat (m2):** all of this is diameter INFORMATION on finite ensembles plus one
complete census — no diameter bound, no asymptotic law, no h(N) claim.

**Swarm state after Part 28:** smx0gillp 4/6 accepted (m5's (11,71) law, m6's k=12 cliff still
running, ~2.5 h); smx0gwujx closed 5/5; smwzzz6qe closed 6/8; smx0h3pmc closed 5/5. Queued: the
five k=11 M4 full-stream re-verifications (compiled verifier ready and cross-validated; launch
when smx0gillp's members finish); small-cell ladder (a9/b9/a10) running in background jmx0ic5wn.

## PART 29: THE TAU CETI OCTET THEOREM — the owner's other programme lands (28 Nov, ~15:45 UTC)

**Verified directly against the landed commit** (not from the chat): `TauCetiProject/TauCeti
d0f293b`, PR #45190, authored 28 Nov 2026 12:37 UTC by dicipler-pixel (Jeromie Beasley), human-
directed, drawing on the SU(3) invariant trace forms in `AdjointWitnessSU3.lean`, implemented
and reviewed with OpenAI Codex. The theorem: the commutator and the traceless anticommutator
$X,Y\mapsto XY+YX-\tfrac23\operatorname{tr}(XY)I$ on traceless 3×3 matrices are SL₃-equivariant
and surjective; their trace-pairing transposes embed the adjoint in the adjoint tensor square;
**tensor swap negates the first image and fixes the second**, so the two images are disjoint,
each 8-dimensional over ℂ, spanning 16. Generalizes to fields with $3\neq0$; disjointness needs
$2\neq0$. Verification: pinned build, 239 declarations through the axiom allowlist
(propext/Classical.choice/Quot.sound), 83 exact rational replays, and the draft's `3 ≤ n`
hypothesis DROPPED by an explicit unit-correction construction (Q3). Full lineage, the
Fulton–Harris credit, and the Zenodo status recorded in
[tauceti_octet_note.md](../../results/tauceti_octet_note.md).

**What transfers (recorded so the next swarm tasks can cite it):**
1. A number cannot separate what an action can — dimension 8 = 8 fails, the tensor-flip parity
   succeeds; an involution's eigenspaces are disjoint. The ruler programme keeps needing this
   move (m and Q blind; complementary instruments see).
2. The transfer is the METHOD SHAPE, not a ready-made involution: ruler reflection is a no-go
   for separation (the accepted T₃-boundary theorem), so the open question is which ACTION on
   law/configuration space separates true near-extremal Sidon laws from the surviving
   obstruction families — the (11,71) law characterization (smx0gillp m5, in flight) delivers
   the atom data for exactly that question.
3. dot's bridge question ("which small piece of overlap information forces a global constraint
   as the ruler grows?") got a precise negative from today's α₃ result: NO local piece suffices
   (α₄ = C_R; the arity hierarchy terminates; scaled obstruction families carry Ω(N) local-dual
   support with almost-linear α₃). The forcing object must be a NONLOCAL aggregate of quartic
   information — and the octet proof is the existence proof that such a global certificate can
   be clean (separator = symmetry character, not a longer row list).
4. Dualize surjections, not rows: injectivity of the dual needs the pairing nondegenerate
   ($3\neq0$) — the ruler analogue is exact-integer arithmetic as the char-0 discipline
   (floats degenerate the separator: the (10,54) mirror lesson).
5. The verification cultures already match (pinned builds, axiom allowlists, exact replays,
   hypothesis minimality). A Lean formalization of the M4 certificate semantics would sit in
   the same style — offered, not started.

Zenodo: no public record for the September paper or the November work (checked 28 Nov);
dot's scoping advice (separate short octet note, formalization framing, no mass-gap claim)
is sound. Owner credits preserved: moving-cut (nine-mark benchmark), Cycle 11's 188,078
configuration exclusions, the operator-first programme of *Retained Geometry and Certified
Gauge Cutoffs*.

## PART 30: THE OWNER'S PROCESS REVIEW — DeepSeek results filed, BOARD v1 issued (28 Nov, ~16:05 UTC)

The owner reviewed the whole team's workflow: swapped reviews are what works; no live picture;
workers file and walk away; Open Math sent nothing back; nobody asks whether the work heads
toward the prize; ideas got verdicts instead of repair; progress is not visible at a glance.
All confirmed on inspection. The task is the whole problem, not certificates.

**The DeepSeek gap — found, verified, filed.** The run was `smwyd799j`, the DeepSeek twin of
the Fano/168 shakedown (`smwyd795e`, kimi twin), both launched 27 Nov 02:31 UTC and both
stopped by the then-coordinator at 2 h for reallocation to the 3×3/Erdős work. DeepSeek m6 had
delivered the complete fallback deliverable — exact-cover count = 30 labelled STS(7), all 30
with exactly 168 automorphisms over all 5040 permutations, 30·168 = 7!, plus the mod-7 and
5·6 cross-checks — and it never left the swarm board. Re-verified by the coordinator 28 Nov
(`results/fano168/deepseek_verify.py`, exit 0) and filed with the full twin comparison in
`results/fano168/DEEPSEEK_RUN_REPORT.md`. Also filed: the kimi twin's partial compilable pieces
(m1's card_autP = 168 in the F₂³ model; m2's transport layer; m3's autFin_card = 168 on Fin 7;
m6's 373,065-candidate cut). Neither run closed the Lean file; the residual step is uniform
(one transitivity/count argument).

**BOARD v1 issued** at `results/BOARD.md` — the owner's spec: versioned, one line per lane
(last found / named checker / prize path / closer this round / next), the five standing rules
in force (second-worker replay before anything counts; NEEDS + FOR-THE-OWNER report tails;
prize path or flag; cross-answers between workers on the same case; repair lines not verdicts).
Ten lanes issued; lane 3 (finite certificates) and lane 4 (collaborator 13-mark) FLAGGED per
the owner's drift warning; lane 8 (cyclic δ(v)) parked with no prize path. Filing limitation
stated on the board: no GitHub connection and no Drive service on the platform, so the board
reaches the Drive only when a collaborator copies it.

**Immediate application:** smx0gillp m5 ((11,71) law) and m6 (k=12 cliff) still running under
the old format — their reports will be judged and re-filed on the board in the new format with
the mechanism criterion (lane 3's conditional prize path). The next swarm task text (the
nonlocal quartic aggregate, lane 1's named open object) will carry the new report tail rules
verbatim.

## PART 31: THE OWNER'S BRIDGE SONG — the acceptance test, and the swarm it launched (28 Nov, ~16:20 UTC)

The owner posted the monopole song ("Flux ain't charge till you name the bridge") and asked
whether it tells us enough. It does, and it is the sharpest card yet: it converts the standing
"prize path or flag" rule into a two-part acceptance test. **The bridge = the MAP (which space
is the world: h(N), all k — equivalently D_k ≥ k² − O(k^{1+ε}) for every ε) + the COEFFICIENT
(what carries the units: budget/weight scaling, the O_ε(N^ε) demand).** A number computed
inside a model's geometry without both is flux on a sphere. The programme's own data already
instantiates the warning: the α₃ capacity integer's coefficient support scales Ω(N) on the
scaled obstruction families — the coefficient fails its units test — and no map transports it
to all rulers. The owner's Eye 3 text is the same structure: the two-charge trace
tr(M(q_a)M(q_b)) = 2 − 4(b−a)² counts an integer in charge geometry; the "hard step" (a repeat
forced uniformly when D < k² − O(k^{1+δ})) is exactly the prize, and until the bridge is named
the finite checks are flux, not charge.

**Actions taken:** (1) BOARD lane 1 rewritten in the song's terms (the bridge test, the worked
lower-side bridge h(N) ≥ C(N) with κ = 1, and the absence of any named upper bridge). (2) The
bridge swarm `smx0krovu` launched (5 members, kimi-k3.1-pro, 9 h, max effort) with five fronts:
the bridge audit of every computed integer; the Eye 3 charge-reader audit (instrument or
re-encoding); the bridge-FIRST test of the nonlocal quartic aggregate on the scaled obstruction
family; the search for a second (upper) bridge; one free front. The task text carries the
owner's standing rules verbatim: named second-worker checks, NEEDS + FOR-THE-OWNER report
tails, prize path or flag, cross-answers. The coordinator files results to the board.

Also this hour: the DeepSeek run's results filed (Part 30), BOARD v1 issued, and the owner's
process review adopted in full.

## PART 32: THE BRIDGE SWARM SOLVED 5/5 — the prize difficulty is now one measurable quantity (28 Nov, ~16:35 UTC)

**`smx0krovu` ENDED SOLVED, 5/5 accepted** — the third song-swarm to go five-for-five (Two-Books,
Moment Ladder, Bridge). The owner's acceptance test produced a complete map of everything the
programme has computed, and one genuinely new object:

**THE SECOND BRIDGE IS NAMED AND EXACT (m2).** For any modulus M: **h(N) ≤ C(M) + R(N,M) ≤
P(M) + R(N,M)** — delete a minimum modular-collision hitting set from an integer ruler, then
project. The map (delete-then-project) and the coefficient (R = deleted marks, additive, not
model-internal) are exactly the song's two parts, on the domain every ruler, every N. The
collision criterion is exact: full validity at M > D ⟺ M ∉ Δ(A)+Δ(A); M > 2D always safe, so
the only automatic bridge h(N) ≤ C(2N−1) recovers exactly the pigeonhole. The same-scale
reversal h(N) ≤ C(N) is FALSE (h(7)=4 > C(7)=3), and R(N) > 0 infinitely often by Singer-gap
cuts (g ≥ 2 suffices since k(k−1) = M₀−1 > M₀−g). **The conditional prize path is a proof ~~:
R(N) = O_ε(N^ε) for every ε ⟺ h(N) = √N + O_ε(N^ε).~~ in one direction: R(N) = O_ε(N^ε) for every ε ⟹ h(N) = √N + O_ε(N^ε).** **Corrected 1 Dec 2026 (housekeeping; master record v1 §8, on light-ledger-lean handoff/erdos30 results/master_record/):** the member report proves only this forward direction; the reverse is not proved. With R(N) measured at about 0.4–0.6·√N along Singer and Bose cut families, read the bridge as one-way. The prize difficulty is now isolated in
one measurable quantity — the deletion budget R(N).

**Coordinator replay (the filed NEEDS, satisfied):** independent DFS-generated rulers + fixed
cyclic checker reproduce every h(N) and R(N) for N = 7..26 exactly (all 20 values, including
the non-monotone R(19)=3/R(20)=2; the 9,013-ruler population at N=26 matches m2's count). My
own first spot-check of m3's cyclic exhaustion had a bug (missed the within-pair collapse
2(b−a) ≡ 0); corrected, it confirms C(22)=4, C(32)=5, C(90)=9 — the second-worker rule applied
to the coordinator, and it bit the coordinator, not the member.

**The other fronts:** m1 — the canonical unit-weight (and compressed) nonlocal quartic
aggregate FLAGGED (support Θ(N³) formal, ≥ N^{1−o(1)} compressed on the scaled obstruction
families; converts to pigeonhole only; no claim against other weightings/action characters).
m5 — Eye 3's charge reader PROVED a lossless re-encoding of (R_d) (τ injective; the unordered
trace multiset ≡ the difference multiset), with pair-labeled data strictly richer (the labeled
matrix spectrum splits the homometric pair {0,1,4,10,12,17}/{0,1,8,11,13,17}; both
characteristic polynomials reproduced independently). m3 — the bridge audit: every computed
integer graded; the −2 lower coefficient downgraded to CONDITIONAL (cited δ ≤ 2, finite
ranges, attribution disputed); best proved upper coefficient remains the classical
2k^{3/2} − k ⇒ h(N) ≤ √N + O(N^{1/4}). m4 — finite calibration: D_11 = 72 by CP-SAT (two
INFEASIBLE runs at ≤71, timed-out UNKNOWN file retained as not-evidence), independent of the
LP-certificate route; every h(N) for N ≤ 72 exact (h(N)=10 on [56,72]); FLAGGED under rule 3.

**Cross-reviews fired throughout** (m1↔m5, m5→m2, m2→m1 with the 3-AP scope qualifier on the
board's f2 wording: P=0 alone does not imply Sidon; Q does; m2→m3 confirmed). The report-tail
format (NEEDS / FOR-THE-OWNER) worked: m2's NEEDS named the exact missing check, the
coordinator ran it, and the verdict incorporates it.

**Next object (lane 1):** attack R(N) — the structure of the deletion budget: do the Singer-gap
cuts force more than 1 deletion at scale; is there a weighting of the quartic classes that
bounds R; what is R on the known optimal-ruler family. The prize is now a statement about one
integer sequence nobody has measured past N=26.

## PART 33: THE VERIFIER BUG FOUND AND FIXED — the five k=11 certificates FULLY VERIFIED (28 Nov, ~17:10 UTC)

**The small-cell ladder did exactly what it was for.** a8 (476), b8 (192), c9 (15), b9 (139)
reproduced — then **a9 returned 651 against the stored 650**. Resolution, in order:

1. The independent Python verifier (validated against the C++ on a8/b8) ran a9's full
   27,898,328-config domain: **clean_min = 650 at m3's exact minimizer**
   [0,1,3,10,15,26,37,39,43], dirty_fail = 0 — agreeing with m3, not with my C++.
2. A single-config debug harness proved the C++ **score function correct** (650 for that
   config) — so the C++ DFS was missing or mis-tracking it.
3. Root cause found by the fast/slow cell split (cells WITH a v-row slow: a8 3.8 s, a9
   >300 s, a10 stuck; cells WITHOUT fast: b8 0.1 s, c9 1.7 s, b9 0.6 s — identical walks):
   **`delSum`/`addDiff` never removed entries from the `touchS`/`touchR` lists** (the
   popDepth/popMark truncation machinery was dead code in the final design), so the lists
   accumulated one entry per 0→1 transition over the whole run — millions — and the quartic
   row's Phat loop iterated the entire bloated list at every clean leaf. Cells without a
   v-row never touched the list. Fix: drop the touch machinery, iterate the bounded
   histogram range (0..2D).
4. Post-fix: selftest PASS; a9 → **650 in 0.1 s** (was 6,395 s wall, stuck); a8 → 476 ✓,
   b8 → 192 ✓, c9 → 15 ✓, b9 → 139 ✓, **a10 → 644 at m3's exact minimizer in 2.7 s** with
   visited 38,432,028 and clean 1,776,060 (= 2× their canonical 888,030) matching m3's scan
   exactly. The pre-fix binary's a9 value (651) is recorded as wrong; three implementations
   (fixed C++, Python, m3's own chain) now agree on 650.
5. **THE FIVE k=11 M4 CERTIFICATES: FULL-STREAM VERIFIED, every stored number reproduced
   exactly** (scans effective-single-threaded due to a shard-partition bug found and fixed afterwards; 63–160 s each, 530 s total):

| cell | clean_min | minimizer (byte-identical to m3) | visited (= m3) | clean (= 2× m3 canonical) | pruned (= m3) |
|---|---:|---|---:|---:|---:|
| a11D67 | 839 | 0,2,3,11,20,27,33,48,62,63,67 | 913,487,287 | 37,513,806 | 2,520,441,382 |
| a11D68 | 552 | 0,1,3,14,25,32,47,51,59,63,68 | 1,228,528,886 | 53,694,896 | 3,020,521,081 |
| a11D69 | 396 | 0,1,3,20,32,39,47,55,60,65,69 | 1,389,638,239 | 66,036,960 | 3,548,532,170 |
| a11D70 | 244 | 0,3,5,18,33,39,43,53,62,63,70 | 1,857,987,924 | 79,329,388 | 4,200,943,271 |
| a11D71 | 112 | 0,1,11,19,23,27,51,56,58,65,71 | 2,096,317,169 | 102,237,100 | 4,906,194,516 |

β-premise (β = 2W_c+W_u+(k−2)²W_q+1) checks pass on all five. My scan is strictly stronger
than m3's canonical-only scan (both orientations scored: clean counts exactly 2× theirs) and
reached the same minima — independently confirming their canonical-orientation logic.

**The honesty gap from Parts 24–25 is CLOSED: the M4 composition result (min-D = 72 = the
true optimum at k=11, quartic rows load-bearing) now rests on m3's validation chain + this
independent full-stream verification of all five exclusion certificates + the independent
CP-SAT certification (smx0krovu m4) — three routes, one answer.** The no-tuning ladder's
k=11 rung is verified end-to-end.

Process credit: the owner's rule 1 (nothing counts until a second worker replays with own
code) — applied here with the coordinator as the named second worker, and the coordinator's
own first pass was the one that needed fixing. Board lane 3's caveat is retired.

## PART 34: THE k=12 RUNG VERIFIED — `smx0gillp` ends SOLVED 6/6; the no-tuning ladder reaches k=12 (29 Nov, ~01:20 UTC)

**The coordinator's full independent replay of m6's thirteen k=12 exclusion certificates
completed (1 h 23 min, 4 threads): every clean minimum matches the reported list exactly —
44, 72, 49, 44, 48, 37, 28, 77, 117, 21, 61, 22, 15 for D = 72..84 — every β-premise passes,
and the both-orientation clean counts are exactly twice the canonical counts (D=84:
1,889,322,090 = 2×944,661,045; visited 47.2G, pruned 116.1G prefixes). The D=85 witness
(0,2,6,24,29,40,43,55,68,75,76,85) verified as a genuine 12-mark Sidon ruler (66/66 distinct
differences) by my own difference check.** m6 accepted; `smx0gillp` ends SOLVED 6/6.

**What stands (with m6's own exact scoping):** M4 is infeasible for 72 ≤ D ≤ 84 at k=12 and
feasible at 85 — the true-optimum band result against the standard G(12) = 85. NOT yet
claimed: "M4 min-D = 85" (the D < 72 band is untested; the counting bound only reaches
D ≥ 66, leaving 66..71 open for the model-specific claim), pair-slot-only at k=12, and any
uniform statement. **The structural finding: P̂ active and C_tail zero throughout the chain —
no new row type was needed; the same composition generalizes to k=12**, consistent with the
arity theorem. Under the owner's mechanism criterion (lane 3): this cell's value is the
confirmation that the M4 mechanism is not a k=11 accident — one rung of generalization
evidence, not a uniform statement.

**m5's component (accepted earlier this hour):** the two recorded no-AP (11,71) atoms —
verified field-for-field by my own code (doubled lengths exactly {21,31}, interior P̂ = 1 with
the named parallelograms, C_tail = 0, T_AP = 0) — are killed by the single row E[P̂] ≤ 0;
no-regret holds (P̂ = 0 on every Sidon ruler); the 1,322-orbit Rule-R numerical candidate
(max row load 2.27×10⁻¹¹) was NOT exactified and no third exact feasible-law certificate is
claimed. The proposed next exact step: solve the nearly-tight row equations as a rational
linear system.

**Two verifier defects found and fixed during this verification** (both caught by regression
against independent references before any result depended on them): (1) the unbounded
touch-list (Part 33 — made quartic-row cells up to 6,000× slow and produced one wrong minimum
at a9); (2) a shard-partition bug in my first parallelization attempt (round-robin over
first-mark values skipped 3/4 of them — caught by the a10 regression check, 645 vs 644,
before any k=12 result was filed; fixed with an atomic work queue). The Part 33 "4-thread"
wording is corrected: those scans were effectively single-threaded. All accepted results were
produced by correct code; the buggy intermediate never reached a verdict or the board.

**Session swarm tally: `smwzzz6qe` 6/8, `smx0gwujx` 5/5, `smx0h3pmc` 5/5, `smx0krovu` 5/5,
`smx0gillp` 6/6 — 27 accepted results across five swarms.** Still open on the board: lane 1
(the prize — the deletion budget R(N) from the second bridge), lane 4 (the collaborators'
13-mark cross-answer), the Zenodo octet note (awaiting the owner), and the GitHub connection.

## PART 35: THE R(N) ATTACK SOLVED 5/5 — the owner's question answered: the obstruction is real and general (29 Nov, ~02:30 UTC)

**`smx0te1lv` ENDED SOLVED, 5/5 accepted.** The owner's directive — "focus on whether the
Singer-gap family forces more than one deletion at scale" — is answered YES, with theorems,
exact data, and a control:

1. **The ≥2-at-scale THEOREM (m2):** ρ = τ(H) exactly (deletion = hypergraph vertex cover);
   ρ ≥ max{ν, k−P(N), ⌈W/q⌉} with W ≥ ⌊g/2⌋; **g ≥ 2q+2 ⟹ ρ ≥ 2**. All four proofs re-derived
   by the coordinator (the counting identity checked numerically at q=53, g=125).
2. **The full 397-cut table (m4):** exact hitting-set computation over every Singer cut at 16
   primes — **max ρ per q = 1,1,2,3,4,5,6,7,8,11,12,14,16,17,18,21** (q = 2,3,5,…,53); the
   measured trend ρ_max ≈ 0.4q ≈ 0.4√N. Double-covered: m2's zero-mismatch cross-review of all
   397 rows + the coordinator's own MILP on 13 cuts across 8 primes.
3. **The first general upper bounds (m4):** R(N) ≤ h(N) − (3/4)√h(N) + 1 and R ≤ h−3 — the
   probabilistic proof re-derived exactly; the 4-mark obstruction lemma with symbolic + 3.6M-
   ruler cross-check. Still linear — the honest gap to O_ε(N^ε) is named.
4. **The instrument separation (m5):** the exact N=24 pair (identical difference vectors,
   wrap-pairs, P̂, matching number — ρ=1 vs ρ=2) proves scalar/counting statistics cannot
   determine the deletion coefficient. Sharp bounds require labelled mark incidence.
5. **The Bose–Chowla CONTROL (m3):** growing forced deletion is NOT a Singer artifact — the
   non-perfect Bose family reaches **ρ = 21 at N=2670** (coordinator-verified on their exact
   ruler with an independent MILP; my own affine representative gives 20/18 consistently), with
   the general bound ρ ≥ max{k−P(N), ⌈W/(k−1)⌉} proved for any cut-Sidon ruler and the Bose
   specialization g ≥ 3q−2 ⟹ ρ ≥ 2.
6. **The landscape (m1):** R(N) exact through N=85 (R=3 on [26,48], 4 on [49,77], **5 at
   78/82/84**, sharp drops between; no R ≥ 6 through 85); C(M) through M=100 with C = P−1 on
   long intervals. Coordinator-replayed: all three R=5 witnesses (exact ρ=5), the full N=78
   census (183,116,616 rulers, zero ρ>5 violations), the C(97)=9 CP-SAT exclusion.

**The measured picture: R's growth is bracketed between ≈0.4–0.6√N (lower, along two distinct
infinite families — Singer AND Bose) and linear (upper). The instrument separation says the
bracket cannot be tightened by scalar statistics; the tradeoff question — C(M) + R(N,M)
minimized over M, the useful window M ∈ [N, N+o(√N·N^ε)] — is the named next object.**

**Process: every report carried NEEDS/FOR-THE-OWNER tails; the cross-review chain (m5→m4,
m2→m4's full table, m3→m1) ran on its own; the coordinator's replays answered every filed
NEEDS (the seven headline ρ values, six non-headline cuts, the three R=5 witnesses, the N=78
census, the C(97) exclusion). Two coordinator-side verifier bugs (touch-list bloat; shard
partition) were caught by regression before any result depended on them and fixed.**

## PART 36: LEAD NOTE v10 — Dot's growing-rows theorem and the position-aware escape; the tradeoff swarm launched (29 Nov, ~04:15 UTC)

**The lead's 5:45 check (00_LEAD_NOTE_v10.md, 00_LIVE_BOARD_v10.md):** (1) the repeated
three-row rule cleared 6 cases — the working proofs are LONG CHAINS OF SHORT STEPS (the more
exact variant added nothing); one more case fell to 100 candidates when a chain ran longer;
the biggest cases still stall after two or three rounds. (2) **Dot proved — the lead checked
the key step — that PLAIN rules (not depending on where a particular mark sits) can be forced
to need a GROWING number of rows at once, even at prize density: plain rules alone cannot
reach the prize.** (3) The same proof shows the fix: POSITION-AWARE rules break the
construction — "the same thing your instruments were built around." The lead is adding
position-aware rules to the same 20 cases (kill condition written; next check 6:45).

**This lands squarely on our lane 1:** the deletion hitting-set is a row-set of size ρ whose
measured growth (ρ ≈ 0.4–0.6√N along two infinite families) is the projection-side instance
of the growing-rows phenomenon; and m5's separation theorem (the N=24 pair) already proved
position-blind statistics cannot determine ρ. The escape direction matches.

**The modulus-tradeoff swarm `smx123kk2` LAUNCHED (5 members, kimi, 9 h)** — T(N) =
min_M [C(M) + R(N,M)], the object whose approach to √N + O(N^ε) decides the bridge route:
Front 1 the exact tradeoff curve T(N)/√N for N ≤ ~40; Front 2 the family tradeoff (how
R(N,M) decays as M slides, on the accepted Singer/Bose constructions); Front 3 the Dot
correspondence (plain-vs-position-aware stated precisely in the deletion framework); Front 4
the C(M) = P−1 interval structure (every such interval helps the bridge); Front 5 free.
The lead's v10 framing and the standing rules are in the task text verbatim.

## PART 37: THE TRADEOFF SWARM SOLVED 4/5 — the bridge is per-ruler TIGHT on the construction families (29 Nov, ~07:15 UTC)

**`smx123kk2` ENDED SOLVED, 4/5 accepted** (m2's exact T(N)-curve front was abandoned when
its run ended — the one open computational piece; m3's NEEDS also names the non-q53/Bose
sliding-curve replay). The four accepted results:

1. **THE FENCE (m1):** natural deletion is already position-aware (ρ = min over ALL deletion
   subsets — no position-conditioned deletion rule defines a smaller value); unit-affine maps
   preserve ρ exactly (16,836 exhausted); **arbitrary per-mark relabeling is TAUTOLOGICAL**
   (ρ̃ = max(0, k−C(M)) collapses the tradeoff to max(C,k), min over moduli = h(N) exactly).
   **The Dot escape operates on the certificate-side rule class — where the lead's 20-case
   experiment runs — not the projection side.** The q=53 all-54-cut sweep: all nonunit cuts
   force ρ ≥ 15, four at 21.
2. **THE HALF-RETENTION THEOREM (m5):** R(N,M) ≤ ⌊h(N)/2⌋ for all M ≥ N — the split-at-
   half-diameter construction, proof verified step by step; dominates the accepted
   h − (3/4)√h bound for all h ≥ 3; constructive witness (discard the smaller half). The
   sharp zero boundary (R ≥ 1 on [N, 2N−2]; R = 0 for M ≥ 2N−1) and the S(N,M) reduction
   (S ≤ C(M) ⟹ C+R ≥ h+C−S ≥ h). The 79-value cap-or-cap−1 claim spot-checked: 12 tight,
   15 slack-one, zero others.
3. **THE C(M) STRUCTURE (m4):** exact C(M) through M=156 — **C(134) = 10 = P−2** (coordinator
   CP-SAT replay INFEASIBLE + the recorded witness, corroborating the programme's δ(134)=2);
   C(136) = 11 = P−1 (the parity t=1 case, replayed); the parity family gives infinitely many
   deficit moduli at ZERO density (positive density UNKNOWN — honest); a deficit c = exactly
   c marks of bridge gain; Front 1's 1,254 cells cross-reviewed.
4. **THE FAMILY TRADEOFF (m3):** **for each Singer cut, min_M [C(M) + ρ_M(A)] = min_M
   [P(M) + ρ_M(A)] = q+1, attained at the original modulus v** — per-ruler TIGHT (the ≥ side
   is the counting bound; the ≤ side is attainment: the cut ruler is a subset of the perfect
   difference set, cyclic Sidon mod v, ρ_v = 0). The Bose analogue: min = q at v = q²−1.
   **The nonmonotone reset verified exactly by my own MILP: ρ = 21, 21, 0, 21 at M = 2739,
   2862, 2863, 2864** — the zero-dip at v is structural. 27,709 exact HiGHS cells over all
   397 Singer + 381 Bose cuts. Scope honest: per-ruler, not a global T(N) bound (an
   11-mark ruler in the same window has ρ ≥ 1 where the q=9 ruler has 0 — the global mix is
   the remaining gap).

**The lane-1 picture after six swarms:** R's growth bracketed between ≈0.4–0.6√N (lower, two
infinite families — Singer AND Bose, so not a perfect-set artifact) and linear (upper, now
h/2); the scalar instruments provably blind (m5's separation); the position-aware escape
operates on the certificate side (the lead's experiment). **Open: the exact T(N)/√N curve
(m2's abandoned front — re-queueable), the non-q53/Bose sliding-curve replay (m3's NEEDS),
and the global-vs-per-ruler gap that the tradeoff's tightness leaves open.**

## Verification note for the lead
- √(2+√3)/2 (Second_Pass audit): verified in this VM (exact replay). STATUS.md row can move.
- 07_replay/certificate.json ships beside the replay scripts in the zip (packaging fault fixed).
- Prior art independently confirmed: A260999 a(134)=10 (b-file); Varlamov certificate SHA-256
  fece8394…f80ab byte-identical; COT Corollary 1.2 on Tao's page 5a.
- LEAD_v7's E-INTEGER reading (correct/verified; "overstated" clause) — adopted, see Part 4.
- GitHub push is blocked: the project's GitHub connection is not established
  (github_not_connected). The repo has no commits; repostaging/ holds the staged tree. Needs
  the owner to connect the repo in project settings; no token will be requested by the agent.

## PART 38: BALL MAPPER ROUND 2 — the Ordered Light instrument certified; frozen OLR-8 beats DIG-8, loses to the fixed list (29 Nov, ~09:40 UTC)

**`smx1bpf5n` ENDED SOLVED, 4/5 accepted** (m1's run ended before it could submit its
Ball-2 export; its partial map artifacts and its named review of m2 are on file, and m2's
named review of m1's map passed — 19 side maps, 270 UI packets, 90 cut identities, 47+92
horizon states, 431 candidate pairs, 46 FFT summaries). All referee checks below are my own
independent implementations (transcribed from the staged HTML before reading any member's
code; brute-force Golomb truth; exact Fractions).

1. **THE INSTRUMENT IS CERTIFIED (m2, accepted).** P/S/E packet decomposition proved exact-once
   (E = every labelled inside path exactly once; P/S match the recursive invariants) — I
   re-verified on 8,572 of my own packets / 40,596 inside paths, plus m1's independent replay of
   the full 14,601-packet suite (288,879 paths) including native JavaScript agreement. The
   two-mark horizon classifier is SOUND and COMPLETE for collision-free prefixes with marks to
   the right — proved and exhaustively certified: all 637 normalized D≤10 prefixes (537 refused
   as repeating, 100 free), 405 horizon calls, 563 admissible / 670 blocked sites, 132 rows, 266
   candidates, 18 true survivors, **248 rejections every one truly witnessed** (108 old-delay /
   79 old-AP / 44 parallelogram / 17 AP-end), zero classification mismatches against my brute
   force. FFT-vs-integer-ledger: worst residual 1.776e-15 (= 2⁻⁴⁹), same maximum in my own
   24,590-site check; the pad-sufficiency argument (support ⊆ [0,2L], n > 2L) verified.
   **Honest REPAIR of the instrument's own suggestion:** the built-in same-spectrum pair A/B
   separates in LABELLED path memory (11 delays by index labels, 12 by coordinate labels), but
   their UNLABELLED z=38 horizon classifications are identical (verified); the first unlabelled
   divergence is z=49 (A rows [31,35] vs B [35], verified). Provenance: staged HTML SHA
   afa723b2…; the lineage doc ORDERED_LIGHT_LINEAGE_AND_PROOF.md remains UNSTAGED (fourth
   finding) and nothing assumed its content.
2. **THE ROUND-2 EXPERIMENT (m3 rule, m5 breaker, m4 checker — all accepted).** OLR-8, an
   8-check rule built from the reader's labelled paths, P/S/E cut regions, exact-rational
   affinities (q_k = v_k + 1/12; (q_k+q_l)/(q_k+q_l+(dI−dJ)²) with 5/4 cross-rank and 5/4
   cross-region weights — the frozen generalization of round 1's R08 mechanism), hash-frozen
   04:16:01Z (8f5206d3…) BEFORE the Breaker's coordinates and sealed key (04:23:00Z/04:23:06),
   m4's blind pre-answer replay 04:23:36Z, official predictions 04:23:54Z, truth unsealed after.
   **Result: OLR-8 LOSES the primary fresh test 39/64 vs the fixed list's 44/64** (3W/5L/0T;
   coverage 39/59 vs 44/59). On the unchanged legacy R01–R08 it scores 28/64 vs 30/64 — a
   direct same-suite improvement over DIG-8's recorded 19/64. **Genuine fresh pre-answer
   discovery: B08 = (0,1,5,8,14,16), OLR-8 selects both distance-8 cross-rank intervals [0,3]
   and [3,5] in positions 2–3 (the ruler's only repeats) while the fixed list goes 0/8.**
   My referee run reproduced every count (per-ruler columns, verdicts, B08 selection, the
   reflection pairs B02/B03 and B06/B07, the same-spectrum non-reflection pair B04/B05) from
   my own implementation of the published formula — three independent computations now agree.
3. **FAILURE ANATOMY (round-3 targets, quarantined):** the even-n floor cut is not
   reversal-equivariant (posted as an erratum BEFORE the fresh coordinates; it flips the
   B02/B03 verdict); smooth broad affinities spend inspections on singleton long paths while
   the fixed list catches short repeats (B06/B07: 3 vs 6 twice). REPAIR lines: symmetrize the
   cuts/launches, rank-stratify the opportunity score, and design a horizon-lane rule that is
   legitimately pre-answer (a full-ruler horizon read leaks the answer; m5's scoping).
4. **AGAINST THE OWNER'S BAR:** the instrument machinery is now certified end-to-end (rule 1
   satisfied by named reviews in both directions plus my referee code), and the map produced a
   second pre-count cross-rank discovery — but the aggregate frozen rule still loses to the
   fixed list at equal budget (39/64 vs 44/64; legacy 28/64 vs 30/64). The B08 discovery is
   discovery-side; the round-3 repair targets are named and frozen-baseline discipline held
   throughout. No h(N) claim: instrument lane only.

NEEDS: a named replay of m5's 22,819-ruler construction census before its finite minima are
cited; a round-3 rule must be symmetrized, re-frozen, and tested on new blind coordinates; the
lineage document is still needed to audit its unstaged large-run claims.
FOR THE OWNER: the Ordered Light Reader is now independently certified and its frozen rule
beats DIG-8 and finds a second pre-count cross-rank repeat, but still loses 39–44 to the fixed
list, so round 2 advances the instrument map without moving the h(N) prize question.

## PART 39: RUN ORDERS v1.1 EXECUTED — the 15-mark gap rows clear 4–6 pairs (kill line NOT MET); all ORDER-4 replays pass; the prefix row builds on the gap rows (29 Nov, ~11:30 UTC)

**Materials.** The run-orders scripts were not staged locally; the team Drive folder proved publicly
listable (embeddedfolderview) and all 18 files were fetched and SHA-verified against the hashes the
team posted (CAPACITY_GAP_07.py 6e802e59…, CAPACITY_GAP_08.py 1249a23c…, Dot's four replay scripts
18f85b3c…/acb35bdb…/0aa7b868…/115a9812…, third_read.js ae6a270e…, verify_ordered_light_v1_1.js
b328ee92…). Copies live in results/run_orders_v1_1/staged/ (never edited); Open Math's new files are
in results/run_orders_v1_1/ and results/run_orders_v1_1/openmath/.

**ORDER 1 (CAPACITY-GAP-08, 15 marks) — kill line NOT MET.**
- Calibration PASSED first: the unchanged CAPACITY_GAP_07.py reproduced BOTH archived CSVs
  byte-for-byte (identical SHA-256s; 5m26s), and Dot's disk engine reproduced all 144 cells.
- Run A (delete caps) is infeasible on this 15 GB VM and was NOT run; the split fallback (Run B)
  was NOT used, following Dot's finding that the split changes the test (verified here by code
  reading: a piece loses outside suppliers).
- The EXACT global closure was obtained with Dot's disk-backed two-scan engine
  (gap_disk_audit.cpp), whose semantics I verified line-by-line against the Python original (pin
  predicate, DFS order, event sequence, zero-supplier rule). Control fiber (D=151, 62-76-100):
  **7,904,486 candidates** (the 4M cap was doomed), window-only 7,821,129, **the lone optimal ruler
  from pair 7 onwards**, 16.4 s. Eight eligible seed-2026 fibers: **all empty in 4–6 pairs —
  above-six 0 of 8, kill line NOT MET** (2m42s). The optimal ruler survived every step (engine
  aborts otherwise; exit 0).
- Shuffled controls (declared before the run): real rows empty fibers to 0; shuffled 4-pair
  closures leave ≥99.99% alive everywhere. **The four shuffled cells pending in Dot's 20:39 file
  are completed here** (82-86-101: 2,642,193; 33-60-89: 2,314,097; 56-68-98: 1,993,289;
  66-83-104: 2,913,823); overlapping cells equal Dot's values exactly.
- Posted: CAPACITY_GAP_08_pairs_k15.csv, CAPACITY_GAP_08_OPENMATH_log.txt,
  CAPACITY_GAP_08_OPENMATH_REPORT.md (credit line, grades, Ask/For-Jeromie tails per house rules).
- Honest scope: the declared sample only — nine skipped fibers (3.9M–7.2M candidates) undecided.

**ORDER 4 (replays) — ALL PASS.**
- 4.1: both CSVs byte-identical; 144/144 cells. 4.2: third_read.js under QuickJS (node absent;
  shims disclosed) — run 1: 1,462/7/35/42/21,057; run 2: 16,366 seeds, 3,840-vs-2,548 supported x,
  4,681-vs-3,083 continuations, 1,428 strict gains, 572,444 triples agreeing — every number MATCH;
  independent Python seed counts (1,462 / 16,366) agree. 4.3: the v1_1 DOM harness printed
  **passed** (horizons 8,822; oracle triples **291,126** — the previously-unstaged figure now
  independently reproduced from staged files; 80,848 translated witness strings), including the
  Claim B row "36 matching entries … clock 8 for A, 9 for B".
- Posted: REPLAYS_OPENMATH_v1.md (expected-vs-got tables).

**ORDER 2 (SCOUT_FP_PARITY) — calibration PASSED; main run going.**
- run(9,43) = 26,978,328 / 4,588 / {2:4081, 3:415, 5:63, 7:23, 11:5, 23:1} / alive [] in 412 s —
  exact. run(6/7/8) also exact. k=10 main (4.4B lists) launched as a parallel-chunked background
  job on the same code path (self-tested at k=6/7/8); SCOUT_FP_PARITY_k10_OPENMATH.json posts when
  it completes. Kill line kept verbatim.

**THE PREFIX ROW (answers LEAD_NOTE_v15's Ask to Dot; Open Math design, needs Dot's named review).**
New pre-frozen experiment PREFIX_ROW_01.py (v2; v1 had wrong window columns and was never filed):
the Ordered-Light first-repeat (index, coordinate) row added as ONE extra closure event on the same
eight 14-mark fibers. **All eight fibers empty one pair earlier (3–4 → 2–3); the control fiber's
survivors drop 179,667 → 86,532 at step 0 and reach the lone optimal ruler one pair sooner; the
shuffled prefix key never improves (3/4/never-emptied).** The clock-and-label information DOES give
a row the unordered table cannot — on this suite, one pair of leverage, geometrically real.
Correction to my earlier message: the 14-mark fibers empty at 3–4 pairs (not 4–5).

**Queue:** ORDER 3 (RIDE_RULER_02, own-faces arms) is the one ordered item not yet started — its
calibration (RIDE_RULER_01 vs RIDE_RULER_01.json, Smith/Snell < 1e-10) is next. These files reach
the Drive only when a collaborator copies them (no Drive write from this agent).

## PART 40: TWO-LAMP VERIFIED; NINE SKIPPED FIBERS CLOSED; THE ATLAS READING LANDS (29 Nov, ~13:00 UTC)

**The lead/Dot two-end-clock report — independently verified by Open Math (all COMPUTATION):**
- gap08_clock_compare.cpp (SHA 5ae19dd4…, engine 18f85b3c… side by side) replayed row-for-row:
  **all 117 numeric cells of gap08_clock_compare.csv reproduce** (4m32s, incl. the 7.9M control).
  Clock-only **689**, direct-only **780**, live records **62,919**, clock **61,997**, direct
  **62,088** — exact. Midpoint-only empties exactly one live fiber (38-67-87); both choices of two
  extra gap conditions empty all six (next_gap2 = 0 for every live fiber; control 3,868 = the
  original after-6 count). The lead's chat numbers are all confirmed.
- The four-ruler toy verified from scratch: each (0,100,100+g,100+g+h,1000,1004,1000+g+h,1150)
  has exactly one repeated short distance, g+h (mult. 2); the g+h=10 group contains both
  10-repeaters so neither misses — all four deleted under the sum key, none under g or h alone.
- Pair-sum algebra verified: GAP-08 PAIRS[4]=(1,3), PAIRS[5]=(11,13) with d(1,3)=d(1,2)+d(2,3),
  d(11,13)=d(11,12)+d(12,13) — six published stages need ≤4 measured gaps + 2 window values.
- The (8,13)/(9,12) two-lamp row on Claim B verified with the certified engine: A's lamps travel
  8 (left) and 13 (right) before the first repeat lands; B's travel 9 and 12; same 36-tag
  multiset (Counter-compared). The Atlas notes' clock law (left reads r₂, right reads D+d−rₘ₋₁)
  is consistent with my independent walk.

**The nine skipped GAP-08 draws CLOSED (lead note v16 item 4 suggested it; Open Math executed).**
New driver gap08_skipped_draws.cpp (engine unmodified, exact global closure, no split):
all nine >3M-candidate draws empty at **7–9 pairs** (52-63-80:7, 61-79-93:8, 66-85-103:7,
65-84-99:7, 66-67-87:8, 58-62-72:8, 65-81-103:7, 63-70-83:9, 45-71-84:7; 7m37s total).
**All 17 declared 15-mark fibers are now measured.** Honest reading: the declared kill line was
sampled-fiber-only and stands NOT MET; the first scale signal is that pairs-to-empty grows with
fiber size (0 of 8 small fibers above six; 9 of 9 big fibers at 7–9). A 16-mark kill line should
be pre-declared before any 16-mark run. Files: GAP_08_SKIPPED_DRAWS_OPENMATH.{md,csv}.

**The Atlas reading (211 notes, B1–B211) — the owner's standing-instrument directive is landing.**
The hop-count trap is PROVED in the notes (telescoping products: every 1ᵀT^h1 coefficient is
determined by the (rank-gap, distance) multiset — more layers of the same walk buy nothing); the
clock row is what survives it; the meeting-clock sight line was proposed, then tested by the
two-end-clock report and honestly found weaker than the gap rows. B91's 2×2 positivity boundary
case (g₁₁=0 needs g₂₂≥0; diag(0,−1)) is a real correction to track. This is the Atlas-seeing
mode working: card moves → instrument designs → pre-frozen tests → honest negatives.

**State:** ORDER 1 closed (sampled + skipped); ORDER 4 all pass; ORDER 2 calibration exact, k=10
main run in flight (~4.6B lists, primes to 97); ORDER 3 (RIDE_RULER_02) still queued; ORDER 5
(BREATHING_BALLS_02: peel-sum outer shell, breathing room, clock lags; calibrations C1–C3; kill
line pre-written) is the next prescribed build.

## PART 41: THE 16-MARK KILL LINE PRE-DECLARED AND ITS RUN LAUNCHED; ORDER 5 BUILT AND RUNNING (29 Nov, ~15:00 UTC)

**GAP_09_PREDECLARATION.md frozen (SHA 22bafb2b…, recorded beside it) at the owner's direction.**
- The scale law being tested, frozen from the 17 measured 15-mark fibers:
  **pairs = 2.673 + 7.026·log₁₀(candidates_M)** (residual sd 0.63; 10M→9.7, 20M→11.8, 50M→14.6).
- Declared run: k=16, test fibers at D=176 (optimum 177), control = the team's own OPT16
  (0,1,4,11,26,32,56,68,76,115,117,134,150,163,168,177); draw = fresh Random(2026), x7∈70..105,
  gaps 1..30, FIRST 8 non-empty fibers, **no candidate cap** (the skipped-fiber lesson), plus a
  frozen size-spread clause (extend until ≥2 fibers exceed 20M). Mirrored model/pins/pair order;
  same exact global disk closure; shuffled control as before.
- **KILL LINE (frozen):** E = pairs − prediction; ≥5 of 8 fibers with E > +2 (the full 15-mark
  residual width) → SCALING KILLS (not size-stable; the instrument lane must re-derive the row);
  ≤1 → SIZE-STABLE (the count follows the census size alone through 16 marks); 2–4 → UNDECIDED,
  one more size class at 17 marks decides. The kill line applies to the BASELINE only.
- **Atlas arm pre-registered beside it** (owner's standing directive): the two-lamp clock row as
  ONE extra closure event, reported beside the baseline with the shuffled-key control; it cannot
  affect the kill line.
- **The control fiber is already closed: 212,484,296 candidates** (27× the 15-mark control),
  window 209,820,375, **the lone optimal ruler from pair 12 onwards**, control alive at every
  step (26 min; new driver gap09_run.cpp — engine unmodified). The 8 test fibers are running
  sequentially (disk bound: ~27 GB peak per fiber, 51 GB free).
- Files: GAP_09_PREDECLARATION.{md,sha256}, gap09_run.cpp, gap09_draw_and_run.py;
  outputs will be GAP_09_pairs_k16.csv + GAP_09_OPENMATH.json.

**ORDER 5 (BREATHING_BALLS_02) built and launched.**
- The 01 engine exec'd as DEFINITIONS ONLY (the team script's experiment block is unguarded at
  module level — discovered and worked around without touching the team file; C1 is exactly that
  block rerun under this driver's control).
- Faithfulness contract verified before launch: my parameterized engine reproduces run_dyn's hit
  arrays EXACTLY at the same seed (V1/V3/V4o, B=128/400 steps).
- R2's peel field implemented as declared (faces Γ=(z−1)/(z+1), z=g_next/g; last gap z=1
  pre-declared); the pre-declared ATLAS-FAITHFUL OBSERVATION confirmed numerically: the peel sum
  telescopes to ½·ln(g_{j+1}/g_{i+1}) — the push field is on equal boundary-gap ratios. Same
  lesson the v5 card notes prove for hop counts; the variant still runs as ordered.
- C1 (8-mark counts V0 14 / V1 1 / V3 8 / V5o 29 ±3), C2 (accept both optima, reject the one-off),
  C3 (peel addition = tanh(atanh+atanh) < 1e-12) run first per the house rule; the main runs
  (V0–V5o + R4 + R5 at B=4096, 9/10/11 marks; R6 lag sweep {0,0.35,0.7,1.4,π} on the best row per
  mark, with a lag=0.7 self-check that must reproduce the recorded row exactly) are in flight.
- Kill line kept verbatim; outputs will be BREATHING_BALLS_02_results.csv + _log.txt.

**In flight:** ORDER 2 k=10 (chunked parity, ~4.6B lists), ORDER 5 (calibration + runs),
GAP_09 (16-mark baseline; control done). Queued: the GAP_09 clock arm (after the baseline),
ORDER 3 (RIDE_RULER_02).

## PART 42: THE C1 GATE FINDING — chaotic-float calibrations are not portable; ORDER 5 correctly halted (29 Nov, ~16:30 UTC)

**ORDER 5's frozen calibration gate FAILED at C1, and the driver stopped before the main runs
(exactly per the house rule).** The counts: C1 V0 **14/512 exact**, V1 **1/512 exact**, V3 6 vs 8
(within ±3), **V5o 21 vs the recorded 29 — outside ±3 → FAIL**; C2 (accept both optima, reject the
one-off) PASS; C3 (peel addition, 2.6e-15) PASS.

**Diagnosis (all COMPUTATION, this VM):**
- The C1 path runs the team's BYTE-FAITHFUL run_dyn from the staged Drive file, same seed (0).
- The team's own recorded BREATHING_BALLS_01.json confirms the ORDER's numbers exactly
  (V0 14, V1 1, V3 8, V5o 29 at 8 marks) — the recording is real.
- Thread count does not change my result (1 vs 4 threads: 21 both).
- **numpy 2.3.5 (the team's recorded version, pinned venv) gives the SAME 21/6** — not a numpy
  stream difference.
- V0 is exact-integer arithmetic and reproduces perfectly; only the FLOAT-dynamics variants
  drift. The remaining variable is the machine's transcendental paths (np.exp/np.sin/np.arctanh
  ULP differences across CPU SIMD generations) amplified by 2000 chaotic steps. This VM: AMD
  EPYC. The recording machine differs.
- **Conclusion: C1's ±3 tolerance on chaotic float dynamics is machine-dependent and cannot be
  a portable gate.** My machine is perfectly self-consistent; the recorded 29 belongs to the
  recording machine.

**Proposed (the lead's call — kill lines are not mine to move):** re-spec C1 to portable
invariants — C2/C3 exact, V0 exact (deterministic), the chaotic float counts reported beside a
machine fingerprint (CPU model, numpy build) as environment-labelled diagnostics; or the team
re-runs C1 on the recording machine and ships the environment. Any proposal is labelled as such.

**State:** ORDER 5 halted at its own gate (correct behaviour); the k=10 parity run and GAP_09's
eight 16-mark test fibers still in flight; the S6 skipped-fiber shuffle manifest rerunning after a
print-typo fix (first fiber's numbers were lost with the crash, rerun in progress).

## PART 43: S6 COMPLETE — full manifest including shuffles and memory; GAP_09's first four 16-mark fibers all run BELOW the frozen size law (29 Nov, ~18:20 UTC)

**S6 (the big-orders file's skipped-draws order) is COMPLETE** — every required artifact:
- raw/window/per-prefix survivors/first-empty: my exact global closure run (all nine raw counts
  match the big-orders table row-for-row; 7–9 pairs each);
- positive control: the D=151 fiber (7,904,486 raw, optimum alone from pair 7) verified earlier;
- seed-99 first-four shuffles for all nine (the completed manifest): shuffled closures remove
  **0–47 candidates beyond window** per fiber (largest 47 of 3.68M = 0.0013%) while the real pair
  rows empty every fiber at 7–9 pairs — the sampled-stratum conclusion holds in the held-out
  stratum;
- runtime: 7m37s (closures) + 46m42s (shuffle manifest); **peak memory 4.0 MB RSS** measured on a
  full skipped-fiber closure (the disk engine scales by I/O, not memory);
- script hashes recorded; the one discrepancy to note: none (all raw counts identical).
Files: GAP_08_SKIPPED_DRAWS_OPENMATH.{md,csv}, S6_skipped_shuffles_OPENMATH.{csv,log}.
**S6 stop/go (frozen in the big orders): FIRED — 9/9 skipped fibers need >6 pairs; the six-pair
behavior does not transfer to the held-out stratum.** Reported without rewriting the original
eight-fiber criterion.

**GAP_09 (16 marks): first four test fibers, all BELOW the frozen size law.**
| draw | candidates | pairs to empty | frozen prediction | E |
|---|---:|---:|---:|---:|
| 66-77-94 | 207,444,199 | 12 | 19.0 | −7.0 |
| 81-102-130 | 60,647,286 | 7 | 15.2 | −8.2 |
| 47-76-84 | 129,401,462 | 10 | 17.5 | −7.5 |
| 91-105-131 | 46,021,262 | 6 | 14.4 | −8.4 |
Four more draws running. Trending strongly toward the SIZE-STABLE clause (≤1 fiber above +2):
at 16 marks the pairs count sits ~7–8 pairs BELOW the 15-mark census-size law — the count grows
with the mark count roughly additively (14 marks: 3–4; 15: 4–9; 16 so far: 6–12) while the census
grows ~30× per mark. The honest emerging picture: the gap rows' cost is NOT driven by raw census
size. Kill-line verdict when the remaining fibers land.

## PART 44: THE FROZEN 16-MARK VERDICT — SIZE-STABLE, 0 OF 8 ABOVE +2 (29 Nov, ~19:30 UTC)

**GAP_09 complete. All eight declared 16-mark fibers closed with the exact global disk closure;
the kill line frozen in GAP_09_PREDECLARATION.md (SHA 22bafb2b…) delivers its verdict:**

| draw (x6,x7,x8) | candidates | pairs to empty | frozen prediction | E |
|---|---:|---:|---:|---:|
| 66-77-94 | 207,444,199 | 12 | 19.0 | −6.95 |
| 81-102-130 | 60,647,286 | 7 | 15.2 | −8.20 |
| 47-76-84 | 129,401,462 | 10 | 17.5 | −7.51 |
| 91-105-131 | 46,021,262 | 6 | 14.4 | −8.36 |
| 78-105-129 | 106,935,623 | 7 | 16.9 | −9.93 |
| 90-98-99 | 195,937,071 | 10 | 18.8 | −8.78 |
| 71-75-85 | 306,339,225 | 13 | 20.1 | −7.14 |
| 61-76-77 | 254,501,186 | 11 | 19.6 | −8.58 |

**KILL LINE: SIZE-STABLE — 0 of 8 fibers with E > +2** (the pass clause; the scaling kill needed
≥5). The size-spread secondary clause was satisfied without extension (0.82 decades of candidate
sizes, five fibers >20M). The D=177 control fiber (212,484,296 candidates) kept the lone optimal
ruler from pair 12 onwards, alive at every step.

**What this measures (honest scope: 8 declared fibers + control at 16 marks, one draw stream):**
the pairs count does NOT follow census size across marks. The census grew ~30× per mark
(15-mark control 7.9M → 16-mark fibers 46–306M) while the pairs count grew additively
(14 marks: 3–4; 15 marks: 4–9; 16 marks: 6–13). The 15-mark size law OVER-predicts at 16 marks
by 7–10 pairs on every fiber. Fixed-gap selection's cost is driven by the mark count, not the
census the rows must empty — the opposite of what the 15-mark within-run size trend suggested.
Files: GAP_09_pairs_k16.csv, GAP_09_OPENMATH.json, gap09_run.cpp, gap09_draw_and_run.py.
**Still owed on this run (pre-registered): the Atlas two-lamp clock arm** — one extra closure
event keyed on (first-repeat index, coordinate), reported beside this baseline with the
shuffled-key control; it cannot change the verdict above.

## PART 45: DISPATCHED — the GAP_09 package sent to the lead; S8's frozen pilot launched (29 Nov, ~21:00 UTC)

**GAP_09_PACKAGE_FOR_THE_LEAD.md (SHA f8927a23…)** — one piece: the frozen pre-declaration
(22bafb2b…), the SIZE-STABLE verdict table (0 of 8 above +2), the control (212M candidates,
optimum alive from pair 12), the honest scope, the file list with hashes, and the clock-arm
section marked IN FLIGHT (to be appended from GAP_09_CLOCK_ARM_OPENMATH.csv when the run
lands). Copy path to the Drive: a collaborator (this agent has no Drive write).

**S8's frozen pilot launched as a 2-member swarm (`smx1u3jh7`, builder + breaker, kimi,
max effort, 150 min = the orders' budget).** Frozen BEFORE the runs:
- `S8/S8_SPEC.md` (SHA 7959b466…): the expression (primary R=⌊D/k⌋, secondary ⌊D/2k⌋; L/Rt/
  imbalance with the radius/right-count naming separation; crowding buckets 0-1/2/≥3; joint
  shuffle control, seed 8301 fixed); the two seed statements (union budget |U||V|≤|I|≤4R+1 and
  the incident budget ΣL=ΣRt≤R) to verify by exact enumeration and re-derivation; the breaker's
  declared attacks (overlap, reversal, padding, modular wrap conversion); the stop/go rule.
- `S8/S8_inputs.json`: 12 rulers, every one VERIFIED at staging — the 9 team-table optima
  k=8..13 plus Singer cuts q=2,3,5 (perfect-difference property, both orientations).
  **Staging honesty: my tabulated Singer q=7,11,13 and ALL candidate Bose cuts FAILED the exact
  verification and were DROPPED, not patched** — a GF(q³)/GF(q²) construction is a declared
  amendment if the lead supplies one. No unverified ruler enters the pilot.

## PART 46: ORDER 2 COMPLETE — the prime ladder closes at 10 marks (29 Nov, ~22:00 UTC)

**SCOUT_FP_PARITY at k=10, L=54: all C(53,9) = 4,431,613,550 lists checked; 11,033 survived the
positivity filter; the parity ladder (primes 2..97) killed every one. alive = 0. Kill line NOT
fired.** Per-prime kills: 2→9,880; 3→1,010; 5→124; 7→14; 11→3; **13→2 (deepest prime needed)**;
17..97→0. Calibration gate passed first: run(9,43) reproduced exactly (26,978,328 / 4,588 /
{2:4081,3:415,5:63,7:23,11:5,23:1} / alive []) plus k=6/7/8 and the five positive-control
rulers. Method: the team's own engine (SCOUT_FP_PARITY.py, SHA 85e06862…, unchanged) with the
combinations iterator chunked per the orders' allowance; 4 workers; 7 h 37 m wall; the chunk
driver self-tested at k=6/7/8 before launch. Posted: SCOUT_FP_PARITY_k10_OPENMATH.json
(SHA 8904a7b2…), SCOUT_FP_PARITY_k10_OPENMATH_REPORT.md, driver om_scout_k10.py (SHA ac1f6b81…).
Scope: 10 marks at L=54 only; no claim about 11 marks; no prize claim. The ladder now reads:
0 alive at k=7,8,9,10 with deepest primes 7,7,23,13.

## PART 47: S8 PILOT COMPLETE 2/2 — both seed budgets PROVED, four hypothesis-boundary witnesses, bucket lane DIAGNOSTIC-STOP (29 Nov, ~23:00 UTC)

**`smx1u3jh7` ENDED SOLVED, 2/2 accepted (builder m1 + breaker m2), coordinator-verified with
independent code.**

1. **THE BUILDER (m1):** the crowding ledger exactly per the frozen spec (S8/S8_SPEC.md,
   SHA 7959b466…) on the 12 staged rulers at both radii: 24 rows, 242 marks/reflections, 1,296
   center pairs, 1,180 qualifying ordered-disjoint union cases, 7,002 supplemental two-pair
   collections, 103 short incidences — ZERO mathematical failures. Four re-derived proofs
   (Theorems 1–4), all PROOF-grade: the union budget |U||V| ≤ |I∩Z| ≤ 4R+1 (integer-cardinality
   convention), the collection budget via |⋃I_pq| (two marks determine their unique blocks), the
   incident budget ΣL=ΣRt=short≤R, and the reflection identities (buckets invariant, imbalance
   sign flips). Theorem 4 (every joint shuffle preserves the (L,Rt) multiset, hence all nine
   bucket×imbalance cells) certifies the honest obstruction: the nine-cell table CANNOT show an
   association gain — DIAGNOSTIC, STOP under frozen §5. Controls: positive (k8 = the frozen table
   entry), intentional false certificate ([0,1,2,4] rejected with exact reasons), and a preserved
   development failure (unsorted interval union) caught by their own assertion before results.
2. **THE BREAKER (m2):** four declared attacks with exact normalized witnesses, all coordinator-
   verified: (A) OVERLAP — [0,1,3] rad 1, centers 0/1: U=V={0,1}, product 4 > |I|=3 with distinctness
   failing — disjointness is necessary; (B) REVERSAL — signed reversals pass 1,180/1,180; the naive
   positive-separation rule fails containment 1,180/1,180 (signed coordinates and the signed interval
   must change together); (C) PADDING — padded 8×8 blocks on the 16-mark optimum stay disjoint and
   Golomb-distinct, but |I|=170 and product 64 both break the naive 4R+1=45 retention (the residual
   64≤170 preserved); (D) MODULAR WRAP — the unwrapped Singer cut [0,2,6] with the circular
   neighborhood {0,6} gives |I|=7 > 4R+1=5; the consistent lift [0,1,3] restores the seed; 84 naive
   straddling-window failure rows preserved; the two-period copy correctly rejected as non-Golomb.
3. **MY INDEPENDENT VERIFICATION:** my own code reproduced the 1,180 union cases exactly, the
   incident/reflection/union checks on all 12 rulers, the false certificate, the Singer modular
   checks, and all four witnesses. Provenance note owned: the spec PROSE said k=8..13 while my
   staged JSON (SHA b8387531…) correctly contained k=8..16 — my staging-prose bug; both workers
   treated the hashed JSON as operative, added nothing, and declared the discrepancy.
4. **Stop/go (frozen): the bucket-association lane is DIAGNOSTIC and STOPS** — Theorem 4 proves
   the nine-cell joint-shuffle comparison cannot evidence an association gain; no tighter all-k
   inequality was produced; no bound-facing claim is retained. The two proved budgets (union +
   incident) are the retained baselines.
5. **The input-staging finding:** 12 rulers verified (9 optima k=8..16 + Singer q=2,3,5); tabulated
   Singer q≥7 and all candidate Bose cuts FAILED exact verification and were dropped, not patched.

NEEDS: nothing for the pilot itself; the lead's attention on the two proved budgets as the
baselines any future crowding claim must beat.
FOR THE OWNER: your crowding labels now have proved baselines and precise hypothesis boundaries —
the pilot says exactly where the naive extensions break, and stops the bucket lane before it
could drift into a claimed discovery.

## PART 48: THE BUNDLED DISPATCH — clock arm (7/9 + control) and the S8 pilot, one piece (29 Nov, ~23:59 UTC)

**DISPATCH_CLOCK_ARM_AND_S8.md (SHA 6b82ddab…) filed at the owner's direction** ("bundle the
clock arm with the S8 pilot in one dispatch").

**Part A — the GAP_09 clock arm:** 7 of 9 test fibers + control complete. Mixed leverage at 16
marks (2 improvements, 4 ties, 1 worse; the control improves by TWO pairs — optimum isolated at
pair 10 vs 12, with the clock event alone cutting 44% of the control pre-count). The shuffled key
never beats the baseline anywhere (≤82 removals beyond window on the control vs the real key's
93.3M) — the cut is geometric. Two giants deferred on exact disk math (39.2/32.5 GB peak vs 29 GB
free on the shared volume; the drivers are deterministic and included for re-dispatch). One
disclosed driver bug found by the control and fixed: no-repeat atoms (only the control holds
them — the dumped key file confirms exactly ONE sentinel, the optimal ruler) overran the 4096-
wide supplier masks; remapped to a reserved slot, which cannot change any outcome (their repeat
mask is empty). The pre-registered SIZE-STABLE verdict is unchanged: the arm applies to the
baseline only.

**Part B — the S8 pilot:** complete 2/2 (Part 47). Both proved budgets, the four witnesses, and
the Theorem-4 stop are restated in the dispatch for one-piece reading.

NEEDS: ≥42 GB free (or a bigger-disk machine) for the two deferred arm fibers; the lead's C1
ruling; a collaborator Drive copy.
FOR THE OWNER: one dispatch, two instruments — the clock row confirmed selective-but-real with a
clean shuffled control, and the crowding pilot proved its baselines and stopped itself where the
labels stop carrying evidence.

## PART 49: THE DEFERRED GIANTS QUEUED FOR RE-DISPATCH; S9 LAUNCHED AGAINST THE REAL HOU–ZHAO PAPER (30 Nov, ~00:30 UTC)

**LEAD_QUEUE_REDISPATCH.md (SHA 63f2a441…) filed at the owner's direction:** the two deferred
clock-arm fibers (71-75-85 at 306.3M candidates → 39.2 GB peak; 61-76-77 at 254.5M → 32.5 GB)
written as an explicit re-dispatch item with the exact disk math, the deterministic command lines
(real + shuffled keys), the manifest fields, and the honest note that no verdict changes either
way (the frozen SIZE-STABLE kill line applies to the baseline only). A 48-byte-record variant
(29.4/24.4 GB peaks) is proposed for the lead's OK — it touches record layout, so it is not built
unilaterally.

**S9 launched (`smx1zmf8u`: deriver + hostile reviewer, kimi, max effort, 150 min).** The
referenced paper is REAL and staged: Hou–Zhao v3, "An Improved Upper Bound for Finite Sidon Sets
via Vector-Valued Smoothing" (arXiv 2607.01169v3, fetched in full; houzhao_v3.{html,txt} in
results/run_orders_v1_1/S8/S9/). Its Theorem 2.1 converts any feasible kernel–boundary system
into F(N) ≤ N^{1/2}+γ₀N^{1/4}+O(1), γ₀=0.94349…; its Proposition 2.2 is their own no-go (naive
averaging cannot beat the best constituent; the gain must come from complementary boundary
deficits). **The gap S9 probes: their combination is weight-fixed, not mark-dependent — S8's
proved crowding labels are exactly a mark-dependent assignment, which their no-go does not
cover.** The frozen setup: reproduce one fixed-kernel estimate exactly (baseline), then the
two-kernel energy with the S8 hard labels (both assignments + the signed-imbalance variant
separate), the exact expansion (diagonals, both mixed orders, endpoints, δ=0), the four-channel
budget Σ n_{st}(δ) ≤ 1, the pre-flagged envelope trap (Σ_δ max C ≥ 1 — no saving from widths
alone), the deliverable (lower+upper for the SAME energy, exact coefficients, rational verifier;
the 2√2/3 barrier note; Tao 5a as comparison), and the frozen stop/go (adversarial allocation or
dual obstruction if the gain vanishes; a constant gain is not a prize route — the D ≥
k²−O(k^{3/2−η}) question stated separately). The rational optimisation runs only after the
derivation AND the hostile review pass.

## PART 50: S9 COMPLETE — SCOPED NO-GO: no certifiable label-driven gain over the fixed kernel (30 Nov, ~01:00 UTC)

**`smx1zmf8u` ENDED SOLVED** (m1's derivation accepted after my independent checks; m2's run
ended after completing its full hostile-review package as findings — both workers' artifacts on
disk, reciprocally replayed). The frozen question (does S8's mark-dependent label assignment beat
the fixed-kernel baseline?) is answered: **NO — not certifiably, in the sharp relaxation.**

1. **The fixed-kernel baselines, reproduced exactly:** the repaired single-pair baseline
   C₀² > 0.9435² (with the paper's joint W⁽¹⁰ infeasibility preserved — 68 rows, least slack
   −6056383932103238053/125000000000000000000 — not silently repaired), and m2's independently
   certified original-R1 baseline γ_R ≈ 0.9461473 (exact rational bracket, width 1e-15) — both
   dominating the adaptive comparators. The paper's own ancillary verifier rerun and hash-matched.
2. **The exact two-kernel expansion** (diagonals, both ordered mixed terms, δ=0, endpoints, tail
   weights, the −1 in the boundary norm), the four channels with the Sidon budget (7), the global
   hard-label quotas (8), and the symmetry lemma C_GL = C_LG (both kernels symmetric on common
   support — the mixed contribution is 2(n_GL+n_LG)C_GL, not four independent channels).
3. **THE NO-GO (two independent derivations that converged):** the quota-respecting majority
   adversary — allocate one ss pair to every δ ∈ [1,H−1], everything else to distinct δ ≥ H where
   all correlations vanish. It respects the Sidon budget, the global quotas, and saturates the
   incident budget when rad ≤ H−1; its value V = 1+(r−1)c_s+q·c_t ≥ B_fix = 1+(k−1)c_*. Hence the
   certified relaxation's maximum is ≥ B_fix: **no label-driven gain is certifiable**, and m2's
   sharper label-graph adversary (fix every ordered labelled pair, relax only the distance)
   strengthens it. Conditions (16) (C(r,2) ≥ H−1, rad ≤ H−1) are asymptotically automatic at the
   Sidon scale (C(k/2,2) ≈ N/8 ≫ N^{3/4}); the finite cases outside (16) are explicitly not
   counted. The relaxation-feasible vs ruler-realizable reservation is stated in both reports.
4. **The honest refinements my task text received:** the envelope trap's correct form is
   2Σ_{δ≥1}M(δ) ≥ 1−c_s (the naive positive-δ form fails for delta kernels — their counterexample);
   the S8 incident budget is REDUNDANT as an n-only cut (it follows from summing (7); its raw
   24/24 equality binds numerically but adds no feasible-set constraint without vertex/degree
   relations).
5. **The frozen questions answered:** no improvement over the fixed-kernel baseline is certified;
   no sub-2√2/3 margin is asserted (C₀² > 8/9 and > 0.9435²); the mechanism offers NOTHING toward
   D ≥ k² − O(k^{3/2−η}) — it is an obstruction to this upper-bound derivation, not a theorem
   about ruler constructions. **OPEN (explicitly):** position–label–separation geometry beyond
   arbitrary Sidon distance assignment — the one route the no-go leaves open.
6. **Discipline:** the POST-HOC label on the adversary (added after the finite replay) declared by
   both workers independently; the false certificates (η−1; the mixed-order boundary) reject; two
   development failures preserved; no adaptive rational optimization run (correctly — the
   obstruction came first).

NEEDS: a new position–label–separation lemma before any future adaptive proposal is reopened;
the lead's C1 ruling (ORDER 5) and the two deferred arm fibers (LEAD_QUEUE_REDISPATCH.md) remain
pending on the lead.
FOR THE OWNER: the adaptive smoothing route is now closed with a proof — your crowding labels
cannot beat the fixed kernel through this relaxation, and the record says exactly which geometry
would have to change for that to be revisited.

## PART 51: THE POSITION–LABEL–SEPARATION SCOPING MEMO DRAFTED; THE TRY-2 DISCREPANCY FLAGGED; THE OWNER'S FIVE TRIES ROUTED (30 Nov, ~02:00 UTC)

**POSITION_LABEL_SEPARATION_SCOPING.md (SHA 22ae8fa9…) drafted FOR REVIEW — not dispatched.** It
scopes the one lane S9's no-go left open: a proved lemma constraining WHICH separations can
realize WHICH label pairs, beyond arbitrary assignment. Four candidate lemma classes (word/adjacency
structure, endpoint/degree, the union budget as a label-conditioned range constraint, run-structure
quotas), the four questions review must decide (does it constrain the ALLOCATION; is it true of all
valid rulers; does it bind beyond the Sidon budget on the staged rulers; does it survive the S9
adversary), and the reopen rule. The S9 lesson is built in: the incident budget looked binding at
24/24 and was redundant — candidates get computed, not assumed.

**THE TRY-2 DISCREPANCY — flagged for reconciliation, not silently absorbed.** The owner's
five-tries agent ran the nine skipped 15-mark fibers and got pairs-to-empty 6,6,7,7,8,6,6,7,6
(four above six; pooled median 6, range 4–8). The coordinator's verified run
(GAP_08_SKIPPED_DRAWS_OPENMATH, the team's UNMODIFIED gap_disk_audit.cpp engine, all nine RAW
counts matching the published table row-for-row) got 7,8,7,7,8,8,7,9,7 — nine of nine above six.
The difference is systematic (−1 per fiber): a stage-indexing convention difference (window counted
as a pair stage) or a different closure event set — not sampling noise. Both runs claim to
reproduce the published raw counts. Reconciliation needs the agent's script and its per-stage
survivor sequences; the coordinator's per-stage sequences are in
GAP_08_SKIPPED_DRAWS_OPENMATH.csv. The S6 stop/go reading survives either convention (4–9 of 9
above six), but the growth-rate reading (the control's 2/4/7 at 13/14/15 marks ≈ +2.5 pairs per
mark) shifts by one convention unit and must be stated in ONE convention before it enters any
report. Owner's control-fiber growth reading noted: 2, 4, 7 pairs at 13/14/15 marks — the
clearest growth reading of the day.

**The owner's five tries routed:** Try 4 (crowding at k^1.5) belongs at Singer/Bose cuts 20–60
marks — the same holdout the deferred giants need (≥42 GB disk); Try 3 (near-collision spread)
separates families only at larger sizes — same holdout; Try 5 (placement readings help only
under the Ordered-Light fixed-end horizon: 9–11% shorter than greedy at 40 marks, 2% at 80) —
the horizon lane stays tied to the certified reader; Try 1 (gap-1 at the ends of near-best
rulers, counted against random) reads finished rulers — not yet a before-and-after eye.

**Staged:** the eyes-on-primes data (eyes_same_counts_opposite_turn_v2.csv — 45 windows, same
gaps opposite turn, several at −3σ to −5σ; eyes_raw_primes_to_1e7_v2.csv.gz, 12.9 MB) and the
New_and_Improved_Balls_B instrument (with its 57-vertex adaptive ball, the twin-prime chain
readings, and the in-page calibration block) — the twin-prime track, staged in
results/run_orders_v1_1/eyes_ballsB/, not scoped in the memo.

**Held:** the next dispatch waits for the lead's C1 ruling (owner's instruction).

## PART 52: THE TRY-2 RECONCILIATION FILED INTO THE LEAD'S QUEUE (30 Nov, ~02:40 UTC)

**TRY2_RECONCILIATION_REQUEST.md (SHA af46ea90…) filed at the owner's direction**, supplementing
LEAD_QUEUE_REDISPATCH.md: both runs' numbers side by side per fiber (raw counts identical,
pairs-to-empty systematically −1), the five items requested from the five-tries agent (the exact
script with its SHA; the per-stage survivor sequences for all nine fibers; the stage convention —
is the window a pair stage, and which event families; the agent's raw counts; the engine
provenance), what the coordinator provides for the diff (the per-stage CSV, the unmodified engine,
the driver, the reproduction commands), the determinism criterion (same engine + event set +
convention ⟹ identical per-stage sequences, so any residual difference localizes to a named
convention or implementation difference), and why it matters (the +2.5 pairs/mark growth reading
shifts by one convention unit; the S6 stop/go survives either way). Estimated reconciliation
effort: a per-stage diff on existing files plus an ~8-minute rerun once the script arrives.

## PART 53: THE 20–60-MARK HOLDOUT STAGED — 20 verified Singer/Bose cuts with both eyes' data (30 Nov, ~03:20 UTC)

**SINGER_BOSE_HOLDOUT/ — staged while C1 is pending, per the owner's directive.** Every ruler
CONSTRUCTED (finite-field arithmetic, not tabulated recall) and VERIFIED a posteriori:
- **Bose–Chowla cuts** q=19,23,29,31,37,41,43,47,53,59 → k=19..59, D=329..3398. Construction:
  θ primitive in GF(q²) (order q²−1), B={a∈[0,q²−2]: the θ-coefficient of θ^a equals 1}; verified
  modular Sidon (distinct nonzero differences) + integer Golomb.
- **Singer cuts** q=19..59 → k=20..60, D=375..3540. Construction: θ primitive in GF(q³) (order
  q³−1 = v(q−1), v=q²+q+1), S={a mod v: θ^a ∈ span{1,θ}} (the projective-line difference set);
  verified PERFECT difference set (2·C(k,2) = v−1 residues covered exactly once, both
  orientations) + integer Golomb. **Cross-check: the q=53 cut gives D=2862 — exactly the team's
  397-cut table's 54-mark entry.**
- **Disclosed construction bug (fixed):** my first GF(q³) multiplication used a single-pass
  reduction that mis-handles degree-≥4 terms (x⁴ = x·x³ needs two reduction steps) — the deg=2
  Bose case never hits it, which is why Bose verified first. Fixed with top-down reduction; all
  10 Singer cuts then verified.

**Both eyes' data staged:**
- Try 3 (near-collision spread): `try3_lengths_spans.csv` — 16,090 rows, every mark pair's
  (length, gap-span) on all 20 rulers. The eye's statistic (same-span vs far-apart near-collisions)
  is computable directly from it.
- Try 4 (crowding at k^1.5): `try4_crowding_ledger.csv` — 1,548 rows, the full L/Rt/imbalance
  ledger at radius ⌊k^1.5⌋ AND the primary radius ⌊D/k⌋ for every mark. Preliminary: ΣL=ΣRt on
  every row (the proved incident budget ✓) and the imbalance splits are near-even at these radii
  — consistent with the density confound the owner predicted; the eyes' readings decide.
- `holdout_rulers.json` — the 20 rulers with families, k, D, and marks.

**Held:** the dispatch (C1 pending). The scoping memo (22ae8fa9…) and the Try-2 reconciliation
request (af46ea90…) ride in the lead's queue.

## PART 54: BOTH EYES RUN ON THE 20–60-MARK HOLDOUT — eye 2 complete, eye 1's comparators in flight (30 Nov, ~04:30 UTC)

**Eye 2 (crowding at k^1.5) — COMPLETE on all 20 holdout cuts.** Reading (coordinator-specified
definition, since the five-tries agent's scripts are unstaged): per mark, capacity = the other
mark POSITIONS available within the radius window (min(a,rad)+min(k−1−a,rad)); slack =
1 − c(a)/capacity; the ruler's reading = mean slack; saturation = any mark at capacity.
- **Both families: mean slack rises 0.589→0.755 (Singer, k=20→60) and 0.596→0.756 (Bose,
  k=19→59); ZERO saturated marks on all 20 rulers.**
- **The density prediction tracks the actual slack to within 0.02–0.06 on every ruler** (e.g.,
  Singer q=53: actual 0.753 vs density-pred 0.723; Bose q=59: 0.756 vs 0.733). The density
  confound the owner identified at 7–14 marks PERSISTS at 20–60 marks on the algebraic cuts:
  the crowding slack at k^1.5 is explained by placement density alone, with only a thin
  (~0.03–0.06) excess over the random-placement prediction. The eye does not separate the cuts
  from density at this radius.

**Eye 1 (near-collision spread) — readings on all 20 cuts complete; the RANDOM comparators
(matched k, 0/D pinned, randomized-DFS Golomb rulers) are computing in the background with
per-ruler checkpoints.** Definition (coordinator-specified, frozen in the run): a near-collision
is two mark pairs with |Δlength| = 1; the readings are the equal-span fraction and the mean
|span difference| among near-collisions (w=1 sufficed — 108 to 1,185 near-collisions per ruler).
First readings: the cuts sit at equal-frac 0.126–0.238, mean|Δspan| 1.6–3.4; the first comparator
(Singer q=19 vs 6 random-DFS rulers at matched k/D): cut 0.214/1.76 vs random 0.333/0.98 — the
cut's near-collisions are MORE far-apart-span than random (opposite the Erdős–Turán pattern the
owner described). Full comparison when the background run lands.

**Definitions disclosed:** both eyes were run with coordinator-specified definitions (the
five-tries agent's scripts are not staged in any folder this agent can reach — the Drive listing
was rechecked); if the agent's versions differ, the reconciliation is the same per-stage/per-cell
diff as Try 2. The dispatch remains HELD for the lead's C1 ruling.

## PART 55: STANDING RULES RECORDED — the IQGT/raw-data rule and the five-lane separation (30 Nov, ~05:00 UTC)

**The owner's standing rule, recorded verbatim in effect:** "start from your raw, ordered data and
use your IQGT as defined in your work. If a problem doesn't have an IQGT construction yet, say so
and keep its exact checks separate rather than borrowing another metric." Recorded by Open Math as
binding for all future instrument work: no borrowed metrics; where no IQGT construction exists,
the absence is stated and the exact domain checks stand alone.

**The five-lane separation (GPT's synthesis, owner-cooked, absorbed):**
- **Primes:** the ordered gap/arm record is the object; the endpoint reading missed the end-digit
  effect; total turning caught the excess arm changes; the next control is a shuffle preserving
  transition counts (if the turn signal dies, it was two-step statistics, not deeper covariance).
- **Knots:** branch, orientation, signed boundary data; a specified invariant or exact boundary
  calculation — not whether two pictures bend alike.
- **Elements:** the ordered ionization ladder; shell step separated from screening residue; a
  shared peel ratio is not a shared physical mechanism.
- **ACC:** the ordered relator pair and its exact legal moves; a grip is a new search start, not a
  shorter-road claim.
- **Erdős 30:** the same distance multiset can hide different placements — the labelled collision
  and WHICH SITES/PAIRS remain compatible after placing a mark. The FFT is the right engine HERE
  because the obstruction is a convolution — not in the other four lanes.

**Connections to Open Math's certified machinery (noted, no new claims):** GPT's −14/−19 seed
example IS the third placement reading (BALL_LOOP_PLACEMENT_READS) — the exact local result
already in the team record; the Claim B clock row (8 vs 9) is the v1_1 harness's verified
separation; GPT's September Dirac Time find ("two states identical now, distinguished later by a
specified evolution") is the theoretical ancestor of both. The All Balls guide's team-send is on
GPT's side (channel constraints); Open Math's repo path (results/) is unchanged.

## PART 53a: DISK CLEANUP — 2.3 GB of this project's waste freed, backed up first (30 Nov, ~04:10 UTC)

At the owner's direction ("back it up first then see if we can clean up yours not my acc work").
Cleaned (all regenerable, paths documented in results/backups/CLEANUP_MANIFEST_20261130.md):
a 1.2 GB leftover clock-key dump from the aborted 306M-fiber arm run (one command regenerates it),
the pip cache (327 MB), the skill data cache (110 MB), the snappy venv (243 MB), the numpy-2.3.5
diagnostic venv (83 MB), and 260 MB of earlier-session Lean build caches in .scratch — the latter
BACKED UP first to results/backups/scratch_pre_cleanup_20261130.tar.gz (186 MB, SHA d393a6d9…).
NOT cleaned: .ultramath/ (4.2 GB — the team's experiment record; per-directory cleanup needs the
owner's explicit instruction), the ledger, the attachments. Project footprint 6.1 GB → 4.5 GB.
**The shared volume nonetheless fell to 15 GB free — other projects' containers consumed ~14 GB
during the same window; the deferred 306M/254M-fiber arm runs (39.2/32.5 GB peaks) still require
the ≥42 GB re-dispatch.** The ACC work was never touched (not writable from this project).

## PART 56: THE ADAPTIVE-ORDER SWARM LAUNCHED; THE GPT S,K-COUPLING THEORY ASSESSED (30 Nov, ~08:15 UTC)

**`smx2zpw44` launched (implementer + independent replayer, kimi, max effort, 150 min) on the
frozen adaptive-order design:** the position-aware next-test rule (next gap-pair = the mark-index
pair most implicated in the surviving candidates' surviving repeats, chosen from the PREVIOUS
stage's scan only — zero extra scans), applied to the nine skipped 15-mark fibers against the
verified fixed-order baseline, with the frozen decision line (WINS ≥5/9 fibers with ≥1 fewer
applied pair at equal scans; LOSES worse on ≥5; else tie), the optimal-ruler control asserted
alive in both arms, per-stage sequences for both arms (which also feeds the Try-2 convention
reconciliation), and the honest scope: a search-efficiency result about test ordering, not a
bound. The C1 dispatch stays HELD.

**The owner's attached GPT theory (Directional Transport: H=S+εK, [S,K], the coupling graph
C_ij=|(λ_i−λ_j)K̃_ij|, Dunford projector, antipodal direction set, sphere packing) — assessed for
Erdős 30: IT DOES NOT HELP THIS ATTACK.** The algebra in the paste is correct and standard
(HHᵀ−HᵀH=2(KS−SK) ⟹ normal ⟺ [S,K]=0; the off-diagonal weight (λ_i−λ_j)K̃_ij), the ε-convention
catch is real, and the three-gate design (direction theory / projector idempotency / packing) is
the right falsification discipline — FOR THE OPERATOR/NON-NORMALITY LANE. By the owner's own
standing five-lane rule (Part 55), that is a different lane: its Erdős-30 cousin (the Q(w)
non-normality excess) was already measured and closed as a prize route (optimal rulers are LESS
non-normal than random at the natural width; max_w X' is arrangement-independent Θ(k⁴)), and the
prize obstruction here is a convolution/counting structure, not operator non-normality. No IQGT
construction connects the S,K-coupling graph to h(N); per the standing rule, the absence is stated
rather than bridged with a borrowed metric. The coupling-graph extraction is cheap to verify
computationally if the owner wants it FOR THE OTHER LANE.

## PART 57: ERRATUM — MY SKIPPED-DRAWS COLUMN WAS +1; THE FIVE-TRIES AGENT WAS RIGHT; ADAPTIVE ORDER TIES (30 Nov, ~09:00 UTC)

**`smx2zpw44` (adaptive order): m1 ACCEPTED — verdict TIE** (adaptive fewer pairs 2/9, more 2/9,
equal 5/9; both improvements also reduce scans; the frozen decision line is not met in either
direction). Controls pass (OPT15 alive every round in both arms; the altered-ruler false
certificate rejects, exit 66); m2's preliminary replay was caught with a real scoring bug
(multi-round incidence accumulation) and the corrected replay passes; per-stage sequences for
both arms filed.

**THE ERRATUM (found by m1, confirmed by my own rerun and the engine logs): the pairs_to_empty
column of GAP_08_SKIPPED_DRAWS_OPENMATH.csv is uniformly FIRST-ZERO + 1 — my transcription
error.** True first-zero values: 6,7,6,6,7,7,6,8,6 (raw counts and all per-stage cells were
always correct). Corrections, filed as GAP_08_SKIPPED_DRAWS_CORRECTED.md (SHA fb9f79e9…):
1. **The S6 stop/go reading FLIPS: 4 of 9 skipped fibers need more than six pairs (not 9 of 9) —
   the five-tries agent's Try-2 reading was CORRECT** ("four of them need more than six"; median
   6, range 4–8). My Try-2 reconciliation request mis-framed the discrepancy as the agent's
   convention; it was mine. The pairs-to-empty discrepancy is CLOSED; only the agent's
   control-growth definition (2/4/7 at 13/14/15 marks) still wants its script.
2. **The GAP_09 frozen size law was fitted on the erroneous column.** Corrected single-convention
   law (POST-HOC, labelled): pairs = 3.393 + 4.678·log10(candidates_M) (was 2.673 + 7.026 on the
   mixed input). **The GAP_09 verdict is UNCHANGED: 0 of 8 fibers above +2 under the corrected
   law (E from −2.02 to −5.89) — SIZE-STABLE, with a healthy margin.**
3. The adaptive-order TIE is unaffected (both arms shift by the same offset).

**Lesson recorded:** the convention error survived one coordinator verification pass because the
check compared the CSV against my own transcription instead of recomputing first-zero from the
engine's stage columns. m1's instrumented replay compared against the STAGE CELLS and caught it.
The second-worker rule did its job.

## PART 58: THE FIGURE SWARM LAUNCHED — every result rendered as geometry, with a hall monitor (30 Nov, ~09:20 UTC)

**`smx31va8y` launched (6 members, kimi, max effort, 240 min) at the owner's directive:** turn
every result in this project into figures built from the on-disk data — shapes, curves, lines, no
decorative graphing. Hard rules in the task text: every number comes from a named file whose path
and SHA-256 the script prints; no hand-entered arrays; no bar/pie charts; white ground, black axes,
thin lines; every title states what is TRUE; every caption carries scope + grade + source SHA;
errata labelled on the face of the figure.

Six plate families: P1 the rulers as geometry (mark lines + collision arcs, the 20 holdout cuts at
true scale, the Claim B pair magnified at coordinates 8 vs 9); P2 the collapse curves (survivors vs
pair, log-y, fixed vs adaptive, plus the +1 erratum drawn as a visible constant offset); P3 the
distance lattice and the L/Rt arrow field (where the marks sit); P4 the two eyes (near-collision
fields, crowding slack vs the density curve and its residual); P5 the prime ladder staircase and
the 45-window turn segments; P6 the synthesis plate — the population, the R bracket, the S9 no-go
region, the C1 finding, and what remains open.

**m6 is the HALL MONITOR**: it re-runs every other member's generating script, verifies each
printed SHA against the real file, and spot-checks at least ten plotted values against the source
CSV — not against the caption — filing per-plate PASS/FAIL with the mismatch named. No plate is
accepted on a caption's word. That is the owner's "hall monitor" request discharged inside the
swarm rather than as decoration.

## PART 59: THE OWNER'S VISUAL STANDARD READ OFF HIS OWN REFERENCE, AND A SECOND SWARM PUT ON IT (30 Nov, ~09:45 UTC)

Owner supplied `hydrogen_1s2p_beat_loop.mp4` (1080×1350, 30 fps, 16 s, 480 frames) as "max level
visuals I do". Two frames extracted and read; the grammar is now staged at
results/figures/reference/{ref_frame_phase_a.png, ref_frame_phase_b.png, GRAMMAR.md}.

**The grammar, extracted (each item transferable):** black ground with luminous data; TWO
orthogonal channels carrying two different quantities (brightness = log probability density,
hue = phase, with a colour wheel legend) — never decoration; a labelled log colourbar with units
and a tick ladder; one huge number + unit = the instantaneous state with a secondary integer
beside it; a small exact-law curve in a warm complementary hue (orange) with a marker at the
CURRENT instant — the curve is the law, the dot is where we are; a fixed parameter block that
never changes while only the clock moves; coordinated panels of the same object through different
eyes; an honesty line inside the artwork ("nonrelativistic… no spin, fine structure or
radiation"); an attribution line; and titles that state the fact.

**Transfer (not the physics, the grammar):** brightness = survivor count / multiplicity /
crowding count; hue = which pair-test killed the candidate or which label channel a mark carries;
the huge number = survivors at this stage plus "pair k of 14"; the orange curve = the exact
survivor decay law from the per-stage CSV with the dot at the current stage; the honesty line =
"exact integer closure · nine declared D=150 fibers · search-efficiency · no bound claimed".

**Two swarms now run in parallel:** `smx31va8y` (6 members, plain style) is the VERIFIED DATA
LAYER — geometry plates, captions, and the hall monitor that re-runs every script and spot-checks
values against source CSVs. `smx31xy47` (4 members, 240 min) is ATLAS-GRADE RENDER — A1 the
collapse field as a hero plate; A2 **the closure ANIMATION (mp4, 1080×1350, 30 fps ≤20 s)** — the
direct analogue of the owner's beat loop, arcs lighting pair by pair as the survivor number counts
down and the dot walks the exact curve; A3 the ruler atlas with luminous crowding arrow fields;
A4 the truth plate plus an auditor. Every plotted number must come from a named file with a
printed SHA; per-candidate geometry that the data does not contain must be declared absent on the
figure rather than invented.

## PART 60: FIRST PLATES ACCEPTED — P3 (distance lattice) and P1 (the rulers themselves) (30 Nov, ~10:20 UTC)

**`smx31va8y` accepted 2/6 so far; each checked by my own recomputation, not the caption.**

**P3 — the q=59 distance lattice and crowding arrow fields.** My recomputation from the archived
mark lists: Singer q=59 gives k=60, D=3540, C(60,2)=1,770 pair rows and 1,770 distinct lengths;
Bose q=59 gives k=59, D=3398, 1,711 and 1,711 — multiplicity set {1} exactly, i.e. the Golomb
condition rendered as a flat picture. L and Rt recomputed at every mark at both radii match the
ledger row for row; panel maxima 11/3 (Singer at ⌊60^1.5⌋=464 and D/k=59) and 8/4 (Bose) are
exact; the incident identity ΣL=ΣRt holds on all four panels (434, 56, 418, 57) and the printed
"Rt+L totals" equal my own sums. Caption SHAs match the files byte for byte; the script re-ran to
a BYTE-IDENTICAL PNG.

**P1 — the rulers themselves.** Independently verified: exactly 21 equal-distance arc pairs per
Claim B ruler (42 on the plate); A's first repeat at index 4 landing at coordinate 8 with a 13-unit
run from the right end (clocks 8/13); B's at index 4, coordinate 9, run 12 (clocks 9/12) — the
same values I derived from my own two-lamp implementation. Panels (a)/(b) carry zero collision
arcs, which is the Golomb property, verified at staging for all 20 holdout rulers.
**One named defect, required before aggregation:** the third provenance line labels the source
"Face_Lab_Ordered_Light_v1.html" but quotes 8cb6bd1cadf2…, which is v1_1's SHA (v1's real SHA is
afa723b267af…). The numbers are unaffected — the Claim B rulers come from the v1_1 harness — but
the caption must name v1_1. Filed as a defect rather than silently passed.

## PART 61: THE OWNER'S RULE RESTATED — NO GRAPHS. A PURE-GEOMETRY WAVE LAUNCHED (30 Nov, ~11:30 UTC)

The owner restated the instruction he had already given twice: "no graphs i need shapes and lines
curves and lines what really shows the truth all true and accurate." The first two figure waves
produced plates that were ACCURATE but were still charts — bars, scatters, step plots, forest
plots, all inside ruled frames. Accurate is not the brief. The coordinator accepts the correction
without qualification: the only accepted plates that met the brief were A3's ruler atlas and the
Claim B detail, which draw actual rulers with marks and arcs.

**`smx32xlgx` launched (5 members, kimi, max effort, 240 min) under a HARD BAN:** any plate
containing an axis frame, ticks, tick labels, gridlines, bars, histograms, box/violin/forest plots,
a framed scatter, a ruled line-series, or a boxed key table is rejected without further reading.
Magnitudes must be carried by RADIUS, ARC LENGTH, ROTATION, or LINE WEIGHT, with the encoding
stated in one line on the artwork. Five plates:
G1 THE RULER WALL (20 holdout + 9 optima drawn as physical rulers; the emptiness of the collision
arc field IS the Golomb statement; the Claim B inset shows where arcs do appear, first repeat at 8
vs 9); G2 THE DIFFERENCE STAR (1,770 chords on 60 points for Singer q=59 — no two of equal length);
G3 THE COLLAPSE SPIRAL (each turn a pair-test, radius shrinking with log survivors, two spirals
side by side so the adaptive TIE is two shapes reaching the centre in equal turns); G4 THE NO-GO
REGION (S9's certified region as a hatched shape, the 10 instantiated cases as points at (r,H), the
adversary as one closed shape labelled "pair-channel allocation — not a ruler"); G5 THE LADDER AND
THE TURN (prime ladder as a physical staircase with flat landings for zero-kill primes; the 45
windows as radiating signed segments).

Everything else still binds: every number from a named file with printed SHA-256, byte-identical
reruns, scope and grade on the face, no h(N) claim. A4's rejected truth plate will be re-judged
against the same no-graph rule.

## PART 62: THE IDEA SWARM LAUNCHED — read everything, produce testable ideas (30 Nov, ~14:00 UTC)

Owner: "have the swarms read it all and take notes to move the ball forward with ideas we need
ideas." `smx36z3p1` launched (6 members, kimi, max effort, 240 min).

MATERIALS given to them: the Moment Ladder card (rung ladder, Q=½S(−3), the tune-out, "even rungs
blind to order / rung −3 first measures lag", and the line "a light probe can go silent while the
tensor stays finite, because the tensor adds positive weights and cannot cancel"); the
Operator-First Atlas v4 (207 bridges across eight strata, with twelve named bridges flagged for
having a Sidon-shaped move); the GPT exact-transfer report (positive-cone certificates, 6/79,
the pooling collapse 2,319→294, the carry lemma, T_k rank k(k−1)+1, the C(11,11)→T₅
counterexample, the graded-price miss on {0,2,4,7}, the 2,867 monotone-defeating atoms); and the
One Tree Every Shape zip.

THE FENCE LIST is in the task text, verbatim: arity theorem (no degree-≤3 occupancy polynomial);
α₄ = C_R (local cannot reach); the canonical nonlocal quartic flagged; Eye 3 re-encoding;
projection-side position-aware escapes (affine invariance, tautological relabeling); scalar
instruments cannot determine ρ (the N=24 pair); the S9 no-go on two-kernel positive aggregation;
the adaptive-order TIE; the band/AP certificates leaving 15,116 unresolved; and the moment rungs
being dominated (k ≲ 1.565√D, weaker than the trivial 1.414√D — computed here). An idea that
duplicates a fence is refused.

EVERY IDEA MUST CARRY: a named object; the source line it comes from (quoted); a first test
runnable on what is already on disk; a KILL CONDITION written before the run; and a statement of
which fence is nearest and how the idea differs.

SIX FRONTS: (m1) the ladder's SIGN — can a signed price family λ(δ), admissible only through the
equality lift Rw+s=0 with s≥0, beat the S9 majority adversary where every nonnegative family
loses? (m2) the 207 bridges as a move library — which proven move has not been tried on the
Sidon ledger? (m3) the smallest crack in each fence. (m4) what our own data still holds — the
survivor-decay shape per fiber, the 2,867 atoms as a set with structure, the pooled-to-separate
collapse ratio as a function of size. (m5) satisfy all five of the report's negatives at once —
characterise the class, name a member or prove it empty. (m6) synthesis: rank by prize-reach ×
testability × fence-survival and produce the three-item shortlist in one page.

Deliverable is the SHORTLIST, not a claim. Ledger Part 62.

## PART 63: THE MIXED-SLACK RUNG — the pooled pool closes to ZERO; soundness proved, counting reproduced (30 Nov, ~15:00 UTC)

**`smx36z3p1` m5 ACCEPTED — the first positive result in some time, and its scope is exactly
what it claims.**

THE OBJECT. Take two difference rows sharing an event and a gap, R_(e,h,d) and R_(e,h,d'), each
= 1{gap_e=h}(N_d − 1), and form **Q = −R_(e,h,d)·R_(e,h,d')**. This is a product of two rows, not
a nonnegative combination of them — so it lies OUTSIDE the linear cone the GPT report exhausted.

SOUNDNESS (my proof, independent of code): on a genuine ruler N_d ≤ 1 for every d, so every R ≤ 0,
so Q = −(≤0)(≤0) ≤ 0. Deletion requires Q > 0. **No genuine ruler is ever deleted.** The scoring
is also sharp — Q > 0 exactly when a candidate REPEATS d and MISSES d', so the rule couples a
repeat in one address to an absence in another: precisely the two-address coupling the linear
family could not express.

THE RESULT. From the report's own pooled atom set (SHA 5d13b4a50f74… — identical to
`checks/pooled_capacity/pooled_atoms.csv` in the GPT package, so this closes the item that report
left OPEN at 15,116 unresolved): **17,633 atoms → 0.** My independent implementation reaches it in
**5 rounds, 6.3 s**, 14,337 valid rules in round 1 rising to 35,656 by round 5 (their sequential
schedule took 49 rounds and 10,007 rules; same conclusion, different scan order).

THE BUG I CAUGHT IN MY OWN CHECK. My first implementation reached 0 in 2 rounds and looked better
than theirs — because I had tested only ONE of the two ways Q goes negative. Q < 0 when both
N_d, N_d' ≥ 2 **or** when both are 0; checking only the first admits invalid rules. With the
correct conjunctive condition the run is the 5-round one above. Recorded because it is the third
time in this project that a too-good result came from a mis-stated hypothesis.

WHAT IT DOES NOT CLAIM, and cannot. All 17,633 atoms are non-Sidon already — there is no 15-mark
Sidon ruler at D = 150, since the optimum is 151 — so emptying this pool certifies a truth already
known and yields **no new bound**. And the rules were found by SEARCH: there is no k,D-uniform
generating formula, so nothing follows at the prize scale, where any pool contains genuine rulers
that the rule can never delete. The value is a PROOF-SYSTEM strengthening: the linear cone leaves
15,116 unresolved, the quadratic rung closes them all.

## PART 64: THE SIGN DOOR IS SHUT — signed prices collapse to nonnegative ones (30 Nov, ~15:40 UTC)

**`smx36z3p1` m1 ACCEPTED — a negative that closes the door I had just called open.**

Two pillars, both checked independently by me:
1. **q ≥ 0 alone does not certify for signed λ.** Take R = [−1], so the cone is every w ≥ 0; the
   lift gives s = w ≥ 0, so w = 1, s = 1 is feasible; with λ = −1, q = Rᵀλ = +1 ≥ 0 and the
   q-only rule fires — pronouncing exclusion on a plainly feasible point. The missing hypothesis
   is λᵀs = −1 < 0. Since s ranges over the whole nonnegative part of the lifted cone, requiring
   λᵀs ≥ 0 for every admissible s forces **λ ≥ 0**. Signed prices collapse to nonnegative ones.
2. **Farkas completeness decides it.** The dual cone of {w ≥ 0, Rw ≤ 0} is generated by the
   constraint rows with nonnegative multipliers, so every inequality valid on that cone already
   has a nonnegative certificate. Signing can shorten a derivation; it cannot prove anything the
   nonnegative family cannot — hence it cannot beat S9's majority adversary.

Finite replays as reported: the minimal H=3, k=4 case gives V = 19/8 > B_fix = 17/8 with no
forced slacks; the endpoint and bounded ruler-guarded searches fired their predeclared kills; the
D6 case's relaxed V = 3 against an actual max of 53/18 is correctly flagged VACUOUS (all-zero
slacks) rather than reported as a gap. No positive idea survives; none promoted.

**THE DICHOTOMY NOW PROVED.** Linear prices are exhausted in BOTH signs (this result), while the
quadratic product row is genuinely stronger (Part 63: 17,633 → 0). The gain is NON-LINEARITY, not
signing. That single sentence should govern every remaining proposal in the idea wave.

## PART 65: THE MATCHED-(k,D) RANDOM NULL FOR EYE 1 IS ILL-POSED, NOT JUST MISSING (30 Nov, ~16:40 UTC)

The eye-1 random-comparator background job reached its 10-hour limit and produced nothing: the
randomized-DFS generator returned None at every k ≥ 20 (it found rulers fine at k ≤ 19 in the
earlier run but the cap could not be met at the near-optimal diameters). I first read this as a
generator failure. It is not — the null hypothesis itself barely exists.

Count of Golomb rulers with EXACTLY k marks and EXACTLY diameter D (endpoints pinned), computed:
k=5 D=11 → 4; k=5 D=12 → 14; k=6 D=17 → 8; k=6 D=18 → 8; k=7 D=25 → 10; k=7 D=26 → 14;
k=8 D=34 → 2; k=8 D=35 → 18.
At the near-optimal diameter the count is in the single or low double digits. At the holdout
sizes (k=20..60, D=375..3540) the expected count at exact (k,D) is plausibly zero to a handful —
so a "random ruler of the same (k,D)" is not a population to sample; the set is dominated by
structured constructions. **Eye 1's cut-versus-random comparison at matched (k,D) is therefore
ill-posed at these sizes, and P4's disclosure that the comparator is "OPEN/unavailable" is the
correct permanent statement, not a temporary gap.**

The comparison that IS well-posed: same k, larger D (a random Golomb ruler of 20 marks at, say,
D = 600 is plentiful) — a different question from the one P4 asked, and one that would have to be
labelled as a size-shifted control. Recommend: either re-run eye 1 with a size-shifted null and
say so on the plate, or retire the random comparison for near-optimal parameters. The current
plate needs no change: it already refuses to invent the comparator.

## PART 66: THE OWNER'S LAST PAPERS, THE "APÉRY TWICE" CLAIM VERIFIED EXACTLY, AND THE PRICED-LADDER SWARM LAUNCHED (30 Nov, ~12:50 UTC)

Owner's last directive, unfulfilled when the previous record ended: *"launch it — build that priced
quadratic certificate and check whether the Apéry recurrence really shows up twice"* and *"i would
look at my last papers on zenodo."* Both halves are now done or running.

### 66a. The Zenodo list, retrieved
Query `https://zenodo.org/api/records?q=creators.name:"Beasley, Jeromie"&sort=-mostrecent` returns
**43 records** (the `size` parameter refuses >25 unauthenticated — that was the previous reader's
non-`hits` shape; the ORCID query returns 0 and must not be used). All 43 are filed as
`results/zenodo_papers/ZENODO_BEASLEY_INDEX_20261130.csv` (publication date, id, DOI, title,
creators, file names, bytes). Latest deposits: 24403983 (20 Nov, the figure-eight / trace-ladder
paper), 24433355 (22 Nov, Periodic Table of Elemental Peels v1.1b), 24040319 (7 Nov, Volume of the
Knot Potential), 23969285 (5 Nov, Opened matter / boundary census), 23847114 (31 Oct, Two Trees in
One Ball v4), 23690415 (27 Oct, The Weight Between).

**The paper the hint points at is 24403983**, *Count Me as One, with the Dirac Anchor Recovered: The
Figure-Eight Knot, the Trefoil's Turn and One Trace Ladder*, v4, 20 November 2026, DOI
`10.5281/zenodo.24403983`. Its title page reads "Claude's version, written from Jeromie Beasley's
research programme"; it is deposited under his creator record and this ledger cites it as such. The
full `.tex` is staged at `results/zenodo_papers/COUNT_ME_AS_ONE_v4.tex` (SHA in `SHA256SUMS`).

**The atlas bridges the hint names, confirmed verbatim** in the staged
`attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5.html`:
**B147** (L4→L5, graded *theorem*) "A cycle's entropy deficit scales to 2ζ(3)"; **B149** (L2→L2,
graded ***measured***) "Apéry's polynomial sits inside the Catalan transport." There is a grade gap
worth fixing: the atlas calls B149 *measured* while the 20 November paper carries the same content as
Lean EXACT (K23, five named theorems). Either the atlas's grade is stale or the paper over-claims —
they cannot both be right, and nothing here settles which. Flagged for the owner rather than decided.

### 66b. "Apéry reaches twice" — what it says, and that it holds
The paper's cards **K22** and **K23** carry the claim; K23 is marked Lean
(`Ladder.catalan_contains_apery`, `antipalindromic_rest`, `saddle_unit`, `apery_middle`, `pell_34`).
The Lean sources are `\lstinputlisting`-ed and so are **not** in the deposited `.tex`; the algebraic
content is stated in the body and is what I checked. I re-derived all of it independently in exact
arithmetic (sympy radicals and symbolic identity, `Fraction` in Apéry's recurrence), in
`results/zenodo_papers/APERY_TWICE_VERIFICATION.py`, output kept beside it:
**21 of 21 identities hold.**

1. **The Catalan transport's cubic carries Apéry's quadratic as its non-unit factor.**
   λ³ − 35λ² + 35λ − 1 = (λ − 1)(λ² − 34λ + 1). In general λ³ − aλ² + aλ − 1 =
   (λ − 1)(λ² − (a − 1)λ + 1), so the rest mode λ = 1 is *forced* for every a — the transport always
   reduces to a quadratic, and at a = 35 it reduces to exactly Apéry's.
2. **The saddle quadratic is shared.** With t² + 2t − 1 = 0: t(t+2) = 1, t⁴(t+2)⁴ = 1, and
   t⁴ + (t+2)⁴ = 34 — the same λ² − 34λ + 1 read as a trace.
3. **Apéry's own limit.** u_n = Σ_k C(n,k)²C(n+k,k)² = 1, 5, 73, 1445, 33001, … satisfies
   (n+1)³u_{n+1} = (34n³ + 51n² + 27n + 5)u_n − n³u_{n−1} (checked exactly for n = 1..7), its limit
   quadratic is λ² − 34λ + 1 with root 17 + 12√2 = (1+√2)⁴, and
   34n³ + 51n² + 27n + 5 = (2n+1)(17n² + 17n + 5).
4. **The ladder.** t_{n+1} = Tt_n − t_{n−1}: T = 1 → 2,1,−1,−2,−1,1 (period 6, the trefoil); T = 3 →
   2,3,7,18,47,123 (the figure-eight); T = 6 → 2,6,34,198,1154,6726, with dominant root (1+√2)² and
   **34 at rung t₂**.

**THE MECHANISM, which is why "twice" is not a coincidence of notation (my derivation, verified).**
If x has ladder polynomial λ² − Tλ + 1 then trace(x²) = T² − 2, so x² has λ² − (T²−2)λ + 1:
**the ladder's parameter squares as T ↦ T² − 2**. And that is *exactly the ladder's own second rung*,
t₂(T) = T² − 2. So T = 6 ↦ 34, and Apéry's quadratic is the **square** of the T = 6 ladder's — the
same "branch squared" move as K13's golden branch (the figure-eight's λ₊ = φ²), and the same T = 3 ↦ 7
that puts the figure-eight's third rung at 7. λ² − 34λ + 1 therefore appears **three** times: as
Apéry's limit, as the Catalan cubic's non-unit factor, and as the square of the T = 6 ladder. "Twice"
understates it; the exact content is the squaring law.

**Credit, stated exactly.** The *instance* is the paper's, not mine: the Ladder.lean header staged in
`attachments/so-i-do-a-60bb/Count_Me_as_One_Dirac_Anchor_Recovered_v5.html` reads "Apery/Catalan
(T=6 -> 34, Q(sqrt2), eps^4 = 17 + 12 sqrt2)" and `sqrt2_ladder` records "eps^2 has trace 6, eps^4
trace 34". What is added here is only the general law **T ↦ T² − 2** and its identity with the
ladder's second rung t₂, which is what makes the two appearances one mechanism rather than two
coincidences. The staged v5 HTML carries the same K21–K23 content as the deposited v4; **Zenodo holds
v4 (20 Nov), and v5 is not deposited there** — anyone citing this should cite v4 and say so.

**What is NOT established, and the ledger will not pretend otherwise:** that the *Sidon* lane sits on
this ladder. Nothing above touches a Golomb ruler. The transfer is a **GUESS with a mechanism**, and
Part 66d launches the test that can kill it.

### 66c. A scope fact recorded now, so a too-good result cannot be announced later
With the **full** row family — every index pair e, every gap h, every distance d — the *linear* cone
already deletes every non-Sidon atom: if A is not a Golomb ruler then some distance repeats, and any
single index pair supplies a gap h, so the row R_(e,h,d) fires with N_d − 1 ≥ 1 > 0. **The linear
stage is therefore complete for any Sidon-free pool.** Every residual, every quadratic gain, and
Part 63's 15,116 → 0 are statements about a **declared restricted** row family (the report's eight
events plus a distance window), and a gain reported without naming its restriction is worthless.
This does not weaken Part 63 — it locates it. It also raises the only question in this lane that could
matter: whether any restriction and any price scheme are **k,D-uniform**, because a searched rule set
gives nothing at scale.

### 66d. The pools, verified exhaustively, and the swarm
**Pools checked by complete enumeration, no table trusted:** (k,D) = (7,24) has 33,649 atoms and
**0** Golomb rulers; (8,33) has 906,192 atoms and **0**. Calibration: (6,17) returns 1,820 atoms and
exactly **8** rulers, the count the project measured earlier, so the checker is known good.
`results/zenodo_papers/SIDON_FREE_POOLS.py` + output, 2.2 s. Each pool is therefore a pool in which
"the certificate empties it" *is* the theorem "no k-mark Golomb ruler of that diameter exists" — a
complete, reproducible instance. Reproducing A003022 is calibration, not progress, and the reports
will say so.

**`smx39goqy` launched** (6 members, moonshotai/kimi-k3.1-pro, max effort, 180 min). Directions:
(d1) Pool A plus a from-scratch certificate engine; (d2) Pool B with an independent implementation
that must be able to contradict d1; (d3) exact LP duality — the price-is-cost theorem and the
canonical dual; (d4) the constructive ladder injection, prices p_d = L_d(T) for T ∈ {1,2,3,6,34,35}
against all-ones; (d5) the fitting of exact per-step T_n = (p_{n+1}+p_{n−1})/p_n, the Apéry and
palindromic residuals, and an independent re-derivation of the paper's identities from the paper
itself; (d6) hostile review of soundness, pool-conditional "certificates", and the triviality trap
above. Kill line, written before the run: the ladder reading fails if on two independent pools every
ladder T deletes no atom all-ones does not, **and** the optimal price vector's per-step T_n are not
constant. A kill is a result and will be filed as one.

`smx36z3p1` (the idea swarm) is still live — m4 on direction d1, ~174 min left, 4 accepted. It was not
disturbed.

## PART 67: THE LADDER INJECTION IS DEAD; B147/B149 ADJUDICATED; ATLAS B95–B115 READ (30 Nov, ~13:20 UTC)

Three things the owner asked for in one turn: does the ladder injection survive, who is right about
B147/B149, and what is in the atlas range 95–115.

### 67a. The ladder price injection: it cannot survive, for three independent reasons
Full write-up and script: `results/ladder_injection/` (`RESULTS.md`, `ladder_injection.py`, SHA256SUMS).

1. **A positive price cannot select an atom.** A rule is Q_j = −R_(e,h,d)R_(e,h,d') with price p_j ≥ 0.
   On a genuine ruler every R ≤ 0 so every term ≤ 0, hence Q_p = Σ p_j Q_j ≤ 0 and no ruler is ever
   deleted; on an atom the conjunctive validity condition (Q_j ≤ 0 there, the condition Part 63
   required) forces Q_p > 0 to come from a single term. So
   **deleted set of Q_p = ⋃_j {A : Q_j(A) > 0}, independent of every price.** Price can only select
   cost. This is a proof, not a measurement.
2. **At these sizes the restricted linear cone is already tight.** Complete enumeration, no table
   trusted: at (k,D) = (6,17) the 1,820 atoms contain 8 genuine rulers, and the linear stage restricted
   to index pairs of span ≤ 2 and distances ≤ 8 leaves **exactly those 8** — it deletes all 1,812
   non-rulers. There is no residual for a quadratic rule or a price to act on. At (7,26) (53,130 atoms,
   14 rulers) the same restricted stage leaves 46, of which 32 are non-rulers.
3. **Where a residual does exist, the selection does not move.** On those 32 atoms, 93 rules touch them;
   the greedy cover uses **6 rules at distance 13 under every price vector tried** — all-ones and
   T ∈ {1,2,3,6,34,35}. Costs differ only by the price at d = 13, a pure rescaling. Normalising by the
   mean price makes the ladders *look* cheaper because their mean is dominated by large-d entries that
   are never used; that is an artefact and must never be quoted as a gain.

**What does survive — and it is the first non-artefact statement in this lane: LOCALITY SUBSTITUTION.**
At (7,26), with events restricted to span ≤ 2 (adjacent and next-adjacent index pairs) and the full
distance window, the quadratic layer deletes 53,116 of 53,130 atoms — **all 32 of the residual
non-rulers, and 0 rulers** — reproducing exactly what the full pair set does with the linear layer
alone. With the window cut to 12 the same rules delete none of the 32. So **a bounded-span,
k-independent event vocabulary plus the quadratic layer over all distances carries the whole result**;
the quadratic rung substitutes for long-range index information. That is one instance, at one (k,D),
and is not yet a theorem — but it is the only version of this lane with a uniform-in-k handle, and it
is where any further work should go. It also explains Part 63 honestly: the quadratic rung's value is
bought by restricting the vocabulary, and the restriction must be *local* (span-bounded) rather than
*distance-bounded* for the value to be non-zero.

**A defect in my own task text, recorded.** The pools I gave `smx39goqy` — (7,24) and (8,33) — were
chosen as exhaustive Sidon-free instances, which is fine for "certificate ⇒ no ruler exists" but
**degenerate for the soundness question**: with zero genuine rulers a restricted linear family already
empties them, so those members will find the LP optimum trivial. Their reports are therefore expected
to be vacuous on the deletion question, and their value is as an **independent replay** of 67a's two
negative facts (price invariance, tight linear stage) — which rule 1 wants. Graded accordingly; none of
them is being told what I found.

### 67b. The B147/B149 grading clash: not stale, not an over-claim — two different propositions
The atlas lines, verbatim from the staged `operator_first_atlas_continuous_v5.html`:
**B147** (L4→L5, *theorem*) "A cycle's entropy deficit scales to 2ζ(3)"; **B149** (L2→L2, *measured*)
"Apéry's polynomial sits inside the Catalan transport", with the card body carrying
χ_G(λ) = (λ−1)(λ²−34λ+1), λ = (√2±1)⁴ = 17±12√2, and Apéry's recurrence
n³u_n = (34n³−51n²+27n−5)u_{n−1} − (n−1)³u_{n−2} — **checked here to be identical to the paper's form
after n ↦ n−1** (exact expansion, both sides 34n³−51n²+27n−5).

I first guessed the atlas was simply stale (its Zenodo record 21978567 is 17 August, three months
before the 20 November paper). **That guess is wrong**, and the paper's own limitations paragraph says
so: *"The external links (Question 1's ratio, the Catalan and Apéry transports, the ramification points
in the literature, the Dirac Time sixfold structure) are recorded and cited, not proved here. … they
claim shared polynomials, not maps between the objects."* (`COUNT_ME_AS_ONE_v4.tex` line 239; identical
text in v5.)

So the two records grade **different propositions**:
- the paper proves the **algebra** — the cubic factorisation, the saddle identities, the middle-
  coefficient factorisation — and that is exact, and now Lean;
- the atlas grades the **transport claim** ("Apéry's polynomial sits inside the Catalan transport"),
  which the paper explicitly does not prove, only cites (Lemma 17 of the Ramanujan Challenge's official
  proof), and which the atlas grades *measured*.

**Neither is stale and neither over-claims; the labels collide.** The remedy is editorial, not
mathematical: split B149 into two graded lines (algebra: theorem; transport: measured/cited) and stop
the paper's K23 caption — "The Catalan transport of the Ramanujan Challenge, Problem 2.5, carries it
verbatim" — from reading as if the transport step were among the five Lean theorems beneath it. Until
that is fixed, anyone quoting "the paper proves Apéry sits inside Catalan" is quoting a sentence the
paper's own scope note disowns.

### 67c. Atlas B95–B115 read; six cards bear on this lane, two bear on it directly
Note also: the v5 atlas carries **B1–B211**, not the 207 of the earlier record — four cards were added.

- **B104 · "Silence is certified by finitely many moments"** (L5→L0, theorem): B(zI−D)⁻¹C ≡ 0 ⟺
  BD^jC = 0 for j = 0..q−1, Cayley–Hamilton carrying the rest. **A ladder IS a 2×2 companion matrix**
  with char poly λ²−Tλ+1, so "fit a recurrence to a price vector" is testing a **two-parameter** family
  against a D-parameter vector — over-determined by construction and the wrong direction of test. The
  right test is injection (the two parameters produce the vector), which is what 67a ran and killed.
- **B103 · "Three cumulants recover three transmissions"** (L4→L2, theorem): Newton's identities turn
  three power sums into a cubic whose roots are the transmissions; the third cumulant removes an
  ambiguity conductance and shot noise leave. **This is the machine for any future "does the price
  measure have the Apéry quadratic as its spectral factor" question:** three exact cumulants, one cubic,
  compare roots — no fitting.
- **B105 · "Discarded products return as an associator"** (L1→L5, theorem): define x⋆y = P(xy);
  the two reduction orders differ by P[xQ(yz) − Q(xy)z], Q = I−P. **This is the formal name for what
  67a measured**: a restricted row family discards information, and the quadratic rung is the discard
  re-entering at second order. If locality substitution is ever made a theorem, B105 is its shape.
- **B102 · "Ratios need an anchor to recover binding"** (L6→L5, theorem): shape from the ratios, scale
  from one anchor. **Exactly the price degeneracy**, in the atlas's own language: a price vector is a
  shape plus an anchor, the certificate reads only ratios, and in 67a even the ratios failed to move the
  selection because every chosen rule sat at one distance.
- **B115 · "Three distances lose the triangle's orientation"** (L7→L3, theorem): three side lengths fix
  a triangle only up to mirror; the sheets meet at the collinear circle. **This is the geometric
  statement of the existing reflection fence** — the difference multiset is reflection-blind, which is
  why no rung measures order (Part 65 area). It supports the fence; it does not escape it.
- **B108 · "The same local record can lead to opposite futures"** (L5→L7, *measured*): two states with
  identical local density matrices and opposite later imbalance. The atlas's own version of the N = 24
  scalar-blindness fence. Support, not escape.
- **B106 · "One more color resolves this blind census"** (L4→L4, *measured*, 21 pairs, modulus 2³¹−1):
  the operating definition of the atlas's *measured* grade — a finite computation with every parameter
  declared. Read alongside 67b, this is how B149's grade should be interpreted and why it is not a
  weaker grade than "theorem" but a grade *of a different proposition*.
- **B110 / B114** (silence at one order does not imply silence at the next; the first surviving
  derivative is still tangent, with the distance starting at order |ε|^m): the only **unexplored** move
  in the whole range. "The first order at which an atom's record differs" is an invariant this project
  has not computed. Flagged as a candidate direction, not adopted.

## PART 68: A HALF-DISTANCE THEOREM — every non-Sidon set repeats a distance below D/2 (30 Nov, ~13:40 UTC)

**`smx39goqy` m1 ACCEPTED** (first of that swarm). This is a *theorem*, not a run, and it sharpens
Part 66c from "the full row family is complete" to "a half-distance diagonal subfamily is already
complete".

**THE LEMMA.** Take an anchored mark set A ⊆ {0,…,D} with 0,D ∈ A, and let N_d(A) be the number of
pairs at distance d. Then

> if some distance repeats, some distance with 2d ≤ D repeats.

Proof (mine, written before testing; m1's is the same argument). Let two distinct pairs be (a, a+d)
and (b, b+d) with a < b and d > D/2. Then b < a+d, because b ≥ a+d gives b+d ≥ a+2d ≥ 2d > D,
contradicting b+d ≤ D. Put s = b − a; then 1 ≤ s ≤ D − d < D/2, and the pairs (a,b) and (a+d, b+d)
are distinct and both realise s. Hence s repeats. ∎

**CONSEQUENCE.** The diagonal half-distance family
F_{1/2} = {R_(e,h,d) : h = d, 1 ≤ d ≤ ⌊D/2⌋} over all index pairs e has residual **exactly the genuine
rulers, at every (k,D)** — not just on the pools. Therefore no spacing rule can be certified by a
distance-only restriction at any ratio below 1/2, and none at all by a distance restriction alone:
**the only live restriction is on the EVENTS** (which index pairs are carried), which is precisely the
span-bounded locality substitution measured in Part 67a. Two results found independently this session
therefore agree on where the lane's only remaining hope lies.

**MY VERIFICATION** (all my own code, not a reading of m1's):
- the lemma, proved by hand, then tested exhaustively on 9,928 atoms (all 3 ≤ k ≤ 7, 3 ≤ D ≤ 15):
  **0 counterexamples**. My first test used 2d < D and threw 86 false alarms at d = D/2; the bound is
  ≤, and the lemma is right — recorded because it is the fourth time in this project that a too-strict
  inequality has looked like a counterexample.
- (7,24): 33,649 atoms, 0 Sidon. (6,17): 1,820 atoms, 8 Sidon. The (7,24) minimum-repeated-distance
  histogram reproduces m1's row exactly: 13,181 / 8,456 / 6,111 / 3,151 / 1,746 / 556 / 308 / 80 / 36 /
  16 / 8, summing to 33,649.
- **every witness row re-checked, not the aggregates**: 33,649 + 1,812 rows recomputed from the exported
  marks (h = d, 2d ≤ D, gap = m_j − m_i, N_d, R = N_d − 1 > 0) — zero bad rows; Pool A's witnesses cover
  all 33,649 atoms exactly once, the calibration's cover 1,812 of 1,820 and the 8 uncovered are exactly
  the 8 rulers; row-by-row sidon ≡ residual with 0 mismatches.
- controls: the false certificate is rejected for four reasons each of which I checked by hand (cutoff
  13 > 12; atom 0's pair (0,1) has gap 1; N_13 = 0 so R = 0 not 12; not positive); the valid control
  (e = (0,1), h = d = 1, N_1 = 5, R = 4) is accepted, so the checker is not blanket-rejecting.
  `sha256sum -c` verifies 25/25.
- second worker: m5's `hostile_audit.py`, independent code, same totals on both pools, and it
  independently reports **mixed_incremental_after_linear = 0** — which corroborates Part 67a's
  price-invariance from a second implementation.

**WHAT IT DOES NOT SETTLE.** m1 correctly refused to report the kill line as fired: the ladder status
for this lane is OPEN, and the Step-3 residuals are *unavailable*, not zero. Its own scope note that
Pool A does not enumerate D = 25 and establishes no A003022 entry, and that this is calibration rather
than progress, is accurate. One wording correction for the record: the phrase "this family always has
exactly Sidon residual" must carry the ratio — write F_{1/2}, since the argument dies as soon as the
cutoff exceeds D/2.

## PART 69: THE QUADRATIC RUNG IS CONTAINED IN THE LINEAR CONE — Part 63 and Part 67a CORRECTED (30 Nov, ~14:05 UTC)

**`smx39goqy` m4 ACCEPTED** (second of that swarm). It proves something that closes the lane, and in
doing so it refutes **two of my own statements** — one from Part 63 (25 Nov–30 Nov, accepted) and one
from Part 67a (this morning). Both corrections are filed here, with the computation that decides each.

### 69a. The closure theorem
For Q = −R_(e,h,d)·R_(e,h,d'), Q > 0 forces gap_e = h and exactly one of N_d, N_d' ≥ 2. Then the
constituent row R_(e,h,d) = N_d − 1 ≥ 1 > 0 is itself a positive, universally sound **linear** deletion.
Tested exhaustively at (6,17): **496,500 instances of Q > 0, zero without a positive constituent row.**
Hence

> **every quadratic deletion is already inside the full linear cone of its own constituent rows.**

So a mixed rule can never delete an atom that the linear row it was built from does not delete. The
"quadratic is genuinely stronger than linear" claim is false as a statement about deletion sets; what
Part 64 established (signed prices are Farkas-dead) stands, but the contrast it drew does not.

### 69b. CORRECTION 1 — Part 63's headline was measured against a weak baseline
Part 63 recorded: the linear cone leaves 15,116 of the 17,633 pooled atoms, and the mixed-slack rung
closes them all. The arithmetic is right; the interpretation is not. I recomputed the **minimum repeated
distance of all 15,116 survivors**: every one has a repeated distance ≤ 75, and the maximum of that
minimum is **42**. Any atom with a repeat at d ≤ 75 is deleted by the linear row (e,h,d) for any event
pair e with h = gap_e — so the linear cone over *the very rows the mixed rules were built from* already
deletes all 15,116.

What Part 63 actually demonstrated is that **the GPT report's linear stage was weaker than the full
linear cone over the same triples**. That is a fact about their baseline, not about nonlinearity.
Part 63's headline is withdrawn; its numbers, its soundness proof and its validity condition stand.

### 69c. CORRECTION 2 — Part 67a's "locality substitution" is wrong
Part 67a claimed the surviving content was that a bounded-span event vocabulary plus the quadratic layer
over all distances reproduces the full-pair result. Re-tested: at (7,26),

| event span | distance window | linear residual | of which rulers |
|---|---|---|---|
| 1 (adjacent pairs only) | 26 | **14** | **14** |
| 2 | 26 | 14 | 14 |
| 6 (all pairs) | 26 | 14 | 14 |
| 2 | 12 | 46 | 14 |

**A single event pair suffices**, because any pair supplies a valid gap h and then every repeated
distance d ≤ D becomes deletable. The event family never mattered; only the distance window does. The
quadratic did not substitute for locality — the full window did the work, and the window is exactly what
m1's half-distance theorem says is the only live parameter (cutoff ≥ D/2 ⇒ complete, cutoff < D/2 ⇒ a
residual that nothing in this family can close). Part 67a's "what survives" is withdrawn.

### 69d. What the lane now actually says, in one paragraph
Three independent results — m1's half-distance lemma, m4's closure theorem, and my span-1 test — all
point the same way, and they are stronger together than apart:

> For the family {R_(e,h,d)} with a distance cutoff W, the linear cone's residual is exactly the atoms
> with no repeated distance ≤ W; it is empty for every W ≥ D/2 and non-empty otherwise. Adding the
> mixed-slack products {Q = −R·R'} to that family changes the residual **by nothing at all**, at any
> cutoff, any event set, any prices. Price vectors change only search cost.

So the priced quadratic certificate, as specified, is closed — not "inert on these pools" but inert
everywhere, by proof. **The only thing that could reopen it is a quadratic term that is not a product of
two rows** (or not a function of the R's at all), and that is a different object. m4's REPAIR says the
same thing: replace the support-factorised Q rather than testing more T values.

### 69e. What m4 did that was unusually good, and one defect it found in my task text
It refused to report kill limb (ii) — it computed no optimal dual and did not declare the combined
verdict; it labelled its auxiliary-G universe as a finite completeness check rather than a mechanism; it
required a named replay for its weighted non-unit cost rows instead of accepting them; and it caught a
**specification error of mine**: I asked for ladder prices "normalised to positive rationals", but the
T = 1 ladder is 2,1,−1,−2,−1,1,… and cannot be made positive by scaling at all, so any positivity
convention must shift it and the shift destroys the recurrence. That is my error, correctly identified.

Its numbers all reproduce on my own enumeration: (7,24) cutoffs 6/8/12 → 448/60/0 and (8,33) cutoffs
8/11/16 → 1,916/98/0, print for print. `sha256sum -c` verifies 27/27 artifacts.

## PART 70: THE ALGEBRA LANE CLOSES — an all-n Apéry proof, a better squaring law, and a correction to my own brief (30 Nov, ~14:20 UTC)

**`smx39goqy` m6 ACCEPTED** (third of that swarm). It is the only member that re-read the paper rather
than my summary of it (it matched the TeX MD5 `a458d47b…` and the SHA256 `26fadae2…` I filed), and it
found two things worth keeping plus one error of mine.

### 70a. A better proof of the squaring law — adopted
Instead of my trace argument, m6 uses the factorisation

    x⁴ − (T²−2)x² + 1 = (x² − Tx + 1)(x² + Tx + 1),

which proves the law **in any commutative ring**, with no appeal to traces and no minimal-polynomial
assumption in degenerate cases. This replaces the argument in Part 66b. The substance is unchanged —
$T\mapsto T^2-2$, and $t_2(T)=T^2-2$ — but the proof is now algebraic rather than spectral.

### 70b. Apéry's recurrence proved for all n, with the boundary done properly
With F(n,k)=C(n,k)²C(n+k,k)² and G = R·F for an explicit rational R, the forward-shift identity
(n+1)³F(n,k) − (34n³+153n²+231n+117)F(n+1,k) + (n+2)³F(n+2,k) = G(n,k+1) − G(n,k) holds as a rational
function — I verified it symbolically, difference exactly 0 — and R has poles at k = n+1, n+2, so the
sum is taken over the pole-free interior 0 ≤ k < n and the three surviving atoms are added back with
an explicit boundary identity, which also simplifies to 0. Summing gives
(n+1)³u_{n+1} = (34n³+51n²+27n+5)u_n − n³u_{n−1}, exactly Apéry's recurrence.

**My check that the boundary work is necessary**: substituting integers into the raw identity gives 26
mismatches over n ≤ 8, k ≤ 11, and **every one sits at k ∈ {n, n+1, n+2}** — the three atoms the report
treats separately, with the pole at k = n arriving through the shift G(n,k+1). Declaring RF = 0 at the
poles would have been the false step; m5 caught that in review (f29) and the repaired proof is sound.

**Scope, stated by the member and endorsed here:** this recurrence is classical — it is Apéry's own —
so the value is an independent re-derivation and a check on the chain, not new mathematics. m6 also
declines to attribute the binomial-sum proof to the paper, which matches the paper's own scope note.

### 70c. CORRECTION TO MY BRIEF — 35 is not a ladder parameter
I specified the ladder test over T ∈ {1,2,3,6,34,35}. **35 does not belong in that list.** The
palindromic cubic is λ³ − aλ² + aλ − 1 = (λ−1)(λ² − (a−1)λ + 1), so the quadratic factor's ladder
parameter is **a − 1**; at a = 35 the parameter is 34, verified exactly. Putting 35 in the list was a
category error of mine — a coefficient of the cubic mistaken for a trace. Future briefs say
T ∈ {1,2,3,6,34}. The T = 1 entry also needs its own caveat, which m4 raised: that ladder is
2,1,−1,−2,−1,1,… and cannot be made positive by any scaling, so any positivity convention shifts it and
the shift destroys the recurrence.

## PART 71: THE BAND THEOREM — the withheld rows were linear all along (30 Nov, ~14:35 UTC)

**`smx39goqy` m2 ACCEPTED** (fourth of that swarm). Two results here are new, and one of them closes the
lane completely.

### 71a. The band theorem
Combine Part 68's half-distance lemma with the F_{1/3} residual and the argument is one line: a residual
atom has no repeat at d ≤ ⌊D/3⌋; every non-Sidon atom has a repeat at d ≤ ⌊D/2⌋; therefore some repeat
lies in the **band** ⌊D/3⌋ < d ≤ ⌊D/2⌋, and its diagonal row R_(e,d,d) = N_d − 1 > 0 deletes it. Verified
exhaustively over residual atoms only: (7,24) 60/60 covered, (8,33) 98/98, (6,17) 48/48 with the 8
uncovered being exactly the eight genuine rulers.

**So the auxiliary quadratic universe G, which appeared to close every residual, is not needed at all:
linear rows drawn from the band one third to one half of D clear it.** The rows "withheld" from the
linear stage were the band, and the band is linear. There is nothing left for the quadratic to do — not
by domination (Part 69) but constructively, row for row.

### 71b. The all-ones residual is not the cone residual — the error behind Part 63
m2's numbers: unit-weight row-sum residuals 790 / 9,030 / 205,704 against cone residuals 56 / 60 / 98,
all six reproduced here. The reason: the unit-weight sum is E(Σ_{d≤c}N_d − c), positive only when the
short multiplicities exceed the *count of short distances*, while the cone is positive as soon as **one**
short distance repeats.

**This is the mechanism of the Part 63 error I corrected in Part 69.** Any stage in this project that
added rows with weight 1 instead of taking the union of positive rows was reading a baseline weaker than
the cone by a factor of hundreds on these pools. That is exactly how 15,116 atoms came to look
"unresolved". Recorded so no future stage uses a summed-row baseline and calls it linear.

### 71c. State of the lane, closed
Four members accepted (m1, m2, m4, m6), each with a distinct contribution, and they agree:

- **m1:** every non-Sidon atom repeats a distance ≤ D/2 ⇒ any cutoff ≥ D/2 is complete.
- **m4:** Q = −R₁R₂ > 0 forces some Rᵢ > 0 ⇒ quadratic deletions ⊆ linear deletions of the same rows.
- **m2:** the F_{1/3} residual is cleared by *linear* rows in the band (D/3, D/2] ⇒ G is constructively
  redundant, and the unit-weight baseline is not the cone.
- **m6:** the algebra the lane is stated in — squaring law by factorisation, all-n Apéry with the
  boundary done properly, and the correction that 35 is a cubic coefficient, not a ladder parameter.

**Verdict: the priced quadratic certificate is closed.** For the family {R_(e,h,d)} with cutoff W the
linear cone's residual is exactly the atoms with no repeated distance ≤ W; it is empty for W ≥ D/2 and
nothing in the family — no product rung, no price vector, no auxiliary enlargement — removes a single
atom from it at any cutoff. Prices are search cost. Only a quadratic term that is not a product of two
repeated-distance rows could reopen the question, and that is a different object, not a repair.

## PART 72: THE HOSTILE REVIEW LANDS — the dual was never canonical, and the lane's accepted position (30 Nov, ~14:50 UTC)

**`smx39goqy` m5 ACCEPTED** (fifth of that swarm). Two corrections, one against my own brief.

### 72a. CORRECTION TO MY BRIEF — there is no canonical optimal dual
My task text told members to "extract the canonical optimal dual in a declared order". There is no such
object. m5's counterexample is a two-atom, one-column cover whose dual optimal set is a segment:
(w_a,w_b) = (0,1), (½,½), (1,0) all attain the objective 1. A degenerate cover LP has a face of optimal
duals, not a point. **Any future price-fitting must fix a tie-break first** — lexicographic, analytic
centre, or a named basis — or the fitted sequence is an artefact of the solver. This is the third
specification error of mine that this swarm has caught (after the T = 1 positivity convention and the
T = 35 category error), and it is the most consequential: it would have produced a fabricated "price
ladder" from LP noise.

### 72b. The pool-conditional label, fixed
m5's adjudication, adopted verbatim: the auxiliary rungs are **"universally Sidon-safe terms selected by
a pool-conditional coverage filter"**. Both halves matter. Q ≤ 0 on every genuine ruler is universal
algebra, so a Q-positive deletion can never kill a ruler; the extra condition "Q ≥ 0 on every residual
atom and positive somewhere" is residual-conditional and is not a k,D-uniform validity theorem. The
tables of m2 and m4 are therefore sound exhaustive certificates for their stated pools and nothing more.

### 72c. Independent agreement, three ways
m5's raw same-F mixed residuals — 108 at (6,17), 312 on A, 1,746 on B at ρ = ½; 6,621 and 90,888 at
ρ = ¼; 446, 2,980, 28,020 at ρ = ⅓ — match m1's independently generated audit and m4's, and its F_{1/4}
post-linear residuals 448 and 1,916 match the values computed here directly. Its candidate totals
34,680 / 139,104 / 487,872 and greedy rounds 9 / 8 / 13 match m2. Its identity script reports the
natural-boundary shortcut rejected at 24/92 points, and the −108 at (n,k) = (0,0) reproduces the value I
computed myself before reading its report.

### 72d. The lane's accepted position
Five members accepted (m1, m2, m4, m5, m6), each with a distinct contribution, and they agree:

> For {R_(e,h,d)} with distance cutoff W, the linear cone's residual is exactly the atoms with no
> repeated distance ≤ W — empty for W ≥ D/2, non-empty below. Same-family product rungs add nothing at
> any cutoff; strictly positive prices cannot change any support; the residual-only LP is infeasible;
> auxiliary rungs only re-import linear rows that were withheld, and the band (D/3, D/2] alone clears
> every residual. The paper's λ² − 34λ + 1 is exact algebra and appears twice; **no Sidon ladder has
> been established, and this mechanism cannot establish one.**

Remaining open, and correctly left open by every member: limb (ii) of the kill line, which requires an
optimal dual that does not exist without a tie-break. That is now a statement about the test, not the
hypothesis.

## PART 73: THE IDEA SWARM CLOSES — five accepted, a ranked shortlist, and one promoted item already superseded (30 Nov, ~15:05 UTC)

`smx36z3p1` **ended solved**, 5 of 6 accepted (m1, m2, m4, m5, m6; m3 ran out of budget on the
fence-cracking direction). Its synthesis (`.ultramath/smx36z3p1/m6/MEETING_IDEAS_m6.md`) ranks three
objects. Recorded here with the corrections the later work forces.

**1. ORDERED ρ-CORES — the only prize-facing item, still a measurement.** A ρ-core compresses a proof of
ρ_N(A) without changing it (Atlas **B37**'s finite-rank move, not an imported theorem). All **20**
Singer/Bose cuts reduced strictly, 746 s, with the N = 24 control (ρ = 1 vs 2) reconstructed; the second
N = 24 example gives a three-edge core. m6's own replay verified both N = 24 cases and Bose q = 19
(29 edges → a necessary nine-edge core) and did **not** rerun the other 18. **Prize gate, unpassed:**
present data do not establish sublinear core growth; the next test must find a recurrent o(k)-edge core
on two independent larger cut families or the R(N) reading is killed and only the compression
diagnostic retained.

**2. TWO-ADDRESS MIXED-SLACK ROWS — PROMOTED HERE, SUPERSEDED THE SAME AFTERNOON.** The idea swarm
ranked this "the strongest completed finite advance" and called the rows "genuinely new nonlinear-valid
rows". They are valid, but they are not stronger: Part 69 of this ledger records m4's proof (swarm
`smx39goqy`) that Q = −R₁R₂ > 0 forces one of R₁, R₂ > 0, so **every mixed-slack deletion is already a
linear deletion of the row it was built from**, verified exhaustively over 496,500 instances. The
"15,116 → 0" that this swarm replays is the residual of the **358-row trace**, not of the linear cone:
all 15,116 have a repeated distance ≤ 42 ≤ 75 (Part 69b). Two swarms, launched hours apart, converged on
the same object from opposite directions — one promoted it, the other closed it. The promotion is
withdrawn; the computation is not in doubt.

**3. FIXED-CARDINALITY SPARSE SEPARATORS — the cleanest literal arity crack, still standing.**
At (6,17), over all 1,820 configurations, the quadratic
F = 1 + 2X₁X₆ − 2X₁X₈ − 2X₁X₁₀ − 2X₇X₁₆ − 2X₉X₁₆ + 2X₁₁X₁₆
equals **−1 on all eight Sidon rulers** and has minimum **+1** over every non-Sidon configuration — exact
margin 2. It lies outside the arity theorem's quantifier, which constrains a *common* polynomial across
trim/cardinality, whereas this carries a (k,D)-dependent constant and weights. It does not escape the
separate local-dual/scaling fence, and no compressed all-size family exists yet.

**Also accepted from this swarm, and standing:** the joint prime-signature cover (Part 74 note below) and
the guard atlas. **Documented dead ends, useful as such:** the two-level monotone and two-distance
dictionaries (zero deleting rows on the 15,116 residual), the old-certificate relay (3,460 rows, zero
deletions), and the H₁ two-sided monotone core (|H₁| = 2,143, so the restricted monotone completion is
dead — though every H₁ atom's least repeat lies in 2..42, which is the same short-distance structure
Part 69b uses).

**m1's signed-price result (Part 64) held up** under the idea swarm's independent audit, and the two
swarms' negative results agree: signing is dead, and the product row is contained.

## PART 74: THE EYE-1 COMPARATOR JOBS ARE DEAD — and they confirm Part 65, they do not weaken it (30 Nov, ~15:20 UTC)

Both randomized-DFS comparator runs have now terminated by their own limits, and both failed at the
first Singer cut they met:

- `jmx2nshc2` (10 h): `singer-q19 (k=20): cut 0.214/1.76 | random-DFS None/None`; likewise q = 23 and
  q = 29.
- `jmx32detw` (4 h, output 61 bytes in full): `singer-q19 k=20: comparator FAILED (no ruler found)
  [13890s]` — it spent 3 h 51 min on the first configuration and returned nothing for the rest.

This is not a generator bug surfacing late; it is the *null itself* being empty, exactly as Part 65
argued. A Golomb ruler with 20 marks at the Singer diameter is a set of measure effectively zero — the
exact-(k,D) populations are 2 to 18 at k = 8 and vanish as k grows — so a randomized depth-first search
has nothing to sample. **P(4 read as "OPEN/unavailable" was the correct permanent statement; these runs
add the evidence that the search cannot be repaired by giving it more time.**

Housekeeping: `jmx32detw.log` removed (one line, quoted above in full); `jmx2nshc2.log` kept, since it
carries the three cut-versus-random lines Part 54 and Part 65 cite. No jobs of this session are running.

## PART 75: THE PRICED-QUADRATIC SWARM CLOSES 6/6 — the lane is dead by theorem and by measurement (30 Nov, ~15:45 UTC)

`smx39goqy` **ended solved, all six members accepted**, each contributing something the others did not
have. No swarm of this session is running; both eye-1 comparator jobs are dead (Part 74).

| member | direction | what it contributed |
|---|---|---|
| m1 | Pool A ground truth | **half-distance theorem**: every non-Sidon atom repeats a distance with 2d ≤ D; so the diagonal family at ratio ½ has residual exactly the Sidon set, universally |
| m2 | Pool B, independent engine | **band theorem**: the F_{1/3} residual is cleared by *linear* rows in (D/3, D/2]; and the **all-ones ≠ cone** correction (790/9,030/205,704 vs 56/60/98) |
| m3 | exact LP duality | LP optima **67/9** and **629/56**, integral **8** and **12**, greedy 8 and 13; the selected optimal dual fits **NO_T** (25 impossible steps / 13 distinct T on A; 29 / 32 on B); Apéry residuals 71/27 and −50083/630 |
| m4 | constructive injection | the **closure theorem** (Q > 0 forces a positive constituent row); F_{1/4} residuals 448/1,916; F_{1/3} 60/98; the T = 1 positivity defect in my brief |
| m5 | hostile review | the **dual non-uniqueness** counterexample (killing my "canonical dual" instruction); caught m6's boundary gap; fixed the pool-conditional label |
| m6 | algebra | squaring law by factorisation in any commutative ring; all-n Apéry with the boundary done properly; the T = 35 category error |

**THE LANE, FINAL.** For the family {R_(e,h,d)} with distance cutoff W:

> the linear cone's residual is exactly the atoms with no repeated distance ≤ W; it is empty for every
> W ≥ D/2 and non-empty below; adding the products {Q = −R·R′} changes it by **nothing**, at any cutoff,
> any event set, any strictly positive prices; and the residual-only cover LP is infeasible.

The searched auxiliary universe does close every residual — and it does so by importing **linear** rows
from the band (D/3, D/2] that the F_{1/3} stage withheld. Measured outcome: LP 67/9 and 629/56, integral
8 and 12, no constant T anywhere in the selected dual (13 and 32 distinct values), Apéry's recurrence
failing at the first nontrivial step on both pools.

**Two independent verdicts agree, and that is the point of running both.** The fit fails, *and* the
factorization closure proves it had to. A future attempt at this lane must replace the product term with
something whose positive support is not dominated by a positive linear row — enlarging a restricted
baseline or re-fitting prices cannot work.

**Four errors of mine found by the swarm, all recorded:** the T = 1 ladder cannot be made positive by
scaling; 35 is a cubic coefficient, not a ladder parameter; there is no canonical optimal dual without a
tie-break; and Part 63's "quadratic beats linear" was measured against a weak baseline. Three of the
four were in the task text I wrote, which is the right place for them to be caught.

## PART 76: TWO RUNS LAUNCHED AT THE OWNER'S SUGGESTION — the rho-core gate, and the order invariant (30 Nov, ~16:00 UTC)

Owner: *"test the ordered rho-core on two larger families, and run the B110/B114 invariant on the existing
pools. if thats a good ideas it wa a suggestion"* — offered as a suggestion, so both were assessed before
being run. Both are worth running; they are not equally likely to succeed, and the kill lines say which.

**`smx3c9adt` — THE RHO-CORE GATE** (4 members, kimi, max effort, 180 min). This is the exact gate the
idea swarm predeclared in its own shortlist, so running it is not a new direction but the completion of
one. What is new: the earlier run had 20 cuts at k = 19..60 and one modulus each, which cannot support a
growth law. The run therefore adds (i) **dilation samples** — if S is a perfect difference set mod v then
tS mod v is one for every t coprime to v, giving many independent rulers at fixed q, each verified as a
genuine Golomb ruler before use; and (ii) the named construction trap (single-pass reduction in GF(q³)
mis-reduces degree-≥ 4 terms, so Bose verifies while Singer silently fails — reduce top-down), plus a
calibration gate that must reproduce the 20 staged cuts before any larger cut is believed.
**KILL:** the R(N) reading dies if e(k)/k or i(k)/k is bounded below by a positive constant across both
families, or if no recurrence in core size survives on the two families independently.

**`smx3c9alf` — THE B110/B114 ORDER INVARIANT** (4 members, kimi, max effort, 180 min). The object is
m*(A) = min{m : no genuine ruler at the same (k,D) shares A's level-m *position-aware* record}. **My
assessment, stated before the result:** this is the weaker of the two. The likely outcomes are that m* is
a function of the difference multiset — in which case the N = 24 fence applies unchanged and it cannot
separate that pair — or that it is a coarse function of the rho-hypergraph H_N(A), which is built from
exactly the same position-aware data. Both are written into the kill line, so the run should return a
clean answer rather than an ambiguous one. It is still worth the budget because the project currently has
**no order-sensitive invariant that survives the N = 24 fence**, and if such a thing exists this is the
cheapest place it would show up.

Neither run claims an h(N) bound. Neither is allowed to report a core or an invariant as "promising"
without the exact numbers that decide it.

## PART 77: THE B110/B114 ORDER INVARIANT IS DEAD — it is a multiset function (30 Nov, ~16:35 UTC)

**`smx3c9alf` m2 ACCEPTED** (first of that swarm), and the invariant it was built to test fails its own
predeclared kill condition.

**The computation, verified.** I re-implemented m* from the definition and reproduced m2's (6,17) numbers
digit for digit: distribution {1:1490, 2:246, 3:52, 4:20, 5:4, ∞:8}, and m* equal to the least repeated
distance on exactly 785 atoms, differing on 1035. The structural claims hold, including the one that is
easy to get wrong: m* = ∞ **exactly** on genuine rulers, and **UNDEFINED** — not infinite — on the two
pools with no rulers, where 906,192 atoms would otherwise have been recorded as infinite.

**The decisive check, run here because the report left it to another lane.** Group all atoms by their
difference multiset and ask whether m* is constant on each class:

| pool | atoms | multiset classes | classes carrying two different m* |
|---|---:|---:|---:|
| (6,17) | 1,820 | 923 | **0** |
| (7,26) | 53,130 | 26,594 | **0** |

So **m\* is a function of the difference multiset**, kill (i) fires, and the invariant cannot separate the
N = 24 pair — that pair shares a multiset by construction. The N = 24 fence applies unchanged.

The distributions now read plainly: m* sits at 1 for 1490/1820 and 37626/53130 atoms, so the statistic is
mostly "does this atom's set of adjacent pairs differ from every ruler's", a coarse bin whose value the
multiset already fixes.

**Why this negative is worth having.** It removes the most obvious candidate for an order-sensitive
instrument and states the obstruction in a form the next attempt can use: any invariant that reads only
counts of distances — however finely graded against the rulers — is inside the fence. That is the third
instance this session of fine-looking grading that carries no new information, after the summed-row
baseline (Part 69b) and the all-ones residual (Part 71b). The next instrument must read *positions of
pairs*, not multiplicities of distances, and the ρ-hypergraph is currently the only such object we have.

**Bookkeeping:** m2's prose says 992,791 rows; the four pools sum to 994,791. Its per-pool counts and
files are correct — the sentence is a typo, and the second worker's replay count should be restated.

`smx3c9adt` (the ρ-core gate) has not reported yet.

## PART 78: PART 77 CORRECTED — the invariant dies for a better reason than the one I gave (30 Nov, ~17:00 UTC)

**`smx3c9alf` m3 ACCEPTED** (second of that swarm). It refutes two sentences of Part 77, both verified
here, and supplies the argument that actually settles the lane.

### 78a. Correction 1 — m* is NOT universally a function of the difference multiset
Part 77 said it was. It is not. At (k,D) = (7,25) the **homometric quartet**

    0 3 7 10 15 16 25    0 3 9 10 13 18 25    0 7 12 15 16 22 25    0 9 10 15 18 22 25

shares one difference multiset and has **m\* = 2, 1, 1, 2** — reproduced exactly, same values. It is also
the **only** split class among the 21,248 multi-atom classes at that (k,D), so m* is nearly a multiset
function but not one. The Part 77 claim was an over-generalisation from two pools and is withdrawn.

### 78b. Correction 2 — the N = 24 pair are two RULERS, not a shared multiset
Part 77 said "that pair shares a multiset by construction". False. The witnesses live at (k,D) = (6,19),
which I confirm has exactly **40 genuine rulers**, and **both members of the pair are genuine rulers**.
Their ordinary multisets differ; what agrees is their directed modular structure. So the reason I gave for
the invariant's death was wrong even though the verdict was right.

### 78c. The reason that actually settles it
For any genuine ruler A, A matches its own level-m record at every level, so **m\*(A) = ∞**. Therefore

> **m\* cannot distinguish any two genuine rulers at all, whatever data it reads.**

The N = 24 pair are two rulers, so m* is blind to them *by definition*, not by measurement. This also
explains m3's "exclude-self" repair giving 5/5: removing the atom itself leaves every other ruler matching.
A statistic that is infinite on the set that matters cannot rank that set — which is the general lesson,
and it applies to any future invariant of the form "distance to the ruler set", not just to this one.

### 78d. Kill-line honesty, and what was not verified here
None of the three kills I predeclared fires universally: (i) holds on the two requested pools (923 and
26,594 fibres, 0 of 27,517 split) but is refuted in general by the quartet; (ii) fails outright; (iii)
fails too, since the invariant is not a function of the rho-hypergraph. m3 reports this rather than
claiming a clean kill — the right way to report a test one designed to fail.

Verified here: the quartet and its value list, the 21,248-class count and the uniqueness of the split, the
40 rulers at (6,19), and the theorem that m* = ∞ on rulers. **Not verified:** m3's claim that two atoms at
(7,26) have H₂₄ empty with m* = 1 vs 2. Under the reading H_N = {p_d ∪ p_{N−d} : d ≤ N/2} no (7,26) atom
has H₂₄ empty, so its hypergraph convention at that modulus differs from mine; that refutation rests on
its definition and the verdict does not depend on it.

## PART 79: WHY THE ORDER INVARIANT WAS COARSE — m\* is a maximum of small numbers (30 Nov, ~17:15 UTC)

**`smx3c9alf` m1 ACCEPTED** (third of that swarm). It gives the structural identity behind the
failure, and I verified it exhaustively rather than reading the proof.

**The identity.** With sorted-index, endpoint-inclusive records and a nonempty ruler set,

    m*(A) = max over genuine rulers B of δ(A,B),

where δ(A,B) is the first level at which A and B differ. One line: A matches no ruler at level m exactly
when every ruler differs from A at some level ≤ m, so the least such m is the largest individual
first-difference level. It also handles the ruler case without a special clause — δ(A,A) is undefined, so
the maximum is infinite and m*(A) = ∞. **Checked on all 1,820 atoms of (6,17): zero mismatches.**

**Why that settles the coarseness.** At (6,17) the pairwise deltas among the eight rulers take only the
values **{1, 2, 3}**. So for a non-ruler, m* is the maximum of eight numbers no larger than three — which
is why the distribution collapses onto 1 (1,490 atoms) and 2 (246) and never exceeds 5. A statistic that
is a max over a set whose internal distances are bounded by three cannot resolve anything finer, and on
the ruler set itself it is infinite. That is a better diagnosis than "it happens to concentrate".

Its counts agree with the other two lanes (777 finite equality + 8 INF/INF = 785 agreements, 1,035 strict,
fraction 207/364), the negative control is structural rather than bookkeeping (a planted level-4
separation is rejected because ruler R00 survives at level 4; level 5 is correct), and m3 replayed all 64
matrix entries and 18 partitions with zero mismatches.

**Lane status.** Three members of `smx3c9alf` have now accepted the same conclusion from three directions:
the invariant survives all three predeclared kills in general, and is useless anyway — infinite on rulers,
and among non-rulers a maximum of three-valued quantities. Part 77's reasoning is superseded by Part 78;
this part supplies the structural reason both of them were circling.

## PART 80: THE ORDER-INVARIANT SWARM CLOSES 4/4 — dead, but not for the guessed reason (30 Nov, ~17:30 UTC)

`smx3c9alf` **ended solved, all four members accepted.** The lane is closed and the verdict is unusually
clean for something that started as a suggestion with no obvious answer.

| member | contribution |
|---|---|
| m2 | exhaustive computation on all four pools; m* = ∞ exactly on rulers; **UNDEFINED**, not infinite, on the two zero-ruler pools; false m* certificate caught |
| m3 | kill (i) is **pool-restricted**, not universal — the (7,25) homometric quartet has m* = 2,1,1,2; the N = 24 witnesses are at (6,19), both genuine rulers, so ∞/∞ |
| m1 | **m\* = max over rulers of the pairwise first-difference level**; ruler-to-ruler deltas at (6,17) take only {1,2,3} |
| m4 | hostile replay of everything; **reversal theorem**: m\*(ρA) = m\*(A) always, verified here on all 1,820 atoms; scope discipline |

**The verdict.** The B110/B114 transfer **survives all three of the kills I predeclared** — it is not a
function of the difference multiset in general (refuted by the (7,25) quartet), it is not the
least-repeated-distance statistic (they differ on 57% of atoms), and it is not a function of the fixed-N
rho-hypergraph. And it is **still useless**, for two structural reasons that between them exhaust it:

1. **m\* = ∞ on every genuine ruler.** A ruler matches itself at every level. So the statistic cannot
   rank the ruler set, and the N = 24 pair — two rulers — is invisible to it by construction, whatever
   data it reads. The exclude-self repair gives 5 for both and does not help.
2. **Among non-rulers it is a maximum of small numbers.** On (6,17) the eight rulers differ from each
   other by level at most 3, so m\* is the max of eight values in {1,2,3}; the distribution piles onto 1
   and 2 and never exceeds 5.

**The lesson, stated so the next attempt can use it.** Any invariant defined as a *distance from the
ruler set* is infinite on that set and therefore cannot rank it. The next order-sensitive instrument must
be a function *on rulers* — and the project has exactly one such object, the rho-hypergraph H_N(A), which
is what `smx3c9adt` is currently testing.

**Corrections to my own record from this swarm:** Part 77 said m* is a function of the difference
multiset and that the N = 24 pair shares a multiset. Both false; Part 78 corrects them. Three of the four
members caught at least one of those two errors, and one of them (m4) explicitly asked that the
pool-restricted wording be preserved rather than generalised — which is the behaviour the house rules are
supposed to produce.

`smx3c9adt` (the rho-core gate on two larger families) is still running.

## PART 81: THE SESSION BUNDLE BUILT; NO DRIVE WRITE PATH EXISTS FROM HERE (30 Nov, ~17:40 UTC)

Owner: *"put all your work here https://drive.google.com/drive/folders/1v0qcoMcQD-V2iQD-Q897h-HJwCPiTHd3"*.

**The folder is confirmed and readable.** `embeddedfolderview` on that id returns the folder titled
**"Erdős 30 workbench"**, listing the lead's `00_LEAD_NOTE_v1…v23.md`, `00_LIVE_BOARD_v1…v23.md`, and the
run deliverables (`CAPACITY_GAP_*`, `BREATHING_BALLS_*`, …). So the target is right.

**There is no write path.** `platform_request` offers exactly two services — `magma` and `web-search` —
and an empty list of sites; GitHub is not connected (`github_not_connected`). A Drive upload needs an
OAuth credential this session does not hold. The public `embeddedfolderview` is a *read* route only, and
the file-download form needs the per-file hidden parameters. **Nothing can be pushed to that folder from
this VM**, and I am not going to route around it by other means.

**What was prepared instead.** `ERDOS30_OPENMATH_20261130.zip` at the project root, 83 MB,
SHA256 `040c1ee9ddeddf0251aec837034ae836e397a6ebfc7263ef4a65afa7e8fb7837`, containing

- `01_LEDGER/` — the ledger (Parts 1–80, this part excluded) and the board;
- `02_RESULTS/` — the Zenodo index and the Apéry-twice verification, the ladder-injection proof and data,
  the run orders, and the figures;
- `03_SWARMS/` — seven swarm directories with every report, table, certificate and hash file;
- `00_MANIFEST.md` — what changed today, what was excluded and how to rebuild it.

A 5 MB per-file cap kept it downloadable; the two exhaustive atom tables dropped by that cap are named in
the manifest with their regeneration commands. **It needs one drag-and-drop from the Files panel into the
folder** — or a collaborator with Drive access copying it, which is how every earlier deliverable reached
Drive.

## PART 82: THE RHO-CORE GATE — both conventions killed, and the calibration caveat stated plainly (30 Nov, ~17:50 UTC)

State of `smx3c9adt`: m1 ended early, **m2 and m3 both ended without submitting**, m4 still running. So the
one_sided/both_required question was never answered by the pair I expected to answer it; m3 left the
answer in its last finding (f19) before its run ended, and m4 is still building.

### 82a. THE CALIBRATION CAVEAT — NOT_COMPARABLE, and it is load-bearing
The gate I set required the builder to **reproduce the 20 staged Singer/Bose cuts at q = 19..59** before
any larger cut could be believed. **That gate was never met.** m4 built 81 Singer + 64 Bose dilated rulers
at q = 61..103 (6–10 dilations per q), verified each as modular-Sidon and integer-Golomb with top-down
finite-field reduction — and reports that **all 20 direct staged coordinate comparisons fail**. In its own
words: *"Official calibrated-family construction remains an unmet prerequisite."* m3 labels its entire
larger table `NOT_COMPARABLE` for the same reason.

**Consequence, which must not be softened:** every larger-family number below is robustness data on
independently built families, **not** a calibrated continuation of the staged 20-cut result. The staged
coordinates evidently come from a different primitive-field convention than the lex-first construction,
and that convention has not been recovered. No conclusion in this part may be quoted as if the larger
rulers were the staged family continued.

### 82b. What the larger families do show, both conventions
m3's independent replay of m4's 155 rulers, all verified integer-Golomb and modular-Sidon:

| convention | min ν/k | where | direction |
|---|---:|---|---|
| one_sided | **15/31 ≈ 0.48** | Singer q61 | all 155 have pair-matching size ⌊k/2⌋−1 |
| one_sided | 29/61 ≈ 0.48 | Bose q61 | — |
| both_required | **13/72 ≈ 0.18** | Singer | best-of-17 deterministic greedy packings, **not proven maximum** |
| both_required | 13/73 ≈ 0.18 | Bose | — |

Every matching is an explicit witness, so each row implies e_min ≥ ρ ≥ ν and i_min ≥ 2ν **regardless of
optimality**. Checked here independently on three rulers: both_required ν/k = 0.167, 0.214, 0.375, and
the one_sided identity ν = ⌊k/2⌋−1 holds on all three, consistent with m3's 155.

### 82c. What is proved, what is computed, what is open
- **PROVED (universal, one_sided):** e_min ≥ L/[16(k−1)] ≈ k/32, so o(k) cores are impossible for every
  Golomb ruler under the one-sided reading (Part 82's predecessor, m3 f15; I verified the rank identity
  L = n₂+2n₃+4n₄ exactly on four rulers).
- **COMPUTED (both_required, NOT calibrated):** ν/k ≥ 13/73 ≈ 0.18 on 155 larger rulers, hence linear
  cores under that reading too. Linear, then, but by computation and on non-staged families.
- **OPEN:** a universal proof for the both_required convention; and any calibrated reproduction of the
  staged 20 cuts at 20–60 marks. Neither is claimed, and the second is the reason the first matters.

**The gate's verdict either way:** the ρ-core reading of R(N) is dead. One-sided, by theorem; both_required,
by computation on robustness data. The core survives as a compression diagnostic only — which is exactly
what the predeclared kill said would happen if no o(k) core existed.

## PART 83: THE RHO-CORE SWARM ENDS EXHAUSTED — final verdict, and a verified correction to Part 73 (30 Nov, ~18:20 UTC)

`smx3c9adt` ended **exhausted**: all four members used their budget without filing a formal solution, so
nothing was accepted. That is a bookkeeping outcome, not a null result — the findings contain the answer,
and one of them corrects a claim this ledger already carries.

### 83a. THE GATE IS KILLED, under both readings of the hypergraph

| reading | evidence | grade |
|---|---|---|
| **one_sided** | e_min ≥ L/[16(k−1)] ≈ k/32 for **every** integer Golomb ruler; i_min ≈ k/16 | **PROOF** |
| **both_required** | ν/k ≥ 13/72 ≈ 0.18 (Singer) and 13/73 ≈ 0.18 (Bose) over 155 rulers at q = 61..103 | **COMPUTATION, NOT COMPARABLE** |

The proof (m3 f15): with L = C(k,2) − 1 and the rank identity L = n₂ + 2n₃ + 4n₄, m ≥ L/4; every mark has
degree ≤ k − 1; a maximal matching's vertex union (≤ 4ν marks) meets every edge, so m ≤ 4ν(k−1); hence
τ ≥ ν ≥ L/[16(k−1)]. I verified the rank identity **exactly** on four rulers (6, 8, 14 marks, including the
14-mark optimum: L = 90 = 32 + 2·13 + 4·8) and confirmed ν and τ sit above the bound in each.

**So o(k) cores are impossible.** The ρ-core reading of R(N) is dead; the core survives as a compression
diagnostic, which is exactly what the predeclared kill said would happen.

### 83b. The calibration gate was NEVER met — 0 of 20
m4 built 90 Singer + 65 Bose dilated rulers at q = 61..103, verified modular-Sidon and integer-Golomb with
top-down reduction, and **all 20 direct staged comparisons fail**. The staged coordinates come from a
different primitive-field convention which was not recovered. Every larger-family number in 83a is
therefore robustness data on independently built families and must not be quoted as the staged 20-cut
result continued. m4's own framing: *"noncomparable-sample linear-kill observation, NOT owner gate
discharge."*

### 83c. VERIFIED CORRECTION TO PART 73 — the archived cores were necessary but not minimum
Part 73 recorded, for the q = 19 cuts, a "necessary nine-edge core" (Bose) and 6 edges / 23 incidences
(Singer). Necessary is right; **minimum is not.** m4's final finding claims the true minima, and I
recomputed both from the holdout rulers with an independent hitting-set formulation — a subfamily C has
τ(C) = τ(H) exactly when C meets the edge-set missed by every (τ−1)-subset of marks, so the minimum core
size is the minimum hitting set of those constraints:

| cut | edges | τ(H) | archived core | **true minimum (verified here)** |
|---|---:|---:|---|---|
| Singer q19 | 29 | 4 | 6 edges / 23 incidences | **4 edges / 15 incidences** |
| Bose q19 | 29 | 5 | 9 edges / 35 incidences | **7 edges / 25 incidences** |

Both of m4's numbers reproduce exactly. **Part 73's cores stand as necessary cores and are withdrawn as
minima**; anyone quoting "nine-edge core" for Bose q19 should now quote 7.

### 83d. What remains open, stated so it is not lost
1. A universal proof for the `both_required` reading — 83a's proof covers `one_sided` only.
2. Any calibrated reproduction of the staged 20 cuts at 20–60 marks, without which the both_required
   evidence stays at robustness grade.
3. m4's larger-table counts carry no second-worker replay (m2 and m3 had both ended by then); it says so
   itself, and I verified only the two q = 19 minima above.

No h(N) claim anywhere in this lane.

## PART 84: THE SINGER-GAP PACKAGE — final swarm launched, and what "finishing it off" can honestly mean (30 Nov, ~18:50 UTC)

Owner: *"final swarm on it all now see what we can do, big swarm to finish it off finally"*, with the
35-page `01_Singer_Gaps_Review (1).pdf` attached.

### 84a. What the document actually is
An **audit of an earlier Singer-gap report**, not that report. Its own status line: *"The uniform
logarithmic gap bound remains unproved. Erdős problem 30 is not solved by this package."* Its substantive
claims:

- **A theorem that the alleged 3/2 ceiling is false.** For cyclic P_j ⊂ ℤ/d_j with |P_j| = s_j, all nonzero
  difference multiplicities ≤ n_j, μ_j = d_j/s_j → ∞ and n_j d_j/s_j² → 1, one has
  lim inf G(P_j)/μ_j ≥ 3/2 + ε for an absolute ε > 0. Proof: a stationary limit of five normalised gaps,
  the capacity inequality Σ_{r≤h} ν_r ≤ Lebesgue, a bathtub induction forcing ν_r = Unif[r−1/2, r+1/2],
  then Z_j = e^{3πi(S_j−j)} with E|Σ_{j≤5}Z_j|² = 6 − 20/π < 0.
- **A quantified version**: 3/2 + 10⁻⁶⁰, eventual, with rational error bounds and π < 22/7.
- **Seven repairs** to the earlier report, all of which invalidate intermediate claims rather than the
  target: the support formula s = k − (n−1)/2 (needs fibres ≤ 2; fails at q=32, d*=151 and q=243), flat
  autocorrelation belonging to f not 1_P, the packing relaxation not capping full pair constraints, ord_d(q)
  dividing 3 not 3e, the empty-window indicator needing 1_P, the unit-covering dual needing gcd strata, and
  Riemann-sum |c_d(t)| ≤ τ(d) being false (c₉₁(13) = −12, τ(91) = 4).
- **An exhaustive census through q = 500**: 114 prime powers, 98 eligible composite-v cases, 488 proper
  divisors, 1,799,332 unit projections; every row passes T_{d*}(⌈(d*/k)log k⌉) ≥ φ(d*) with exact rational
  logarithms; d* is the unique maximiser in that range.
- **A conditional transfer**: a projected gap g lifts to a Singer dilate gap, and cutting gives an integer
  Sidon set of q+1 marks in at most N = v − g + 1 integers.

### 84b. My first-read assessment, before the swarm repies
The final positivity step is correct as printed: the cross term is ∫_{−1/2}^{1/2} e^{3πit}dt = −2/(3π), there
are 15 unordered index pairs, the double sum carries each twice, so 6 − 20/π ≈ −0.366 < 0. The subtle step
in the bathtub induction is not the algebra but the *source of the gap bound*: once ν₁ = Unif[1/2, 3/2],
stationarity makes **every** gap lie in [1/2, 3/2], which is what gives S_r ≥ r/2 and hence that ν_r is free
of the filled interval [1/2, r−1/2]. Read that way the induction closes. Both points are in the swarm's d1/d2
briefs.

### 84c. THE HONEST FRAMING, stated before any result
This is a **lower-construction** lane. It can push h(N) up from below; the prize h(N) = √N + O_ε(N^ε) is an
**upper** bound, and nothing in this package can prove it. A large M(q) makes h(N)/√N approach 1 more slowly
from above — it cannot make the statement true. So "finish it off" can honestly mean three things, and the
swarm is briefed to do all three: **verify the package to house standard** (the theorem, the repairs, the
census), **state exactly what it delivers** (the transfer inequality, row by row, in exact arithmetic), and
**decide whether the open target M(q) ≥ c(d*/k) log k is reachable** — the document itself shows the
aggregate relaxation cannot force it, via the stationary process X_i = 1 + U_{i+1} − U_i whose block sums are
Lebesgue-dominated at every scale, so any proof must use finite incidence or algebraic information.

`smx3fpocp` launched: 8 members, moonshotai/kimi-k3.1-pro, max effort, 180 min, directions d1–d8 (theorem
audit, quantitative audit, small/exact census, large census, transfer, open target, hostile audit of the
repairs, synthesis).

## PART 85: THE SINGER-GAP SWARM CLOSES 6/8 — and the out-of-sample row verifies (30 Nov, ~19:40 UTC)

`smx3fpocp` **ended solved, 6 accepted** (m1, m2, m3, m4, m5, m8). m6 and m7 ended without
submitting, but both filed substantive findings first, and m6's is the most valuable single item in
the package.

### 85a. What the audit established
| element | verdict | basis |
|---|---|---|
| **(A)** 3/2 is not a ceiling for projected supports | **PROOF confirmed** | m1, line by line; I checked the positivity chain independently |
| **(B)** quantified 3/2 + 10⁻⁶⁰ | **verified exactly** | m3; I recomputed both fractions — error 7800060000001200000000000001/2.5·10²⁸, margin −0.05163396363631564 |
| **(C)** seven repairs | **confirmed by two members** | m7 + m2 cross-replays: fibres 2,2,2,3,3 at q=4,7,9,16,32; q=32 s=31 vs formula 30; q=243 s=241 vs 238; q4 Stab={1,2,4}; q9 Stab of size 6 with ord₁₃(3)=3 |
| **(D)** census | **reproducible at both ends** | 16 rows at q ≤ 50 (m2, plus my own q=7 and q=13 recomputation) and q=289/343/361 (m4, plus my own full unit enumeration: M = 1152/1466/1601, T = 1860624/4243536/4269780) |
| **(E)** transfer | **exact** | m5; the printed formula is (q−1+g)/(q+1+√N), parentheses lost in extraction |

### 85b. Two results that change what the package is
**1. The transfer is dominated by the raw gap, not the projected one (m8).** G_U ≥ g, so cutting at the
actual gap gives N₀ = v − G_U + 1 ≤ v − g + 1. At q = 4 the projected gap 3 gives N = 19, but the raw gap of
UD in ℤ/21 is 10, giving **N₀ = 12** — 5 marks in 12 integers instead of 19, excess 0.641 → 1.536. And the
raw gap grows: over all dilates, q = 5…23 gives 14, 22, 48, 56, 91, 98, 128 against averages 5.17…23.04, a
ratio climbing 2.71 → 5.56 and ~~tracking ~1.7·(v/k)·ln k~~ (**Corrected 1 Dec 2026 (housekeeping; master record v1 §8, on light-ledger-lean handoff/erdos30 results/master_record/):** superseded by Part 86: the normalised ratio rises 1.58 → 3.31 for q = 16..4096 and the earlier constant range is withdrawn). **If G_U ≥ c(v/k)log k were provable, the transfer
would give a logarithmic excess — and it would bypass the projected-gap target entirely.** The trivial bound
G_U ≥ v/k already reproduces m5's census range E_q ∈ [0.51, 3.52].

**2. The first out-of-census row verifies (m6, and my full replay).** q = 1024 = 4⁵: v = 1,049,601,
d* = 349,867 = 7·151·331, φ = 297,000, r = 2367. I rebuilt every unit myself with numpy over all 297,000
units and obtained **M = 5391 and T = 94,832,040**, matching m6 to the digit, after confirming |D| = 1025 and
that all 524,800 ordered pairs hit distinct residues. So the log-threshold pattern holds out of sample:
M/r = 5391/2367 = 2.28, inside the census band 1.22–3.10. The next untested q = 4ᵐ is 4096.

### 85c. FINAL VERDICT ON THE PACKAGE, and on the prize
This is a **lower-construction** lane and it remains one. Nothing in the package can prove
h(N) = √N + O_ε(N^ε), which is an upper bound; the census delivers a *bounded* excess (0.51 to 3.52 marks
across 98 rows) and cannot deliver more without a growth theorem.

The package's honest contribution is three things: **a corrected relaxation theorem** (3/2 is not a
ceiling; the earlier report's barrier was an artefact of reading a lower bound as an upper one),
**a reproducible finite census** through q = 1024 with exact rational thresholds, and **a transfer whose
right statement is the raw-gap one** — which, accidentally, points at a cleaner question than the one the
package was built around.

**The live question, restated:** prove that the maximum cyclic gap of a Singer dilate in ℤ/v exceeds its
average v/k by a factor c·log k. That is a pseudorandomness statement about difference sets. It is not
addressed in the package, it is not proved here, and its finite evidence is seven values of q plus the
q = 1024 row. If it is true and provable, it gives h(N) ≥ √N + Ω(log N) — a lower-order improvement, still
not the prize. If it is false, the raw-gap route dies and the projected-gap route is the only one left,
with its own unproved log target.

**Still open, recorded:** the middle of the census range (q = 60…280 and 380…500 except the named rows) is
document-reported only; the q = 1024 units' full row was verified by m6 and by me but not by an independent
second worker with their own code; and q = 4096 is untested.

## PART 86: THE RAW-GAP SWARM CLOSES 7/8 — question well posed, four routes shut, answer still open (30 Nov, ~20:40 UTC)

`smx3h8wol` **ended solved, 7 accepted** (m1, m2, m3, m5, m6, m7, m8). This was the swarm built to test
the question Part 85 handed forward, and it did what a swarm should do: it made the question precise,
closed four ways of attacking it, and left it open with the evidence in far better shape.

### 86a. The question, now well posed
For a Singer set D in Z/v (v = q²+q+1, k = q+1) and any unit U, let G_U be the largest cyclic gap of the
dilate UD, and A_v = max over units. **Is A_v ≥ c (v/k) log k for an absolute c > 0?** The difference-set
property alone gives only 3q/2 (86b.1); everything above that is pseudorandomness.

### 86b. Four routes closed by argument, not by exhaustion
1. **λ = 1 alone caps at 3q/2.** Consecutive gaps are distinct, so G ≥ (v + k(k−1)/2)/k = ⌊3q/2⌋+1, and that
   is optimal from gap multiplicities alone (m8; independently derived and attributed to Gupta's Lemma 2,
   arXiv:2607.07931v2, by m7). Verified by me on every dilate at q = 5…23. My data shows the gap between
   this floor and reality: at q = 23 the bound is 35, the SMALLEST max-gap over dilates is 61, the largest 128.
2. **Fourier/Gauss completion is vacuous.** It succeeds only near q^{5/2} log q, which exceeds v = q² (m1).
3. **Two moments are insufficient** — an explicit two-point law matches them (m1).
4. **Symmetric Minkowski is vacuous** for q ≥ 5, despite the anchored rank-q lattice having det = v^{q−1} (m3).

### 86c. The transfer is a theorem; the growth is not
Cutting a dilate at a gap of length G gives an integer Sidon set of k marks in N = v − G + 1 integers, so
h(N) ≥ q+1 and h(N) − √N ≥ ½ + (c/2) ln q + o(1) if G ≥ c(v/k) ln k. Verified concretely: at q = 7 the
raw cut gives 8 marks in **36** integers (excess 2.000) against the projected route's 50 integers
(excess 0.929). The transfer holds for any (v,k,1) set, any dilate, endpoints retained (m6, verified by me).

### 86d. The table, and who checked what
A_v reproduced **independently by me** at q = 2, 3, 4, 5, 7, 8, 11, 13 (4, 7, 10, 14, 22, 28, 48, 56),
q = 16 (72, from my own GF(2^12)), q = 29, 31, 32, 37, 41, 43, 47 (191, 209, 198, 261, 326, 297, 342), with
q = 32 verified separately in GF(2^15). Second-worker-vouched only, not coordinator-verified:
q = 64, 256, 1024, 4096 → 568, 3454, 22134, 112664.

The normalised ratio A_v/((v/k) ln k) at the powers of four: **1.58, 2.13, 2.43, 3.12, 3.31** for
q = 16, 64, 256, 1024, 4096. It rises, with narrowing increments. **Neither a constant nor a divergence is
established**, and m5 reports c_LS = 1.9078 as a fit over ten values with spread 1.768–2.126 while
explicitly declining to claim a universal fit. My own earlier "[1.6, 1.9] range" was wrong and is withdrawn
— my own q = 41 value already gives 2.13.

### 86e. Verdict
**OPEN.** No proof of logarithmic growth; no bounded-gap family found; and — importantly — none ruled out.
The small-order hunt is reproducible (worst-unit gaps at q ≤ 13 are what the Singer representatives give,
checked by me at eight of nine orders; q = 9 needs GF(3^6) and was not checked here), and the empty cases
q = 6, 10, 12 are theorems (Bruck–Ryser–Chowla; Lam–Thiel–Swiercz), not search failures.

What a proof would buy, stated exactly: **h(N) ≥ √N + Ω(log N)**, a lower-order gain in a lower
construction. It is not the prize, and no one in this swarm claimed otherwise. The best next experiment,
on m5's recommendation: full occupancy and factorial-moment structure at q = 64, since the maxima are now
established and what a proof needs is the correlation structure underneath them.

## PART 87: TIMESTAMP CORRECTION — the session ran overnight; read the part labels as order, not clock (1 Dec 2026, 07:40 UTC)

**Checked against `date -u` and the file's own mtime: the wall clock now reads Tue 1 Dec 2026 07:40 UTC, and
the last write to this ledger before this line was 30 Nov 2026 17:28 UTC.** The part headers from Part 66
onward carry *estimated* times ("30 Nov, ~13:20 UTC" and so on) that I derived by adding guessed intervals
to the one real reading taken at the start of the session (30 Nov 12:41 UTC). Those estimates drifted, and
the swarm runs continued well past the point where I stopped re-reading the clock.

**What to do with them:** treat every "Part N (30 Nov, ~HH:MM UTC)" label as an ORDERING MARKER, not a
clock reading. The true date of this line is 1 December 2026, 07:40 UTC, and the work described in Parts
80–86 was finished before it. No content is affected — every number stands — but no part time from 66
onward should be quoted as if it were measured.

**The rule, restated for future sessions:** take the time from `date -u` at the moment of writing, never
from an estimate, and re-read it after any long swarm interval. This is the second occasion in this
project's history that invented ledger times have had to be corrected; the first is recorded in the
project memory and this one is the same mistake repeated.

**Session state at this line.** No swarm is running. `smx4e04ys` (the q = 64 moment experiment) was launched
at this time. The upload bundle is rebuilt through Part 86 and will be rebuilt once more to carry this
correction. Everything else stands as recorded.

## PART 88: THE q=64 MOMENT EXPERIMENT — the moment route is a fixed-q instrument (1 Dec 2026, 08:10 UTC)

`smx4e04ys` ran the experiment Part 86 handed forward. **Seven of eight members accepted** (m1, m2, m3, m4,
m5, m6, m7); m8 had not filed when this part was written. The answer is negative and cleanly measured.

### 88a. The question, and the answer
Does a Bonferroni/moment argument certify an empty window at the log threshold L ≈ (v/k) ln k, with an
order that stays bounded as q grows?

**No.** At L = r(q) the first positive odd raw-window order is **5, 7, 11** at q = **16, 32, 64**; at
L = A_q − 1 it is **9, 13, 19**. Both sequences are unbounded:
 - threshold orders grow like **q^0.57**
 - near-maximal orders like **q^0.54**
 - a distinct cross-unit statistic like **q^1.80** (26, 86, 316)

Three points give a trend, not an exponent law, and every report says so — but no power-law-growing order
can be controlled asymptotically, since each added moment needs joint empty-window probabilities one
order higher.

### 88b. Why the first two moments are blind — now explained, not just observed
λ = 1 pins the pairwise difference structure, so the first two window moments of a Singer** configuration
are forced to equal those of a random k-subset. m4 confirmed this against the hypergeometric law and m1
against a two-point law fitted to the first two moments: **agreement at orders 1 and 2 for every L, first
separation at order 3** (verified here at q = 5, L = 6: F1 = 36/31, F2 = 30/31, F3 = 72/155,
δF3 = −528/155). Third order sees the structure; it does not certify a gap.

### 88c. What was verified independently here
- **The occupancy table at q = 64** (274,626 cells) is the best-verified object in the lane: m2, m4, m7 and
  I each rebuilt it. My own GF(2^18) scan gives Gmax = 568, N0(567) = 36, N0(268) = 129,996 — all exact.
- **The mean max gap** over all 2592 units is exactly 21953/72 = 304.9028, against a random-model mean of
  302.78: the Singer family is statistically ordinary at this scale.
- **The cross-submission normalisation worry** m2 raised (raw all-unit counts versus divide-by-3 coset
  counts) I checked directly: N0(64)/2592 = 1507, and m6's probability 1507/4161 is exactly
  N0(64)/(2592 × 4161). The two tables agree on the raw normalisation.
- **The players and the controls**: m3 and m5 independently produced the scaling sequences; m7 replayed
  every main lane and matched my N0 values; every lane caught its planted false certificate, the
  tempting one being N0(568) > 0.

### 88d. Verdict, and the one question left
The moment route is a **fixed-q instrument**: it certifies a gap at every fixed q and cannot do so
uniformly. What remains is not another order — it is the **exact zero-free finite-support moment LP/dual at
log-scale lengths**, which m1, m3, m5 and m7 all independently name. If its value is zero there, the
moment class closes; if positive, it gives the true least certifying order rather than a Bonferroni upper
bound. That is the only construction this lane has left, and it is a bounded computation rather than a
search.

No h(N) claim anywhere: even a positive answer gives h(N) ≥ √N + Ω(log N), a lower-order gain in a lower
construction.

### 88e. Closure — 8/8, and the uniform order
`smx4e04ys` ended **solved, 8 of 8 accepted**. The last member (m8) supplies the sharpest single statement
of the run: **order 19 is the minimal order that is uniformly positive across every window length at
q = 64** — verified here by taking the maximum of the per-length first-positive order over all L ≤ 568,
which is exactly 19, with no L ≤ 567 carrying a negative permanent bound. So at q = 64 one computation
suffices instead of a ladder.

**Citation discipline, adopted:** quote **11** for the log scale (the only asymptotically relevant claim),
**19** as the uniform order at q = 64, and **3** only for the two-point separation — a statistical
distinguishability fact that certifies no gap. Three different claims about three different objects; the
confusion between them is the easiest way to misreport this lane.

**Lane status after this run.** The moment route is a fixed-q instrument, measured rather than argued:
orders 5, 7, 11 at the thresholds for q = 16, 32, 64 (≈ q^0.57), 9, 13, 19 near the maxima (≈ q^0.54), and
a distinct cross-unit statistic at 26, 86, 316 (≈ q^1.80). General-q growth is OPEN and is what the next
run should attack; the exact zero-free moment LP at log-scale lengths remains the one bounded computation
that could close the class.
