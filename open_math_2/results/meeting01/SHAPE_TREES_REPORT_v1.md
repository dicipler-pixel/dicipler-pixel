# Shape-tree worker report v1: Erdős 30 (27 Nov 2026)

Folder: `/home/claude/work/erdos30-workbench/notes/balls-and-trees/trees/`. Every number below comes from a script in this folder. Each script's first line is `# SCRIPT: NAME`, and its output sits beside it as a `.out` file.

Grades: PROOF / COMPUTATION / GUESS. Scope is given each time: one fixed object, a family, or all rulers.

## 0. Ground work and controls

- `sidon_lib.py` (SIDON-LIB-01) builds every control from its definition and checks each one by direct integer differences:
  - Singer q = 5, 7, 11, 13, 17, 19, 23
  - Bose q = 7 to 23
  - Ruzsa p = 7 to 23
  - the 312, 314 and 319 cyclic rulers. Their shortest interval cuts reproduce 203, 205 and 214.
  - optimal Golomb rulers for 4 to 16 marks
  - Erdős–Turán 2pk + (k² mod p)
  - Mian–Chowla
  - random greedy Sidon sets
  - the 31 homometric 6-mark pairs
- `census.c` (RULER-CENSUS-01) is an exhaustive C enumerator. It lists every k-mark Sidon ruler with diameter up to L, one per reflection pair.
  - Checks: it reproduces the 66,457 six-mark rulers of diameter 15 to 40. Its shortest diameter for each k equals the known optimal length for k = 6 to 12 (17, 25, 34, 44, 55, 72, 85).
  - Censuses run:
    - k=6 up to 36 (30,005 rulers)
    - k=7 up to 49 (379,548)
    - k=8 up to 60 (1,778,624)
    - k=9 up to 66 (908,211)
    - k=10 up to 72 (70,381)
    - k=11 up to 80 (1,028)
    - k=12 up to 92 (16)
- FFT rules followed (`controls_fft.py`):
  - zero-padding to at least the full linear length
  - the autocorrelation is checked to be at most 1 at every nonzero lag
  - every FFT output is rounded and re-checked against `numpy.convolve` on integers
- Prior art checked before building: the "index-gap ladder" tree I planned first (pairs of rank r as tree levels) is exactly Open Math's consecutive-scale ledger P_t, E_t (Second_Pass_Interval_Sidon_Audit.md). Pooled over scales it gives √15/4, and with optimal weights √(2+√3)/2. I did not redo it. Its two losses read in his language:
  - E_t is the symmetric end-peel ledger: L_m = D minus the diameter of the core left after peeling m−1 marks from each end.
  - P_t is the "space between": the missing short distances.

## 1. Inside-out: closing the ruler into a ring

**Shape.** Turn the interval inside out. Ask for the smallest modulus m > D at which the ruler is a cyclic Sidon set.

**Exact reading (PROOF, all rulers).**
- At modulus m > D, a wrap collision is exactly two positive differences d, d' (d = d' allowed) with d + d' = m.
- So the first ring modulus is m_min = the first hole of the sumset Δ+Δ above D, where Δ is the positive difference set. This can be computed with FFT as the self-convolution of the autocorrelation.
- A cyclic Sidon set of k marks needs m ≥ k² − k + 1. Writing g0 = m_min − D (the closure gap) gives:
  - **D ≥ k² − k + 1 − g0.**
  - If every ruler of small diameter also had a small closure gap, g0 = O(k^(1+η)), this would be the prize's upper side.
- With deletions: for every m > D, (k − c(m))(k − c(m) − 1) ≤ m − 1. Here c(m) is the fewest marks whose deletion kills all wrap collisions at m.

**Kill condition (written before the run).** The route dies if near-extremal rulers (diameter within 2 of the optimal length) can have g0 of order D. Separately, it is useless for telling near-extremal rulers from ordinary ones if g0 does not track D at fixed k.

