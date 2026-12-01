# Balls on a Sidon ruler — report v1 (27 Nov 2026)

Jeromie Beasley's balls put to work on Erdős problem 30. AI-assisted (Claude, ball worker). Everything below was run in this folder. Each script carries its kill condition in its header, written before it was run. The output files sit beside the scripts.

Grades used: PROOF (argued in full and checked on every control), COMPUTATION (measured, finite), GUESS. Scope: fixed object, family, or all rulers.

## Controls (CONTROLS-01, `controls.out`)

- **Near-extremal rulers.** Interval cuts, taking the best over the affine orbit:
  - Singer rings at q = 7, 11, 13, 17, 19, 23
  - Bose rings at q = 11, 13, 17, 19, 23
  - Ruzsa rings at p = 13, 17, 19, 23
  - the 314, 312 and 319 rings. Their cut diameters reproduce 205, 203 and 214.
  - optimal Golomb rulers, k = 8 to 14. Each was re-verified as Sidon, and each diameter matches OEIS A003022.
  - The Singer cuts reach the known optimum at k = 12, 14, 18, 20 and 24 (85, 127, 216, 283, 425).
- **Structured, half density.** Erdős–Turán sets 2pk + (k² mod p), at p = 11 to 23.
- **Ordinary.**
  - 144 random-order greedy Sidon sets at k = 12, 14, 16, 18, in windows of 2k², 3k² and 5k².
  - Mian–Chowla.
- **Homometric pairs.** All 6-mark pairs with diameter 15 to 40: there are 31 (diameters 17 to 40).
- **Dense census (added late, see below).** Every Sidon ruler with k = 8 and D = 34 to 40, and with k = 9 and D = 44 to 50.

**Instrument check (B0, `b1_b2_row_and_oneway.out`).**
- The zero-padded FFT autocorrelation equals the integer count on all 240 rulers. The worst rounding error is 1.8e-15.
- "Sidon" and "every lag off zero is at most 1" agree on all 240.
- The unpadded length-(D+1) FFT shows a repeated lag on 224 of the 240 Sidon rulers. It is the ruler closed into a ring, which is a different object. The cyclic FFT is used only where that ring is meant (B4).

## B1 — the row of balls: faces from neighbouring gap ratios

Setup: each mark is a ball and each gap is the space between. Face i has clock ratio z = g(i+1)/g(i), reflection Γ = (z−1)/(z+1), and rate r = ln z.

- **B1a (PROOF, all rulers; checked to 3.8e-15 on 178 rulers).** Faces with no line between them compose by peel addition to Γ(g_last/g_first). The static chain sees only the two end gaps; the ratios telescope. This is the same fact as SMITH-SNELL-01 S3.
- **Exact side fact.** Sidon forbids equal neighbouring gaps, so no face is ever invisible (Γ ≠ 0). This is his "two balls pushed together always leave a layer of gap", read on the faces.
- **B1b transitions.** The measures were total turning, TV = mean |r|, and reflected power per face, P = mean Γ².
  - Kill condition: near-extremal values falling inside the ordinary range at fixed k, or the real gap order sitting among its own shuffles.
  - Result: **KILLED.** At k = 12, 14, 16 and 18, every near-extremal ruler lies inside the ordinary range for both TV and P. Its TV percentile among 400 shuffles of its own gaps runs from 0.06 to 0.89.
  - What it showed: the transitions of neighbouring gaps carry no extremality signal. The lesson from the periodic table (transitions are sharper than static coordinates) does not carry over here, because a Sidon ruler's gap order is not a peel sequence.

## B2 — the one-way photon (first-order echo)

Weak balls sit at the marks and the photon comes in from the left. The first-order reflected power is |Σ e^{2ika}|², the Fourier transform of the autocorrelation.

- **PROOF (all rulers).** This is identical for homometric rulers. Checked: all 31 pairs have identical spectra.
- **Verdict.** The one-way reading only knows the difference multiset. Anything built from it inherits the smoothing-certificate cap.

## B3 — the round trip: the tail controls the tip (his Kakeya direction)

This is the heading the coordinator asked for, after his message: "think like Kakeya work — the tail controls the tip, it's a feedback".

The model: lossless balls that reflect ρ from the left and −ρ from the right, and pass τ. A photon goes in, and every echo is read by its delay. One site of round trip is one unit, so a bounce at mark a returns at delay a.

