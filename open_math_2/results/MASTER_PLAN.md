# Master Plan — Sidon walls, capacity, and the six moduli
**Session date 2026-11-27 · three completed swarms (smwzciamz, smwzekmh7, smwzhz6tf) · 20 accepted member solutions, all referee-verified · prepared for Jeromie + GPT**

## 1. Where the programme stands

**Cyclic (working-example layer).** Target 314 is closed: $\delta(314)\le2$ via the rounded-Bose construction with shared phase — Bose17@288, delete $\{1,174\}$, $x=25(a-1)\bmod 288$, nearest-round $f_p(x)=\lfloor(314x+p)/288\rfloor$, $120\le p\le201$ (82 phases, boundaries at source positions 228 and 247). Kernel-checked Lean witness (axioms `[propext, Quot.sound]`), independently counted by GPT, m10, m12, and the coordinator. Bonus: $\delta(272)=0$ (Ruzsa), $h(201)\ge16$, $h(206)\ge16$. **Open: 308, 309, 310, 311, 315, 316.**

**Interval (prize layer).** The capacity instrument is fully formalized: a seed-uniform capacity bound on every $\lfloor\sqrt N\rfloor$-mark seed is *equivalent* to $h(N)\le\sqrt N+C_\varepsilon N^\varepsilon$. The wall instrument is formalized in Lean (Wall, Cross, DoubleLeft, DoubleRight; outside ⟺ $x+y\in A+A$) and is a complete seed identifier at padding 23. The literature coefficient chain: 0.98183 published ([CHO25]) → 0.94304 for $k\ge483$ ([COT26], **Corollary 1.2**, arXiv:2610.36207) → 0.94349 (Hou–Zhao [HZ26]) → 0.9428095* (Akwei [Akw26], m=1024) and 0.942809491151629 (**Varlamov [Var26]**, independent exact-integer certificate — SHA-256 `fece8394…f80ab` identical to the certificate.json this programme verified) — with the barrier $ab\ge8/9$, i.e. $\sqrt{ab}\ge2\sqrt2/3$, now a **verified theorem for the whole certificate class** (Akwei's 16 Nov 2026 preprint, independently checked twice here; earlier limit claim Chen). **The prize itself is untouched; the fences around it are now exact.** *v = 134 prior art (owner correction, verified): OEIS A260999 (Cariboni) gives a(134) = 10 and Buratti–Stinson 2020 (arXiv 2007.01908, Table 1) lists v = 134 as a non-existence case for k = 11 — the once-proposed lemma C(v) ≥ B(v) − 1 is refuted by the published record at v = 134; credit those tables.*

## 2. Verified results ledger (grade, owner, one-line scope)

| # | Result | Grade | Owner | Scope limit |
|---|---|---|---|---|
| 1 | 314 witness + Lean certificate | PROOF (kernel) | m2/m6 discovery, m12 cert | finite; $C(314)$ exact max unknown |
| 2 | Shared-phase mechanism + MRV width-6 exhaustion of 4 template families | COMPUTATION (complete domains) | m2 | carry domain only, no global negative |
| 3 | $\delta(272)=0$ (Ruzsa 16-mark) | PROOF+COMPUTATION | m3 | — |
| 4 | $C(v)$ exact for $2\le v\le100$ | COMPUTATION (complete) | m4 | census only |
| 5 | Affine-symmetry obstruction at all 7 targets | PROOF+COMPUTATION | m9 (reproduction) | excludes symmetric witnesses only |
| 6 | Rank-4 spectral counterexample at 312 (parity intensity 20) | PROOF+COMPUTATION | m5 | spectral relaxations only |
| 7 | Transport theorem (arbitrary lifts), $C(v)\le h(v)$, $h(N)\le C(2N-1)$ | PROOF (Lean) | m13 | one direction only |
| 8 | Cut diameters 203/205/214; $h(204),h(206),h(215)\ge16$ | COMPUTATION | m13/m2/m7 | affine cuts only |
| 9 | Capacity reformulation + double-count criteria | PROOF | m6 (capacity) | needs uniform cap bound to bite |
| 10 | Averaging shortcut dead at fixed $s$; $M_s=\binom Ns(1-O_s(1/N))$ | PROOF | m6 | fixed $s$ only |
| 11 | Certificate zoo exact on all 6 controls (clique/hybrid, LP, inertia, degree/link, bins) | PROOF+COMPUTATION | m10,m5,m8,m1,m7 | seed-wise, not uniform |
| 12 | Obstruction syntax: 3 pair + 2 triple + 1 quadruple forms | PROOF | m4 (capacity) | — |
| 13 | No-go: isomorphic pair shadows, capacities 3 vs 2 | PROOF+COMPUTATION | m2 (capacity) | pair-only instruments |
| 14 | No-go: fixed-$s$ capacity $\Omega(N^{1/3})$; $W\subseteq F(B)$ | PROOF | m9 (capacity) | fixed $s$; $F(A)\subseteq[-D,2D]$ |
| 15 | No-go: $\mathrm{cap}/\alpha(G_2)\to0$ for $s=o(N^{1/4})$ | PROOF | m9 (capacity) | excludes $s\sim\sqrt N$ |
| 16 | Wall theorem (outside ⟺ $x+y\in A+A$), Smith ratio, affine transport | PROOF (Lean) | m4 (walls) | one mark per side |
| 17 | Wall signature injective on 66,457 rulers at padding 23 (exact minimum) | COMPUTATION (complete) | m9 (walls) | this census only |
| 18 | Loss algebra $\binom{c_1^{out}}2-c_2^{out}=W+E_{LL}+E_{RR}$; $W_{p+1}-W_p=m$ | PROOF | m6/m1 (walls) | refutes absolute uniform loss |
| 19 | Sum support $A+A$ determines the seed; 31 pairs are difference-homometries | PROOF | m8 (walls) | — |
| 20 | Even-modulus ledger $S=H+T+P$; affine-$\mathbb F_2$ 2-lifts | PROOF | m16 | — |
| 21 | Attributed smoothing certificate 0.942809491151629 | COMPUTATION (verified) | m7 (cyclic) replay; framework Hou–Zhao Thm 2.1; kernels Akwei V6 App. D; **certificate authored by Varlamov [Var26] — SHA-256 `fece8394…f80ab` identical to the verified certificate.json per Tao's constants page 5a**; earlier 2√2/3 limit claim Chen | attributed, not originated |

## 3. Materials ledger — what you gave, and what it did

| Artifact | Used? | Contribution (evidence) | Unmined depth |
|---|---|---|---|
| **Operator-First Atlas v5** (211 bridges, 8 strata, web map) | **partially — this was our gap** | B35 (Wall→Memory) → m14's block-projector reading; B55/B9/B27 → m14's measurement geometry; B132 → m5's parity reading; Four Methods card → m16's ledger/lift/recurrence results | **196 of 211 cards never opened.** Coordinator's mining pass (this turn) extracts all card bodies to `results/atlas_cards_v5.json` and flags live candidates: **B18 (T)** "capped capacity forces full dimension" ≈ the uniform-capacity question; **B141** "gapped census obeys an area law, reads the boundary" ≈ m9's $F(A)$ band; **B17** "overflow builds the wall" ≈ the wall-loss phenomenon; **B72** reciprocal-gap compliance ≈ wall sensitivity; **B73** derived exponents; **B77** "threshold statements safe, extremal ones on a moving floor" = the grade discipline; **B102** ratio-ladder + anchor; **B95** threshold profiles; **B117** extremal rigidity (swaps only); **B131** two-probe + sum-rule bracketing |
| **One Tree, Every Shape** kit | partially | m13's static audit (length distortion, lost endpoint labels) — informed the "labels survive representation change" discipline that became the transport theorem | solver never run end-to-end |
| **Sidon Face Lab** (5-mark) | yes | m10's rigidity diagnosis: integer spacing defeats continuous wall escapes | per-seed only |
| **Sidon Reciprocal Atlas** | yes | controls loaded; m5's parity-curvature reading; m2 used its failure notes | folding machinery unmined |
| **The Moment Ladder** | partially | m13: odd rungs survive cancellation — informed the signed-ledger design; no atomic calculation rerun | the even-rung cancellation warning maps to the $E_{LL}/E_{RR}$ terms we found |
| **Centre Is Always in Flux** (Parts I–VI) | yes | the grade system (PROOF/COMPUTATION/GUESS) governed every report and this ledger | open sections not systematically cross-checked |
| **Sidon Four Methods** | yes, deeply | m16: Mirzakhani recurrence, Lisi 43,362/6,720/36,642, Scholze affine-$\mathbb F_2$ lifts, Hairer ledger $S=H+T+P$ — plus the correction that the card's odd $E=T+2P$ model is blind to antipodes at even $v$ | the corrected ledger is now the tool |
| **Viazovska–Piccirillo notebook** | partially | m5's binary-factor criterion and norm filters; m16 skipped (d9's scope) | 47 papers, ~5 used |
| **Capacity expedition brief** | fully replayed | 66,457/66,426/31 census — reproduced byte-identically by ≥6 independent implementations | — |
| **Your three numeric chart claims** (17 pairs, 14,994/2,883/1,013) | verified + corrected | all reproduce at padding **21** (not 10 — convention corrected by m1/m2/m6 independently); the chart's discriminating power is now explained (sum data vs difference data) | — |
| **GPT's independent audits** | verified | 82-phase window boundary marks (228, 247); diameter-205 cut at multiplier 67; $B(314)=18$; independent 240/240+136/136 count | the walls handoff file itself never reached the VM |

