# FINDING 0001 — Upper-side fences for Erdős 30 (Open Math session, 27 Nov 2026)

Grades: PROOF (machine-checked or independently re-derived), COMPUTATION (complete finite replay).
All on the UPPER side of the prize unless stated. Every number below was re-run in the VM by the
coordinator, not accepted on member report.

## F1. The smoothing barrier is a theorem for the certificate class — PROOF
For every Hou–Zhao certificate (finite symmetric/two-sided kernel mixture, arbitrary real boundary
weights, covering system Σλ_ℓ Σ_i p_i w_{q+i} ≥ 1): ab ≥ 8/9, so √(ab) ≥ 2√2/3 ≈ 0.94280904.
Infimum attained by centred-uniform kernels up to O(n⁻²) (a_n·b ≤ 8/9 + 482/n² + 629/n⁴).
Theorem due to John Akwei (unrefereed preprint, 16 Nov 2026, Thms 1/4.4/5.3, App. D); independently
checked twice in this programme (two full dual proofs; exact rational replay of the n=512
certificate, 12,289/12,289 inequalities, corrupted-certificate rejection).
Analytic explanation (this programme): every covering constraint is active at the optimum
(Laurent factorization, all n); exact optimum a = 4/3 − 1/(3n²), b∞ = 2/3 + 1/(3n²),
ab∞ = 8/9 + 2/(9n²) − 1/(9n⁴); the verified certificate matches to 7.8×10⁻¹².

## F2. Unweighted finer moments and higher norms cannot improve — PROOF
(a) A binary moment-feasible configuration (r(±d)=1 on the support, r(0)=k) saturates every
scale's diagonal bound simultaneously; unweighted higher/joint moments hold with equality there.
(b) Mass-augmented projection absorbed by the affine normalization (normalized γ identical to 25
digits). (c) Direct p>2 moments: Hölder gives k = O(N^{1−1/p}) — the √N leading term is an L²
phenomenon. (d) The L³ certificate (naive 1.0824, rescaled 0.9591) does not beat 8/9.

## F3. The escape is quantified — PROOF (the fence statement)
A genuine improvement of the coefficient by η/2 requires location-sensitive arithmetic input at
order N^{3/4} (V + SΔ ≥ ηN^{3/4}). The H+T+P collision ledger is identically zero on Sidon sets
and cannot supply it alone. Location labels evade binary-moment saturation at the constituent
level (all 31 homometric pairs have distinct (P_t,E_t)) but the support-only saturator has no
additive lift (exhaustively empty at k=6, D=15).

## F4. The identifiability fence — PROOF (Lean, TargetA.lean + sharpness correction)
Kernels of ranks q₁,q₂ identical ∀t ⟺ moments agree ∀n < q₁+q₂. Sharpness CORRECTED beyond the
paper: its example refutes only a two-moment threshold; the new rational pair
(B₁=(1,1), D₁=diag(7,−7)) vs (B₂=(7/5,1/5), D₂=diag(1,−49)) has moments (2,0,98) agreeing through
n=2 with kernels differing at π/2 (0 vs −48i/25) — the threshold n < q₁+q₂ is exactly sharp.
Consequence: any capacity certificate consumes records up to moment order q₁+q₂−1; below it,
distinct futures exist.

## F5. Charging-rule families fenced (four derivations, three formalizations) — PROOF
The location-labelled one-charge fractional-cover family: C₁² ≥ (2+√3)/4, so C₁ ≥ √(2+√3)/2 —
0.945 unreachable through it. Bounded-density degeneration C₁² = S₁S₃/S₂² ≥ 1 (worse than
classical Lindström). Nesting proof (one-charge feasible set ⊆ repeated-charge set, all w).
Universal no-separation: every mean-feasible vector satisfies every cover certificate (strict
converse at k=20: cover accepts a mean vector outside the distinct-assignment hull).

## F6. Lower side — PROOF (accounting) + SOURCE
h(N) ≥ √N − O(N^{21/80}) via Singer + BHP; sharp threshold √N − h(N) < r − p; the exponent is
(21/40)/2 from N ≍ p². Improvement routes: uniform prime gaps O(p^{2η}) (external) or an all-k
diameter theorem D_k = k² + O(k^{1+2η}) (bypasses interpolation). Finite constructions
table-covered (Dogon–Rokicki, 40,000 marks).

## Prior-art credits (owner-directed, source-verified)
v=134: OEIS A260999 (Cariboni) a(134)=10; Buratti–Stinson 2020 Table 1 nonexistence at k=11 —
the lemma C(v) ≥ B(v)−1 is refuted at v=134. Certificate 0.942809491151629: authored by
Varlamov [Var26] (SHA-256 fece8394…f80ab identical to the verified certificate.json); kernels
Akwei V6 App. D; starred 0.9428095* Akwei; earlier limit claim Chen; framework Hou–Zhao.
COT k ≥ 483 bound = Corollary 1.2. [Mad26] 0.94325* (this programme's team) is on Tao's page 5a.

## What is NOT here
No N^ε claim. No h(N) coefficient improvement over COT's 0.945. No six-moduli closure
(308,309,310,311,315,316 remain open; every cheap domain exhausted with completeness
certificates; 311 radius-8 UNKNOWN). No lower-side improvement.