### E1 — the late echo is the capacity wall

**Claim (PROOF, all rulers).** Take the three-bounce echoes that arrive later than the far ball's own echo: in at a, back at d, out at c, with delay a − d + c > D. Their delays are exactly the sites x > D where no new ball can go. The number of such paths at each delay is the number of witnesses.

Proof:
1. A site x > D is blocked exactly when x − a = c − d for marks a and c > d. The midpoint case x − a = b − x is impossible beyond D.
2. Then x = a + c − d, and x > D ≥ c forces a > d.
3. So d lies below both a and c: that is exactly the path in at a, back at d, out at c. Each step reverses.

Checks:
- The combinatorial test and the set of paths agree on all 240 rulers, with 0 disagreements.
- In the full multiple-scattering stack (ρ = 1e-3, all orders summed), the late echo divided by −ρ³ equals the path count to within 6.6e-4. That is integer-exact. The physics computes the wall.

His picture holds: "if you were a photon going through it, it would be like one tree, it just knows layers". The photon's third layer of echoes is the capacity wall past the far end.

### E2 — one way against the round trip

The one-way reading predicts as blocked only D + s, for each difference s. That is the far ball's own echo of each difference (c = D). The rest of the late echo has c < D: a right-tip offset y = D − c > 0, which blocks s = (a − d) − y. That part is the tail feeding back into the tip.

Kill conditions:
- The one-way prediction lands within one site of the true right capacity on (D, 2D].
- Homometric pairs always have equal right capacity.

Result: **SURVIVES.**
- The one-way prediction is off by more than one site on 177 of 178 control rulers.
- 27 of the 31 homometric pairs have identical one-way echoes but different right capacity. Example: [0,2,3,10,14,19] has right capacity 3, while [0,2,11,12,16,19] has 2.
- The round trip carries capacity information that the one-way reading cannot.

**E4 — mirror at the far wall (PROOF; checked).** A perfect mirror at D turns the row into A together with its image 2D − A. The cross lags of that pair are exactly 2D − (A+A): the sum set. These are the lines x + y = s that form the only joint condition for adding one ball on each side (the Open Math Walls note).
- All 31 homometric pairs have different sum sets.
- 17 of 31 have different two-sided capacity at p = 10, matching Open Math's count of 17.
- In his words: a round trip with the wall at D turns the difference reading (tip) into a sum reading (both tips together).

### E3 — does the feedback separate near-extremal rulers?

- **E3, feedback share.** Measure: tail-blocked sites divided by one-way-free sites, on (D, 2D]. **KILLED** as a separator. Nine of the 11 near-extremal rulers at k = 12, 14, 16 and 18 lie inside the ordinary range. The 2 outside (both at k = 12, both above it) are the Singer q = 11 cut and the Ruzsa p = 13 cut. Across the ordinary rulers, the share correlates with D/k² at −0.60.
  - A side result: a ruler and its reflection can differ (Singer q = 11 cut: 0.579; its reflection, the listed optimal Golomb ruler at k = 12: 0.421). The left and right tips are not the same tip.
- **B3B, echo front** F_R: the first silent late echo, which is the first site past the far end that takes a ball. Also the free fraction of the first k sites past each end. **KILLED** as a separator: every near-extremal value is inside the ordinary range at its k.
- **B3C, tail budget against tip budget (PROOF, all rulers).** The two budgets are:
  - tail: N_T = #{left-tip x, right-tip offset y, x + y < T} ≤ T, the sum condition;
  - tip: S_T = #{pairs with difference < T} ≤ T − 1, the difference condition.
  - Measured: on every near-extremal ruler, the largest N_T/T for T > k is reached at T ≈ D, where it is only the global count k(k−1)/2 ≤ D. At intermediate scales, the tail budget does not limit how crowded the tips are. **KILLED** in counting form: the feedback adds nothing beyond the trivial count.
  - The tip budget is nearly saturated on near-extremal rulers. TipFill = max S_T/T is 0.84 to 0.99 there, against at most 0.63 for random greedy rulers.
- **B3D, is TipFill structure or density?** Repaired twins (same k and D, a few marks refilled at random) exist for only one ruler. The near-extremal rulers are rigid: random refill of even 3 marks never produced a different k-mark ruler in 3,000 tries on 20 of the 21 rulers tried. On the one testable ruler (the Ruzsa p = 13 cut), TipFill sits inside its twins' range (0.773 to 0.952). The dense census (B4D) then shows TipFill falling smoothly with D. **KILLED** as a separator: it measures density.