**Result (COMPUTATION).**
- **The ring reading names each algebraic family's own modulus exactly.** Singer cuts have defect m_min − (k² − k + 1) = 0, so the certificate is exact. Bose has defect q − 2, Ruzsa 2p − 3, and the 312, 314 and 319 rulers give m_min = 312, 314 and 319 (`controls_fft.out`).
- **It fails on true optimal rulers that are not cuts of a ring.** The optimal 13-, 15- and 16-mark rulers have m_min = 206, 293 and 347, about 2D. Their defects are 49, 82 and 106.
- In the censuses, the median g0 is about D at every k. The correlation between the rank of D and the rank of g0 at fixed k lies between −0.28 and +0.14. Few near-extremal rulers are ring cuts: 2 of 24 at k=8, 1 of 9 at k=9, 0 of 13 at k=11 (`closure_census.out`, `two_paths_reflection.out`).
- The deletion certificate (`ring_cover.py`, exact minimum hitting sets) misses D by 36, 64 and 70 on the optimal 13-, 15- and 16-mark rulers. That is more than k, because each deleted mark costs about 2k.
- **Killed as a route** (scope: all rulers; the counterexamples are the optimal 13-, 15- and 16-mark rulers). It survives only as an exact certificate for perfect-difference-set cuts.
- Homometric control: g0 depends only on Δ, and it agrees within all 31 pairs. This is expected and harmless here, because homometric rulers share D.

## 2. The Kakeya feedback: does the tail control the tip?

**Mapping from his Kakeya work** (KakeyaCut / KakeyaCutCompletion / RestrictionBridge).
- Restricting to a cut cancels internal labels and keeps entering labels.
- In a ruler, the differences near D (the tail) are made only by pairs (left tip, right tip): d = D − x − y.
- So the tail is distinct exactly when the sums x+y are distinct. That holds exactly when (X−X) ∩ (Y−Y) = {0}: the tail's sum condition is the two tips' difference condition read across the cut.
- I built the loop explicitly: tips → tail occupancy → competition with the short slots → middle → tips.

**Kill condition (before the run).** The loop gives nothing new if either:
- (a) the tail condition is always implied by each tip being Sidon on its own, or
- (b) the tail lengths and the short lengths used by the pooled inequality (index gap at most U, U = floor(√(12k/5)), slots 1 to M_U) never compete for the same slots.

**Result.**
- **Leg tip → tail is never binding at leading order (PROOF, all rulers, using the classical Erdős–Turán local bound).**
  - Let X and Y be the left and right offsets. The tail count is #{d ≥ D − w} = #{(x, y) : x + y ≤ w}.
  - Each tip is Sidon, so it holds at most √t + O(t^(1/4)) offsets up to t.
  - The sum over x of a decreasing function is largest when X is packed as early as possible. That gives #{x + y ≤ w} ≤ (π/4) w + O(w^(3/4)).
  - So it is strictly below the w + 1 slots: the sum condition is implied by the two difference conditions.
  - Measured tail occupancy (maximum over w from k to D/2): up to 0.889 at very small k, and 0.39 to 0.47 for Singer and Bose at k ≥ 18. All are consistent with this.
- **Tail and short slots separate as k grows (COMPUTATION, family).**
  - The overlap measure is (D − L_U) − M_U, where L_U is the combined diameter of the first U and the last U marks.
  - It is negative (the ranges overlap) for every optimal ruler and algebraic cut with k ≤ 16.
  - It turns positive for Singer from q = 17 (k = 18), and for Bose from q = 17. For a near-extremal ruler with evenly spread marks it should grow like k² − 3Uk (GUESS, heuristic).
  - Asymptotically the tail lives near D and the short budget near k^1.5, so they cannot exchange charge in the interval. The loop gives finite-k gains at most, and none in the coefficient.
- **The loop does close in the ring** (Section 1): there the wrapped tail D − x − y lands on short slots. But closing costs either a gap of order D or about 2k per deleted mark on non-algebraic near-extremal rulers.
- **Verdict: killed for counting.** This loop gives no counting inequality stronger than treating short and long distances separately: not stronger than the two-scale bound (0.97832 concentric) or the pooled endpoint bound (√(2+√3)/2). What survives is the identity tail = tip sums ⇔ tip differences disjoint (PROOF), and the π/4 ceiling on tail occupancy.

## 3. Peel transitions (his periodic-table lesson)