## 4. Open problems with exact quantifiers

1. **Six cyclic moduli.** For $v\in\{308,309,310,311,315,316\}$: exhibit a 16-mark directed-difference ruler (closes $\delta(v)\le2$) or prove none exists (needs a complete model, not a shell). Exhausted: unit/cut transports (3 sweeps), order-cell 1–2 wall neighbours, carry width ≤6 around 4 template families, two-block reassemblies (24.1M), repair radii ≤8. Recorded next: MRV on structurally new 18-mark families (Ruzsa-342, Singer-307 with deletion pairs). One UNKNOWN: 311 radius-8 (checkpointed chunks specified in m16's report).
2. **Uniform wall loss.** $W_{p+1}-W_p=|A+A|$ for $p\ge2D$ (m6-walls), so no absolute $p$-independent bound exists. Viable formulations: $W_p/(|L||R|)$ as $p\to\infty$ (→ 0 at rate $m/p$); max-diagonal $k_s\le\min(l,r)$; the near-extremal class $N_{\eta,C}(D)=\{A:\eta\sqrt D\le|A|\le C\sqrt D\}$ with a named window law $p(D)$. Any claim must state seed class, window law, and functional (max vs average).
3. **Prize reformulation.** Prove: $\forall\varepsilon>0\ \exists C_\varepsilon$ such that $\forall N$, every $A\in R_{\lfloor\sqrt N\rfloor}(N)$ has $\mathrm{cap}(A,W_N)\le C_\varepsilon N^\varepsilon$. Known fences: fixed-$s$ capacity $\ge\rho(N)-s$ (so the seed size must grow); pair-only data insufficient; pair shadows loose off the near-extremal regime; wall loss $K\le|E_2|$ is a labelled cross-subset only.

## 5. Next expeditions

- **E-ATLAS (launching now):** one member per stratum L0–L7 mines all ~26 cards each against the three fronts; deliverable = card → mechanism → exact transfer test → applies/refuted/no-link, with the B18/B141/B17/B72 leads as calibration.
- **E-TEMPLATE:** MRV width-6 on Ruzsa-342 and Singer-307 deletion templates at the six targets (m2's specified next test).
- **E-311R8:** checkpointed completion of the one UNKNOWN shell.
- **E-UNIFORM:** the B18-shaped attempt at a cutoff-refinement bound on per-seed capacity deficit, using the certificate zoo as the threshold-flat capacity.

## 6. How GPT and Jeromie plug in

- GPT: audit this ledger the way you audited 314 (the phase boundaries and the diameter-205 cut were both confirmed independently — keep doing exactly that). The walls handoff file still has not reached the VM; the four assignments in it are folded into E-ATLAS's board.
- Jeromie: the Atlas criticism is acted on — the mining pass is running with stratum ownership. If the live-card list above (B18, B141, B17, B72, B73, B77, B102, B95, B117, B131) misses cards you know are load-bearing, name them and they go to the front of the queue.
- Everything replayable: `results/atlas_web_v5.json`, `results/atlas_cards_v5.json`, `results/MASTER_PLAN.md` (this file), and the three `.ultramath/` boards.

## 7. E-ATLAS outcome (added at board close, smwzizbh3, 8/8 accepted)

All 211 cards audited, 385 stratum rows (multi-stratum routes counted per stratum): **24 APPLIES (all narrowly scoped), 37 REFUTED transfers (each with a witnessed failure), 324 NO-LINK.** Per stratum: L0 0/2/19, L1 0/13/55, L2 1/3/60, L3 4/4/46, L4 6/6/20, L5 7/3/52, L6 3/4/15, L7 3/2/57.

New mathematics the mining produced:
- **Front 2 partial answer (L3/m2):** the proved uniform normalized bound W_p/(lr) ≤ s(s+1)/(2(p−D)) for every p > D, giving the explicit near-extremal window law p = D + ⌈(C²D+C√D)/(2δ)⌉ forcing W_p/(lr) ≤ δ for all s ≤ C√D. First positive result on the collaborator's uniform-loss question; scalar-aggregate only.
- **Formulation fence (L5/m5):** the diameter-18 homometric pair (0,1,3,8,14,18)/(0,1,5,7,15,18) has identical normalized loss for every p ≥ 36 (shared law W_p = 21p−544) and tying max_s k_s — so no scalar aggregate separates real seed distinctions; Front 2 statements must retain location or spectrum data.
- **Unification (L5/m5):** the pencil F(z)F(z^{−u}) contains both ledgers (u=−1 sums, u=+1 differences); superlinear p(D) is settled uninformative — the open uniform-loss case is exactly linear windows.
- **Instrument-failure witnesses:** the wall matrix rank refutation of fixed-coarse-rank encodings (L4, ranks 34/52 vs |A+A| = 21); equal-|F| unequal-W (L4/L6); identical-book unequal-loss (L1); equal-normalized-loss unequal-maps (L6's B102 pair).
- **Refuted triage leads (coordinator's):** B131 (scalar gap threshold), B17-as-fixed-rank (L4), B18-as-padding-flat (L6), B63 (logarithmic wall). B17 survives only as the explicit window law (L3).

Direct-application frame tally per the owner's methodological point: ~82% NO-LINK. The dwelling pass on the no-link rows (loose generalizations, surfaced keys, no apply/refute columns) is the agreed next Atlas stage.

## 8. Refocus (owner directive): the $1,000 problem is the primary objective

E-ATLAS closed (see §7). E-BARRIER launched (smwzjx2ve, 6 members): attack or characterize the 2√2/3 barrier of the smoothing method — (1) exact optimal ab for kernel families beyond centred-uniform (any family beating 8/9 is a genuine upper-coefficient improvement); (2) barrier characterization incl. exact small-n optima table; (3) finer-accounting attack using the session's collision ledgers (the smoothing proof uses only diagonal energy C_ℓ(0); the S=H+T+P ledger and rank-4 syntax are finer); (4) precise lower-side requirements statement. Every coefficient claim needs a fully machine-checked rational certificate per the var-cert template. The six cyclic moduli are out of scope for this expedition.

## 9. E-FORMALIZE (smwzk834a): the connection-energy framework enters as a prize tool

Owner directive: the unmapped v14/v15 formalization proceeds ONLY for prize-moving parts; existing d6016ec verification stands; the framework is a tool for understanding what the Erdős problem needs. Triaged targets, both class (a), both with no standalone Lean row:
- **Target A — two-channel moment-recovery corollary** (paper ~line 2775): kernels of ranks q₁,q₂ identical ∀t ⟺ moments agree ∀n < q₁+q₂. Prize link: the GENERAL identifiability fence — the exact data threshold any capacity certificate consumes, replacing the enumerated homometry counterexamples (sum-reconstruction, B102 equal-normalized-loss, identical-books pairs). Builds on the existing VOTKP.Memory.transfer_silence/moment_horizon declarations.
- **Target B — Chebyshev/Pincherle trichotomy** (paper eqs. (50)–(51)): t_ℓ = 2T_ℓ(c/2); |c|>2 geometric with continued-fraction error (λs/λd)^n; |c|<2 no minimal solution; |c|=2 polynomial degeneration with error 1/n. Prize link: the formal skeleton of E-BARRIER Line 2 — Akwei's renewal recurrence is a three-term recurrence and the 2√2/3 barrier is the candidate |c|=2 parabolic degeneration where convergence goes from geometric to polynomial.
Out of scope: Section 9 arithmetic/Hasse, Koide cone, Penrose, relaxation flow. Method per owner: loose generalization stated first, Lean as the check; false controls in the house style (17-control precedent).

## 10. Attribution corrections (owner, 27 Nov 2026 — all verified against sources)

1. **v = 134 prior art.** OEIS A260999 (Cariboni table) gives a(134) = 10; Buratti–Stinson 2020 (arXiv 2007.01908, Table 1) lists v = 134 among the non-existence cases for k = 11. The once-proposed lemma C(v) ≥ B(v) − 1 is therefore refuted by the published record at v = 134. Credit those tables. (Verified live: A260999 b-file — a(133) = 12 = B(133), a(134) = 10, a(135) = 11.)
2. **Certificate provenance.** The 12,289-inequality n = 512 certificate at 0.942809491151629 that this programme verified (and replayed in E-BARRIER) is authored independently by **Varlamov [Var26]**, *An independent certificate for C₅ₐ ≤ 0.9428095 in the Hou–Zhao framework* — its certificate SHA-256 `fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab` is byte-identical to the certificate.json verified here, per Tao's Optimization Constants page 5a. Full attribution: framework Hou–Zhao; kernels Akwei V6 App. D; starred bound 0.9428095* Akwei (m = 1024, 6,145 inequalities); certificate Varlamov; earlier 2√2/3 limit claim Chen. Also on page 5a: [Mad26] 0.94325* — this programme's team's own jointly-optimised certificate from the earlier session, with two independent exact-rational checkers.
3. **COT Corollary 1.2.** The k ≥ 483 bound (0.94304·N^{1/4} + 0.44466; diam ≥ k² − 1.88607k^{3/2}) is COT26's Corollary 1.2 — cite by name. Page 5a also records a slip in [COT26] §1 (1.98183 for [CHO25], whose own figure is 1.96365/2 = 0.981825).

## 11. E-BARRIER closed (smwzjx2ve, 6/6 accepted) — the finer-ledger answer

**The finer ledgers do not open the upper side, as far as the tried methods go — and the door is now quantified.**
- Line 1+2 (m1, m4, m2): the barrier theorem ab ≥ 8/9 for the whole Hou–Zhou certificate class (Akwei, independently checked twice), with the analytic explanation — every covering constraint active at the optimum (Laurent factorization for all n), exact optimum a = 4/3 − 1/(3n²), b∞ = 2/3 + 1/(3n²), ab∞ = 8/9 + 2/(9n²) − 1/(9n⁴); the verified n=512 certificate matches the predicted optimum to 7.8×10⁻¹².
- Line 3 (m3, m5): (a) unweighted higher/joint moments cannot improve the diagonal relaxation — a binary moment-feasible configuration saturates every scale simultaneously (exact identity Σ_{d≠0}r(d)C_r(d) = 1 − C_r(0)); (b) the mass-augmented projection is absorbed by the affine normalization (normalized γ identical to 25 digits); (c) direct p > 2 moments cannot recover the √N leading term (Hölder: k = O(N^{1−1/p})); (d) the L³ certificate — naive 1.0824, rescaled 0.9591 — does not beat 8/9, and the tempting 0.838 candidate was infeasible.
- **The quantified door:** a genuine escape needs location-sensitive arithmetic input at order N^{3/4} (V + SΔ ≥ ηN^{3/4} lowers γ by η/2). The H+T+P ledger is identically zero on Sidon sets and cannot supply it alone.
- Line 4 (m6): the lower side's 21/80 comes entirely from N ≍ p² × BHP's 21/40; improvement needs uniform prime gaps O(p^{2η}) or an all-k diameter theorem D_k = k² + O(k^{1+2η}); this programme's instruments provably don't move it as-is.

**The $1,000 state at session close:** upper side capped at 2√2/3 within the certificate class, as a twice-verified theorem with the optimum explicitly constructed and every constraint explained; unweighted finer moments and the tried higher-norm routes closed with quantified no-gos; the open door named (N^{3/4}-order location-sensitive input); lower side fenced with two named routes. The Chebyshev/Pincherle trichotomy is formalized in Lean (Target B, smwzk834a) as the barrier's candidate mechanism (|c|=2 degeneration — conjecture to check). Target A (the two-channel moment-recovery identifiability fence) relaunched on smwzl6xpo.

## 12. E-FORMALIZE Target A closed (smwzl6xpo, 1/1 accepted) — the identifiability fence is formalized

The two-channel moment-recovery corollary is now a Lean theorem: kernels of ranks q₁,q₂ identical ∀t ⟺ moments agree ∀n < q₁+q₂. **Sharpness correction by the critic (verified by the coordinator's own arithmetic): the paper's sharpness example (B = (1,1)/√2, spectra (0,2) vs (1,1)) has moments first differing at n = 2 — it refutes only a two-moment threshold, not the full n < Q−1 = 3 criterion.** The new rational pair B₁ = (1,1), D₁ = diag(7,−7) (moments 2,0,98,0) vs B₂ = (7/5,1/5), D₂ = diag(1,−49) (moments 2,0,98,−4704; kernels at π/2: 0 vs −48i/25) makes the threshold n < q₁+q₂ exactly sharp. Caveat recorded: the builder abandoned, so the audit is not independent of the final proof text; mitigated by the corollary-level route from the paper's own transfer_silence and the coordinator's numeric check.

**The Erdős reading:** any capacity certificate for the reformulation consumes records up to moment order q₁+q₂−1; below that, distinct futures exist — one general theorem replacing the enumerated counterexamples (sum-reconstruction m8, B102 equal-normalized-loss, identical-books pair, C/D future-split).

**Session total: six expeditions closed, 46 member solutions accepted, every one referee-verified.** All boards: smwzciamz (cyclic, 11), smwzekmh7 (capacity, 10), smwzhz6tf (walls, 9), smwzizbh3 (Atlas, 8), smwzjx2ve (E-BARRIER, 6), smwzk834a + smwzl6xpo (E-FORMALIZE, 1+1).

## 13. Collaborator second pass (GPT/audit team, 27 Nov) — verified here, integrated

- **The endpoint-charging family has a proved sharp constant:** pooling all consecutive index-gap scales with optimal positive continuum weights gives $h(N)\le\sqrt N+\frac{\sqrt{2+\sqrt3}}{2}N^{1/4}+O(1)$, $\frac{\sqrt{2+\sqrt3}}2\approx0.965926$ — with both inequalities equalities at the $p=\sqrt3$ scale density. Coordinator replay: finite inequality verified on all tested rulers (incl. the diameter-205 314 transport), threshold diameters 57,909 (k=256) and 16,274,370 (k=4096), $C^2=(2+\sqrt3)/4$ exact. This is a stopping-point theorem for that family — between the classical 1 and COT's 0.945.
- **The chain so far (one charging rule, increasingly coupled):** single scale 1 → two scales 16507/16528 ≈ 0.99873 → concentric ≈ 0.97832 → all scales √15/4 ≈ 0.96825 → optimal weights √(2+√3)/2 ≈ 0.965926 → COT's different method 0.945.
- **Mean-assignment relaxation obstruction:** a relaxation averaging random lengths admits $D=k^2-(2/\sqrt3)k^{3/2}$ with all triangle means feasible — mean-only arguments cannot beat coefficient 0.577·… i.e. they fence themselves below the prize. Location data are necessary (consistent with the programme's identifiability fence).
- **Endpoint-dependent labelled certificate:** $D\ge53$ at $k=10$ where the unlabelled relaxation tops at 51 — labelled weights clear the finite ceiling.
- **Companion-matrix diagnostic:** $Q=\|BB^T-B^TB\|_F^2$ width-profile separates 31/31 homometric pairs; the Cauchy–Schwarz floor $Q\ge12[\sum(j-i)B_{ij}^2]^2/[k(k^2-1)]$ derived; a Sidon-specific upper bound on $Q$ at the diameter scale would be needed for prize use.
- **The named next calculation:** couple more than two scales with a single ledger per missing distance (the one-charge rule), via disjoint block pairs or a fractional cover — E-COUPLE launched.
- **Skills directive (owner):** members use the platform's 27 skills explicitly; capabilities document at results/CAPABILITIES.md.

## 14. E-COUPLE closed (smwzm5vgu, 6/6 accepted) — the one-charge route is fenced

The collaborator's named next calculation is answered: the location-labelled one-charge fractional-cover family cannot beat the family barrier. Four independent derivations (m3 per-edge, m6 per-prefix-edge, m2 physical-mirrored-pair with the nesting proof, m1 the adversarial capstone) agree: **C₁² ≥ (2+√3)/4, so C₁ ≥ √(2+√3)/2 ≈ 0.9659 — 0.945 unreachable through the one-charge route.**
- m1's capstone adds: the **universal no-separation theorem** (every mean-feasible vector satisfies every one-charge and repeated-charge certificate — samplewise joint consistency is the missing constraint; the requested separation witness is impossible, with an exact strict converse at k=20: the cover accepts a mean vector outside the distinct-assignment convex hull, 98 smallest means 4845 < T(98) = 4851); the **obstruction-mirror resolution** (all 31 homometric pairs have different (P_t,E_t) vectors — location labels evade binary saturation at the constituent level — yet the k=6 binary support has no additive lift among all C(14,4) interiors, so the fence rests on the domination proof R₁ ≤ R_rep, not on saturation transfer); and the exact weakness tables (at (256,24): R_rep = 1,864,720 vs R₁ = 732,960; thresholds 57,909 vs 57,473).
- The bounded-density degeneration C₁² = S₁S₃/S₂² ≥ 1 and the tail formula C₁²(p) = 3(p+2)/(2(p+3)) agree across all four derivations. Lean packing lemmas (m2) put the semantics in the kernel-checked layer.
- **The upper side's final shape:** every charging-rule family — single-scale, two-scale, pooled, optimal-weight, one-charge coupled in three formalizations — is fenced at or above 0.9659; COT's 0.945 is a different method; the ledgers are closed by the saturation and moment no-gos; the identifiability fence (moment order q₁+q₂) delimits what data any certificate consumes. The open door: location-sensitive arithmetic input at order N^{3/4}, which no charging rule produces.