## B4 — close the row into one ball: the seam

Close the ruler into a ring of circumference M > D. The seam s = M − D is the space between the last ball and the first across the join. s_min is the least seam that keeps the ring Sidon. This is where the unpadded cyclic FFT is the correct instrument; checked against the integer test on 28 rulers.

**PROOF (all rulers).** Two facts:
1. The ring count k(k−1) ≤ M − 1 gives D ≥ k² − k + 1 − s_min(A).
2. s_min depends only on the difference multiset, so it is equal on all 31 homometric pairs.

Consequence: if every ruler with D < k² closed with a seam of O(k^{1+η}), the prize's upper side would follow. Measured s_min/k:

| Family | s_min/k |
|---|---|
| Singer cuts | 2.75, 4.00, 4.00, 5.06, 4.90, 5.33 (holes = 0, so the seam equals k² − k + 1 − D exactly) |
| Bose cuts | 4.2 to 6.1 |
| Ruzsa cuts | 3.7 to 5.2 |
| 314/312/319 cuts | 6.6 to 6.8 |
| Optimal Golomb | up to 7.7 (k = 13: s_min = 100, with 49 holes; k = 8, 9, 11 and 13 do not come from perfect rings) |
| Ordinary rulers | 0.06 to 22 |

**Verdict.** For ring cuts the seam bound is the prize bound restated; nothing is gained. As a separator it fails: sparse rulers have tiny seams.

**B4B (PROOF, all rulers; 0 violations in 240).** The echo front never passes the seam: F_R ≤ s_min. Proof: on the ring Z_M with M = D + s_min, suppose a new ball at M collided, M − a = c − d. Then the lag from d to c would equal the lag from a to 0, and ring-Sidon would force c = 0, which is impossible.
- Equality held on 20 of 25 near-extremal rulers, 1 of 116 ordinary rulers with s_min ≥ k, and 0 of 5 Erdős–Turán sets.
- **B4D, the fair dense baseline: every ruler, exhaustively.** Equality at either end is common in all dense rulers. At k = 8 the rate is 1.00, 0.78, 0.71, 0.60, 0.48, 0.53 and 0.44 for D = 34 to 40. At k = 9, the unique optimal ruler (D = 44) does not have it.
- **KILLED** as a mark of extremality: it follows density.

**B4C, the extension wall.** The guess was that D + min(F_R, F_L) ≥ k² − k + 1 for every ruler. **KILLED**: 14 rulers fail, including the optimal Golomb ruler at k = 9 (wall −1) and 13 homometric rulers. Every Singer cut sits exactly at wall 0.

## B5 — transmission through the whole row (`b5_transmission.out`)