- **Method.** Peel greedily from the ends, removing whichever end gap is larger. Read Γ = (D_j − D_(j−1)) / (D_j + D_(j−1)) for consecutive diameters, and Γ again for consecutive peel drops (the "transition of transitions"). Compare these with static readings that do not depend on scale.
- **Kill condition (before the run).** The idea dies if every transition statistic is within 0.05 AUC of the best static one, or if all of them lie between 0.4 and 0.6.
- **Test groups.** The roughly 300 shortest rulers at each k against 5,000 rulers at the census maximum diameter, for k = 7, 8 and 9 (`peel_transitions.out`).
- **Result (COMPUTATION, censuses).**
  - Best transition reading: the first-step Γ, AUC 0.35 to 0.38 (that is, 0.62 to 0.65 separation).
  - Best scale-free static reading: the end-gap share, AUC 0.34 to 0.38, about the same.
  - The second-order drop Γ and its sign alternation sit at 0.43 to 0.51, which is no information.
  - The one higher separator, minimum gap over mean gap (0.82 at k=9), leaks scale because gaps are integers, so I do not count it.
- **Killed.** Transitions carry nothing beyond the static end density. Near-extremal rulers have denser tips; the end ledger E_t already says this.

## 4. Two paths in one tree: a ruler and its reflection

- **Identity (PROOF).** With R = D − A, the sumset A + R equals D + (A − A) as multisets. So the sums-path of the ruler with its reflection is the differences-path shifted by D.
- Checked on 123 rulers (controls plus both members of every homometric pair) with 0 mismatches (`two_paths_reflection.out`).
- **Killed by identity.** The reflection path adds no information to differences.

## 5. What survived

- **PROOF, all rulers:**
  - the ring inequality D ≥ k² − k + 1 − g0, with g0 equal to the first hole of Δ+Δ above D, minus D
  - its deletion form
  - tail = tip sums ⇔ tip difference sets disjoint
  - the tail-occupancy ceiling π/4 + o(1)
  - A + (D − A) = D + (A − A)
- **COMPUTATION, families:**
  - The ring reading recovers each algebraic family's native modulus exactly: defect 0 for Singer, q − 2 for Bose, 2p − 3 for Ruzsa, and 312, 314 and 319 named exactly.
  - Non-algebraic optimal rulers (13, 15 and 16 marks) need m ≈ 2D: m_min = 2D − 6, 2D − 9 and 2D − 7, so Δ+Δ covers all of (D, 2D − 10] in all three.
- **Failures kept, with what they showed:**
  - the closure gap as a near-extremality detector (no correlation)
  - the deletion certificate (each mark costs about 2k)
  - the Kakeya loop as a counting gain (its two legs live in separate slot ranges)
  - peel-transition separation (no better than static end density)
  - the reflection path (an identity)

## 6. Single best surviving measurement (for the teammate to attack)

**The ring defect**

δ(A) = m_min(A) − (k² − k + 1),

where m_min(A) is the least integer m > D with no two positive differences of A summing to m.

- How to compute it: take the FFT self-convolution of the difference indicator, zero-padded to length at least 2D + 1, rounded and re-checked with integer convolution.
- It is exact and invariant under reflection.
- It satisfies D ≥ k² − k + 1 − (m_min − D) for every ruler (PROOF).
- It is zero exactly on the perfect-difference-set cuts tested.
- What to attack: on non-algebraic near-extremal rulers δ is about D/2 (49, 82 and 106 on the optimal 13-, 15- and 16-mark rulers). What makes Δ+Δ fill (D, 2D − c] with no hole?

## 7. One next experiment

For each near-extremal ruler (the optimal 13- to 16-mark rulers, and census rulers within 2 of optimal at k = 9 to 12), measure the top end of the sumset: the length c of the stretch where Δ+Δ stops covering just below 2D. That stretch is made only by tail-plus-tail sums, so it is set by the two tips. Then test whether c, or the ring defect, is governed by the end ledger E_t; a GUESS that c ≈ the combined first end gaps is the claim to try to kill.

Kill condition: if c does not track E_t (or the end gaps) better than it tracks D, the ring's top wall is not a tip feedback either.