- **T1 (PROOF by Jensen's formula: with integer spacing, 1/t is a polynomial with no zeros inside the disk; checked).** The mean of ln T over a period equals k·ln τ², the sum of the single balls. This holds for every arrangement, including a non-Sidon one. Checked to 1.4e-15 at ρ = 0.1 and 1.9e-8 at ρ = 0.5, with the grid refined until the mean settled. Deep transmission dips need fine grids: at the first grid the error looked like 2e-2, and it fell to 2e-10 when the grid was refined 64 times.
  - At his wall, ρ = 1/√2, the worst residual is 1.4e-5. At ρ = 0.9 it is 8.3e-5. In both cases the grid hit its cap of 2^21 points, because the transmission dips reach 1.7e-18 and 8.2e-31 there. The residuals were still falling as the grid was refined; the same refinement was traced above for ρ = 0.5 and 0.9.
  - Verdict: the photon's average loss through the row is blind to where the balls sit.
- **T2 (PROOF at first order; checked).** At weak balls, Var(ln T)/ρ⁴ equals E − k², where E is the additive energy. For every Sidon ruler that is k² − k (measured: 56, 132, 182, 306, 380, 552 on the Singer cuts, and 30 on the homometric rulers). For the non-Sidon control it is 94 against 42. So T2 detects Sidon, but it cannot separate one Sidon ruler from another.
- **T3, sixth moment** E3 = #{a+b+c = d+e+f}. **PROOF (all rulers):** E3 ≥ k⁶/(3D+1), so D ≥ (k⁶/E3 − 1)/3.
  - Measured certified fraction φ of D: Singer 0.595 to 0.636; Bose 0.609 to 0.629; Ruzsa 0.560 to 0.574; the 314/312/319 cuts 0.534 to 0.583; optimal Golomb 0.606 to 0.662; Erdős–Turán about 0.36; ordinary 0.14 to 0.53.
  - It does not rise with k. **KILLED** as a route to constant 1.
  - Why (GUESS backed by the numbers): if a dense Sidon set looks uniform, 3A has the profile of a sum of three uniforms. That profile's integral of the square is 11/20, which gives φ → 20/33 = 0.606. This matches the Singer values. It is the same disease as the kernel-smoothing cap: the profile of the sum set is not flat.
- **Snell angle and total internal reflection (PROOF sketch, all rulers).** With identical balls, the incidence angle enters only through ρ(θ) and the phase k·cos θ. The angle family is the same family of spectra, re-labelled. Past the critical angle every ball is opaque or evanescent, which has nothing to do with the ruler. Open Math reached the same verdict on its Face Lab. Not pursued further.

## What survived

1. **E1 (PROOF, all rulers):** the late three-bounce echo is exactly the right-hand capacity wall, with witness counts equal to path amplitudes. Checked in the real multiple-scattering stack.
2. **E2/E4 (PROOF plus COMPUTATION):** the round trip carries capacity information that the one-way echo cannot. 27 of 31 homometric pairs share one-way spectra but differ in right capacity. The mirror at D turns the difference reading into the sum reading (both tips at once).
3. **Exact facts:**
   - Γ ≠ 0 on every face.
   - The mean log transmission is blind to the ruler.
   - The weak-ball variance of ln T is a Sidon detector (k² − k).
   - D ≥ k² − k + 1 − s_min.
   - F_R ≤ s_min.
   - The sixth-moment route is capped near 20/33.
4. **Nothing separates near-extremal from ordinary rulers beyond density.** Every separating candidate was killed by a density control: transitions, feedback share, echo front, TipFill, front equal to seam, the extension wall.

## Best surviving measurement (for the shapes-and-trees teammate to attack)

**The late-echo wall.** For a ruler A on [0, D], define the late echo L(x) = #{(a, c, d) in A³ : d < a, d < c, a + c − d = x} for x > D. This is the third-order echo amplitude at delay x, divided by −ρ³.
- Right capacity in a window (D, D + w] is exactly #{x in the window : L(x) = 0}.
- Split L = L₁ + L_tail. L₁ is the c = D part, the one-way echo of the far ball (x − D a difference). L_tail is the part with c < D.
- The open question: on near-extremal rulers, does L_tail fill the holes that L₁ leaves near the tip?
- In the prize's capacity form: for a seed of about √N marks in a window of N sites, is the number of silent late-echo sites at most N^ε?
- Scope: all rulers; the identity is a PROOF. Grade of the open question: unknown.

## The one next experiment

Run the late-echo wall on the **complete dense census** (B4D style: every k-mark ruler with D within a few sites of the optimum, k = 8 to 10). Count silent late-echo sites in (D, D + w] for w = k, 2k and k^{3/2}, split by L₁ and L_tail. Write the kill condition first: if the number of silent sites grows with D at fixed k as a pure function of D (the same at equal D for every ruler), the wall is density alone.

This is the experiment that would show whether the tail's feedback ever pins the tip harder than counting does. Every separating candidate above died exactly on that question.

## Files

`sidonlib.py`, `controls.py` (`controls.out`), `b1_b2_row_and_oneway.py`, `b3_echo_tail_tip.py`, `b3b_echo_front.py`, `b3c_tip_budget.py`, `b3d_tipfill_dense_baseline.py`, `b4_ring_seam.py`, `b4b_front_vs_seam.py`, `b4c_extension_wall.py`, `b4d_dense_census.py`, `b5_transmission.py`. Each has its `.out` beside it.

Prior art:
- The first-order echo as autocorrelation, Jensen's formula and the mean-log-transmission theorem for commensurate stacks are textbook.
- Ring cuts of Singer, Bose and Ruzsa sets and modular Golomb rulers are classical.
- Higher-energy moment bounds for Sidon sets are known to give constants below 1.
- The two-sided wall lines are Open Math's.
- New here: the exact late-echo identity (E1), the round-trip/homometric capacity split (E2), and F_R ≤ s_min, as readings in his ball picture. These are not new mathematics in themselves.
