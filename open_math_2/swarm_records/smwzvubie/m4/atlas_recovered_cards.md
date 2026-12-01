# Recovered full-body Atlas dossier (m4)

Source: Jeromie Beasley, Operator-First Atlas v5, `results/atlas_cards.txt`.
These are complete source sections, not newly proved ruler results.
The 41 cards whose JSON prefixes omit Witness are included, together with 21 cards flagged by m13 and 5 current-frontier cards (union 64).

## B1 — Curvature cannot exceed what the metric affords.

Source lines 1–23; grade T; route L1→L2.

```text
=== SECTION 1 ===
class="bridge" style="color:#4FA3C7">
 B1 L1 → L2 
 L2 L1 Subspace → Spectrum 
 theorem 
 Curvature cannot exceed what the metric affords. 
 4 det g ≥ |Ω|² Q ij = Tr(Π∂ i Π∂ j Π) = g ij − (i/2)Ω ij · Π = Π † four times the determinant of the metric bounds the squared curvature 
 The quantum geometric tensor of an occupied subspace splits into a metric and a curvature. Twisting is not separately budgeted: it is paid for out of the same capacity that measures distance between subspaces. The bound is Cauchy–Schwarz on a 2×2 Gram matrix, and it inherits that hypothesis: definiteness of the pairing is what makes it hold. 
 impossible: |Ω|² > 4 det g two bands sit on the line more bands fall below it 10⁻⁶ 10⁻⁴ 10⁻² 10⁰ 10⁻⁶ 10⁻⁴ 10⁻² 10⁰ 4 det g (across) against |Ω|² (up) · 300 random Hermitian bands, sizes 2–5 
 How to cross 
 1 Carry A smooth two-parameter family of orthogonal projectors Π(x, y), of any rank, in any finite dimension. 
 2 Check Π = Π † , so Q is a Gram matrix of the tangent vectors (1 − Π)∂ i Π and positive semidefinite. 
 3 Arrive A ceiling on the curvature set by the metric at the same point, with no dynamics involved. 
 Closed when Drop self-adjointness and the guarantee goes: B23 and B54 measure where, and B91 finds the locus. Equality is a separate question (B60). 
 Links feeds B91 The licence lapses before the metric degenerates. contrasts B23 The bound breaks at any non-Hermiticity. pairs with B60 Saturation flags a hidden rank-one structure. same form as B85 The real part of a rank-one complex form is never definite. 
 Linked from contrasts B117 Swaps are the extremal shuffle. built on by B118 Every spin gives a larger saturated band. contrasts B123 Leave the orthogonal projectors and the overlap can exceed the rank. sharpened by B131 Two optical readings bound the metric from both sides. same form as B136 The eigenline curvature is certified from the spectrum, and the bands sum to zero. extended by B28 It does not need pure states. sharpened by B32 The two-band case sits hard against the bound. built on by B54 Three ways for the bound to fail, and they are nested. same form as B190 Every edge obeys a complementarity relation, P² + V² + L² = 1. 
 Why it holds For an orthogonal projector Q ij = ⟨v i , v j ⟩ with v i = (1 − Π)∂ i Π·Π, so Q is a Hermitian positive semidefinite 2×2 matrix. Its determinant is g₁₁g₂₂ − |g₁₂ − (i/2)Ω₁₂|² = det g − Ω²/4 ≥ 0. 
 Witness 300 random Hermitian families of sizes 2–5, a random band each: no violation (smallest relative margin -3e-15). The 62 two-band points sit on the line; larger systems fall below it. 
 Reference Gravity Ledger Ed. 6 · Universal Projector Geometry v3.2 · Gravity Ledger Ed. 6 Theorem 3 · UPG v3.2 Theorem 6.1 · Dirac Time v3 Theorem P1 · random families, finite differences 
 Extended by I01 The curvature deficit measures departure from a complex line For X≠0, c=Tr(YX†)/‖X‖² and D=‖X‖²‖Y−cX‖². The nonnegative deficit D=gVVgWW−gVW²−Ω²/4 vanishes exactly on the complex line. This is more informative than the inequality alone. IQGT v7.3.1 · §6.3, equation (6.3); rigidity_checks.py I06 A scalar curvature trace drops matrix information For rank k>1, Ω is the trace of the non-abelian curvature; the scalar trace does not retain its traceless sector or matrix holonomy. Retain matrix-valued projector curvature and a frame/connection when those are required. Do not interpret scalar trace loss as proof that all projector data lose the non-abelian sector. IQGT v7.3.1 · Remark 4.2 
 B1 · L1-L2 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Gravity Ledger Ed. 6 · Universal Projector Geometry v3.2
```

## B7 — Unit-circle roots are where the integer may step.

Source lines 128–150; grade T; route L5→L5.

```text
=== SECTION 7 ===
class="bridge" style="color:#79C089">
 B7 L5 → L5 
 L5 Memory → Memory 
 theorem 
 Unit-circle roots are where the integer may step. 
 σ K (ω) steps ⇒ Δ K (ω) = 0 and |ω| = 1 σ K (ω) = sign((1 − ω)V + (1 − ω̄)V T ) · the implication runs this way only may, not must 
 The Levine–Tristram signature is piecewise constant around the unit circle and can only change at roots of the Alexander polynomial lying on it. May, not must: the square knot has a double root there and a signature identically zero. Roots off the circle are irrelevant entirely, and no claim runs in the other direction. 
 θ = π/3 θ = 5π/3 trefoil σ(ω) = −2 figure-eight and square knot: σ ≡ 0 ω = exp(iθ) around the unit circle · dashed: roots of Δ for the trefoil 
 How to cross 
 1 Carry A Seifert matrix V of the knot. 
 2 Check The form (1 − ω)V + (1 − ω̄)V T is Hermitian for |ω| = 1. 
 3 Arrive The places where the integer is allowed to change. 
 Closed when A root on the circle permits a step; it does not force one. 
 Links feeds B51 The whole classification is one comparison. feeds B94 A ledger that is Lipschitz in the forgiving metric cannot mark a wall. pairs with B68 Paired spectrum is where the integers come from. 
 Linked from extended by B106 One more color resolves this blind census. same form as B174 A mirror-fixed object keeps only its even readings. same form as B128 The defect and the branch guard share one budget: δ + g² ≤ 4. built on by B157 Knot complements carry an integer record; a mirror-symmetric knot records zero. pairs with B151 The offset is the log-odds of empty against full. built on by B163 A torus knot’s Dirac-time arcs are its eta window. pairs with B93 A branch condition is not a positivity condition. built on by B10 Memory is stored in the moduli space. same form as B196 A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. 
 Why it holds The signature of a continuous Hermitian family changes only where an eigenvalue crosses zero, that is where the determinant vanishes; det((1 − ω)V + (1 − ω̄)V T ) is a unit multiple of Δ(ω). 
 Witness Trefoil: σ = 0 then −2, stepping at θ/π = 0.3339 and 1.6668, the roots e ±iπ/3 of t² − t + 1. Figure-eight: roots off the circle, σ ≡ 0. Square knot: a double root on the circle and σ ≡ 0 over all 3000 sample points. 
 Reference paper — · plate L5 · method signature scan · prior source J. Levine, Comment. Math. Helv. 44 (1969) 229–244, doi:10.1007/BF02564525; A. Tristram (1969) — citation not verified . The jump-locus statement itself is P. M. Gilmer, C. Livingston, Proc. Amer. Math. Soc. 144 (2016) 5407–5417, doi:10.1090/proc/13129: “the signature function can have discontinuities only at roots of the Alexander polynomial” · status (audit) own discovery; the same result is known and was rediscovered — source named 
 Extended by X05 Wall parity has a representation window Keep root multiplicity, signature jump, phase interval and mirror convention. Half-jump parity follows the stated regular wall hypotheses. The thin census signature is blind to 2,525 groups; a fuller signature separates one declared pair in a bounded phase window. VOTKP v2.9 · §13.7 
 B7 · L5-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Operator-First Atlas v5
```

## B9 — Around a defect, the winding is what survives.

Source lines 171–192; grade T; route L1→L5.

```text
=== SECTION 9 ===
class="bridge" style="color:#4FA3C7">
 B9 L1 → L5 
 L1 L5 Subspace → Memory 
 theorem 
 Around a defect, the winding is what survives. 
 wind = (1/2π) ∮ d arg Φ stable where the spectral flow is not · the degeneracy has codimension two the phase returns turned 
 Encircling a diabolical point, the stable invariant is the winding of the eigenvector phase rather than the spectral flow. The degeneracy locus has codimension two, so no eigenvalue crosses along a loop around it; the flow is zero on every such loop and cannot tell inside from outside. The phase winding can. 
 around the point: winding 1 beside it: winding 0 degeneracy gap on both loops ≥ 2.000: no eigenvalue ever crosses, spectral flow 0 
 How to cross 
 1 Carry A gapped two-band family on a loop in parameter space. 
 2 Check The gap stays open on the loop. 
 3 Arrive An integer that detects an enclosed degeneracy. 
 Closed when The winding is defined up to gauge; its value on a closed loop is not. 
 Links pairs with B67 A record that is a group element. feeds B13 Going around swaps the pair; twice restores it. same form as B68 Paired spectrum is where the integers come from. 
 Linked from built on by B107 A knot does not fix its field loading. same form as B156 No global most-rigid direction on the shape sphere: the poles sum to χ(S²). same form as B159 A path ledger is a potential exactly when every loop is silent. pairs with B71 Distance is blind to orientation; holonomy is not. pairs with B79 When the vector is unavailable, take the phase. pairs with B92 The determinant discards exactly one wrap. pairs with B87 A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. built on by B33 It returns a measured topological number. contrasts B187 Odd loops frustrate the opposite; the double cover holds both books as one. same form as B193 On an odd ring the two books take turns, and together they cut the worst frustration to a quarter. contrasts B194 One loop never frustrates a complex subspace field; two incompatible loops do. 
 Why it holds H = xσ x + yσ y has eigenvalues ±√(x² + y²), which vanish only at the origin; the upper eigenvector is (1, e iφ )/√2 with φ the polar angle, so its relative phase winds once around the origin and zero times around any loop that misses it. 
 Witness Loop of radius 1 about the degeneracy: winding 1. Same loop shifted off it: winding 0. The gap is at least 2.0000 on both, so the spectral flow is 0 on both. 
 Reference paper — · plate L1/L5 · method 2000-point loops · prior source — · status (audit) own discovery — nothing earlier known to me 
 B9 · L1-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Operator-First Atlas v5
```

## B17 — Overflow builds the wall it overflows.

Source lines 337–358; grade V; route L4→L3.

```text
=== SECTION 17 ===
class="bridge" style="color:#C9A227">
 B17 L4 → L3 
 L4 L3 Census → Wall 
 measured 
 Overflow builds the wall it overflows. 
 overflow = forced coarse-graining: rank-one channels lost, the coarse subspace kept source: ‖ψ‖²| cell = 0.992 on 1% of the area, against a uniform 0.0115 the light makes the wall, then the wall shapes what crosses 
 Crowd more directions through a region than it can carry and it does not merely fail to resolve them: the fine rank-one channels lose trackability while a coarse subspace of the capacity’s size survives. In the source’s driven crossing model the dominant pseudomode then collects on one percent of the lattice, a rigidity interface grown in the interior, away from any material boundary. 
 nothing past 13 40 directions, capacity 13: 13 coarse channels survive closest pair: sin²θ = 0.409 eigenvalues of the 40 × 40 direction Gram, largest first 
 How to cross 
 1 Carry A family of directions larger than the capacity of the region. 
 2 Check Count channels above threshold; compare the coarse rank with the capacity. 
 3 Arrive The capacity’s worth of coarse channels and an untrackable fine structure. 
 Closed when The 0.992 concentration is the source’s finite prescribed-field model, not a self-consistent optical wall. 
 Links builds on B16 A direction costs one channel. feeds B19 The wall stiffens as fast as it is stressed. same form as B35 Phase crosses what amplitude cannot. 
 Linked from fed by B39 Past the critical angle nothing gets through. built on by B18 A capped capacity forces full dimension. 
 Why it holds Directions in a space of dimension C span at most C dimensions, so their Gram matrix has at most C nonzero eigenvalues; individual pairs can be arbitrarily close (untrackable) while the span stays C-dimensional, the rank-one form of the trackability loss of B35. 
 Witness 40 random directions in ℝ¹³: the Gram matrix has exactly 13 nonzero eigenvalues (40 → 13, as in the source’s census gate) while the closest pair sits at sin²θ = 0.409. 
 Reference Price of a Direction v4 · Light Ed. 7.2 · Price of a Direction v4 Proposition 5.2, KAKEYA-BULGE-01 · Light Ed. 7.2 §5.2 · rank count; the 0.992 is quoted 
 B17 · L4-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Price of a Direction v4 · Light Ed. 7.2
```

## B18 — A capped capacity forces full dimension.

Source lines 358–378; grade T; route L4→L6.

```text
=== SECTION 18 ===
class="bridge" style="color:#C9A227">
 B18 L4 → L6 
 L4 L6 Census → Volume 
 theorem 
 A capped capacity forces full dimension. 
 n − d ≤ log C₀ / log(1/a) demand e (n−d)t against capacity C₀ at depth t = log(1/a) the deficit vanishes as the cutoff refines 
 Because the measured capacity does not move when the threshold moves, the comparison between directional demand and what a boundary can carry closes: the dimension deficit is bounded by the logarithm of that capacity over the cutoff depth, and vanishes as the cutoff refines. The alternative, multiplicity concentrating on a lower stratum, is wall-shaped, and in three dimensions that door is shut by cited input. 
 1.114 0.557 0.278 0.139 0.070 a = 10⁻¹ a = 10⁻⁴ a = 10⁻⁸ a = 10⁻¹⁶ cutoff a refining to the right · bound on n − d with capacity C₀ = 13 
 How to cross 
 1 Carry A directional support set with a δ-net of directions, a cutoff a and a threshold-flat capacity C₀. 
 2 Check The inputs: straight-tube counting, threshold-flat capacity, the trackability threshold. 
 3 Arrive A lower bound on the dimension. 
 Closed when The concentration alternative (Proposition 5.1) is a structural hypothesis; three dimensions close it by Wang–Zahl, cited. 
 Links builds on B16 A direction costs one channel. builds on B17 Overflow builds the wall it overflows. feeds B77 The dictionary’s extremal limit is a packing number. 
 Why it holds At depth t the direction count grows as e (n−d)t while the capacity stays C₀; resolvability at the terminal scale needs e (n−d)t max ≤ C₀, which is the bound after taking logarithms. 
 Witness With C₀ = 13: the bound on n − d is 1.114 at a = 10⁻¹, 0.557 at 10⁻², 0.278 at 10⁻⁴, 0.139 at 10⁻⁸ and 0.0696 at 10⁻¹⁶. 
 Reference Price of a Direction v4 · Price of a Direction v4 Theorem 4.1 · arithmetic of the bound 
 B18 · L4-L6 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Price of a Direction v4
```

## B20 — Some questions are closed to their own instrument.

Source lines 399–420; grade T; route L0→L7.

```text
=== SECTION 20 ===
class="bridge" style="color:#9AA9B2">
 B20 L0 → L7 
 L7 L0 Calibration → Realizations 
 theorem 
 Some questions are closed to their own instrument. 
 corr(U₀, ΔU) independent of a uniform precision σ i → sσ i scales the Fisher matrix by s⁻² and leaves every correlation fixed buy a different measurement, not more of the same one 
 Where two parameters enter through the same exponential, a larger starting value trades almost exactly against a smaller drift. For uniform precision the correlation between them is exactly independent of how precise the counting is, and every achievable precision profile leaves it near −1. No amount of counting separates them: the degeneracy is structural, and the answer is to change the measurement rather than buy more of it. 
 0.99 realistic 0.02 → 0.30 uniform 0.18 uniform 0.05 uniform 0.02 flattened 0.05 → 0.10 inverted 0.30 → 0.02 |corr(U₀, ΔU)|: normalization free (wide), fixed (thin) uniform profiles: -0.999475 at every precision 
 How to cross 
 1 Carry The evolving-screening yield model and a precision profile (B169). 
 2 Check Normalization free, as in an actual fit. 
 3 Arrive A correlation fixed by the shapes of the curves alone. 
 Closed when The theorem is the scale invariance; the near-collinearity is measured on this model. 
 Links same form as B169 No counting precision separates the evolving-state parameters. builds on B168 A constant fit to an evolving target overshoots its campaign mean. pairs with B83 The frame is part of the instrument. 
 Linked from sharpened by B101 The thin end is a shunt with a reference plane. sharpened by B102 Ratios need an anchor to recover binding. same form as B132 A probe set either certifies the target or leaves an invisible perturbation. same form as B158 A large weak value is paid for in success probability. same form as B62 The station travels twice. 
 Why it holds The Fisher matrix is JᵀΣ⁻²J. Multiplying every σ i by s multiplies it by s⁻², the covariance by s², and leaves the correlation coefficient unchanged. 
 Witness Normalization free: correlation -0.9987, -0.9995, -0.9995, -0.9995, -0.9993, -0.9998 for the realistic, uniform 18%, 5%, 2%, flattened and inverted profiles. For uniform precision 30%, 10%, 2% and 0.1% it is -0.9994754209 each time. 
 Reference SCREEN-PROG-03 · SCREEN-PROG-03 §6.4 · Fisher information 
 B20 · L0-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley SCREEN-PROG-03
```

## B36 — One fold, read three ways.

Source lines 738–759; grade T; route L3→L3.

```text
=== SECTION 36 ===
class="bridge" style="color:#D8534F">
 B36 L3 → L3 
 L3 Wall → Wall 
 theorem 
 One fold, read three ways. 
 ds² = dw₃²/(4w₃) = dσ₃² σ₃ = sign(det X) √w₃ · K finite at w₃ = 0 · B(0) = λ * I a coordinate pole, a finite curvature, a cone seen through a fold 
 In the Gram coordinate the coplanar wall of four-body shape space looks like three failures at once: a metric coefficient that diverges, curvature that seems to, and a Jordan block. In the signed amplitude σ₃ = ±√w₃ all three are one fold. The wall lies at finite distance, the curvature stays finite, and the block is a plain double point on the oriented cover, where a tetrahedron meets its mirror image. 
 B(0) = 2.6 I : a cone beside the joint condition w₃ = σ₃² tetrahedron mirror image σ₃ = 0 eigenvalues of the lift, real on both sides 
 How to cross 
 1 Carry A four-body configuration as G = XᵀX with Tr G = 1, the sign of det X, and the transport A(H) = TH + HT − 2Tr(TH)G with T diagonal and positive. 
 2 Check Rank exactly two at the wall (w₃ = 0, w₂ > 0). For the double point, the joint condition t₁ + t₂ − 2t₃ = (t₁ − t₂)(w₁ − w₂). 
 3 Arrive The mirror configuration on the far side, at distance arcsin√ε from w₃ = ε, with the spectrum real on both sides. 
 Closed when At the collinear stratum w₂ = w₃ = 0, where rotations about the common line act trivially: a genuine singular stratum. 
 Links builds on B66 The wall is branched, and squareness is why. builds on B34 A shape space carries a state-space metric. feeds B172 The cover keeps a sign the Gram observer cannot see. same form as B179 A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. contrasts B177 The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. 
 Linked from same form as B99 A shell wall separates into two contributions. fed by B171 The transport is normal in its own metric; its non-normality belongs to the frame. contrasts B173 Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. pairs with B180 Fisher information is eight times the shape kinetic energy. built on by B181 Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃. fed by B121 At the coplanar wall the transport splits into a shape pair and three shears. pairs with B199 One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. 
 Why it holds In σᵢ = √wᵢ the eigenvalue block Σdwᵢ²/(4wᵢ) becomes Σdσᵢ², the round metric of the octant of the unit sphere, so along w₁ = w₂ the length from the wall to w₃ = ε is arcsin√ε. Rotations act freely on rank-two configurations, so the oriented quotient is a smooth Riemannian manifold through the wall, and its curvatures are finite there. The Gram coordinate vector ∂ σ₃ = −√6 σ₃E₂ vanishes at the wall, so the lift B = J⁻¹AJ cancels the σ₃² in A₂₁ and is analytic, with B(0) = λ * I on the joint condition. A cone read through a singular change of frame becomes a Jordan block. 
 Witness Along w₁ − w₂ = 0.4 the metric-normalised sectional curvature K(E₂, E₅) is 10.721, 10.997, 11.000 at w₃ = 10⁻², 10⁻⁴, 10⁻⁸, and K(E₄, E₅) → 4.000, with corrections of order w₃. At t = (2, 1, 1.3) the lift has B(0) = 2.6 I and gap / |σ₃| = 2√0.84 = 1.833030. 
 Reference Black Hole v8.4 · §2 Theorems 1–2, §3 Theorems 6–8 · BH-WALL-CHECK-01, BH-LIFT-05; curvature by an independent 90-digit run 
 B36 · L3-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Black Hole v8.4
```

## B48 — The seam is a Schur complement.

Source lines 986–1008; grade D; route L3→L2.

```text
=== SECTION 48 ===
class="bridge" style="color:#D8534F">
 B48 L3 → L2 
 L2 L3 Wall → Spectrum 
 derived 
 The seam is a Schur complement. 
 det M = det D · det(A − BD⁻¹C) K Σ = D Σ − CA⁻¹B − GE⁻¹F · δK Σ = GE⁻¹(δE)E⁻¹F the identity is standard; that the interface is this block form is ours 
 Coupling two sectors across an interface is governed by a Schur complement. The determinant identity is textbook and cited as such. What carries our hypotheses is the claim that the interface operator takes this block form: then the seam retains loading from both sides through their inverses, and the bulge height and the resolvent bound follow. 
 A D B C det M = det D · det(A − BD⁻¹C) 200 random blocks: 9e-15 δK_Σ = G E⁻¹ δE E⁻¹ F finite difference: 2e-10 the seam sees both sides through their inverses 
 How to cross 
 1 Carry A block operator with invertible interior and exterior blocks. 
 2 Check A and E invertible; the interface variables are the middle block. 
 3 Arrive The effective interface operator and how it responds to changes on either side. 
 Closed when The physical identification of an interface with this block form is the hypothesis, not a theorem. 
 Links feeds B144 Gluing keeps the resolvent bound when the coupling is small. pairs with B151 The offset is the log-odds of empty against full. builds on B78 One contour, any function, no eigenvectors. 
 Linked from built on by B104 Silence is certified by finitely many moments. same form as B105 Discarded products return as an associator. built on by B175 A boundary that returns nothing is a matched load; the horizon is one. fed by B44 Five keeps the sectors apart; the small block drives the large one. built on by B65 Two diagnostics, not two views. pairs with B84 Two sectors say what, one says why. built on by B58 A collective cone exceeds its parts. same form as B204 The boundary sets the sign of the offset: it flips when the two residuals trade places. 
 Why it holds Eliminate the outer variables: u I = −A⁻¹Bu Σ , u O = −E⁻¹Fu Σ ; substituting gives K Σ u Σ = 0. Differentiating E⁻¹ gives −E⁻¹(δE)E⁻¹. 
 Witness 200 random block matrices: the determinant identity holds to 9e-15 relative. A three-block interface: the first-order response to a change of the exterior block matches finite differences to 2e-10. 
 Reference What Transport Keeps · UPG v3.2 · What Transport Keeps Proposition 10 · UPG v3.2 Theorem 4.3 · random blocks, finite differences 
 Extended by X01 Schur memory as one channel measure For H=[A B; B† D], retain dM(E)=B dED(E) B†. Then Σ(z)=∫dM(E)/(z−E), K(t)=∫e−iEt/ℏdM(E), and contours recover Bf(D)Q B†. Keep hidden initial-state forcing as well. Exact for the declared self-adjoint block model. VOTKP v2.9 · §§5.3–5.4, 20 X08 Entropy misses the signed Schur offset For a fermionic correlation matrix, keep the declared Schur construction and signed boundary log-odds. C and I−C share entropy while the signed offset changes sign (reported example ±0.417419). Use the scalar only with its correlation and coupling record. VOTKP v2.9 · §20 
 B48 · L3-L2 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley What Transport Keeps · UPG v3.2
```

## B52 — The endpoint decides, not the size.

Source lines 1069–1089; grade V; route L5→L5.

```text
=== SECTION 52 ===
class="bridge" style="color:#79C089">
 B52 L5 → L5 
 L5 Memory → Memory 
 measured 
 The endpoint decides, not the size. 
 class ⟺ an arc end on β = 0 not a threshold on λ min · the endpoint is the criterion, the gap a consequence in this rebuild the sizes also separate; the endpoint is the one that is exact 
 What separates the two classes is where the unitary arc terminates: on the line β = 0, or only off it. That criterion is exact and follows from B51. The source reported that gap sizes overlap between the classes, so that a size threshold misclassifies; in this rebuild’s coordinates they do not overlap, though the margin is modest, and the overlap is entered as the source’s. 
 7₄ 0.253 7₂ 0.293 5₁ 0.314 5₂ 0.361 3₁ 0.524 6₂ 0.689 8₁ 0.951 8₃ 1.047 6₁ 1.163 6₃ 1.442 4₁ 1.533 green: an arc end on β = 0 · red: every end off the line peripheral gap 2π · dist to ℤ², sorted 
 How to cross 
 1 Carry The SU(2) arcs and their ends for a set of two-bridge knots. 
 2 Check Classify by the ends; compare with the gaps. 
 3 Arrive A class that does not depend on a threshold. 
 Closed when Gap sizes depend on the coordinate normalization; the endpoint criterion does not. 
 Links builds on B50 Which factor stops the arc sets the class. builds on B51 The whole classification is one comparison. builds on B8 A spectral question becomes a lattice question. 
 Why it holds An end on β = 0 is an abelian character, which exists iff Δ(s²) has a root on the circle (B51). The gap is 2π times a distance in normalized coordinates and moves with the normalization. 
 Witness Eleven knots. With an end on β = 0: gaps 0.253 to 0.689. Every end off the line, closest at |β| = 0.196: gaps 0.951 to 1.533. The on-line class also has branch ends off the line (5₂ at |β| = 0.249), so “where the arc ends” means the closest end. 
 Reference paper — · plate L5 · method SU(2) arcs, 11 knots · prior source an unnamed source ("gap overlap") · status (audit) imported — the card itself names it as the source’s · in the card’s own words in this rebuild’s coordinates they do not overlap, though the margin is modest, and the overlap is entered as the source’s. 
 B52 · L5-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Operator-First Atlas v5
```

## B72 — The gap is a stiffness.

Source lines 1486–1508; grade T; route L2→L1.

```text
=== SECTION 72 ===
class="bridge" style="color:#E0793A">
 B72 L2 → L1 
 L2 L1 Spectrum → Subspace 
 theorem 
 The gap is a stiffness. 
 dΣ ↦ dΠ, singular values 1/|λ in − λ out | each of multiplicity two, the rest exactly zero · dΠ = Σ a∈in, b∈out (|a⟩⟨a|dΣ|b⟩⟨b| + h.c.)/(λ a − λ b ) load, deformation, modulus, compliance 
 The map from a perturbation of the operator to the resulting rotation of the projector is linear, and its singular values are the reciprocal gaps between what is inside the block and what is outside. Each appears twice and everything else is exactly zero. Read as mechanics: the perturbation is a load, the rotation the deformation, the gap the modulus. 
 1/|λ in   − λ out   |, each twice 13 singular values exactly zero singular values of dΣ ↦ dΠ (bars) against reciprocal gaps (dots) five levels, two inside the block · the gap is the stiffness 
 How to cross 
 1 Carry A Hermitian Σ with a gap between the k levels inside the block and the rest. 
 2 Check The gap is open: λ in ≠ λ out for every pair. 
 3 Arrive The full spectrum of the linearization, so the compliance is computed rather than bounded. 
 Closed when As a gap closes its compliance diverges; at an exceptional point the map is no longer linear (B70). 
 Links pairs with B22 Leakage out of a channel is the capacity. sharpens B140 The projector is Lipschitz while the gap holds; its eigenvectors need not be. builds on B31 Change has only one place to go. 
 Linked from same form as B110 A silent direction can change the next response. built on by B113 The outer gap holds what the inner gap cannot. contrasts B127 Regularised response caps at 1/η and saturates only on a kernel. fed by B25 The gaps belong to the susceptibility. pairs with B8 A spectral question becomes a lattice question. built on by B69 A gap predicts a rate, and picks the route. 
 Why it holds First-order perturbation theory gives the formula for dΠ. Each in–out pair (a, b) contributes a real and an imaginary off-diagonal direction, both mapped with gain 1/|λ a − λ b |; perturbations inside either block, and diagonal ones, do not move Π. 
 Witness Five levels (−2, −1.3 | 0.4, 1.1, 2.7), two inside: the finite-difference Jacobian on the 25-dimensional space of Hermitian perturbations has 12 nonzero singular values, matching the six reciprocal gaps each twice to 2e-09; the other 13 are zero. 
 Reference paper — · plate L2 · method finite-difference Jacobian · prior source C. Davis, W. M. Kahan, SIAM J. Numer. Anal. 7 (1970) 1–46, doi:10.1137/0707001 · status (audit) own discovery; the same result is known and was rediscovered — source named 
 Extended by X02 Absorption reads the quantum metric For a ground-state spectral model, g e = (1/π)∫₀ ∞ Im α e (x+i0)/x² dx. Retain dipole strengths, full positive-frequency support and conventions. Finite probe samples do not replace the integral; infrared convergence matters. VOTKP v2.9 · §§4, 20 I05 Retarded response is not a Hermitian tangent Adding iη to denominators regularizes a response weight to 1/(Δ²+η²), but the resulting Vη is not a self-adjoint projector tangent. Keep response and geometric interpretations distinct. The regulator-to-zero error is O(η²) at fixed open gap. IQGT v7.3.1 · §7.5 I07 Spectral equality fixes the active couplings The sharp HS gap bound requires every active pair at the minimum gap, and k equal nonzero singular values of the coupling block at the drive norm. A zero drive is the trivial equality case and must be handled separately. Speed-bound equality additionally needs the relevant gap and drive extrema along the whole path. IQGT v7.3.1 · Theorem 6.3(i)–(ii) 
 B72 · L2-L1 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Operator-First Atlas v5
```

## B78 — One contour, any function, no eigenvectors.

Source lines 1612–1634; grade T; route L2→L1.

```text
=== SECTION 78 ===
class="bridge" style="color:#E0793A">
 B78 L2 → L1 
 L2 L1 Spectrum → Subspace 
 theorem 
 One contour, any function, no eigenvectors. 
 f(A) = (1/2πi)∮ Γ f(z)(zI − A)⁻¹dz f = 1: the block projector · f = log: the ledger · f = z: the block’s weighted mean a degeneracy inside the contour is merely enclosed 
 Take any function holomorphic near the spectrum, integrate it against the resolvent round a contour, and the result is an operator, with no eigenvector formed anywhere. That is why objects built this way survive what eigenvectors do not: a Jordan block inside the contour changes nothing about the integral. The block projector, the ledger and the mean are the same tool at three choices of f. 
 Jordan block at λ = 1 λ = 3, outside f = 1: 2.000000000000 f = log(2 + z): 2.197224577336 f = z: 2.000000000000 = 2, 2 log 3, 2: exact through the block one contour, three functions, no eigenvector formed 
 How to cross 
 1 Carry An operator A, a contour Γ enclosing part of its spectrum, and f holomorphic on a neighbourhood of the enclosed part. 
 2 Check Γ avoids the spectrum; for log, a branch cut outside the enclosed region. 
 3 Arrive f applied to the enclosed spectral part, including at a defective point. 
 Closed when The contour must stay separated from the rest of the spectrum; as it is squeezed the integral’s conditioning worsens. 
 Links feeds B35 Phase crosses what amplitude cannot. feeds B24 The gaps cancel in the ledger. pairs with B65 Two diagnostics, not two views. feeds B79 When the vector is unavailable, take the phase. 
 Linked from same form as B104 Silence is certified by finitely many moments. same form as B113 The outer gap holds what the inner gap cannot. built on by B125 The trace-log of the imported form-space operator starts with the Einstein term. built on by B126 The selected trace-log answers every source probe; finitely many fix it. built on by B140 The projector is Lipschitz while the gap holds; its eigenvectors need not be. built on by B81 The transport is flat; the bundle keeps the curvature. built on by B92 The determinant discards exactly one wrap. built on by B48 The seam is a Schur complement. same form as B45 Curvature over a provably flat connection. 
 Why it holds The Riesz–Dunford calculus: the resolvent is analytic off the spectrum, so the integral depends only on the enclosed spectral part and agrees with f applied to it, Jordan blocks included. Taking the trace gives the sum of f over the enclosed eigenvalues with algebraic multiplicity. 
 Witness A 3×3 with a Jordan block at 1 and an eigenvalue at 3, contour |z − 1| = 0.5: Tr Π = 2.000000000000 with ‖Π² − Π‖ = 2e-14; Tr log(2 + A) over the block = 2.197224577336 = 2 log 3; Tr AΠ = 2.000000000000. 
 Reference Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Theorem 13 · trapezoidal contour quadrature 
 Extended by X01 Schur memory as one channel measure For H=[A B; B† D], retain dM(E)=B dED(E) B†. Then Σ(z)=∫dM(E)/(z−E), K(t)=∫e−iEt/ℏdM(E), and contours recover Bf(D)Q B†. Keep hidden initial-state forcing as well. Exact for the declared self-adjoint block model. VOTKP v2.9 · §§5.3–5.4, 20 X06 A trace drops Jordan data that an operator retains For J=λI+N, N²=0, f(J)=f(λ)I+f′(λ)N. Its trace erases the nilpotent part. Preserve the cluster projector, nilpotent block and branch of f when the operator response is needed. VOTKP v2.9 · §§20.1–20.2 
 B78 · L2-L1 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Gravity Ledger Ed. 6
```

## B87 — A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical.

Source lines 1802–1823; grade T; route L2→L3.

```text
=== SECTION 87 ===
class="bridge" style="color:#E0793A">
 B87 L2 → L3 
 L2 L3 Spectrum → Wall 
 theorem 
 A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. 
 forbidden: gap ∼ ϑ², holonomy +1 · allowed or broken: gap ∼ r, holonomy −1 selection rule: a linear term needs the displacement’s symmetry type inside the symmetric square of the degenerate pair’s the rule is what the symmetry allows, not whether there is one 
 At a degenerate point fixed by a symmetry, what decides the order of the crossing is whether that symmetry allows a linear coupling between the degenerate pair and the displacement. On the equal-mass shape sphere the operator is invariant under every rotation about the pole: the traceless part turns twice as fast as the displacement, no linear term survives, and the gap closes quadratically with no Berry phase. A threefold symmetry alone would allow it, as in the Jahn–Teller cone; and unequal masses break the symmetry and leave genuine cones. 
 equal masses (protected) gap/ϑ² → 1.0000 masses 1, 2, 3 (broken) gap/r → 0.4006 holonomy +1 holonomy -1 radius of the loop decreasing to the right 
 How to cross 
 1 Carry A real symmetric 2×2 family near a degenerate point, and the symmetry fixing that point. 
 2 Check Compare how the displacement and the traceless part of the tensor transform: their rotation weights. 
 3 Arrive The order of the gap and the holonomy, before computing either. 
 Closed when The weights must be read from the actual action; naming the group is not enough (Z₃ allows what SO(2) forbids). 
 Links builds on B155 On the shape sphere the Gram spectrum is cos²ϑ and 1. pairs with B9 Around a defect, the winding is what survives. feeds B88 Shape space is a crystal: uniaxial when protected, biaxial when not. contrasts B26 Coalescence alone is not enough. 
 Linked from same form as B172 The cover keeps a sign the Gram observer cannot see. pairs with B173 Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. contrasts B156 No global most-rigid direction on the shape sphere: the poles sum to χ(S²). pairs with B76 A degenerate point is a count in hiding. 
 Why it holds Under a rotation by α about the fixed point the displacement turns by α and the traceless symmetric tensor by 2α. A linear map between them is equivariant for all α only if it vanishes, so continuous rotation symmetry forces the quadratic term. For α = 2π/3 alone, turning by 2α equals turning by −α, so the conjugate linear map is allowed: the Jahn–Teller cone. 
 Witness Equal masses: gap/ϑ² = 0.996671, 0.999967, 0.9999997, 0.99999998 at ϑ = 10⁻¹ … 10⁻⁴; holonomy +1; the operator is rotation-invariant about the pole to 2e-15. Masses 1, 2, 3: gap/r → 0.40062 at the conical point, holonomy -1. The linear coupling [[x, −y], [−y, −x]] is equivariant under the 120° rotation to 8e-16 and fails under a generic rotation by 1.22; its cone has gap/r = 2.0. 
 Reference Three-Body v3 · Three-Body v3 Theorem 5, Proposition 13, Remark 7 (repaired) · three-body operator rebuilt; equivariance tests 
 B87 · L2-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Three-Body v3
```

## B88 — Shape space is a crystal: uniaxial when protected, biaxial when not.

Source lines 1823–1844; grade T; route L3→L7.

```text
=== SECTION 88 ===
class="bridge" style="color:#D8534F">
 B88 L3 → L7 
 L3 L7 Wall → Realizations 
 theorem 
 Shape space is a crystal: uniaxial when protected, biaxial when not. 
 equal masses: 2 points, one axis · m = (1, 2, 3): 4 points, two axes M = diag(cos ϑ, 1)R φ ᵀQR φ diag(cos ϑ, 1) · axes at φ along Q’s eigenvectors, cos²ϑ = q min /q max two index sheets, so the degeneracies are optic axes 
 The two eigenvalues of the relational operator are two index sheets, so their touchings are optic axes. With equal masses they touch at the poles: one axis meeting the sphere twice, the uniaxial case. Unequal masses split the touching into four isolated conical points on two axes, the biaxial case, confined to the plane of the residual symmetry. At such a point the lower sheet has no single normal: a circle of ray directions, conical refraction in shape space. 
 equal masses: one axis masses 1, 2, 3: two axes axes at cos²ϑ = 36/49 · near an axis the lower sheet’s gradient takes 12 directions on 12 approaches: a circle of rays 
 How to cross 
 1 Carry The three squared mutual distances over I as a map from the mass-weighted shape sphere. 
 2 Check Masses fixed; the map is affine in (w₁, w₂), which defines Q. 
 3 Arrive The number and position of the optic axes. 
 Closed when Positions depend on how distances are weighted by mass; the uniaxial–biaxial split does not. 
 Links builds on B87 A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. builds on B47 The same operator rebuilds the choreography. pairs with B157 Knot complements carry an integer record; a mirror-symmetric knot records zero. 
 Linked from same form as B115 Three distances lose the triangle’s orientation. 
 Why it holds In the orthonormal frame (e ϑ , e φ ), dΦ = L R φ diag(cos ϑ, 1), so M is that product. It is a multiple of the identity only when R φ ᵀQR φ is diagonal (φ along an eigenvector of Q) and cos²ϑ q max = q min : two φ’s and two hemispheres, four points on two axes. Equal masses give Q ∝ I and only the poles. 
 Witness Rebuilt for masses 1, 2, 3 on the mass-weighted sphere: q min /q max = 36/49 exactly, so the axes sit at cos²ϑ = 0.734694, sin²ϑ = 0.265306; all four points found by minimisation to 1e-9, and the pole now has a gap of 0.1204. Near an axis the lower sheet’s gradient points in 12 distinct directions over 12 approaches. 
 Reference Three-Body v3 · Three-Body v3 Propositions 14, 16 · operator rebuilt; minimisation 
 B88 · L3-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Three-Body v3
```

## B94 — A ledger that is Lipschitz in the forgiving metric cannot mark a wall.

Source lines 1949–1975; grade T; route L5→L3.

```text
=== SECTION 94 ===
class="bridge" style="color:#79C089">
 B94 L5 → L3 
 L3 L5 Memory → Wall 
 theorem 
 A ledger that is Lipschitz in the forgiving metric cannot mark a wall. 
 |Δ (1/n) log det η | = C K · d H one transposition costs 2/n in normalized Hamming exact; C K depends on the knot and not on the number of points 
 Feed a finite permutation representation into the transported package — the Alexander polynomial, the colored Jones tower and the twisted Reidemeister torsion — and every two-bridge knot tested returns a non-unit twisted polynomial. Then perturb: one transposition costs 2/n in normalized Hamming, the map stops being a homomorphism, and only a regularized determinant survives. Its normalized response is exactly proportional to the Hamming cost, with the constant flat in n. A Lipschitz intensive observable falls to zero with the defect, so the estimate that makes the functional well defined on approximate systems is the estimate that stops it obstructing them. 
 LIPSCHITZ, THEREFORE NO FLOOR 
 response = Cₖ · dₕ 
 slope fixed, no dependence on n 
 small defect, small reading — and no floor beneath it 
 η-plateau 1.863e-2 
 ten knots, n from 6 to 96 
 How to cross 
 1 Carry A finite permutation representation of the knot group with its colored data, and the regularized log-determinant at fixed η. 
 2 Check Pad with trivial points so the twisted Fox matrix block-diagonalizes and the perturbed block does not grow; subtract the coboundary direction exactly by gauge fixing rather than averaging over it. 
 3 Arrive An exact Lipschitz law: response = C K · d H , flat in n. 
 Closed when A Lipschitz observable cannot be bounded below while the defect is not — it can never mark a wall. 
 Links builds on B7 Unit-circle roots are where the integer may step. same form as B116 A permutation count is a projector distance. pairs with B95 The threshold profile reads the cycle type. 
 Linked from built on by B96 The gap between the rails is the supply. built on by B146 The permutation coboundary constant of the complete complex is k/3. 
 Why it holds Padding with trivial points block-diagonalizes the twisted Fox matrix, so one transposition changes a block of fixed size. The regularized determinant response is then a fixed amount per moved point, and dividing by n gives a response proportional to the Hamming fraction with a knot-dependent constant. Anything with that Lipschitz bound tends to zero with the defect. 
 Witness Ten two-bridge knots, n = 6 to 96: response ÷ Hamming cost constant in n for each knot; regularization plateau 1.863×10⁻² unchanged from η = 10⁻² to 10⁻⁵. 
 Reference Sofic trace · COLTOR-GATE-01 · ten two-bridge knots, n = 6 to 96 · η-plateau 1.863×10⁻² unchanged from η = 10⁻² to 10⁻⁵ 
 B94 · L5-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Sofic trace
```

## B95 — The threshold profile reads the cycle type.

Source lines 1975–1996; grade T; route L4→L5.

```text
=== SECTION 95 ===
class="bridge" style="color:#C9A227">
 B95 L4 → L5 
 L4 L5 Census → Memory 
 theorem 
 The threshold profile reads the cycle type. 
 C(ε) = Σ j #{ k : sin²(πk/L j ) ≥ ε } Gram spectrum on a cycle of length L: 2 sin²(πk/L) · a long cycle holds 1 − (2/π) arcsin √ε flat in ε if and only if every cycle is a transposition — at fixed Hamming cost 
 Each moved point of a permutation defect carries one unit displacement, and that is a direction; two directions stay apart at threshold ε when sin²θ ≥ ε. The Gram matrix of the family splits over the cycles, so the number of resolvable directions is fixed by the cycle type and by nothing else — half the demand at every threshold when the cycles are transpositions, running with ε as soon as they are longer. 
 swaps one cycle SAME HAMMING COST wedges never meet wedges overlap and merge θε = arcsin√ε C(ε) ε flat running 
 How to cross 
 1 Carry The defect as its set of moved points, each with its unit displacement (e π(i) − e i )/√2. 
 2 Check Threshold on sin²θ; for a transposition the two neighbor entries add, so its Gram block is [[1, −1], [−1, 1]]. 
 3 Arrive The cycle type, read from the threshold profile: flat for swaps, running for anything longer. 
 Closed when The profile is blind to placement; the per-cell demand reads placement and is blind to cycle type. 
 Links extends B16 A direction costs one channel. pairs with B117 Swaps are the extremal shuffle. builds on B80 The running is measured from two sides. 
 Linked from pairs with B94 A ledger that is Lipschitz in the forgiving metric cannot mark a wall. pairs with B96 The gap between the rails is the supply. pairs with B146 The permutation coboundary constant of the complete complex is k/3. 
 Why it holds Unit displacements on one cycle of length L have Gram matrix I − ½(S + Sᵀ), with S the cycle shift — half the cycle-graph Laplacian — with eigenvalues 2 sin²(πk/L). For a transposition the two neighbour terms coincide and add, giving [[1, −1], [−1, 1]], with eigenvalues 0 and 2: one direction at every threshold. A long cycle keeps the fraction of k with sin²(πk/L) ≥ ε, which tends to 1 − (2/π) arcsin √ε. 
 Witness n = 96, 24 moved points: twelve transpositions hold 12 directions at every ε from 0.02 to 0.90; arrangements with longer cycles swing by 12 to 18. 
 Reference k/3 permutation paper · §5, Theorem 7 and Corollary 9 · n = 96, 24 moved points: twelve transpositions hold 12 at every ε from 0.02 to 0.90; longer cycles swing 12–18 · no two cycle types share a Gram spectrum up to 40 moved points 
 B95 · L4-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley k/3 permutation paper
```

## B102 — Ratios need an anchor to recover binding.

Source lines 2120–2141; grade T; route L6→L5.

```text
=== SECTION 102 ===
class="bridge" style="color:#9B7FD4">
 B102 L6 → L5 
 L6 L5 Volume → Memory 
 theorem 
 Ratios need an anchor to recover binding. 
 I k+1 = I k (1 + Γ k )/(1 − Γ k ) B q = Σ j=q+1…Z I j · E q = −B q shape from the ratios, scale from one anchor 
 Reverse the peel by retaining one absolute threshold and the ordered ratios. Sum the remaining thresholds to obtain the binding energy of the ion relative to the bare nucleus and free electrons. With a separately specified nuclear mass, this ledger supplies the electronic binding correction to atomic mass. 
 anchor ×1 anchor ×½ Γ = ⅓ Γ = ⅓ Γ = ⅓ threshold same ratios, same shape · the anchor alone sets the binding 
 How to cross 
 1 Carry One energy anchor, all ratios with their grades, Z, charge q, and the ground-state convention. 
 2 Check A complete ladder and one consistent energy zero. 
 3 Arrive The binding ledger B q , and with a nuclear mass, the atomic-mass correction. 
 Closed when Threshold reconstruction does not rebuild a wavefunction or optical matrix elements. 
 Links builds on B97 A threshold ratio is a Smith coordinate. same form as B61 Size and mass cannot scale the same way. sharpens B20 Some questions are closed to their own instrument. 
 Linked from fed by B99 A shell wall separates into two contributions. 
 Why it holds Invert the Cayley coordinate rung by rung: I k+1 = I k (1 + Γ k )/(1 − Γ k ). Every rung is fixed relative to the anchor, so one absolute threshold fixes all of them, and the sum of the remaining thresholds is the energy to strip the ion bare. 
 Witness Ladder 1, 2, 4, 8 at Γ = ⅓ on every rung: total 15 with anchor 1, total 7.5 with anchor ½. 
 Reference VOTKP v2.9 · §§20.1.3–20.1.4 and the reverse-peel records · ladder 1, 2, 4, 8 at Γ = ⅓ 
 B102 · L6-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley VOTKP v2.9
```

## B104 — Silence is certified by finitely many moments.

Source lines 2162–2183; grade T; route L5→L0.

```text
=== SECTION 104 ===
class="bridge" style="color:#79C089">
 B104 L5 → L0 
 L5 L0 Memory → Calibration 
 theorem 
 Silence is certified by finitely many moments. 
 B(zI − D)⁻¹C ≡ 0 ⇔ BD j C = 0 for j = 0, …, q−1 Cayley–Hamilton carries the zeros the rest of the way 
 To certify that a q-dimensional hidden block never transfers a signal between the declared input and output, test its first q matrix moments. Cayley–Hamilton propagates those zeros to every later moment. Checking fewer can miss a delayed response: the finite bound is sharp. 
 D moves the signal one site per step 0 1 2 3 4 input C output B j = 0 0 j = 1 0 j = 2 0 j = 3 0 j = 4 1 BDʲC four moments: all silent — not enough q = 5 moments decide 
 How to cross 
 1 Carry D, input map C, output map B, hidden dimension q, and every tested moment. 
 2 Check Finite-dimensional, linear, time-invariant hidden block. 
 3 Arrive A finite certificate that the hidden block is silent for all time. 
 Closed when Silence is relative to these input and output maps; it does not say the hidden state is absent. 
 Links builds on B48 The seam is a Schur complement. same form as B78 One contour, any function, no eigenvectors. pairs with B103 Three cumulants recover three transmissions. 
 Linked from built on by B182 Delay is not trapping: a slow return and no return differ only in the limit. same form as B126 The selected trace-log answers every source probe; finitely many fix it. same form as B135 Dual transport conserves the pairing, not the Euclidean metric. pairs with B161 A hidden preservation shows as a finite return. 
 Why it holds Expand (zI − D)⁻¹ = Σ j≥0 D j /z j+1 : the transfer vanishes identically exactly when every moment BD j C vanishes. By Cayley–Hamilton, D q is a combination of I, D, …, D q−1 , so the first q moments decide all the rest. 
 Witness A five-site shift with input at site 0 and output at site 4: BD j C = 0, 0, 0, 0, 1. Checking four moments would have called it silent. 
 Reference VOTKP v2.9 · §5.5 · resolvent expansion and Cayley–Hamilton · q = 5 nilpotent shift first speaks at j = 4 
 B104 · L5-L0 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley VOTKP v2.9
```

## B106 — One more color resolves this blind census.

Source lines 2204–2224; grade V; route L4→L4.

```text
=== SECTION 106 ===
class="bridge" style="color:#C9A227">
 B106 L4 → L4 
 L4 Census → Census 
 measured 
 One more color resolves this blind census. 
 J₂(K) = J₂(K′) · J₃(K) = J₃(K′) J₄(K; s = 3) ≠ J₄(K′; s = 3) mod (2³¹ − 1) 21 volume-different pairs, measured 
 For 21 computable volume-different pairs in the 11–12 crossing census, colors 2 and 3 have identical Laurent coefficient lists, with the declared mirror convention. Color 4 gives a differing modular evaluation in every pair. A finer representation separates distinctions that the coarser record erased. 
 color 2 color 3 color 4 all 21 pairs merged all 21 split 
 How to cross 
 1 Carry Knot and mirror conventions, normalization, integer Laurent coefficients, s = q 1/2 , modulus and guards. 
 2 Check The same mirror convention for both knots of a pair. 
 3 Arrive A certificate that the pair differs — one differing residue suffices. 
 Closed when An equal residue would not certify equality; this is a finite census, not completeness of the colored Jones hierarchy. 
 Links extends B7 Unit-circle roots are where the integer may step. builds on B10 Memory is stored in the moduli space. pairs with B107 A knot does not fix its field loading. 
 Why it holds Equal integer polynomials have equal residues at every evaluation point modulo every prime. So a single differing residue certifies that the polynomials differ; an equal residue certifies nothing. 
 Witness 21 volume-different pairs at 11–12 crossings: colors 2 and 3 identical coefficient for coefficient; color 4 at s = 3 differs modulo 2³¹ − 1 in every pair. 
 Reference VOTKP v2.9 · §13.4 · certify_ladder.py · exact_validate.py · certify_ladder_selftest.py 
 B106 · L4-L4 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley VOTKP v2.9
```

## B108 — The same local record can lead to opposite futures.

Source lines 2245–2266; grade V; route L5→L7.

```text
=== SECTION 108 ===
class="bridge" style="color:#79C089">
 B108 L5 → L7 
 L5 L7 Memory → Realizations 
 measured 
 The same local record can lead to opposite futures. 
 |ψ±⟩ = (|10⟩ ± i|01⟩)/√2 ρ₁ = ρ₂ = I/2 · later imbalance = ±sin(2gt) the correlation phase is the missing record 
 The two states have identical local density matrices and opposite correlation phases. Under the same exchange Hamiltonian, their later population imbalance has opposite sign. A local summary adequate for the present is insufficient for the future; the missing correlation record is a reusable witness of that failure. 
 ψ+ ψ− +0.531186 −0.531186 start: ρ₁ = ρ₂ = I/2 for both t = 0.4 imbalance P₁₀ − P₀₁ over t = 0 → 1 at g = 0.7 
 How to cross 
 1 Carry The joint state or its coherence, exchange coupling g, evolution time, subsystem labels and readout sign. 
 2 Check Exchange Hamiltonian g(|10⟩⟨01| + |01⟩⟨10|), ħ = 1, imbalance P₁₀ − P₀₁. 
 3 Arrive A witness that local records cannot predict the later response. 
 Closed when Dephasing changes the global state; it is not a cost-free intervention. 
 Links same form as B35 Phase crosses what amplitude cannot. builds on B79 When the vector is unavailable, take the phase. sharpens B71 Distance is blind to orientation; holonomy is not. 
 Linked from same form as B176 The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH. 
 Why it holds On the pair {|10⟩, |01⟩} the Hamiltonian is gσ x , and d⟨σ z ⟩/dt = 2g⟨σ y ⟩. The states |ψ±⟩ start with ⟨σ z ⟩ = 0 and ⟨σ y ⟩ = ±1, so the imbalance is ⟨σ z ⟩(t) = ±sin(2gt). Tracing out either site leaves I/2 for both states. 
 Witness g = 0.7, t = 0.4: imbalance ±sin(0.56) = ±0.531186. 
 Reference VOTKP v2.9 · §§20.5.2–20.5.3, collective-phase witnesses · g = 0.7, t = 0.4: sin(0.56) = 0.531186 
 B108 · L5-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley VOTKP v2.9
```

## B110 — A silent direction can change the next response.

Source lines 2287–2308; grade T; route L1→L2.

```text
=== SECTION 110 ===
class="bridge" style="color:#4FA3C7">
 B110 L1 → L2 
 L2 L1 Subspace → Spectrum 
 theorem 
 A silent direction can change the next response. 
 ∂ b P = 0 does not imply ∂ b g aa = 0 g aa = ½ Tr[(∂ a P)²] silence is a statement at one order 
 A block-diagonal change leaves the present spectral subspace unmoved at first order. It can still shift the cross-gap energies or rotate states inside each sector, changing how another perturbation moves the subspace. Silence is a statement at one order and for one readout; retaining the operator records the conditions for the next response. 
 g aa   = ¼ 0.087 the response to a still moves ∂ b   P = 0 : the projector holds 0 0.7 b, with a = 0 · H = σz + aσx + bσz 
 How to cross 
 1 Carry The operator family, both directions a and b, the mixed derivative ∂ b ∂ a P, gap changes and intra-sector rotations. 
 2 Check A persistent isolated spectral cluster; derivatives that include the changing eigenvectors. 
 3 Arrive The response of the metric along a direction the projector ignores. 
 Closed when Freezing the eigenbasis can erase the three-state terms that carry the effect. 
 Links builds on B25 The gaps belong to the susceptibility. same form as B72 The gap is a stiffness. feeds B114 The first surviving derivative is still tangent. 
 Linked from sharpened by B126 The selected trace-log answers every source probe; finitely many fix it. same form as B139 A traceless perturbation enters the zeta ledger at second order. contrasts B164 A static magnetic zero mode cannot source its own field. 
 Why it holds Write H = (1 + b)σ z + aσ x . At a = 0 the ground projector is the same for every b, so ∂ b P = 0. But the two-level metric is g aa = ¼|∂ a n|², with n the unit Bloch vector, and ∂ a n = 1/(1 + b) at a = 0, so g aa = 1/[4(1 + b)²] still moves with b. 
 Witness b from 0 to 0.7: g aa falls from 0.25 to 0.0865 while ∂ b P stays exactly zero. 
 Reference IQGT v7.3.1 · §§4.2–4.3 and 7.1 · s4_checks_v2.py 11/11 · silent witness ∂ b g₀₀ ≈ 0.1130 
 B110 · L1-L2 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley IQGT v7.3.1
```

## B114 — The first surviving derivative is still tangent.

Source lines 2369–2389; grade T; route L1→L1.

```text
=== SECTION 114 ===
class="bridge" style="color:#4FA3C7">
 B114 L1 → L1 
 L1 Subspace → Subspace 
 theorem 
 The first surviving derivative is still tangent. 
 P (1) = ⋯ = P (m−1) = 0 P (m) = PP (m) + P (m) P hidden motion appears at order m 
 Differentiate idempotence until the first nonzero projector derivative appears. Every lower product vanishes, so that derivative obeys the original tangent law. The chordal distance begins at order |ε| m , and its square at order |ε| 2m . The metric’s first-order kernel can therefore contain motion visible only at a higher resolution. 
 m = 1 slope 1 m = 2 slope 2 m = 3 slope 3 10⁻¹ 10⁻² ε shrinking → · log d = m log ε − log m! 
 How to cross 
 1 Carry The first nonzero jet, its order m, the Taylor remainder, the path parameter and the distance normalization. 
 2 Check A C m+1 path of orthogonal projectors. 
 3 Arrive The order of motion hidden by first-order silence, read as a log–log slope. 
 Closed when Odd m separates the two sides; t = ε m is not a local diffeomorphism at zero. 
 Links extends B57 Zero length, and still moving. same form as B90 The clock exponent says whether a system is open. builds on B110 A silent direction can change the next response. 
 Why it holds Differentiate P² = P m times. All the lower derivatives vanish, so only P (m) P + PP (m) survives, which is the tangent law again. Taylor then gives P(ε) − P(0) = ε m P (m) /m! + O(ε m+1 ). Even m makes the two sides agree to leading order (a fold); odd m makes them separate (the family passes through). 
 Witness d = ε m /m! for m = 1, 2, 3: log–log slopes 1, 2, 3. At m = 4 the two sides meet (a fold); at m = 5 the family passes through. 
 Reference IQGT v7.3.1 · §8.5, Proposition 8.6 · silent_order_check.py m = 2–5 · Lean: m = 2 identity 
 B114 · L1-L1 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley IQGT v7.3.1
```

## B115 — Three distances lose the triangle’s orientation.

Source lines 2389–2410; grade T; route L7→L3.

```text
=== SECTION 115 ===
class="bridge" style="color:#E8E3D4">
 B115 L7 → L3 
 L3 L7 Realizations → Wall 
 theorem 
 Three distances lose the triangle’s orientation. 
 P = ψψ†/‖ψ‖² · ψ = (ρ₁, ρ₂) distance record: (w₁, w₂, w₃) ↦ (w₁, w₂) mirror sheets fold at the collinear circle 
 The Jacobi-vector projector keeps triangle shape after removing size and planar rotation. Normalized squared mutual distances retain two components of its shape-sphere vector and lose the sign of the oriented area. A triangle and its mirror then share a record. Their sheets meet at the collinear circle, where the distance pullback has a transverse kernel. 
 1 2 3 + area 1 2 3 − area same three side lengths shape sphere collinear circle where the sheets meet 
 How to cross 
 1 Carry Mass and Jacobi conventions, particle labels, normalized distances — and the orientation sign when a full shape is needed. 
 2 Check Three labelled equal masses in the plane, away from total collision. 
 3 Arrive The shape up to reflection, from three distances. 
 Closed when The distance-record metric is not the round mass metric that drives the motion. 
 Links sharpens B71 Distance is blind to orientation; holonomy is not. builds on B34 A shape space carries a state-space metric. same form as B88 Shape space is a crystal: uniaxial when protected, biaxial when not. 
 Linked from contrasts B138 Join edges force thickness three: C₇[K₄] is not biplanar. same form as B155 On the shape sphere the Gram spectrum is cos²ϑ and 1. pairs with B197 The triangle’s first prime keeps the cubic record that both books erase. same form as B206 Three overlaps of two subspaces, and the books see only the first. 
 Why it holds For equal masses the three normalized squared distances are (1 + w·u ij )/3, with u ij three unit vectors at 120° in the (w₁, w₂) plane. The oriented area lives in w₃ alone, so the distances keep w₁, w₂ and lose its sign. The map (w₁, w₂, w₃) ↦ (w₁, w₂) drops rank on the circle w₃ = 0. 
 Witness A labelled scalene triangle and its mirror image: identical side lengths, opposite area, w₃ = ±. 
 Reference IQGT v7.3.1 · §8.5, Example 8.8 · rigidity_checks.py · Lean: mirror_same_distance 
 B115 · L7-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley IQGT v7.3.1
```

## B122 — A Jordan block grows before it decays exactly when κ = |μ|/b > 2.

Source lines 2533–2554; grade T; route L2→L7.

```text
=== SECTION 122 ===
class="bridge" style="color:#E0793A">
 B122 L2 → L7 
 L2 L7 Spectrum → Realizations 
 theorem 
 A Jordan block grows before it decays exactly when κ = |μ|/b > 2. 
 ‖e −Jt ‖ = e −bt (√(4 + μ²t²) + |μ|t)/2 J = [[b, μ], [0, b]] · M max = exp[arsinh(√(κ² − 4)/2) − √(κ² − 4)/κ] at t * = √(κ² − 4)/|μ| a spectrum that only decays, a norm that first grows 
 A 2×2 Jordan block with decay rate b and coupling μ has a single eigenvalue and still amplifies for a while. Its semigroup norm has a closed form, and the transient rises above one exactly when the coupling beats twice the decay. An input confined to the interface direction, rather than the optimal state, needs more: κ above 2.48527. 
 κ = 1.5 κ = 2 κ = 3 κ = 4 0 1 2 3 4 5 1 b t · ‖e^{−Jt}‖ for J = [[b, μ], [0, b]], κ = |μ|/b 
 How to cross 
 1 Carry A defective block J = [[b, μ], [0, b]] with b > 0, in the norm the block is read in. 
 2 Check b > 0; the input is either the optimal right singular vector or the stated interface vector. 
 3 Arrive Whether, when and how much the block amplifies: t * and M max . 
 Closed when In a metric where the operator is normal there is no transient at all; the bound belongs to the norm. 
 Links builds on B2 Normality is exactly commutation. same form as B19 The wall stiffens as fast as it is stressed. feeds B165 Tilting the field into the shear trades amplification for stored stress. contrasts B171 The transport is normal in its own metric; its non-normality belongs to the frame. 
 Linked from same form as B145 The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε. pairs with B44 Five keeps the sectors apart; the small block drives the large one. same form as B199 One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. pairs with B201 Along the relaxation flow both books fall, and the total drained is the departure from normality. 
 Why it holds N² = 0 for N = [[0, 1], [0, 0]], so e −Jt = e −bt (I − μtN). The top singular value of [[1, s], [0, 1]] is (√(4 + s²) + |s|)/2 = e arsinh(|s|/2) , so log‖e −Jt ‖ = arsinh(|μ|t/2) − bt. The first term is concave with slope |μ|/2 at t = 0, so the norm exceeds 1 for some t > 0 exactly when |μ|/2 > b. Setting the derivative to zero gives t * . 
 Witness κ = 3: t * = √5/3 = 0.745356 (b = 1) and M max = 1.242428, both matched by a direct scan. The interface-only input overshoots only for κ > κ r = 2.485267513, from x = bt solving 1 − x = e −2x (x = 0.796812). The closed form matches ‖expm(−Jt)‖ to 10⁻¹⁰. 
 Reference Filament rev. 4 · Theorem 4.1, eqs. (4.1)–(4.3) · norm checked against the matrix exponential 
 B122 · L2-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Filament rev. 4
```

## B123 — Leave the orthogonal projectors and the overlap can exceed the rank.

Source lines 2554–2575; grade T; route L1→L1.

```text
=== SECTION 123 ===
class="bridge" style="color:#4FA3C7">
 B123 L1 → L1 
 L1 Subspace → Subspace 
 theorem 
 Leave the orthogonal projectors and the overlap can exceed the rank. 
 Re Tr(P(0)P(t)) = k − ½ Re Tr(D²) t² + o(t²) q(D) = ½ Re Tr(D²) has signature (2k(n − k), 2k(n − k)) on idempotent tangents the cap Tr(PR) ≤ k belongs to orthogonal projectors 
 For orthogonal projectors the overlap Tr(P R) never exceeds the rank. On all rank-k idempotents of Mₙ(ℂ) the natural form q(D) = ½ Re Tr(D²) is neutral: half its directions are negative. Move along a negative direction and the overlap rises above k at second order; the cap is a property of self-adjointness, not of idempotence. 
 the rank k = 1 oblique: q(D) < 0 orthogonal: q(D) > 0 t · Re Tr(P(0) P(t)) for P(t) = e^{tA} P₀ e^{−tA} 
 How to cross 
 1 Carry A C² family of rank-k idempotents P(t), its tangent D = P′(0), and the form q. 
 2 Check Constant rank k; finite dimension; D satisfies PD + DP = D. 
 3 Arrive The sign of q(D) decides whether the overlap falls below or rises above k. 
 Closed when On orthogonal projectors (P = P†) q is positive and the cap holds; a restricted family carries its own inertia. 
 Links contrasts B1 Curvature cannot exceed what the metric affords. builds on B31 Change has only one place to go. feeds B124 A metric wall can sit where no eigenvalues meet. 
 Linked from pairs with B184 The two books are the halves of one product: a fixed budget and a signed trace form. 
 Why it holds Put P = diag(I k , 0). The tangent equation forces D = [[0, X], [Y, 0]] with X and Y independent, and q(D) = Re Tr(XY). With U = (X + Y†)/2 and V = (X − Y†)/2 the form becomes ‖U‖² − ‖V‖², each with 2k(n − k) real coordinates. Differentiating P² = P twice gives Tr(PD) = 0 and Tr(PP″) = −Tr(D²), which is the overlap expansion. 
 Witness The tangent signature is (2, 2, 0) at n = 2, k = 1; (8, 8, 0) at n = 4, k = 2; (12, 12, 0) at n = 5, k = 2. For P(t) = e tA P₀e −tA with A = [[0, −1], [−1, 0]] (q = −1), the overlap is 1.010033 at t = 0.1 and 1.168717 at t = 0.4; for 50 unitary rotations of a rank-2 orthogonal projector it never exceeds 2. 
 Reference Gravity Ledger ed. 6 · Theorems 1, 6 and 8, Corollaries 7 and 9 · signature counted by eigenvalues of the form on a real basis 
 B123 · L1-L1 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Gravity Ledger ed. 6
```

## B125 — The trace-log of the imported form-space operator starts with the Einstein term.

Source lines 2595–2616; grade C; route L2→L6.

```text
=== SECTION 125 ===
class="bridge" style="color:#E0793A">
 B125 L2 → L6 
 L2 L6 Spectrum → Volume 
 conjecture 
 The trace-log of the imported form-space operator starts with the Einstein term. 
 −Tr₁₁ log(I − βℝ) = 3βR + (β²/2)(R² + R μν R μν + R μνρσ R μνρσ ) + O(β³ℝ³) S B = −ℓ P ⁻⁴ ∫ √−h Tr₁₁ log(I − βℝ) · β = ℓ P ²/(48π) gives 1/(16πG) an imported action, expanded on its own branch 
 Place the trace-log ledger on the eleven-dimensional form space Λ⁰ ⊕ Λ¹ ⊕ Λ² with the curvature operator ℝ. On its analytic branch the first term is three times the scalar curvature, so one choice of β reproduces the Einstein–Hilbert coefficient, and the second order is the Gauss–Bonnet density plus 5R μν R μν . The action is imported, and G enters through ℓ P ; this is a recovery within that action, not a derivation of gravity. 
 Λ⁰ R Λ¹ R/4 Λ² R/6 traces: R + R + R = 3R −Tr log(I − βℝ) = 3βR + (17/24)β²R² + … β = ℓ P   ²/(48π) gives 1/(16πG) constant curvature: the eleven form-sector eigenvalues of ℝ 
 How to cross 
 1 Carry A four-dimensional metric h, its curvature operator on forms ℝ = R ⊕ R μ ν ⊕ ℛ μν ρσ , and a small β. 
 2 Check βℝ small enough for the logarithm’s series on the stated branch. 
 3 Arrive The Einstein term with coefficient 1/(16πG), plus quadratic corrections. 
 Closed when The covariant variation, the branch and the form-space normalisation are further inputs; the projector metric of B1 is a different object. 
 Links builds on B78 One contour, any function, no eigenvectors. feeds B14 The budget is written on horizons. contrasts B43 The last metric choice is removed. 
 Linked from built on by B29 The coefficients meet the classical ones. same form as B184 The two books are the halves of one product: a fixed budget and a signed trace form. 
 Why it holds −log(I − X) = X + X²/2 + …. The curvature trace is R on Λ⁰, Tr R μ ν = R on Λ¹, and the normalised Riemann endomorphism has trace R on Λ², so the first order is 3βR. The squared traces are R², R μν R μν and R μνρσ R μνρσ . With the prefactor ℓ P ⁻⁴, matching 3β/ℓ P ⁴ to 1/(16πℓ P ²) fixes β. 
 Witness On constant curvature the form-sector eigenvalues are R once, R/4 four times and R/6 six times, and −log(1 − βR) − 4 log(1 − βR/4) − 6 log(1 − βR/6) = 3βR + (17/24)β²R² + O(β³), matching the general expansion. Solving 3β/ℓ P ⁴ = 1/(16πℓ P ²) gives β = ℓ P ²/(48π) symbolically. 
 Reference Gravity Ledger ed. 6 · §13, Proposition 23 · action of Bianconi, branch of Pereira · series and coefficient checked symbolically 
 B125 · L2-L6 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Gravity Ledger ed. 6
```

## B126 — The selected trace-log answers every source probe; finitely many fix it.

Source lines 2616–2637; grade T; route L2→L0.

```text
=== SECTION 126 ===
class="bridge" style="color:#E0793A">
 B126 L2 → L0 
 L2 L0 Spectrum → Calibration 
 theorem 
 The selected trace-log answers every source probe; finitely many fix it. 
 ∂ t Z C (K + tB)|₀ = Tr(P C K⁻¹B) q C (b) = b†P C K⁻¹b = Σ λ∈J λ⁻¹‖P λ b‖² ≥ 0 a ledger that can be probed, and a subspace that can be recovered 
 Select a spectral cluster with a contour and record Z C = Σ log λ over it. Its response to a rank-one source b b† is a positive quadratic form whose null space is exactly the complement of the cluster: a source can be silent to a record that exists. Probing along eᵢ, eᵢ + eⱼ and eᵢ + ieⱼ recovers P C K⁻¹ entry by entry, and its support is the selected subspace. 
 selected silent: q = 0 q C   (b) = Σ λ⁻¹ ‖P_λ b‖² zero exactly on ker P C   n + n(n − 1) probes recover P C   K⁻¹ and its support P C   q on the plane of one selected and one silent direction 
 How to cross 
 1 Carry An invertible K, a contour C isolating a cluster, an analytic logarithm there, and calibrated complex sources b. 
 2 Check K = K† > 0 for positivity; sources in a known orthonormal basis; a way to vary K by t b b†. 
 3 Arrive The full matrix P C K⁻¹ and the selected projector P C from n² probe readings. 
 Closed when The unperturbed number Z C alone does not determine the subspace; without positivity the response is not a measure. 
 Links builds on B78 One contour, any function, no eigenvectors. sharpens B110 A silent direction can change the next response. same form as B104 Silence is certified by finitely many moments. 
 Linked from pairs with B132 A probe set either certifies the target or leaves an invisible perturbation. 
 Why it holds With R(z) = (z − K)⁻¹, ∂ t R = RBR, so ∂ t Z C = (1/2πi)∮ log z Tr(RBR) dz = −(1/2πi)∮ log z ∂ z Tr(BR) dz. Integrating by parts around the closed contour gives (1/2πi)∮ z⁻¹Tr(BR) dz = Tr(BP C K⁻¹). For positive K, P C K⁻¹ = Σλ⁻¹P λ is positive with range Ran P C ; polarisation recovers each entry. 
 Witness A random 5×5 positive K with the two lowest eigenvalues selected: the finite-difference derivative 11.801369063 against Tr(P C K⁻¹B) = 11.801369063. 25 probes recover P C K⁻¹ to 10⁻¹², whose support equals P C ; a probe along an unselected eigenvector reads 2e-17. 
 Reference Gravity Ledger ed. 6 · Theorem 26, Corollaries 27–28 · derivative, tomography and support checked numerically 
 B126 · L2-L0 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Gravity Ledger ed. 6
```

## B131 — Two optical readings bound the metric from both sides.

Source lines 2718–2738; grade T; route L0→L1.

```text
=== SECTION 131 ===
class="bridge" style="color:#9AA9B2">
 B131 L0 → L1 
 L1 L0 Calibration → Subspace 
 theorem 
 Two optical readings bound the metric from both sides. 
 B/β(a) ≤ g ≤ F 1/4 (B/2) 3/4 B = [R(y₂) − R(y₁)]/(y₂ − y₁) · β(a) = 2a³/[(a² − y₁)(a² − y₂)] · F = ⟨K⟩ (oscillator budget) a divided difference brackets the metric 
 Take the subgap response at two frequencies and form its divided difference. Between resonances that single number keeps exactly the metric’s silent subspace, and with an oscillator-strength budget it bounds the quantum metric from below and above. The static response is bracketed by the metric too, so two optical readings and a sum rule pin the geometry to an interval. 
 the metric g = 0.6556 B / β(a): lower bound upper bound, with the oscillator budget F second reading y₂ (first at y₁ = 0) · gap a = 1 
 How to cross 
 1 Carry Two subgap readings R(y₁), R(y₂) in one field direction, the gap a, and an independent oscillator budget F. 
 2 Check 0 ≤ y₁ < y₂ < a², no pole crossed; response, density, gap and budget in one calibration. 
 3 Arrive An interval for g, and with measurement errors an interval that can flag inconsistent data. 
 Closed when Without the budget F only the lower bound survives; an empty interval means the hypotheses fail. 
 Links builds on B130 Below the gap, the optical response and the quantum metric share a null space. sharpens B1 Curvature cannot exceed what the metric affords. same form as B103 Three cumulants recover three transmissions. 
 Why it holds In spectral form g = ∫t⁻²dμ, B = ∫2t dμ/[(t² − y₁)(t² − y₂)], F = ∫t dμ. The ratio of the B kernel to the g kernel decreases in t, so B ≤ β(a)g. Also B ≥ 2∫t⁻³dμ, and Hölder on t⁻² = t 1/4 (t⁻³) 3/4 gives g ≤ F 1/4 (∫t⁻³dμ) 3/4 . 
 Witness Gap a = 1, three transitions at 1, 1.5, 3 with weights 0.5, 0.3, 0.2, readings at y = 0 and 0.5: 0.5611 ≤ g = 0.6556 ≤ 1.2165. On 300 random spectra the lower and upper bounds and the static bounds 2ag ≤ α₀ ≤ 2(g²F) 1/3 , α₀² ≤ 2FB all hold. 
 Reference Light ed. 7.2 · Proposition 4.5a, Corollaries 4.7–4.8 · bounds checked on random spectral measures 
 B131 · L0-L1 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Light ed. 7.2
```

## B132 — A probe set either certifies the target or leaves an invisible perturbation.

Source lines 2738–2758; grade T; route L0→L1.

```text
=== SECTION 132 ===
class="bridge" style="color:#9AA9B2">
 B132 L0 → L1 
 L1 L0 Calibration → Subspace 
 theorem 
 A probe set either certifies the target or leaves an invisible perturbation. 
 F ∈ span ℝ {uᵢuᵢᵀ} ⇒ Tr(RF) = Σ aᵢ q R (uᵢ) otherwise ∃ H = Hᵀ: uᵢᵀHuᵢ = 0 ∀i, Tr(HF) ≠ 0 · Q = Σⱼ D(yⱼ)² has ker Q = ∩ ker A m an identifiability dichotomy with certificates either way 
 Read a quadratic form R only through probe directions uᵢ. A target linear functional Tr(RF) is determined for every R exactly when F lies in the span of the probe outer products; then the readings combine into it with fixed coefficients. Otherwise there is a symmetric perturbation that every probe misses and the target sees, even among positive-definite R. Finitely many signed responses at non-pole frequencies recover the support of a change. 
 u₁ u₂ u₃ e₃: no probe reaches it F in span{uᵢuᵢᵀ}: Tr(RF) = Σ aᵢ q R   (uᵢ) a = (0.5, −2.5, 1.5) otherwise: H with uᵢᵀHuᵢ = 0 and Tr(HF) ≠ 0 R and R + tH read the same three probes in a three-dimensional space: one target certified, one invisible 
 How to cross 
 1 Carry Probe vectors uᵢ, a target F, and the readings q R (uᵢ) = uᵢᵀRuᵢ. 
 2 Check Linear algebra over the declared field; for the support statement, at least as many sample frequencies as distinct poles. 
 3 Arrive Either an exact reconstruction formula or an explicit invisible direction. 
 Closed when Special observed values (exact zeros on a positive boundary) can carry extra information this uniform statement ignores. 
 Links same form as B20 Some questions are closed to their own instrument. builds on B130 Below the gap, the optical response and the quantum metric share a null space. pairs with B126 The selected trace-log answers every source probe; finitely many fix it. 
 Why it holds If F = Σaᵢuᵢuᵢᵀ, linearity gives Tr(RF) = Σaᵢ q R (uᵢ). If not, the Frobenius-orthogonal component H of F to the span has uᵢᵀHuᵢ = ⟨H, uᵢuᵢᵀ⟩ = 0 and ⟨H, F⟩ = ‖H‖² ≠ 0; R and R + tH read the same. For the support: multiplying D(y)v by Π(p m − y) gives a vector polynomial of degree below ℓ with r ≥ ℓ zeros, so it vanishes. 
 Witness Probes e₁, e₂, (e₁ + e₂) in ℝ³: the target [[2, 1.5, 0], [1.5, −1, 0], [0, 0, 0]] is certified with a = (0.5, −2.5, 1.5); the target with an e₁e₃ entry is not, and H = F itself is invisible to all three probes with Tr(HF) = 2. Two poles sampled at two frequencies give rank Q = 2 with the untouched direction in its kernel. 
 Reference Light ed. 7.2 · Propositions 4.5b and 4.5e · span test and invisible direction checked 
 B132 · L0-L1 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Light ed. 7.2
```

## B137 — Non-normality is connection energy.

Source lines 2839–2860; grade T; route L2→L5.

```text
=== SECTION 137 ===
class="bridge" style="color:#E0793A">
 B137 L2 → L5 
 L2 L5 Spectrum → Memory 
 theorem 
 Non-normality is connection energy. 
 ⅛‖[H, H*]‖² F = Σ {i,j}∈E ‖Dᵢ − A ij D j A ij *‖² F H = D + A · Dᵢ Hermitian · A* = −A, A ij unitary on edges · U ij (X) = A ij XA ij * the self-commutator is a Dirichlet energy of the obstruction field 
 Place Hermitian blocks Dᵢ on the vertices of a graph and unitary couplings on its edges. The squared self-commutator of the whole transport is exactly the energy of the field D under the induced edge transport X ↦ A ij XA ij *. So the operator is normal exactly when D is parallel; on a connected graph that holds exactly when the base block commutes with every loop holonomy. 
 D parallel: H normal ⅛‖[H, H*]‖² off-parallel part s added at one vertex · four vertices, five edges, 2×2 blocks 
 How to cross 
 1 Carry A finite graph, Hermitian vertex blocks Dᵢ, unitary edge blocks A ij with A ji = −A ij *. 
 2 Check Unitary edge blocks, so the Frobenius norm is invariant under them. 
 3 Arrive A local, edge-by-edge reading of non-normality, and its loop test. 
 Closed when Non-unitary edge blocks break the identity; the scalar case reduces to the weighted Dirichlet identity. 
 Links builds on B2 Normality is exactly commutation. same form as B45 Curvature over a provably flat connection. pairs with B159 A path ledger is a potential exactly when every loop is silent. 
 Linked from contrasts B148 Under a tensor product the misses multiply. pairs with B183 Non-normality has an opposite: the energy of the anti-parallel field. contrasts B191 A constant is invisible to the connection energy; the opposite records it. built on by B194 One loop never frustrates a complex subspace field; two incompatible loops do. 
 Why it holds H* = D − A, so [H, H*] = −2[D, A], and [D, A] ij = DᵢA ij − A ij D j = (Dᵢ − A ij D j A ij *)A ij . Unitary invariance removes the trailing A ij , and the two orientations of each edge give equal terms, so ‖[H, H*]‖² = 4 · 2 Σ edges . Each term vanishes exactly when Dᵢ is the transport of D j . 
 Witness Four vertices, five edges, 2×2 blocks: ⅛‖[H, H*]‖² = 106.3563335634 against the edge sum 106.3563335634. With holonomies sharing an eigenbasis with D₀ and D transported along a tree, ‖[H, H*]‖ = 6e-15; adding an off-parallel part 0.3σ x at one vertex gives 2.0785. 
 Reference Non-normality v7 · One-page note, eqs. (1)–(3) · self-commutator and graph-connection framework classical · identity and loop test checked numerically 
 B137 · L2-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Non-normality v7
```

## B141 — A gapped census obeys an area law and ignores the region size.

Source lines 2921–2942; grade V; route L4→L6.

```text
=== SECTION 141 ===
class="bridge" style="color:#C9A227">
 B141 L4 → L6 
 L4 L6 Census → Volume 
 measured 
 A gapped census obeys an area law and ignores the region size. 
 N ε ∝ |∂A| (gapped) 1D: N constant in L · 2D: N linear in the side · gapless: N grows faster the census reads the boundary and nothing else 
 Count the mixed channels of a gapped free-fermion vacuum across the boundary of a region. In one dimension the count is flat as the interval grows; in two dimensions it grows with the perimeter, not the area. Close the gap and the count grows faster. The gap is the load-bearing hypothesis: it sets a correlation length, and nothing deeper than that length from the cut is counted. 
 25 50 100 200 gapped: 4 gapless: 8 → 10 1D interval length L 4 6 8 10 12 gapped 2D: N = 8(L − 1) 2D square side L 
 How to cross 
 1 Carry A free-fermion ground-state projector, a region A, and a threshold ε. 
 2 Check A spectral gap, so correlations decay on a length ξ; regions larger than ξ. 
 3 Arrive A census proportional to the boundary, independent of the region’s infrared size. 
 Closed when At a gapless point (an extended Fermi surface or a Dirac node) the area law fails. 
 Links builds on B5 Without a boundary there is no list to count. feeds B14 The budget is written on horizons. builds on B133 The off-diagonal block counts the mixed channels. 
 Linked from built on by B37 A finite count makes it finite. pairs with B80 The running is measured from two sides. 
 Why it holds Correlations of a gapped projector decay exponentially, so only channels within about ξ of the cut can be shared across it; their number scales with the size of the cut. Without a gap the decay is algebraic and the count picks up the familiar logarithm. 
 Witness Two-band chain h(k) = sin k σ x + (m + 1 − cos k)σ z at ε = 10⁻³: m = 0.5 gives N = 4 at L = 25, 50, 100, 200; the gapless m = 0 gives 8, 8, 10, 10. The two-band plane at m = 1 gives N = 24, 40, 56, 72, 88 for sides 4 to 12, exactly 8(L − 1). 
 Reference FOFT v2 · Matter v5 · FOFT Theorem 10.4 · Matter Theorem 3 · census recomputed on a stated two-band model 
 B141 · L4-L6 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley FOFT v2 · Matter v5
```

## B143 — Boundary rates split on the smooth divisor and merge at its corner.

Source lines 2963–2983; grade T; route L6→L3.

```text
=== SECTION 143 ===
class="bridge" style="color:#9B7FD4">
 B143 L6 → L3 
 L6 L3 Volume → Wall 
 theorem 
 Boundary rates split on the smooth divisor and merge at its corner. 
 λ max = 1/ε − 1 + O(ε), λ frame ≍ ε −1/2 C₀(H) = G −1/2 HG −1/2 − tr(G⁻¹H)G · g k = ε (smooth) · g k = g l = ε (corner): all rates ε⁻¹ two divergence rates on the wall, one at the corner 
 Let one eigenvalue of the Gram matrix go to zero and the congruence operator built from the volume metric sends exactly one eigenvalue off like 1/ε and d − 1 others like ε −1/2 ; no Jordan block forms. Let two vanish together, at the corner where the divisor det G = 0 is itself singular, and the two rates collide into one. The operator sees the difference between a smooth wall and its corner as a change of exponent. 
 smooth divisor: rates −1 and −½ ε⁻¹ ε⁻¹ᐟ² 10⁻² 10⁻⁶ corner: the rates merge ε⁻¹ 10⁻² 10⁻⁶ g min   → 0 · top three eigenvalues of the congruence operator C₀, log–log 
 How to cross 
 1 Carry G = diag(g) with Tr G = 1 approaching the divisor, and the congruence operator C₀ on traceless symmetric directions. 
 2 Check One eigenvalue → 0 with the others bounded away (smooth part), or two together (corner). 
 3 Arrive Measurable exponents that tell the smooth divisor from its corner. 
 Closed when The singularity class of the corner in Arnold’s hierarchy is not settled; the Lyapunov operator A₀ has a single rate everywhere. 
 Links builds on B86 The pairing that pins the geometry shut degenerates on the divisor. pairs with B42 Interlacing keeps the interior real. builds on B142 The cubic form of the volume metric is its Christoffel data; geodesics close in form. 
 Why it holds The eigenvalue block of C₀ satisfies a secular equation; writing λ = 1/g k − δ shows one root escapes as 1/ε − 1. On the frame direction E (jk) , C₀ acts by 1/√(g j g k ), which diverges as ε −1/2 when only g k = ε. At the corner g k = g l = ε, the frame pair (k, l) gives 1/√(ε·ε) = 1/ε, and e k − e l carries an exact 1/ε. The gradient of det G is adj(G), which vanishes exactly where two eigenvalues vanish. 
 Witness d = 3, g = (0.6, 0.4)(1 − ε), ε: log–log slopes -1.0001 and -0.4999 over ε ∈ [10⁻⁶, 10⁻³], with λ max = 999999.0000 at ε = 10⁻⁶ against 1/ε − 1. At the corner g = (1 − 2ε, ε, ε) the top three slopes are -1.0000, -1.0000, -1.0003. 
 Reference Ladder v4 · §11, Theorem 11.10, Corollary 11.11, Proposition 11.13 · slopes recomputed 
 B143 · L6-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Ladder v4
```

## B150 — The constant is recovered, not chosen.

Source lines 3105–3126; grade T; route L6→L7.

```text
=== SECTION 150 ===
class="bridge" style="color:#9B7FD4">
 B150 L6 → L7 
 L6 L7 Volume → Realizations 
 theorem 
 The constant is recovered, not chosen. 
 ∂ ν (R + κT) = 0 R μν − ¼g μν R = κ(T μν − ¼g μν T) · ∇ μ T μν = 0 ⇒ R + κT = 4Λ the trace-free equations leave one constant of integration 
 Keep only the trace-free part of Einstein’s equations and add conservation of matter. The contracted Bianchi identity then forces the combination R + κT to be the same everywhere on a connected spacetime. Naming that constant 4Λ gives back the full equations with a cosmological constant. Λ is not a parameter of the trace-free theory: it enters as an integration constant, fixed by the solution and not by the law. 
 R + κT = 4Λ R(t) −κT(t) 4 0 t · flat FRW, dust + Λ, κ = Λ = 1 each piece runs; their sum is the integration constant 
 How to cross 
 1 Carry A connected four-dimensional spacetime with the Levi-Civita connection; a conserved stress tensor T μν ; the trace-free field equations. 
 2 Check ∇ μ T μν = 0 and connectedness; the trace-free equations hold everywhere. 
 3 Arrive One number, R + κT, fixed by the solution and read back as 4Λ. 
 Closed when The value of the constant is not predicted: a trace-free law with matter conservation admits every Λ. This is the unimodular-gravity reading (classical), quoted here with its hypotheses. 
 Links pairs with B151 The offset is the log-odds of empty against full. contrasts B63 A rescaling can only be seen as a running. same form as B159 A path ledger is a potential exactly when every loop is silent. 
 Linked from fed by B37 A finite count makes it finite. built on by B191 A constant is invisible to the connection energy; the opposite records it. 
 Why it holds Divergence of the trace-free equations: the left side gives ∇ μ R μν − ¼∂ ν R = ½∂ ν R − ¼∂ ν R = ¼∂ ν R by the contracted Bianchi identity; the right side gives −¼κ∂ ν T by conservation. So ∂ ν (R + κT) = 0, and on a connected spacetime R + κT is one constant. Writing κT = 4Λ − R inside the trace-free equations restores R μν − ½Rg μν + Λg μν = κT μν . 
 Witness Symbolic, flat FRW with dust and Λ, a(t) = sinh 2/3 (3t√(Λ/3)/2): R and −κT both vary, but R + κT = 4Λ exactly (sampled spread 4e-16 at κ = Λ = 1). De Sitter a = e Ht satisfies the trace-free equations for every H; Λ never appears in them. 
 Reference Offset v31 · Offset v31 Proposition 1; unimodular gravity (classical) · sympy, exact 
 B150 · L6-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Offset v31
```

## B151 — The offset is the log-odds of empty against full.

Source lines 3126–3147; grade T; route L4→L5.

```text
=== SECTION 151 ===
class="bridge" style="color:#C9A227">
 B151 L4 → L5 
 L4 L5 Census → Memory 
 theorem 
 The offset is the log-odds of empty against full. 
 τ A = Σ i ε i = log det(I − C A ) − log det C A = log P(N A = 0)/P(N A = L) K A = log(I − C A ) − log C A · 0 < C A < I the trace of the entanglement Hamiltonian is a ratio of two rare events 
 For a Gaussian fermion state restricted to a region of L modes, the trace of the one-particle entanglement Hamiltonian is a finite number with a plain meaning: the log of the probability that the region is empty over the probability that it is full. No translation invariance, filling or gap is needed. A shift K → K + kI is not a harmless constant: it adds kN̂ to the many-body operator and moves the offset by kL. 
 0.023 N = 0 0.325 N = 1 0.550 N = 2 0.100 N = 3 0.002 N = 4 τ = log P(N = 0)/P(N = 4) = 2.5057 = Tr K four modes, random covariance, brute force on the 16-state Fock space 
 How to cross 
 1 Carry A number-conserving Gaussian state; the regional covariance C A = ⟨c i † c j ⟩. 
 2 Check 0 < C A < I strictly, so both determinants are positive. 
 3 Arrive A finite scalar, read as a probability ratio, that a symmetry can set to zero. 
 Closed when Exact 0 or 1 occupations make the trace undefined; a regulator must then be stated. 
 Links builds on B48 The seam is a Schur complement. pairs with B7 Unit-circle roots are where the integer may step. pairs with B176 The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH. 
 Linked from pairs with B150 The constant is recovered, not chosen. built on by B152 A particle–hole symmetry pins the offset at zero. built on by B153 The offset is a rapidity: τ = 2 artanh a. built on by B154 One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant. pairs with B93 A branch condition is not a positivity condition. fed by B5 Without a boundary there is no list to count. fed by B6 Entropy is membership ambiguity, counted. pairs with B191 A constant is invisible to the connection energy; the opposite records it. built on by B204 The boundary sets the sign of the offset: it flips when the two residuals trade places. 
 Why it holds Diagonalize C A : each mode is occupied with probability ν i independently, so P(empty) = Π(1 − ν i ) = det(I − C A ) and P(full) = Πν i = det C A . Their log-ratio is Σ log((1 − ν i )/ν i ) = Σε i = Tr K A . Under K → K + kI each occupation configuration b gains kN(b): zero for empty, kL for full. 
 Witness Four modes with a random complex covariance: Tr K = 2.5056907874, and brute force on the 16-state Fock space gives log P(0)/P(4) = 2.5056907874. Shifting K by k = 0.7 moves the log-ratio by 2.800000 = 4k. 
 Reference Offset v31 · Offset v31 Theorems 2–3 · Fock-space brute force 
 B151 · L4-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Offset v31
```

## B153 — The offset is a rapidity: τ = 2 artanh a.

Source lines 3168–3189; grade T; route L5→L7.

```text
=== SECTION 153 ===
class="bridge" style="color:#79C089">
 B153 L5 → L7 
 L5 L7 Memory → Realizations 
 theorem 
 The offset is a rapidity: τ = 2 artanh a. 
 τ = log(m/p) = 2 artanh a, a = (m − p)/(m + p) |τ L | → 2 artanh γ · γ = |v|/√(E min E max ) < 1 · E min/max = √((t₁ ∓ t₂)² + v²) an asymmetry between two positive numbers, added like velocities 
 For an odd interval the offset reduces to the log-ratio of one positive boundary prediction error and its reflected partner. Any such ratio is 2 artanh of a normalized asymmetry a in (−1, 1), so offsets compose like rapidities. In the gapped Rice–Mele chain the asymmetry tends to γ = |v|/√(E min E max ), which is always below one, and the offset to the finite value 2 artanh γ. 
 10⁰ 10⁻⁴ 10⁻⁸ 10⁻¹² 10⁻¹⁶ 1 5 9 13 17 |τ L   | → 2 artanh γ = 0.881157 γ = |v|/√(E min   E max   ) = 0.414124 odd L · distance of |τ L   | from the endpoint, 40-digit arithmetic 
 How to cross 
 1 Carry Two positive numbers p, m (the boundary errors for v and −v); for the limit, a connected gapped Rice–Mele chain. 
 2 Check p, m > 0; E min > 0 with a nonzero hopping, so (E min E max )² − v⁴ = (t₁² − t₂²)² + 2v²(t₁² + t₂²) > 0. 
 3 Arrive A bounded offset whose limit is fixed by the band edges alone. 
 Closed when The endpoint is a large-size limit, not a finite-L identity; the sign alternates with (−1) n and is a separate statement from the magnitude. 
 Links same form as B98 The atom and the film share an addition law. builds on B151 The offset is the log-odds of empty against full. 
 Linked from pairs with B176 The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH. same form as B198 At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it. pairs with B204 The boundary sets the sign of the offset: it flips when the two residuals trade places. 
 Why it holds With d = (m + p)/2 and a = (m − p)/(m + p), m = d(1 + a), p = d(1 − a), so log(m/p) = log((1 + a)/(1 − a)) = 2 artanh a; since m + p > |m − p|, |a| < 1. The odd-block offset is τ = log m − log p by an exact Schur reduction; the limit |a| → γ comes from a determinant transfer and an equal-hopping Hankel asymptotic (Szegő-type), and continuity of artanh on (−1, 1) carries it to τ. 
 Witness Reference point (0.6, 1, 0.4): γ = 0.414123876567, 2 artanh γ = 0.881157076037. The 17-site interval gives τ = 0.881157076037163155, below the endpoint by 6.6e-15; the odd-L errors fall geometrically, with signs +−+−+−+−+. 
 Reference Offset v31 · Offset v31 Theorems 9, 11, Proposition 10, Eq. (89) · 40-digit covariance; identity symbolic 
 B153 · L5-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Offset v31
```

## B159 — A path ledger is a potential exactly when every loop is silent.

Source lines 3291–3312; grade T; route L5→L5.

```text
=== SECTION 159 ===
class="bridge" style="color:#79C089">
 B159 L5 → L5 
 L5 Memory → Memory 
 theorem 
 A path ledger is a potential exactly when every loop is silent. 
 ℓ(γ: x → y) = n(y) − n(x) ⟺ ℓ(λ) = 0 for every loop λ ℓ(γ₁ ∗ γ₂) = ℓ(γ₁) + ℓ(γ₂) · ℓ(γ̄) = −ℓ(γ) a running count descends to a state label only if no loop counts 
 An additive ledger on paths, such as spectral flow, defines a state number at each point exactly when every closed loop reads zero. Then the ledger of any path is the difference of the end labels. If some loop reads nonzero, no labelling exists and the honest object is the path ledger itself. A positive ledger is also not a time order: with r on x → y and a loop N > r at y, there is a positive path back from y to x. 
 0 5 -1 4 1 2 -2 -3 0 edge ledgers = differences of the numbers on the nodes add one unit on the red edge: some loop reads 1, and no numbering fits 
 How to cross 
 1 Carry A path-connected space with an admitted path groupoid; an additive, orientation-odd ledger ℓ valued in an abelian group. 
 2 Check Every admitted loop at one base point (and hence at all) has ledger zero. 
 3 Arrive A potential n with ℓ = Δn, unique up to a constant; or a certified obstruction. 
 Closed when Silence on loops gives a label, not an orientation; antisymmetry of reachability needs separate hypotheses. 
 Links pairs with B137 Non-normality is connection energy. same form as B9 Around a defect, the winding is what survives. 
 Linked from same form as B150 The constant is recovered, not chosen. pairs with B67 A record that is a group element. fed by B89 Reciprocity breaks at first order; conductance can only see it at second. built on by B203 The book ratios fix the route; the signs fix the endpoint. 
 Why it holds If n exists, a loop reads n(x) − n(x) = 0. Conversely fix x₀, define n(x) = ℓ(p x ) along any path from x₀; two choices differ by a loop, so n is well defined; and p x ∗ γ ∗ p̄ y is a loop, giving ℓ(γ) = n(y) − n(x). 
 Witness A random connected graph with 16 edges and a 8-cycle basis: integer edge ledgers from a potential sum to zero on every basis cycle and the potential is rebuilt from a spanning tree. One unit added to one edge makes the cycle sums [1, 0, -1, 0, 0, 0, 0, -1], and the best least-squares potential leaves residual 0.784. With r = 1 and N = 3, the return path reads +2. 
 Reference Dirac Time v3 · Dirac Time v3 Theorem P3 · graph, exact integers 
 B159 · L5-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Dirac Time v3
```

## B161 — A hidden preservation shows as a finite return.

Source lines 3332–3353; grade T; route L5→L0.

```text
=== SECTION 161 ===
class="bridge" style="color:#79C089">
 B161 L5 → L0 
 L5 L0 Memory → Calibration 
 theorem 
 A hidden preservation shows as a finite return. 
 ∃t: 𝓡e t𝓛 Δ ≠ 0 ⟺ ∃j ≤ d T ² − 1: 𝓡𝓛 j Δ ≠ 0 𝓛 = −i[H, ·] · 𝓡Δ = 0 now two presents that look the same differ later only if some finite derivative shows it 
 Two states that give identical present readings become distinguishable later exactly when some finite derivative of their difference reaches the observed sector. The check is finite: d T ² − 1 derivatives suffice. Two qubits prepared in (|01⟩ ± i|10⟩)/√2 have identical marginals and energy, yet an exchange coupling makes them perfectly distinguishable at t = π/4g. A ZZ coupling with a nonzero memory kernel never does. 
 t = π/4g: perfectly distinguishable ZZ control: zero forever t · trace distance of the working qubit, |sin 2gt| both histories start with identical marginals I/2 
 How to cross 
 1 Carry A finite total dimension d T , a Liouvillian 𝓛, a linear observation map 𝓡, two states with 𝓡ρ a = 𝓡ρ b . 
 2 Check Finite dimension, so Cayley–Hamilton closes the derivative list. 
 3 Arrive A finite certificate of future readability, with the first order at which it appears. 
 Closed when A nonzero kernel is not enough; only a nonzero 𝓡𝓛 j Δ counts. 
 Links pairs with B104 Silence is certified by finitely many moments. feeds B162 Entropy produced = correlation built + heat exported. 
 Linked from pairs with B158 A large weak value is paid for in success probability. 
 Why it holds f(t) = 𝓡e t𝓛 Δ is analytic with Taylor coefficients 𝓡𝓛 j Δ/j!; the j = 0 term vanishes. If some coefficient is nonzero the first one dominates for small t. If the first d T ² of them vanish, Cayley–Hamilton writes every higher power of 𝓛 through them, so f ≡ 0. 
 Witness Exchange g = 0.3, ε = 1: the trace distance of the working qubit equals |sin 2gt| to 1e-12 at 200 times, the local energies always sum to ε, and the first nonzero order is j = 1. For H = gZ⊗Z and two diagonal correlated histories with equal marginals, no order up to 15 is nonzero and the marginals agree for all t. 
 Reference Dirac Time v3 · Dirac Time v3 Theorem P5, P5a · exact evolution, 4×4 
 B161 · L5-L0 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Dirac Time v3
```

## B165 — Tilting the field into the shear trades amplification for stored stress.

Source lines 3415–3436; grade V; route L3→L7.

```text
=== SECTION 165 ===
class="bridge" style="color:#D8534F">
 B165 L3 → L7 
 L3 L7 Wall → Realizations 
 measured 
 Tilting the field into the shear trades amplification for stored stress. 
 G max = max t ‖e tL̃ ‖² · K = sup Re z>0 Re z ‖(z − L̃)⁻¹‖ L̃ = FLF⁻¹ in the energy norm · B ∥ = v A sin θ past the quench every mode is damped, and the transient budget shrinks with tilt 
 A tanh shear layer with a magnetic field tilted by θ into the flow direction is Kelvin–Helmholtz unstable until the field component along the shear is large enough, then every mode is damped. Beyond that quench the layer can still amplify disturbances transiently. That transient budget, measured by the peak energy growth and by the Kreiss constant, falls steadily as the field tilts further. This is the curve an inclination-binned analysis of solar vortex lanes can test. 
 modally unstable G max   8.8 2.3 Kreiss 1.81 1.09 0° 30° 60° 90° field tilt into the shear · k = 0.45, energy norm, N = 200 
 How to cross 
 1 Carry The linearized incompressible MHD lane, Eqs (1)–(2): U = tanh y, N = 200, ν = η = 2×10⁻³, v A = 1.5, k = 0.45. 
 2 Check Growth measured in the energy norm, not the raw coordinates; the hydrodynamic control reproduces Michalke. 
 3 Arrive A quench angle, a decreasing amplification curve beyond it, and a commutator that grows while amplification falls. 
 Closed when Fixed k, two-dimensional slice: optimizing over wavenumber and 3D mechanisms gives larger transient growth. The stress reading of the commutator is an interpretation [H]; its size depends on the norm. 
 Links builds on B122 A Jordan block grows before it decays exactly when κ = |μ|/b > 2. same form as B19 The wall stiffens as fast as it is stressed. feeds B166 One ratio, λ/d = 13.96, predicts the vortex growth rates. 
 Linked from built on by B40 A prediction placed on the resolution floor. 
 Why it holds Below quench some eigenvalue has positive real part. Above it the spectral abscissa is negative, but L̃ is non-normal, so ‖e tL̃ ‖ can exceed one; G max and K measure how far. Tension from B ∥ couples the velocity and field blocks, which damps the shear-driven transient as θ grows. 
 Witness Rebuilt independently: hydrodynamic control σ max = 0.1863 at k = 0.441 (Michalke 0.1897 at 0.445), neutral at k = 1.01. At k = 0.45 growth is +0.0283 at 30° and -0.0007 at 32.5°. Beyond quench, θ = 35 … 90°: G max = 8.8, 5.4, 4.0, 3.3, 2.7, 2.4, 2.3; Kreiss = 1.81, 1.39, 1.26, 1.20, 1.13, 1.10, 1.09 (paper 8.8 → 2.3, 1.80 → 1.08). Meanwhile ‖[L̃, L̃ † ]‖ F rises 0.90 → 1.48 (paper 0.37 → 1.48). 
 Reference Suns v1.5 · Suns v1.5 §2 (SHEAR-LANE-01); nonmodal growth literature · independent discretization 
 B165 · L3-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Suns v1.5
```

## B168 — A constant fit to an evolving target overshoots its campaign mean.

Source lines 3477–3498; grade V; route L0→L7.

```text
=== SECTION 168 ===
class="bridge" style="color:#9AA9B2">
 B168 L0 → L7 
 L7 L0 Calibration → Realizations 
 measured 
 A constant fit to an evolving target overshoots its campaign mean. 
 R(E i , U fit ) ≃ (1/ΔΦ i )∫R(E i , U inst (Φ))dΦ R ∝ E⁻¹exp(−√(E G /(E + U e ))) · E G = 986 keV the beam changes the target while it measures it, and the fit averages in yield space 
 When the screening energy of a target drifts during the measurement, a constant-U e fit does not return the average. The averaging happens in yield, which depends exponentially on U e , and the lowest energies, measured last on the most altered target, carry the most leverage. The fitted value lands above the campaign mean in every evolving case, and above the endpoint for linear drift. A residual test does not flag it. 
 416 300 → 400 483 250 → 450 552 200 → 500 532 sat. Φ₀ = 0.2 418 sat. Φ₀ = 1.0 campaign mean constant fit - - endpoint Uₑ in eV · eight points 6000 → 1250 eV, Uₑ drifting across the campaign 
 How to cross 
 1 Carry The s-wave penetration factor with additive screening; a measurement sequence over accumulated fluence; a constant-U e fit with free normalization. 
 2 Check Points acquired from high to low energy as fluence accumulates; equal fluence per point. 
 3 Arrive A biased number that looks like a clean fit. 
 Closed when The size of the bias depends on the evolution law and the acquisition order. It does not by itself explain the elevenfold ZrD₂ disagreement. 
 Links pairs with B169 No counting precision separates the evolving-state parameters. 
 Linked from built on by B20 Some questions are closed to their own instrument. 
 Why it holds The fitted value solves the constant model against yields that are fluence-averages of exp(−√(E G /(E + U))); the integrand is increasing and convex in U, so the average pulls toward the high end. Because energy and fluence are correlated in the sequence, the fit also absorbs the drift into the energy dependence, which can push it past the endpoint. 
 Witness Eight points 6000 → 1250 eV, point i at fluence i/7. Linear rows reproduce the paper’s 415, 482, 550 to under 3 eV. linear 300 → 400: mean 350, fit 416; linear 250 → 450: mean 350, fit 483; linear 200 → 500: mean 350, fit 552; saturating, Φ₀ = 0.2: mean 427, fit 532; saturating, Φ₀ = 1.0: mean 308, fit 418. The paper’s saturating fits (607, 394) are not reproduced from the stated recipe: here the excess over the mean is +25% and +36% (paper: 28–42%), and the Φ₀ = 1 fit lies below its 500 eV endpoint. 
 Reference SCREEN-PROG-03 · SCREEN-PROG-03 §6.2–6.3 · synthetic campaign, least squares 
 B168 · L0-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley SCREEN-PROG-03
```

## B169 — No counting precision separates the evolving-state parameters.

Source lines 3498–3519; grade V; route L0→L0.

```text
=== SECTION 169 ===
class="bridge" style="color:#9AA9B2">
 B169 L0 → L0 
 L0 Calibration → Calibration 
 measured 
 No counting precision separates the evolving-state parameters. 
 corr(U₀, ΔU) ≈ −0.99 for every precision profile U e (Φ) = U₀ + ΔU·Φ · normalization free · Fisher information better statistics shrink the error bars but not the trade between them 
 Fit an evolving target with a starting value and a drift. Both parameters act through the same exponential, so a higher start trades almost exactly against a smaller drift. The correlation between them stays near −1 under every counting-precision profile. For uniform precision it is exactly independent of the precision. Target-state evolution cannot be recovered from a spanning yield curve; fluence has to be varied as a controlled variable. 
 0.5% 2% 5% 18% 10 100 1000 corr(U₀, ΔU) = -0.9995 at every precision: the errors move, the correlation does not uniform counting precision · sd(U₀) in eV, normalization free 
 How to cross 
 1 Carry The yield model with U e (Φ) = U₀ + ΔU·Φ, a free normalization, and a precision profile over the eight points. 
 2 Check The same energy points and acquisition order as B168. 
 3 Arrive A structural degeneracy, not a statistical one. 
 Closed when The fix is a different measurement, a two-energy interleaved ratio against controlled fluence, not a better fit. 
 Links same form as B20 Some questions are closed to their own instrument. builds on B168 A constant fit to an evolving target overshoots its campaign mean. 
 Linked from pairs with B62 The station travels twice. 
 Why it holds The Fisher correlation depends on the precisions only through their ratios: scaling every σ i by s scales the information matrix by s⁻² and leaves the correlation unchanged. Here the U₀ and ΔU columns of the Jacobian are s i and s i Φ i , nearly collinear once the normalization column is projected out. 
 Witness Fisher correlation with normalization free: -0.999, -0.999, -0.999, -0.999, -0.999, -1.000 for the realistic, uniform 18%, 5%, 2%, flattened and inverted profiles (paper, Monte Carlo: −0.979 to −0.997). For uniform precision 30%, 10%, 2% and 0.1% the correlation is -0.999475 each time. 
 Reference SCREEN-PROG-03 · SCREEN-PROG-03 §6.4 · Fisher information 
 B169 · L0-L0 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley SCREEN-PROG-03
```

## B172 — The cover keeps a sign the Gram observer cannot see.

Source lines 3560–3581; grade T; route L3→L5.

```text
=== SECTION 172 ===
class="bridge" style="color:#D8534F">
 B172 L3 → L5 
 L3 L5 Wall → Memory 
 theorem 
 The cover keeps a sign the Gram observer cannot see. 
 a G = a reg + ½ dσ₃/σ₃ complex loop: −1 in the Gram frame, +1 on the cover · real loop through the mirror: eigenline −1 half a unit of flux per simple zero of det J 
 Two eigenvector signs live at the wall point, in different places. A complex loop of σ₃ flips the eigenvectors in the Gram frame, through a residue ½ that comes from the singular frame, and leaves them unchanged on the cover. A real loop in (σ₃, t₃) has to pass through the mirror configurations; there the self-adjoint lift turns its eigenline half a turn, a chart-free conical sign that no loop in w₃ ≥ 0 can reach. 
 mirror side σ₃ < 0 around the wall point: comes home reversed Gram image: retraces, +1 w₃ = 0 loop in (σ₃, t₃) of radius 0.05 about (0, 1.3) · holonomy -1 
 How to cross 
 1 Carry The joint point of B36, the biorthogonal connection a = u·dv/(u·v), and the oriented coordinate σ₃. 
 2 Check The loop encircles the wall point and no other degeneracy; a real loop must cross σ₃ < 0. 
 3 Arrive An eigenline holonomy of −1 that only an orientation-keeping observer records. 
 Closed when A loop that does not encircle the wall point returns +1 in every chart. 
 Links builds on B36 One fold, read three ways. same form as B87 A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. pairs with B13 Going around swaps the pair; twice restores it. feeds B174 A mirror-fixed object keeps only its even readings. 
 Linked from pairs with B186 The sector flip is a quarter turn, and it swaps the two halves. 
 Why it holds On the joint condition λ − A₁₁ = σ₃p and u·v = 2σ₃²√Q p, so a G has a simple pole at σ₃ = 0 with residue p(0)/(2√Q(0)) = ½, and e −∮a = e −iπ = −1. Under A = JBJ⁻¹ the connection shifts by (u₂v₂/u·v) dσ₃/σ₃. At the wall point the linear part of B has zero diagonal, so each eigenvector puts exactly half its pairing across the fold. On the cover B is analytic and a reg holomorphic, so the same loop returns +1. A real loop in (σ₃, ε) sees −εσ z + κσ₃σ x , whose eigenvector turns half as fast as the parameter point: one turn reverses it. 
 Witness At t = (2, 1, 1.3), δ = 0.4, a complex loop of radius 0.02 returns -1.001 in the Gram frame and +1.000 on the cover; the folded share at the wall point is 0.500000000000. A real loop of radius 0.05 about (0, 1.3) returns -1; the same loop centred at σ₃ = 0.2 returns +1. 
 Reference Black Hole v8.4 · §3.3, Theorem 10 · BH-EP-SPINOR-04, BH-LIFT-05 
 B172 · L3-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Black Hole v8.4
```

## B173 — Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D.

Source lines 3581–3602; grade T; route L7→L2.

```text
=== SECTION 173 ===
class="bridge" style="color:#E8E3D4">
 B173 L7 → L2 
 L2 L7 Realizations → Spectrum 
 theorem 
 Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. 
 ψ Q (z) = n(z)ᵀ Q n(z) n(z) = (1 − z², i(1 + z²), −2z) · n·n = 0 · Q traceless complex symmetric four stars, one Jordan form 
 A Weyl tensor acts on self-dual bivectors as a traceless complex symmetric 3×3 matrix Q, and its four principal null directions are the roots of one binary quartic. How the stars coincide fixes how Q fails to diagonalise. A double star is a Jordan block, unfolded linearly when the star splits; two double stars — Kerr — are a diagonalisable degeneracy that splits quadratically. 
 I diagonal 2 II one 2-block 2 2 D diagonal (λ, λ, −2λ) 3 III one 3-block 4 N Q² = 0 Kerr: Ψ₂ only, two double stars → eigenvalue ratio −2, no block splitting a double star: gap ∝ δ toward II, ∝ δ² toward D four principal null directions, one Jordan form 
 How to cross 
 1 Carry A Weyl tensor at a point as Petrov’s matrix Q, or its quartic ψ Q . 
 2 Check Q traceless; the linear map Q ↦ ψ Q is invertible on the five traceless directions. 
 3 Arrive The Jordan structure from the star multiplicities: I and D diagonal, II one 2-block, III one nilpotent 3-block, N with Q² = 0. 
 Closed when Beside a transport operator the comparison is of Jordan structure and unfolding exponents only; a Weyl tensor is not a transport operator. 
 Links pairs with B87 A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. contrasts B36 One fold, read three ways. pairs with B179 A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. 
 Linked from same form as B205 Rice–Mele and Kitaev are opposite chains for the self-dual mode. 
 Why it holds Because n(z) is null, the trace part of Q drops out of nᵀQn, so Q ↦ ψ Q is linear from the five traceless directions to binary quartics, and it is invertible. Coincident roots are coincident eigen-null directions, and the classical table sends them to Jordan types. Splitting a double star by δ moves the quartic’s coefficients by ε ∝ δ². A Jordan block’s gap grows as √ε, linearly in δ; a diagonalisable double eigenvalue splits as ε, quadratically. 
 Witness In the basis diag(1, −1, 0), diag(1, 1, −2), eᵢeⱼᵀ + eⱼeᵢᵀ the map has determinant 3072. Building Q from two double stars (ψ ∝ Ψ₂z², Kerr’s Ψ₂ = −M/(r − ia cos θ)³ at M = 1, a = 0.7, three points) gives eigenvalue ratio −2 exactly and no block. Splitting stars: gap/δ → 1.300 toward II, gap/δ² → 1.000 toward D, for the configurations in the check. 
 Reference Black Hole v8.4 · §3.4, Proposition 11 · the correspondence is classical · BH-PETROV-06; stars-to-Q map rebuilt independently 
 B173 · L7-L2 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Black Hole v8.4
```

## B174 — A mirror-fixed object keeps only its even readings.

Source lines 3602–3623; grade V; route L5→L7.

```text
=== SECTION 174 ===
class="bridge" style="color:#79C089">
 B174 L5 → L7 
 L5 L7 Memory → Realizations 
 measured 
 A mirror-fixed object keeps only its even readings. 
 ⟨K⟩ N (q⁻¹) = conj ⟨K⟩ N (q) 4₁: (2π/N) log[⟨4₁⟩ N /(3 −1/4 N 3/2 )] → Vol(4₁) · trefoil: |F(q)| ∼ N 3/2 the mirror conjugates; a fixed point stays real 
 Replacing q by q⁻¹ mirrors a knot and conjugates its quantum invariant at a root of unity. The amphichiral figure-eight is its own mirror: its Kashaev invariant is real and grows at the rate of its hyperbolic volume. The chiral torus knots are carried to their conjugates, with signatures of opposite sign, and grow only like N 3/2 ; for 8₁₉ the constant in front repeats with period 16 in N. 
 25 50 100 200 400 800 10⁻⁶ 10⁻⁵ 10⁻⁴ 10⁻³ 10⁻² figure-eight: |rate − Vol(4₁)|, falls like N⁻² trefoil: | |F|/N³ᐟ² − 1 | sign flips (open ring) N, at q = e^{2πi/N} · both converge, by different laws 
 How to cross 
 1 Carry A knot, its quantum invariant at q = e 2πi/N (Kashaev sum or Kontsevich–Zagier series), and its mirror. 
 2 Check Root of unity q = e 2πi/N ; the series terminates; enough working precision for the cancellation. 
 3 Arrive Which readings survive a mirror symmetry: the even ones — reality, the volume, the ledger. 
 Closed when Readings odd under the mirror — signature, imaginary part, the handed part — vanish on a fixed object and say nothing there. 
 Links same form as B7 Unit-circle roots are where the integer may step. pairs with B157 Knot complements carry an integer record; a mirror-symmetric knot records zero. pairs with B172 The cover keeps a sign the Gram observer cannot see. 
 Linked from pairs with B89 Reciprocity breaks at first order; conductance can only see it at second. 
 Why it holds The mirror sends q to q⁻¹ = q̄ on the unit circle, and the invariants are polynomials in q with integer coefficients, so the mirror image is the complex conjugate. An amphichiral knot equals its mirror, so its invariant equals its own conjugate and is real. The figure-eight sum Σ|(q;q) k |² is visibly real and is dominated by its largest term, whose growth is set by the volume. 
 Witness At N = 800, (2π/N) log[⟨4₁⟩/(3 −1/4 N 3/2 )] = 2.029889 against Vol(4₁) = 2.029883, and |F(e 2πi/N )|/N 3/2 = 1.000012 for the trefoil, computed at 120 digits. At N = 37 the mirror series equals the conjugate of the trefoil series to 10⁻²⁰. 
 Reference Black Hole v8.4 · §3.6, Proposition 12 · 8₁₉ period-16 constant measured there · BH-KNOT-08, BH-KNOT-14; 4₁ and trefoil recomputed 
 B174 · L5-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Black Hole v8.4
```

## B175 — A boundary that returns nothing is a matched load; the horizon is one.

Source lines 3623–3644; grade T; route L3→L7.

```text
=== SECTION 175 ===
class="bridge" style="color:#D8534F">
 B175 L3 → L7 
 L3 L7 Wall → Realizations 
 theorem 
 A boundary that returns nothing is a matched load; the horizon is one. 
 I − S b *S b = 4(WV b )* Herm L (WV b ) Z b = L bb − L bi L ii ⁻¹L ib = W*LW · S b = (Z b − I)(Z b + I)⁻¹ the power not returned is interior dissipation, pulled back 
 Eliminate the interior of any passive operator and the boundary impedance inherits passivity, with no normality assumed. Its Cayley map is a contraction, and the deficit is exactly the interior’s dissipation pulled back to the boundary. Zero reflection is the matched load Z b = I. The membrane horizon carries a surface resistivity equal to the impedance of empty space, so in this calculus it returns nothing. 
 S = −⅓ S = +⅓ matched: S = 0 1 0.1 10 1 0 Z b   / Z₀ · horizon: R H   = 4π/c = 376.73 Ω = Z₀ |S b   | 
 How to cross 
 1 Carry A passive L (Herm L ⪰ 0) split into boundary and interior blocks, and a reference impedance to normalise by. 
 2 Check L ii and Z b + I invertible. For the horizon: the membrane description, R H = 4π/c with B H = E H × n. 
 3 Arrive ‖S b ‖ ≤ 1, with S b = 0 exactly at the matched load. 
 Closed when No reflection is not full absorption, and an impedance says nothing about causality; the horizon reading is structural. 
 Links same form as B97 A threshold ratio is a Smith coordinate. builds on B48 The seam is a Schur complement. pairs with B101 The thin end is a shunt with a reference plane. contrasts B182 Delay is not trapping: a slow return and no return differ only in the limit. 
 Linked from pairs with B179 A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. fed by B90 The clock exponent says whether a system is open. same form as B189 One scalar edge is one reflecting step. contrasts B207 The doubled Schwarzschild slice reads as the two books of one scalar edge. 
 Why it holds Put W = (I; −L ii ⁻¹L ib ). The interior row of LW vanishes, so LW = (Z b ; 0) and W*LW = Z b , hence Herm Z b = W*(Herm L)W ⪰ 0. Then (Z + I)*(Z + I) − (Z − I)*(Z − I) = 2(Z + Z*); multiplying on both sides by V = (Z + I)⁻¹ gives I − S*S = 4V*(Herm Z)V = 4(WV)*(Herm L)(WV). 
 Witness On 200 random passive samples the identity holds to 6e-15, with largest ‖S b ‖ = 0.950. The membrane value 4π/c converts to 376.7303 Ω = μ₀c; normalised, Z b = 1 gives S b = 0, while Z b = ½ and 2 give S b = ∓⅓. 
 Reference Black Hole v8.4 · §4.2, Proposition 13 · membrane resistivity from Damour; Thorne, Price and Macdonald · BH-SPINE-09, BH-MATCHED-12 
 B175 · L3-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Black Hole v8.4
```

## B179 — A horizon’s static base and the coplanar wall share one fold normal form; only κ differs.

Source lines 3705–3726; grade H; route L3→L7.

```text
=== SECTION 179 ===
class="bridge" style="color:#D8534F">
 B179 L3 → L7 
 L3 L7 Wall → Realizations 
 reading 
 A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. 
 ds² = dX²/(4c²X) = dλ²/c² X = λ², λ ↦ −λ an isometry · horizon: X = N, c = κ · Σ₄: X = w₃, c = 1 the same fold; only the constant differs 
 Written in the lapse N, the static base of a Schwarzschild exterior has a metric coefficient diverging like 1/(4κ²N); written in λ = √N it is finite and even. The coplanar wall of four-body shape space does the same with c = 1. Both are the fold normal form, the generic look of any smooth metric read through a square, so the match is structural: κ is physical, our c is a normalisation, and nothing on our side goes null. 
 Schwarzschild base, κ² N h NN   Tangherlini (5D), κ² N h NN   Σ₄ wall path, w g ww   ¼ at the locus even observable X (N or w) in λ = √X each is finite and even: ds² = dλ²/c² 
 How to cross 
 1 Carry A static base h = dr²/N + r²dΩ², its lapse N, and the signed lapse λ = ±√N. 
 2 Check A non-degenerate horizon, κ ≠ 0, so that the lapse is linear in proper distance. 
 3 Arrive A smooth, even metric across the doubled horizon, as across the coplanar wall. 
 Closed when At an extremal horizon proper distance diverges logarithmically and the lapse is exponential in it: there is no fold. 
 Links builds on B36 One fold, read three ways. contrasts B177 The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. pairs with B175 A boundary that returns nothing is a matched load; the horizon is one. 
 Linked from pairs with B173 Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. same form as B3 Rigidity diverges as the fourth power. built on by B66 The wall is branched, and squareness is why. pairs with B207 The doubled Schwarzschild slice reads as the two books of one scalar edge. 
 Why it holds With N = 1 − 2M/r, r = 2M/(1 − N), and h NN = (dr/dN)²/N = 4M²/(N(1 − N)⁴) ∼ 1/(4κ²N), κ = 1/(4M). In λ = √N, h λλ = 16M²/(1 − λ²)⁴: finite, even, with h λλ (0) = κ⁻². On Σ₄ along w₁ = w₂, g ww = 1/(4w(1 − w)), so w g ww → ¼ and g σσ = 1. 
 Witness Symbolically: N h NN → 4M² = 1/(4κ²) for Schwarzschild; for five-dimensional Tangherlini (N = 1 − 2M/r², κ = 1/√(2M)) N h NN → M/2 = 1/(4κ²) and h λλ (0) = 2M = κ⁻². All three curves in the figure start at ¼. 
 Reference Black Hole v8.4 · §7.3 · the doubling across the horizon follows the spacetime Penrose-inequality manuscript · BH-FOLD-PARALLEL-01, BH-ISCO-CUBE-17 
 B179 · L3-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Black Hole v8.4
```

## B182 — Delay is not trapping: a slow return and no return differ only in the limit.

Source lines 3767–3788; grade T; route L5→L7.

```text
=== SECTION 182 ===
class="bridge" style="color:#79C089">
 B182 L5 → L7 
 L5 L7 Memory → Realizations 
 theorem 
 Delay is not trapping: a slow return and no return differ only in the limit. 
 ẋ = 𝒫 − (κ + a)x + by, ẏ = ax − by mean residence (1 + a/b)/κ for b > 0 · at b = 0 a share a/(κ + a) stays the limits t → ∞ and b ↓ 0 do not commute 
 A slow return and no return look identical over any finite observation. With any return rate b > 0, all of an impulse eventually leaves, after a mean residence time (1 + a/b)/κ that grows without bound as b shrinks. At b = 0 a fixed share a/(κ + a) never leaves. Storage decides how long; the return channel decides whether. 
 return rate 0.2 return rate 0.02 no return: half stays 0 4 8 12 16 1 ½ time · energy that has left through the outside, κ = a = 1 
 How to cross 
 1 Carry Accessible and retained stocks x, y ≥ 0 with release rate κ, capture rate a and return rate b. 
 2 Check Linear rates, non-negative stocks, an impulse x(0) = E₀. 
 3 Arrive The total and mean of the outflow, and whether all of it ever comes out. 
 Closed when This is a conditional energy model, not a simulation of a star or a black hole. 
 Links builds on B104 Silence is certified by finitely many moments. contrasts B175 A boundary that returns nothing is a matched load; the horizon is one. pairs with B12 Entropy production is exported misalignment. 
 Linked from fed by B35 Phase crosses what amplitude cannot. 
 Why it holds The Laplace transform of the outflow κx after an impulse is F̂(s)/E₀ = κ(s + b)/(s² + (κ + a + b)s + κb). At s = 0 it equals 1 for every b > 0: everything leaves. Its mean is −F̂′(0)/E₀ = (1 + a/b)/κ. At b = 0, x = E₀e −(κ+a)t and the total that leaves is κ/(κ + a). 
 Witness κ = a = 1: b = 0.2 gives total 1 and mean residence 6; b = 0.02 gives total 1 and mean 51; b = 0 keeps 0.5 of the impulse forever. Exact by the transform, checked symbolically. 
 Reference Black Hole v8.4 · §4.5 · BH-SPINE-09 
 B182 · L5-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Black Hole v8.4
```

## B183 — Non-normality has an opposite: the energy of the anti-parallel field.

Source lines 3788–3809; grade T; route L2→L5.

```text
=== SECTION 183 ===
class="bridge" style="color:#E0793A">
 B183 L2 → L5 
 L2 L5 Spectrum → Memory 
 theorem 
 Non-normality has an opposite: the energy of the anti-parallel field. 
 ⅛‖H² − H*²‖² F = Σ E ‖D i + A ij D j A ij *‖² F H = D + A · H² − H*² = (D + A)² − (D − A)² = 2{D, A} · zero exactly when H² is Hermitian the same operator, compared with its square instead of its adjoint 
 The connection energy compares HH* with H*H. The other natural comparison is H² against H*², and on the same graph operator it is exactly a second edge energy with a plus sign where the first has a minus. It vanishes when the field is anti-parallel: flipped across every edge by the transport. Same carry, same proof, opposite zero. 
 sum = 8 at every angle E⁻ (solid) E⁺ (dashed) parallel anti-parallel 0 π/4 π/2 3π/4 π 0 4 8 θ: U = exp(−iθσ y   ), D i   = D j   = σ z   · E⁻ = ‖D i   − UD j   U*‖², E⁺ = ‖D i   + UD j   U*‖² 
 How to cross 
 1 Carry A finite graph; Hermitian vertex blocks D i ; a skew transport A with unitary edge blocks A ij , A ji = −A ij *. 
 2 Check Hermitian blocks and unitary edges, the hypotheses of B137. 
 3 Arrive A second book on every edge, the sum ‖D i + U ij (D j )‖², and the test “H² Hermitian ⇔ D anti-parallel”. 
 Closed when With non-unitary edges the factor A ij no longer leaves the norm; the edge sum then carries weights and orientation. 
 Links pairs with B137 Non-normality is connection energy. builds on B2 Normality is exactly commutation. extends B64 One operator, five names. 
 Linked from built on by B184 The two books are the halves of one product: a fixed budget and a signed trace form. built on by B185 Both books are Born sums over the transport. built on by B187 Odd loops frustrate the opposite; the double cover holds both books as one. built on by B190 Every edge obeys a complementarity relation, P² + V² + L² = 1. built on by B192 The opposite has a gap exactly when every component holds an odd cycle. built on by B202 Both books are blind to which way an edge runs; the resolvent is not. 
 Why it holds H* = D − A, so H² − H*² = 2(DA + AD). The diagonal blocks of {D, A} vanish because A ii = 0, and an edge block is D i A ij + A ij D j = (D i + A ij D j A ij *)A ij . A unitary factor leaves the Frobenius norm unchanged, and each edge appears twice, once per orientation, with the same norm. Squaring the factor 2 gives 4, the two orientations give 8. 
 Witness On 300 random graphs with blocks up to 3×3, ⅛‖H² − H*²‖² from the full matrix equals the edge sum to 6e-16 relative. On one edge with D i = D j = σ z and U = e −iθσ y , the books are 4(1 − cos 2θ) and 4(1 + cos 2θ): parallel at θ = 0, anti-parallel at θ = π/2. 
 Reference Connection Energy v16 · §1 eq. (4) · random graphs, full-matrix comparison 
 B183 · L2-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B184 — The two books are the halves of one product: a fixed budget and a signed trace form.

Source lines 3809–3830; grade T; route L2→L6.

```text
=== SECTION 184 ===
class="bridge" style="color:#E0793A">
 B184 L2 → L6 
 L2 L6 Spectrum → Volume 
 theorem 
 The two books are the halves of one product: a fixed budget and a signed trace form. 
 E⁻ + E⁺ = 2Σ i deg(i)‖D i ‖² = 2‖DA‖² · E⁻ − E⁺ = 2 Re Tr (DA)² E⁻ = 2‖Herm(DA)‖², E⁺ = 2‖Skew(DA)‖² · normal and H² Hermitian ⇒ D i = 0 at every vertex with an edge the transport only decides how a fixed amount is shared 
 Put X = DA. Its Hermitian half is ½[D, A] and its skew half is ½{D, A}, so the connection energy and its opposite are twice the squared norms of the two halves. They add to a budget that does not depend on the transport at all. Their difference is the indefinite trace form Re Tr X², the same split as the gravity ledger’s positive and negative books, and its sign says which half wins. 
 right: 158 graphs, Re Tr (DA)² > 0, the connection energy wins left: 142 graphs, the opposite wins −1 0 +1 (E⁻ − E⁺)/(E⁻ + E⁺) = 2 Re Tr (DA)² / budget, sorted · 300 random graphs budget E⁻ + E⁺ = 2Σ deg(i)‖D i   ‖² held to 9e-16 
 How to cross 
 1 Carry The operator H = D + A of B183 on a fixed graph with a fixed field. 
 2 Check Unitary edge blocks, so ‖D i A ij ‖ = ‖D i ‖. 
 3 Arrive One budget, one signed difference, and the corollary that H normal with H² Hermitian forces the field to vanish. 
 Closed when The budget is an identity of a fixed field, not a conservation law: when the field itself changes, the budget changes with it. 
 Links builds on B183 Non-normality has an opposite: the energy of the anti-parallel field. same form as B125 The trace-log of the imported form-space operator starts with the Einstein term. pairs with B123 Leave the orthogonal projectors and the overlap can exceed the rank. 
 Linked from built on by B186 The sector flip is a quarter turn, and it swaps the two halves. built on by B201 Along the relaxation flow both books fall, and the total drained is the departure from normality. 
 Why it holds X* = A*D = −AD, so Herm X = ½(DA − AD) and Skew X = ½(DA + AD). The two halves are orthogonal in the Frobenius inner product, so their squared norms add to ‖X‖², and ‖DA‖² = Σ i,j ‖D i A ij ‖² = Σ deg(i)‖D i ‖². Re Tr X² = ‖Herm X‖² − ‖Skew X‖² for every square matrix. If both books are zero, the budget is zero. 
 Witness 300 random graphs: the budget holds to 9e-16 and the difference to 2e-16, each side computed separately from the full matrices. The trace form came out positive 158 times and negative 142 times: neither half is favoured. 
 Reference Connection Energy v16 · §2 eqs. (budget), (diff); Gravity Ledger ed. 6 Proposition 15 · random graphs, full-matrix comparison 
 B184 · L2-L6 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B185 — Both books are Born sums over the transport.

Source lines 3830–3851; grade T; route L1→L0.

```text
=== SECTION 185 ===
class="bridge" style="color:#4FA3C7">
 B185 L1 → L0 
 L1 L0 Subspace → Calibration 
 theorem 
 Both books are Born sums over the transport. 
 E ∓ e = Σ a,b W ab (λ a ∓ μ b )², W ab = |⟨a|A ij |b⟩|² W doubly stochastic · rank-k projector fields: E ∓ e = 2k(1 ∓ p e ), p e = Tr(PU QU*)/k the jump and the sum of the eigenvalue, weighted by transition probability 
 Diagonalise the two ends of an edge. The connection energy is the squared jump of the eigenvalue across the edge, weighted by the Born probability that an eigenstate carried by the transport lands in each eigenstate at the far end; the opposite is the same sum of squared sums. On fields of rank-k subspaces the two books are 2k times the improbability and the probability of the transition. Balanced books mean a zero cross-moment, not independence. 
 0.42 0.19 0.39 0.55 0.10 0.34 0.03 0.71 0.26 λ = -1.88 λ = +0.18 λ = +2.03 μ = -2.64 μ = -0.94 μ = +1.12 every row and column sums to 1 15.949 17.719 ΣW(λ−μ)² ΣW(λ+μ)² one edge, 3×3 blocks · W ab   = |⟨a|A ij   |b⟩|² is the Born matrix of the transport 
 How to cross 
 1 Carry One edge with Hermitian end blocks D i = Σλ a P a , D j = Σμ b Q b and a unitary transport A ij . 
 2 Check Unitary transport, so W has unit row and column sums; with repeated eigenvalues kept as one projector, the sums are the ranks. 
 3 Arrive Each book as an expectation over a transition, and for subspaces the transition probability itself. 
 Closed when For a non-unitary edge map the weights are not stochastic and the reading has no probabilistic meaning. 
 Links builds on B183 Non-normality has an opposite: the energy of the anti-parallel field. same form as B129 Which-path knowledge and visibility are two entries of one Gram. feeds B116 A permutation count is a projector distance. 
 Linked from contrasts B188 Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. extended by B206 Three overlaps of two subspaces, and the books see only the first. 
 Why it holds Expand ‖D i ∓ UD j U*‖² = ‖D i ‖² + ‖D j ‖² ∓ 2Tr(D i UD j U*). With the spectral sums, Tr(P a UQ b U*) = W ab , and the unit row and column sums turn the two norms into Σ W ab λ a ² and Σ W ab μ b ². For two rank-k projectors ‖P ∓ R‖² = 2k ∓ 2Tr(PR). 
 Witness One random edge with 3×3 blocks: the Born sums give 15.948631 and 17.719262, equal to the direct books to 1e-14. λ = (2, −1), μ = (1, 2) with W = I balance at 10 = 10 while their covariance is −¾. Two random rank-2 projectors in ℂ⁵ give p = 0.246533 and books 2k(1 ∓ p) exactly. 
 Reference Connection Energy v16 · §1 “The Born reading”, eqs. (born), (pborn) · random edges 
 B185 · L1-L0 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B187 — Odd loops frustrate the opposite; the double cover holds both books as one.

Source lines 3871–3892; grade T; route L5→L3.

```text
=== SECTION 187 ===
class="bridge" style="color:#79C089">
 B187 L5 → L3 
 L3 L5 Memory → Wall 
 theorem 
 Odd loops frustrate the opposite; the double cover holds both books as one. 
 ker E⁺ ≅ {X : (−1) ℓ(C) W C XW C * = X for every loop C} E⁻ cover (S ± T) = 2E⁻(S) + 2E⁺(T) · bipartite: flipping D on one side swaps E⁻ and E⁺ the opposite is the connection energy of the sign-twisted transport 
 The opposite book is the connection energy of the transport with every edge negated, so a loop of length ℓ picks up the sign (−1) ℓ . An even loop asks what the connection energy asks; an odd loop with trivial holonomy admits no anti-parallel field at all. On a bipartite graph a sign flip on one side swaps the two books. On the bipartite double cover, even fields feel the connection energy and odd fields feel the opposite, with no cross term. 
 3 1.000 4 0 5 0.382 6 0 7 0.198 8 0 9 0.121 10 0 odd loops: 2 − 2cos(π/N) > 0, frustrated even loops: an anti-parallel field fits cycle length N · least opposite energy per unit field, λ min   (D + A G   ) 
 How to cross 
 1 Carry A connected graph with a base vertex, the loop holonomies W C , and for the cover two fields S and T. 
 2 Check Unitary transport; for the swap, a bipartite graph. 
 3 Arrive The zero set of the opposite, the parity rule for its frustration, and the cover identity. 
 Closed when A holonomy that carries its own sign rescues an odd loop: a half-turn σ z leaves a two-dimensional set of anti-parallel fields. 
 Links builds on B183 Non-normality has an opposite: the energy of the anti-parallel field. same form as B66 The wall is branched, and squareness is why. contrasts B9 Around a defect, the winding is what survives. 
 Linked from built on by B188 Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. pairs with B192 The opposite has a gap exactly when every component holds an odd cycle. built on by B193 On an odd ring the two books take turns, and together they cut the worst frustration to a quarter. built on by B195 The two ends of one zeta pencil are the two books. 
 Why it holds −U ij is still invertible with (−U ij ) −1 = −U ji , so the parallel-transport argument of B137 runs unchanged with every loop holonomy multiplied by (−1) ℓ . For an odd loop with W C = I the condition is X = −X. On the cover each edge lifts twice, carrying (S i + T i ) to (S j − T j ) and the reverse; expanding the two squares, the cross terms cancel. 
 Witness Least opposite energy of a unit scalar field on the N-cycle: 0 for even N, 1.0000, 0.3820, 0.1981 for N = 3, 5, 7, equal to 2 − 2cos(π/N). On a triangle in Herm(2) the anti-parallel kernel has dimension 0 with trivial holonomy and 2 with holonomy iσ z . The cover identity holds to 3e-14 on a random graph. 
 Reference Connection Energy v16 · §3 eqs. (antikernel), (swap), (cover) · cycles, kernels, random cover 
 B187 · L5-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B188 — Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5.

Source lines 3892–3912; grade T; route L1→L7.

```text
=== SECTION 188 ===
class="bridge" style="color:#4FA3C7">
 B188 L1 → L7 
 L1 L7 Subspace → Realizations 
 theorem 
 Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. 
 min Σ e p e = (N/2)(1 − cos π/N) in ℂ² · 0 in ℝ³ pentagon: v i = (c, s cos 4πi/5, s sin 4πi/5), c² = 1/√5 · Σ⟨ψ|P i |ψ⟩ = √5 > 2 mirror edges on an odd loop are the configurations of quantum contextuality 
 For rank-one projector fields, an edge has equal books exactly when the two lines are orthogonal. Around an odd cycle with trivial transport that is impossible in ℂ², whose floor is the ground state of the antiferromagnetic ring, and possible in ℝ³. On the triangle the three lines are one complete measurement, whose Born weights add to one; on the pentagon they are the Klyachko–Can–Binicioğlu–Shumovsky configuration, whose weights reach √5, above the bound 2 of any non-contextual assignment. 
 v0 v1 v2 v3 v4 ψ: centre dot · linked vectors orthogonal 2 √5 = 2.236 non-contextual pentagon Σ⟨ψ|P i   |ψ⟩ over the five mirror edges · both books equal 10 
 How to cross 
 1 Carry An odd cycle, trivial transport, rank-one projector fields in ℂ² or ℝ³. 
 2 Check p e = Tr(P i P j ) on each edge; mirror edges have p e = 0. 
 3 Arrive The dimension at which every edge can balance, and the contextuality bound those balanced fields obey. 
 Closed when A prescribed nontrivial transport changes the odd-cycle obstruction; the structural link to contextuality is a comparison, not one theorem with Gleason’s. 
 Links builds on B187 Odd loops frustrate the opposite; the double cover holds both books as one. pairs with B129 Which-path knowledge and visibility are two entries of one Gram. contrasts B185 Both books are Born sums over the transport. 
 Why it holds In ℂ² a rank-one projector is a Bloch unit vector n and p = ½(1 + n·m); around an odd ring the sum of n i ·n i+1 is least when the vectors turn by π(N−1)/N each, which gives the floor. In ℝ³ the third axis lets the vectors alternate without closing up. Orthogonality of neighbours is exactly the exclusivity the non-contextual bound 2 uses; the pentagon weights are 5c² = √5, the Lovász number of the pentagon. 
 Witness Numerical minimisation over rank-one fields in ℂ² reproduces the floor 0.7500 for N = 3 and 0.4775 for N = 5. The pentagon vectors have neighbour overlaps below 2e-16, total weight 2.236067977500 at ψ = (1, 0, 0), and both books equal 10. 
 Reference Connection Energy v16 · §3 “Balance on every edge, and the third dimension”; KCBS 2008 · minimisation; exact pentagon 
 B188 · L1-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B189 — One scalar edge is one reflecting step.

Source lines 3912–3933; grade T; route L3→L7.

```text
=== SECTION 189 ===
class="bridge" style="color:#D8534F">
 B189 L3 → L7 
 L3 L7 Wall → Realizations 
 theorem 
 One scalar edge is one reflecting step. 
 E⁻/E⁺ = Γ², Γ = (d i − d j )/(d i + d j ) = tanh(½ ln d i /d j ) E⁺ − E⁻ = 4d i d j · boost d i ↦ e φ d i , d j ↦ e −φ d j : Γ ↦ (Γ + tanh φ)/(1 + Γ tanh φ) the ratio of the two books is the squared reflection coefficient 
 On a scalar edge the two books are (d i − d j )² and (d i + d j )². Their ratio is the square of the coefficient of a wave meeting a step between impedances d i and d j , and their difference is the transmitted part of the flux balance. A matched edge has no connection energy; a positive semidefinite field can never have more connection energy than opposite on any edge. 
 solid: Γ = tanh(½ ln d i   /d j   ) dashed: E⁻/E⁺ = Γ² dotted: transmitted 1 − Γ² matched edge −3 −2 −1 0 1 2 3 −1 0 1 ln(d i   /d j   ) on one scalar edge 
 How to cross 
 1 Carry Two positive end values, or two positive semidefinite blocks and a unitary transport. 
 2 Check Positive values for the tanh form; positive semidefinite blocks for |Γ| ≤ 1. 
 3 Arrive The Smith coordinate of the edge, its rapidity ln(d i /d j ), and composition by the velocity law. 
 Closed when Exchanging the ends negates Γ and leaves both books unchanged: the books do not say which end is larger. 
 Links same form as B97 A threshold ratio is a Smith coordinate. same form as B175 A boundary that returns nothing is a matched load; the horizon is one. extends B98 The atom and the film share an addition law. 
 Linked from built on by B198 At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it. built on by B203 The book ratios fix the route; the signs fix the endpoint. same form as B207 The doubled Schwarzschild slice reads as the two books of one scalar edge. 
 Why it holds (d i − d j )² + 4d i d j = (d i + d j )². With s = d i /(d i + d j ), Γ = 2s − 1 = tanh(½ log(s/(1 − s))). A boost multiplies the ratio d i /d j by e 2φ , so it adds 2φ to the rapidity and composes tanh by the addition law. For positive semidefinite blocks Tr(D i UD j U*) ≥ 0, so E⁻ ≤ E⁺. 
 Witness 2000 random edges: the ratio, the tanh form and the flux balance hold to 3e-14, and the boost law to 4e-16. 3000 random positive semidefinite 3×3 edges: E⁻ − E⁺ never exceeded 0e+00. 
 Reference Connection Energy v16 · §4 eqs. (gamma), (boost), (passive) · random edges 
 B189 · L3-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B191 — A constant is invisible to the connection energy; the opposite records it.

Source lines 3953–3974; grade T; route L2→L5.

```text
=== SECTION 191 ===
class="bridge" style="color:#E0793A">
 B191 L2 → L5 
 L2 L5 Spectrum → Memory 
 theorem 
 A constant is invisible to the connection energy; the opposite records it. 
 [H + cI, (H + cI)*] = [H, H*] · (H + cI)² − (H + cI)*² = H² − H*² + 4cA D i = c i I + T i : E ∓ = rΣ(c i ∓ c j )² + Σ‖T i ∓ U(T j )‖² · one site: MJ + JM = (Tr M)J the self-commutator cannot see a constant; the opposite records it, carried by the transport 
 Split each block into its trace and trace-free parts. Transport keeps both, so each book splits with no cross term, and a uniform constant costs nothing in the connection energy while adding 4rc² per edge to the opposite. At the level of the operator the commutator is blind to H + cI, and the opposite moves by exactly 4cA. This is why the opposite was introduced: it gives the offset a book to be written in. 
 connection energy: flat in c opposite: + 4r c² per edge −1.5 −1 −0.5 0 0.5 1 1.5 constant c added to every block D i   · triangle, 2×2 blocks, random unitary edges 
 How to cross 
 1 Carry The operator H = D + A, a real constant c, and for the split each block’s trace. 
 2 Check c real; for the one-site form, a real symmetric 2×2 M and J = [[0, 1], [−1, 0]]. 
 3 Arrive Where a constant shift lives: in the opposite, multiplied by the transport. 
 Closed when Centering moves the balance point: centered rank-k projectors in ℂ r balance at ρ = k/r, uncentered ones at ρ = 0. The background must be declared before balances are compared. 
 Links pairs with B151 The offset is the log-odds of empty against full. builds on B150 The constant is recovered, not chosen. contrasts B137 Non-normality is connection energy. 
 Linked from built on by B200 Koide’s relation is the balance of the centered books on one plane. 
 Why it holds cI commutes with everything, so [H + cI, H* + cI] = [H, H*]. (H + cI)² − (H* + cI)² = H² − H*² + 2c(H − H*) = H² − H*² + 4cA. Transport preserves I and the trace, and ⟨I, T⟩ = Tr T = 0, so the cross terms vanish. For M symmetric, MJ + JM = (Tr M)J by Cayley–Hamilton, and the two squared norms add to 4‖M‖². 
 Witness Triangle with 2×2 blocks, c = 0.83: both operator identities and the one-site and centered-projector identities hold to 9e-16. As c sweeps −1.5 to 1.5 the connection energy stays at 33.8710 while the opposite traces a parabola. 
 Reference Connection Energy v16 · §5 eqs. (const), (shift), (onesite), (centered) · exact identities, random fields 
 B191 · L2-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B195 — The two ends of one zeta pencil are the two books.

Source lines 4034–4055; grade T; route L5→L2.

```text
=== SECTION 195 ===
class="bridge" style="color:#79C089">
 B195 L5 → L2 
 L2 L5 Memory → Spectrum 
 theorem 
 The two ends of one zeta pencil are the two books. 
 K ρ (u) = I − uA ρ + u²(Deg − I) · K(+1) = L⁻, K(−1) = L⁺ det(I − uB ρ ) = (1 − u²) (m−n)d det K ρ (u) · ⟨D, L ∓ D⟩ = E ∓ · ζ ρ (−u) = ζ −ρ (u) at u = +1 the connection-energy operator, at u = −1 its opposite 
 The twisted Ihara zeta of a graph has poles at u = ±1 whenever there are more edges than vertices, so the zeta itself is not the energy at either end. Its Bass pencil is: with the transport induced on End(E), the pencil at +1 is the connection-energy operator and at −1 its opposite. Replacing u by −u multiplies every prime’s holonomy by (−1) length , the parity of B187, and the double cover’s zeta is ζ(u)ζ(−u). 
 u = +1 L⁻: connection energy u = −1 L⁺: opposite |u| = 1/√q zeros of the Bass pencil, cubic graph (q = 2), random U(1) twist red: the one pair off the circle, from the eigenvalue beyond 2√q 
 How to cross 
 1 Carry A finite graph with transports ρ ij , ρ ji = ρ ij −1 , its non-backtracking arc matrix B ρ and degree matrix. 
 2 Check Inverse reversal ρ ji ρ ij = I; unitarity is not needed for the formula. 
 3 Arrive One generating function whose two real ends are the two books, and the sign that separates them. 
 Closed when These are graph primes, closed non-backtracking walks, not prime integers. 
 Links same form as B8 A spectral question becomes a lattice question. builds on B187 Odd loops frustrate the opposite; the double cover holds both books as one. pairs with B147 A cycle’s entropy deficit scales to 2ζ(3). 
 Linked from built on by B196 A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. built on by B197 The triangle’s first prime keeps the cubic record that both books erase. 
 Why it holds Bass’s determinant formula, proved here in finite matrices by Sylvester’s identity, gives det(I − uB) = (1 − u²) (m−n)d det K(u); it uses only ρ ji ρ ij = I. At u = ±1, K = Deg ∓ A ρ (degrees acting blockwise), and expanding ⟨D, (Deg ∓ A)D⟩ edge by edge gives Σ‖D i ∓ U ij (D j )‖². B −ρ = −B ρ . 
 Witness Random graphs with induced 4×4 transports: Bass’s formula holds to 2e-15, and the two ends reproduce ⅛‖[H, H*]‖² and ⅛‖H² − H*²‖² from the full H to 1e-14. On a random U(1) graph the cover zeta factors as ζ(u)ζ(−u) to 2e-16. In the figure exactly one eigenvalue, 2.8696, lies beyond 2√2, and exactly one pair of zeros leaves the circle. 
 Reference Connection Energy v16 · §8 eqs. (bass), (ends), (endforms), (signflip), (coverzeta) · random graphs 
 B195 · L5-L2 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B196 — A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution.

Source lines 4055–4075; grade T; route L2→L5.

```text
=== SECTION 196 ===
class="bridge" style="color:#E0793A">
 B196 L2 → L5 
 L2 L5 Spectrum → Memory 
 theorem 
 A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. 
 t ℓ = c t ℓ−1 − t ℓ−2 , c = λ/√q · minimal solution ⇔ |λ| > 2√q Pincherle: c − 1/(c − 1/(c − …)) → λ d geometrically · |c| = 2: error ~ 1/n · |c| < 2: no limit the graph Riemann hypothesis, read as the absence of minimal solutions 
 Each eigenvalue of the twisted adjacency leaves its share of the prime counts as a three-term recurrence. Off the Ramanujan bound the recurrence has a geometrically minimal solution, and by Pincherle’s theorem its continued fraction converges to the dominant root; on the bound it creeps in like 1/n; inside it never settles. So a zero of the zeta leaves the circle |u| = 1/√q exactly when its eigenvalue’s recurrence has a minimal solution, and at the coalescence the recurrence’s companion is a nonzero nilpotent. 
 c = 2.5: geometric c = 2: like 1/n (dashed) c = 1.5: never settles (dotted) 1 10⁻⁵ 10⁻¹⁰ 10⁻¹⁵ 1 10 20 30 40 n · error of the convergent c − 1/(c − 1/(c − …)) against the dominant root 
 How to cross 
 1 Carry A (q+1)-regular graph with a unitary twist and the spectrum of A ρ . 
 2 Check Regularity for the pencil mirror; unitary twist for real eigenvalues; trivial modes counted separately. 
 3 Arrive A per-eigenvalue test, convergence of a continued fraction, equivalent to the zero leaving the circle. 
 Closed when This restates the graph Riemann hypothesis; it proves no case of any Riemann hypothesis. 
 Links same form as B7 Unit-circle roots are where the integer may step. pairs with B149 Apéry’s polynomial sits inside the Catalan transport. builds on B195 The two ends of one zeta pencil are the two books. 
 Why it holds The local factor 1 − λu + qu² has roots of product 1/q, both on |u| = 1/√q exactly when |λ| ≤ 2√q. With z = √q u the recurrence has characteristic roots z 1 z 2 = 1: real and unequal off the bound, so λ s ℓ is minimal; unimodular inside, so every solution is A cos ℓθ + B sin ℓθ. Pincherle’s theorem turns minimality into convergence. The companion’s traceless part squares to (c²/4 − 1)I. 
 Witness Convergent errors at n = 40: below 10⁻¹⁵ for c = 2.5, exactly 1/40 for c = 2, and oscillating by more than 1 for c = 1.5. On 60 cubic graphs, half with random U(1) twists, the continued fraction converges for exactly the eigenvalues with |λ| > 2√2, in 1200 of 1200 cases. 
 Reference Connection Energy v16 · §8 eqs. (circle), (primetrace), (pincherle), (companion); Pincherle, Gautschi · continued fractions on graph spectra 
 B196 · L2-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B197 — The triangle’s first prime keeps the cubic record that both books erase.

Source lines 4075–4096; grade T; route L5→L4.

```text
=== SECTION 197 ===
class="bridge" style="color:#79C089">
 B197 L5 → L4 
 L4 L5 Memory → Census 
 theorem 
 The triangle’s first prime keeps the cubic record that both books erase. 
 ζ φ (u) −1 = 1 − C₃u³ + u⁶, C₃ = 2cos3φ · e₃ = d³ − 3dt² + t³C₃ Φ = F diag(x) F* = circulant(d, te iφ , te −iφ ) · Tr Φ² fixes d, t · Ad(e iφ I) = 1, Ad(diag(e iφ , 1)) keeps C₃ quadratic data fix the scale and the spread; one cycle supplies the cubic 
 The two books are quadratic. A Hermitian circulant on a triangle has its quadratic data in d and t, and its third invariant only through cos 3φ, the coefficient of the triangle’s primitive cycle. So (d, t, C₃) recover the spectrum, and two fields with the same books can carry different spectra. A scalar phase on the edges is lost to the induced transport; a noncentral rank-two transport keeps it. 
 all three positive for |φ| < π/12 d, t fixed: both books fixed −π/3 −π/6 0 π/6 π/3 0 1 2 triangle phase φ · eigenvalues d + 2t cos(φ + 2πj/3); only C₃ = 2cos3φ moves them 
 How to cross 
 1 Carry A triangle with a U(1) or rank-two connection; a circulant field Φ. 
 2 Check The representation must be declared: scalar phases act trivially on End(E). 
 3 Arrive The cubic record C₃, and which transports carry it. 
 Closed when No prime here generates masses; the triangle supplies a coefficient, not a selection rule. 
 Links pairs with B115 Three distances lose the triangle’s orientation. builds on B195 The two ends of one zeta pencil are the two books. same form as B147 A cycle’s entropy deficit scales to 2ζ(3). 
 Linked from pairs with B200 Koide’s relation is the balance of the centered books on one plane. pairs with B206 Three overlaps of two subspaces, and the books see only the first. 
 Why it holds The circulant’s eigenvalues are d + 2t cos(φ + 2πj/3). Their power sums give Tr Φ² = 3d² + 6t² and Tr Φ³ = 3d³ + 18dt² + 6t³cos3φ, so the characteristic polynomial is (v − d)³ − 3t²(v − d) − t³C₃. The two primitive cycles of the triangle have holonomies e ±3iφ , whose factor is 1 − C₃u³ + u⁶. Ad(diag(e iφ , 1)³) has eigenvalues 1, 1, e ±3iφ . 
 Witness 200 random triples: the spectrum is recovered from (d, t, C₃) to 5e-14. With U = diag(e iφ , 1) on every forward edge and the field σ z at all three vertices, the books are (0, 24) for every φ tested while Tr Ad(U³) = 2 + C₃ moves. 
 Reference Connection Energy v16 · §8 Theorem 3, Proposition 4; Brannen’s circulant · random circulants, exact 
 B197 · L5-L4 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B198 — At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it.

Source lines 4096–4116; grade T; route L7→L5.

```text
=== SECTION 198 ===
class="bridge" style="color:#E8E3D4">
 B198 L7 → L5 
 L5 L7 Realizations → Memory 
 theorem 
 At a good prime the Frobenius edge keeps a p ² and erases its sign; the twist count keeps it. 
 E⁻ p = 4p − a p ², E⁺ p = a p ² · Γ p = a p /(p + 1) = tanh(τ p /2) U p = diag(e iθ p , e −iθ p ), a p = 2√p cos θ p · Ad(−U) = Ad(U) · N p ± = p + 1 ± a p normalised Frobenius as a unitary edge, and the local twist as a scalar edge 
 Put normalised Frobenius on one edge with the field √(p/2)σ x at both ends: the books are 4p − a p ² and a p ² on the budget 4p. At an odd prime they never balance, since a p ² = 2p has no integer solution. The books depend on a p ² only, because U and −U induce the same transport; the curve and its local quadratic twist are the two ends of a scalar edge whose coefficient a p /(p + 1) keeps the sign. 
 signed record a p   /2√p = cos θ p   : kept by the twist count opposite book a p   ²/4p: the sign is gone; ½ would be balance, never reached at odd p 0 250 500 750 1000 good primes p < 1000 of 37a1, y² + y = x³ − x 
 How to cross 
 1 Carry An elliptic curve over ℚ and a prime of good reduction; for the twist, a nonsquare at p. 
 2 Check Good reduction; Hasse |a p | < 2√p strictly, so θ p ∈ (0, π). 
 3 Arrive The squared record in two books, the signed record in Γ p , and the rapidity τ p = log(N p + /N p − ). 
 Closed when U p is a representative of a conjugacy class, not a physical inner product or time evolution; nothing here bears on rank or on the Birch–Swinnerton-Dyer conjecture. 
 Links same form as B97 A threshold ratio is a Smith coordinate. same form as B153 The offset is a rapidity: τ = 2 artanh a. builds on B189 One scalar edge is one reflecting step. 
 Why it holds With D = √(p/2)σ x , U p DU p * = √(p/2)(cos 2θσ x + sin 2θσ y ), so ‖D ∓ UDU*‖² = 2p(1 ∓ cos 2θ), which is 4p − a p ² and a p ². Negating both Frobenius eigenvalues replaces U by −U, invisible to X ↦ UXU*. A nonsquare twist negates the character sum in the point count, so N + + N − = 2(p + 1) and the edge coefficient is a p /(p + 1). 
 Witness Curve 37a1, every good prime below 1000 (167 primes): a p by the Legendre sum agrees with brute-force counts, the books hold to 2e-12, no odd prime balances, and max |a p |/√p = 1.9760 < 2. The opposite wins at a share 0.1497 of these primes; the Sato–Tate value is ½ − 1/π = 0.1817. 
 Reference Connection Energy v16 · §9 Theorems 5–6, Proposition 7; Hasse, Sato–Tate, LMFDB 37a1 · point counts at every good prime < 1000 
 B198 · L7-L5 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B199 — One wall where the trace form vanishes: the spinning key, critical damping, the ISCO.

Source lines 4116–4137; grade T; route L3→L3.

```text
=== SECTION 199 ===
class="bridge" style="color:#D8534F">
 B199 L3 → L3 
 L3 Wall → Wall 
 theorem 
 One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. 
 T² = q(T)I, q = ½(‖Herm T‖² − ‖Skew T‖²) · q = 0, T ≠ 0 ⇔ a nonzero nilpotent key: q = h² − r² · oscillator: q = ω²(ζ² − 1) · orbit: [[0, 1], [−κ², 0]] · four-body Gram chart · prime-trace companion the Hermitian and skew halves balanced on the smallest block 
 Every real traceless 2×2 matrix squares to a multiple of the identity, and that multiple is the trace form: positive gives a growing and a decaying mode, negative gives turning, zero with T ≠ 0 gives a Jordan block. The spinning key, the damped oscillator at critical damping, the circular orbit at the ISCO, the four-body block in its Gram chart and the companion of the prime-trace recurrence all meet the same wall. For the oscillator, the asymptotic decay rate has its single maximum exactly there. 
 ζ = 1: T² = 0, T ≠ 0 turning: q < 0 growth and decay: q > 0 0.8682 at ζ = 1.01 0 0.5 1 1.5 2 0 0.5 1 damping ratio ζ · asymptotic decay rate α/ω of ẍ + 2ζωẋ + ω²x = 0 
 How to cross 
 1 Carry A declared real traceless 2×2 generator, or the traceless part of one. 
 2 Check Real entries and dimension two: in higher rank or with complex entries q = 0 does not force nilpotence. 
 3 Arrive One criterion, the sign of q, for growth, turning and the wall, and fastest asymptotic settling at the wall. 
 Closed when Equal books on a graph are not the wall: σ z and σ x on one edge have E⁻ = E⁺ = 4 and four distinct eigenvalues. At a finite tolerance an underdamped response can finish first. 
 Links same form as B122 A Jordan block grows before it decays exactly when κ = |μ|/b > 2. same form as B177 The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. pairs with B36 One fold, read three ways. pairs with B167 The dynamo wave is born at an exceptional point. 
 Linked from built on by B200 Koide’s relation is the balance of the centered books on one plane. 
 Why it holds For real traceless T, Cayley–Hamilton gives T² = −det(T)I = ½Tr(T²)I, and Tr T² = ‖Herm T‖² − ‖Skew T‖². For ẍ + 2ζωẋ + ω²x = 0 in energy coordinates the traceless part squares to ω²(ζ² − 1)I. The decay rate is ωζ below critical and ω(ζ − √(ζ² − 1)) above, so its maximum ω sits at ζ = 1. The critical Schur block is [[−ω, 2ω], [0, −ω]], κ = 2, the threshold of B122. 
 Witness α(1.01)/ω = 0.8682, down from 1 at ζ = 1. At t = π/0.6 the propagator norms are 0.0151646 for ζ = 0.8 and 0.0562309 for ζ = 1: the clock and the exponent disagree. The key with moments (3, 5, 6) has a = b = −⅓: symmetric, normal, and it still tumbles. 
 Reference Connection Energy v16 · §10 eqs. (qwall), (key), (osc), (rate), (finitenorm) · exact; matrix exponentials 
 B199 · L3-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B200 — Koide’s relation is the balance of the centered books on one plane.

Source lines 4137–4157; grade D; route L3→L7.

```text
=== SECTION 200 ===
class="bridge" style="color:#D8534F">
 B200 L3 → L7 
 L3 L7 Wall → Realizations 
 derived 
 Koide’s relation is the balance of the centered books on one plane. 
 Q = Σm/(Σ√m)² · h²/s² = 3Q − 1 · (E⁻ W , E⁺ W ) = (2(1 − ρ K ), 2ρ K ) = (1, 1) at Q = ⅔ Z = h₁σ z + h₂σ x + sJ, Z² = (h² − s²)I · minimally passive shift: ζ = h/s, ζ² = 3Q − 1 · e₃ = √(m e m μ m τ ) free a declared encoding fixes a cone and leaves one number free 
 Write the square-root masses as a democratic part s and a spread h. Koide’s Q = ⅔ is exactly h = s: a null cone, a nonzero nilpotent Z, a damped oscillator at critical damping, and a pair of centered books (1, 1) on the plane of √m and (1, 1, 1). The measured pole masses sit on it within the τ-mass uncertainty. The balance fixes the cone, not the point: the cubic invariant e₃, the triangle’s C₃, stays free. 
 measured leptons: ρ K   = 0.5000017 E⁻ = 2(1 − ρ) E⁺ = 2ρ ⅓ ½ ⅔ 1 0 1 2 ρ = (Σ√m)²/3Σm = 1/3Q · centered books on the plane of √m and (1,1,1) 
 How to cross 
 1 Carry Three positive masses, their square roots, and the declared encoding: one coherent positive phase, pole masses. 
 2 Check Unequal roots, so the plane is two-dimensional; the weight reading needs coherent positive amplitudes. 
 3 Arrive Koide as equal books, as critical damping, and the one number a selection principle would still have to fix. 
 Closed when This is a conditional reformulation, not a derivation: generator, shift, resource and objective are all assumptions. Full dephasing gives ρ = ⅓ for every triple, and running masses are a different object. 
 Links builds on B199 One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. pairs with B197 The triangle’s first prime keeps the cubic record that both books erase. builds on B191 A constant is invisible to the connection energy; the opposite records it. 
 Why it holds |x|² = s² + h² and (Σx)² = 3s², so Q = (s² + h²)/3s². The weight of the democratic ray is ρ K = 1/3Q. Compress P = ψψᵀ and R = eeᵀ to their plane and center by ½I: the books are ‖P − R‖² = 2(1 − ρ) and ‖(P − ½I) + (R − ½I)‖² = 2ρ, equal at ρ = ½. Shifting Z by hI makes its top Hermitian eigenvalue zero and gives [[0, 1], [−1, −2h/s]] up to rotation. 
 Witness m e = 0.51099895069, m μ = 105.6583755, m τ = 1776.93 ± 0.09 MeV: Q = 0.6666644634, ρ K = 0.5000016525, centered books (0.999997, 1.000003), ζ = 0.9999967. The τ error gives σ Q = 5.08e-06, so Q sits 0.43 standard deviations from ⅔. 
 Reference Connection Energy v16 · §10 eqs. (koideq), (koidebooks), (koideosc), (e3); Koide 1982–83, Foot, Brannen; PDG masses · exact algebra; measured masses 
 B200 · L3-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B202 — Both books are blind to which way an edge runs; the resolvent is not.

Source lines 4177–4197; grade T; route L1→L7.

```text
=== SECTION 202 ===
class="bridge" style="color:#4FA3C7">
 B202 L1 → L7 
 L1 L7 Subspace → Realizations 
 theorem 
 Both books are blind to which way an edge runs; the resolvent is not. 
 E ∓ (Hᵀ) = E ∓ (H) [Hᵀ, (Hᵀ)*] = −[H, H*]ᵀ · (Hᵀ)² − (Hᵀ)*² = (H² − H*²)ᵀ · L = [[−1, 0], [0.3, −2]]: |R₂₁(0.5i)| = 0.130158, |R₁₂| = 0 a one-way coupling and its reverse have the same two books 
 Transposing an operator reverses the direction every coupling carries signal, and changes neither book: both self-commutator and opposite are transposed, so their norms are equal. The resolvent sees the difference at once: a one-way block transfers from site 1 to 2 and not back, and its transpose does the opposite. Direction is a record the books do not keep. 
 0.130158 at z = 0.5i 1 → 2: |R₂₁| for L, |R₁₂| for Lᵀ 2 → 1: exactly 0 (dashed) books of L and Lᵀ: (0.0245, 0.2025) −4 −2 0 2 4 frequency ω · transfer of the resolvent (iω − L)⁻¹, L = [[−1, 0], [0.3, −2]] 
 How to cross 
 1 Carry Any square operator H, and for the contrast a frequency at which to read the resolvent. 
 2 Check The Frobenius norm is transpose-invariant. 
 3 Arrive A limit on what the books can say: nothing about which way an edge runs. 
 Closed when The books are not a transfer measurement; reciprocity and its breaking are read from the resolvent or the response. 
 Links contrasts B89 Reciprocity breaks at first order; conductance can only see it at second. pairs with B65 Two diagnostics, not two views. builds on B183 Non-normality has an opposite: the energy of the anti-parallel field. 
 Why it holds (Hᵀ)* = (H*)ᵀ, so [Hᵀ, (H*)ᵀ] = (H*H − HH*)ᵀ and (Hᵀ)² − ((H*)ᵀ)² = (H² − H*²)ᵀ. Transposition preserves the Frobenius norm. For lower triangular L the resolvent is lower triangular, so its (1, 2) entry is zero; Lᵀ is upper triangular. 
 Witness L and Lᵀ both have books (0.024525, 0.202500); |R₂₁| = 0.130158 at z = 0.5i for L, with |R₁₂| = 0, and the entries swap for Lᵀ. 100 random complex 5×5 matrices: books of H and Hᵀ agree to 10⁻¹⁰. 
 Reference Connection Energy v16 · §11 eq. (transpose) · exact; random matrices 
 B202 · L1-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B205 — Rice–Mele and Kitaev are opposite chains for the self-dual mode.

Source lines 4238–4258; grade V; route L5→L7.

```text
=== SECTION 205 ===
class="bridge" style="color:#79C089">
 B205 L5 → L7 
 L5 L7 Memory → Realizations 
 measured 
 Rice–Mele and Kitaev are opposite chains for the self-dual mode. 
 Rice–Mele: ν = ½ in odd blocks only · Kitaev: two modes → ½ at every length c ↦ ic reverses every pairing term: the sign-twisted transport · Nambu spectrum paired ν ↔ 1 − ν ⇒ offset 0 where the swap can be broken, and where it is built in 
 In the Rice–Mele chain particle number is kept, and a mode sits exactly at the self-dual point ν = ½ only in odd blocks; a small staggering tips it and the offset appears. In Kitaev’s chain part of the hopping is replaced by pairing, which the phase turn c ↦ ic reverses: the sign-twisted transport of the opposite book. There the Nambu spectrum is always paired, two modes approach ½ at every length in the topological phase, and the offset can never show. 
 Rice–Mele, odd blocks: one mode exactly at ½ Kitaev, topological: two modes → ½ at every length Rice–Mele, even blocks (grey) Kitaev, trivial: none 1 10⁻⁵ 10⁻¹⁰ 10⁻¹⁵ 2 4 6 8 10 12 14 16 block length L · distance of the nearest mode to ν = ½ (no staggering) 
 How to cross 
 1 Carry A Rice–Mele chain (t₁, t₂, v) and a Kitaev chain (μ, t, Δ), each with a block of L sites. 
 2 Check No staggering for the exact Rice–Mele pin; |μ| < 2t for the Kitaev topological phase. 
 3 Arrive The parity pattern of the self-dual mode in each chain, and why the offset lives in one and not the other. 
 Closed when Only the doubled (Nambu) form of the Kitaev log-odds is computed here; its many-body version is open. 
 Links pairs with B152 A particle–hole symmetry pins the offset at zero. builds on B204 The boundary sets the sign of the offset: it flips when the two residuals trade places. same form as B173 Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. 
 Why it holds At v = 0 the Rice–Mele interval is protected by sublattice symmetry, and an odd interval has one unpaired sublattice site, which forces one mode at ½. The Kitaev Bogoliubov–de Gennes form has particle–hole symmetry built in, so its block spectrum pairs ν with 1 − ν at every length; in the topological phase each cut carries a Majorana end mode, and the two cuts give two modes at ½ up to an exponentially small splitting. 
 Witness Rice–Mele (0.6, 1, 0) on a 120-site ring: the nearest mode to ½ is below 10⁻¹⁵ for every odd L from 3 to 15 and 0.1579, 0.0725, 0.0367 for L = 2, 4, 6. Kitaev (μ, t, Δ) = (0.5, 1, 1): 5.4e-04 at L = 4 and 2.8e-10 at L = 14, about a factor 4 per site; at μ = 3, trivial, no mode comes within 0.44. 
 Reference Connection Energy v16 · §11 “The self-dual mode and its opposite”; Kitaev 2001; Rice–Mele 1982 · exact diagonalisation 
 B205 · L5-L7 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B206 — Three overlaps of two subspaces, and the books see only the first.

Source lines 4258–4278; grade T; route L1→L4.

```text
=== SECTION 206 ===
class="bridge" style="color:#4FA3C7">
 B206 L1 → L4 
 L4 L1 Subspace → Census 
 theorem 
 Three overlaps of two subspaces, and the books see only the first. 
 ρ = (1/k)Σc a , F = ((1/k)Σ√c a )², D = Πc a · D 1/k ≤ F ≤ ρ ρ − F = Var(√c a ) · Tr(P₀P₁P₂ ± ) = (1 ± i)/4 with every pairwise overlap ½ the Born overlap, the fidelity and the Slater overlap 
 For two rank-k subspaces with squared principal cosines c a , the two books read only the mean ρ. The squared Uhlmann fidelity F and the squared Slater overlap D are further records, ordered below it, and the gap ρ − F is exactly the variance of the cosines. Even all pairwise overlaps miss the orientation of a loop: three lines with every overlap ½ can carry Bargmann invariants (1 + i)/4 or (1 − i)/4. 
 solid ρ: what the books read dashed F: fidelity dotted D: Slater overlap 0 π/8 π/4 3π/8 π/2 0 0.5 1 second principal angle, first fixed at 0.5 · two planes, D ≤ F ≤ ρ 
 How to cross 
 1 Carry Two rank-k orthogonal projectors, or their principal cosines; for the loop, three rank-one projectors. 
 2 Check Equal ranks; cosines in [0, 1]. 
 3 Arrive A hierarchy of overlaps and the third-order invariant that pairwise data cannot reach. 
 Closed when The first k power sums Tr(PR) j fix every c a , so the hierarchy is complete at that order; the books stop at j = 1. 
 Links pairs with B197 The triangle’s first prime keeps the cubic record that both books erase. extends B185 Both books are Born sums over the transport. same form as B115 Three distances lose the triangle’s orientation. 
 Why it holds E(√c)² ≤ E(c) is the variance identity, and the geometric mean of the c a is at most the square of the arithmetic mean of their roots. Also ρ/k ≤ F because (Σ√c)² ≥ Σc, and max(0, kρ − k + 1) ≤ D ≤ ρ k by the elementary bounds on products in [0, 1]. Tr(P₀P₁P₂) = ⟨0|1⟩⟨1|2⟩⟨2|0⟩, whose phase survives conjugation. 
 Witness c = (1, 0) and c = (½, ½): both ρ = ½, with (F, D) = (0.25, 0.00) and (0.50, 0.25). 2000 random cosine lists obey every inequality to 1e-16. The rays (1, 0), (1, 1)/√2, (1, ±i)/√2 give Tr(P₀P₁P₂) = (1 ± i)/4 exactly. 
 Reference Connection Energy v16 · §11 eqs. (overlaps3), (hierarchy), (bargmann); Uhlmann, Bargmann · exact; random 
 B206 · L1-L4 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Connection Energy v16
```

## B209 — The bound is tight exactly when the velocity lies along the projected gradient.

Source lines 4319–4340; grade T; route L4→L4.

```text
=== SECTION 209 ===
class="bridge" style="color:#C9A227">
 B209 L4 → L4 
 L4 L4 Census → Census 
 theorem 
 The bound is tight exactly when the velocity lies along the projected gradient. 
 R = ⟨Ṗ,T⟩² / (‖Ṗ‖²‖T‖²) = cos² ∠(Ṗ,T) two-level, transverse H, g > 0: R = s y ²/((1−s z ²)(s y ²+s z ²)) · saturated ⇔ ν = ½ or ⟨σ x ⟩ = 0 the ratio is a squared cosine, so it sees the direction of the velocity 
 Saturation is not a property of the census, the offset or the coupling; it is the statement that the velocity is aligned with [P,[P,F]]. In two levels with a transverse Hamiltonian the alignment is forced by the data, which is why the exhibit looks canonical rather than curated. With an oblique component it is not forced: two states with identical four data give 44/93 and 4/31. 
 R = 1 R = sin²φ: the four data are flat, R is not φ = π/2 and 3π/2: the two aligned phases 
 How to cross 
 1 Carry A state, a Hamiltonian, and the four data: census, offset, cross weight, coupling. 
 2 Check R is a squared cosine, so it depends on the direction of Ṗ, which the four data do not fix. 
 3 Arrive Saturation ⇔ alignment, and a reading of which data determine the ratio. 
 Closed when The data determine the ratio when the data-fibre carries a single value: v_z = 0 (transverse), nu = 1/2, maximal coupling g = |v|^2, or a fibre with only one admissible branch. They do not in general — and an oblique H is not automatically a failure: with v = (1,0,1) at nu = 3/4, g = 1 both fibre states give R = 2/3. At n >= 3 failure is generic but not universal (transverse H at nu = 1/4 gives R = (4g - |chi|^2)/(3g) for every state). All statements need g > 0, 0 < nu < 1 and H Hermitian. 
 Links same form as B60 Saturation flags a hidden rank-one structure. sharpens B208 A record moves no faster than twice the square root of the weight. contrasted with B210 Without self-adjointness the bound fails, and S stops being a norm. 
 Why it holds ⟨Ṗ,T⟩² ≤ ‖Ṗ‖²‖T‖² is Cauchy–Schwarz with equality iff Ṗ ∝ T. The data fix C and ‖Ṗ‖² = 2g, never the direction. For a general fixed two-level H = v·σ, R = (v x s y − v y s x )²/(g(1−s z ²)) with g = |v|² − (v·s)². 
 Witness At fixed data, H(φ) = h|ψ⟩⟨ψ ⊥ | + h.c. with |h| = ω gives R = sin²φ to 2.2e-16 over a full phase circle, the four data constant to 1.1e-16. H = σ x +σ z with s 1 = (−¼, √11/4, ½) and s 2 = (−¾, √3/4, ½): ν = ¾, τ = −log 3, Tr X A = 3/16, g = 31/16 for both, and R = 44/93 against 4/31. At fixed transverse H the ratio is a function of the data (201 fibres, spread 0). 
 Reference Operator-First Atlas v5 · Weight between and exit line v4, Prop 3.9 · audit: results/saturation_hunt.md, results/scripts/sat_converse.py 
 Extended by AU The audit's derivation B60’s statement for the geometric tensor, carried to the offset: saturation diagnoses alignment, not a count of data. light-ledger-lean · results/ 
 B209 · L4-L4 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Operator-First Atlas v5
```

## B210 — Without self-adjointness the bound fails, and S stops being a norm.

Source lines 4340–4361; grade T; route L5→L3.

```text
=== SECTION 210 ===
class="bridge" style="color:#79C089">
 B210 L5 → L3 
 L3 L5 Memory → Wall 
 theorem 
 Without self-adjointness the bound fails, and S stops being a norm. 
 τ̇² = 625/16 > 4gS = 5009/200 broken step: 2S = ‖PFQ‖² + ‖QFP‖² · sharp: τ̇² ≤ 2gK, K = ‖Π V (F*)‖², V = {X = PXQ + QXP} the printed proof needs an identity only orthogonal projectors satisfy 
 The proof needs S = ‖PFQ‖² = ‖QFP‖², a fact about orthogonal projectors. Off that locus S and the norm of the off-diagonal part of F are unrelated — median discrepancy 4.1 over 300 random idempotent cases — and the bound fails. What survives is Cauchy–Schwarz against the whole velocity space V, not against the two blocks separately: their ranges are not mutually orthogonal once P ≠ P*, and the cross terms carry the constant. K is not a function of C, so no census-only functional can be sharp. 
 4gS = 25.05 τ̇^2 = 39.06 slack 14.0175 -- the printed bound is short by exactly K/(2S) K = 122070625/6261266, 2gK = 39.0625002 
 How to cross 
 1 Carry An idempotent P (P² = P, P ≠ P*), a region E, C = E†PE, and a velocity. 
 2 Check The diagonal blocks of H still cancel, so only S is at risk; Q = I − P. 
 3 Arrive An exact violation, the sharp constant, and why it cannot be read off the census. 
 Closed when Sharp off the locus but not computable from the census; the best C-only repair is K ≤ ‖[C(I−C)]⁻¹‖ F ², valid and loose. On the orthogonal locus K = 2S and the two agree; in the family P(c,b) with b REAL the exact constant is K = (b⁴+t²)/(t²Δ). For complex b that form fails — it can exceed ‖F‖² — and the repair is β = |b|² in place of b². 
 Links contrasts B23 The bound breaks at any non-Hermiticity. contrasts B208 A record moves no faster than twice the square root of the weight. pairs with B91 The licence lapses before the metric degenerates. 
 Why it holds Tr(FṖ) = Tr(PFQ·QṖP) + Tr(QFP·PṖQ), and ⟨F*,X⟩ over X ∈ V is maximised at X = Π V (F*) with squared value ‖Π V (F*)‖². S = Tr[(C(I−C))⁻¹] equals half of ‖PFQ‖²+‖QFP‖² only when C is Hermitian and P orthogonal, because ‖PFQ‖² = Tr[W(I−C)WC] uses the adjoint structure. 
 Witness P(c,b) = [[c,b],[c(1−c)/b,1−c]] is idempotent, and at c = 1/5, b = 10 it is the corpus’s A1 witness: τ̇² = 39.0625 against 4gS = 25.045, machine-checked as Fit.MThm8_fails_without_orthogonality. It is **near-extremal**: K = 122070625/6261266 = 19.4961570072, so 2gK = 39.0625001797 against 39.0625000000 — slack 9/50090128 = 1.797e-7, utilisation 1 − 4.6e-9 — and 4gS understates the sharp bound by 1.5597 to eight digits, though not exactly by K/(2S) (K/(2S) = 1.5596925606 against taudot²/(4gS) = 1.5596925534). The same C = 1/5 with b = 10, 1, 0.4 gives K = 19.4962, 16.6152, 12.5. 
 Reference Operator-First Atlas v5 · MTOD eq. (4) / WPMK Thm 8 · FAILURES A1 · audit: results/nonnormal_speed_limit.md, results/scripts/nonnormal_bound.py, nn_sharp.py 
 Extended by AU The audit's derivation B23’s statement for the geometric tensor, carried to the offset, with the sharp constant and the extremal witness. light-ledger-lean · results/ 
 B210 · L5-L3 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Operator-First Atlas v5
```

## B211 — Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level.

Source lines 4361–4445; grade T; route L3→L4.

```text
=== SECTION 211 ===
class="bridge" style="color:#D8534F">
 B211 L3 → L4 
 L4 L3 Wall → Census 
 theorem 
 Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level. 
 λ = ν(1−ν): every λ ∈ ℂ is attained C(A) = [[A,I],[A−A²,I−A]] · Γ b = |1−2&nu| = √|1−4λ| ∈ [0,∞), not [0,1] the census survives as an algebraic-multiplicity identity and nothing more 
 With an idempotent cut, Y A = A − A² = ν(1−ν) and the eigenvalues of Y A are the image of those of A, with algebraic multiplicity; no positivity is used. But the image of ℂ under ν ↦ ν(1−ν) is all of ℂ, so there is no quarter bound to inherit: the boundary coordinate √(1−4λ) leaves the disk, and past λ = ¼ it is imaginary. Orthogonality is what restores λ ∈ [0,¼] and |Γ b | ≤ 1. What survives opening is the algebraic-multiplicity statement, which is weaker than it sounds: a defective block can carry two counted levels and one eigenvector. 
 outside the disk: |Gamma_b| > 1 |Gamma_b| = 1, the rim lambda = 1/4 -1 0 1/4 1/2 lambda = nu(1-nu) of an idempotent block 
 How to cross 
 1 Carry An idempotent cut C with block A, and no positivity. 
 2 Check The (A,A) block of C² = C gives Y A = BE = A − A²; the image of a triangle under the quadratic is again triangular. 
 3 Arrive Every λ ∈ ℂ attained, Γ b out of the disk, and the count an algebraic-multiplicity statement. 
 Closed when Sharp as stated: every λ is attained by the dilation C(A) for arbitrary A, so no further restriction exists. On the orthogonal locus λ ∈ [0,¼] and the wall chart of B124 applies. 
 Links pairs with B5 Without a boundary there is no list to count. pairs with B76 A degenerate point is a count in hiding. contrasts B124 A metric wall can sit where no eigenvalues meet. 
 Why it holds Schur-triangularise A: spec(A − A²) = {ν(1−ν)} with algebraic multiplicity. The dilation C(A) = [[A,I],[A−A²,I−A]] is idempotent with Y A = A−A² for every A, so the achievable set is the whole image of ℂ, namely ℂ. And Γ b = √(1−4λ) is real only for λ ≤ ¼. 
 Witness ν = 2 gives C = [[2,1],[−2,−1]] — the corpus’s oblique example — with Y A = −2 and Γ b = 3, outside the disk. ν = ⅓ gives Y A = [[2/9,⅓],[0,2/9]]: algebraic multiplicity 2, geometric 1. ν = ½ gives a scalar block for m ≤ 2, but only to first order: with a Jordan block A = ½I + N one gets Y A = ¼I − N², which is not scalar once N² ≠ 0 (m ≥ 3). An earlier version of this card claimed the collapse outright. The dilation is idempotent to 1.9e-14 on 200 random A through m = 4, and spec(A−A²) = {ν(1−ν)} to 5.0e-14. Note Γ b is the modulus |1−2&nu| = √|1−4λ|; the complex root carries a branch (ν = (1−i√3)/2 gives λ = 1 and root i√3). 
 Reference Operator-First Atlas v5 · Weight between and exit line v4, Thm 4.1 · audit: results/scripts/nn_census.py, results/wall_exact.md 
 Extended by AU The audit's derivation The range statement behind Thm 4.1: the census survives opening, but only as a statement about algebraic multiplicity, and the boundary coordinate is not confined to the disk. light-ledger-lean · results/ 
 B211 · L3-L4 · THE OPERATOR-FIRST ATLAS · Jeromie Beasley Operator-First Atlas v5 
<iframe class="webframe" title="The web of bridges" srcdoc="<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Web of Bridges</title>
<style>
:root{--ground:#0C161C;--ink:#DCE6E8;--dim:#8FA3AC;--faint:#4E6470;--rule:#22333D;
--L0:#9AA9B2;--L1:#4FA3C7;--L2:#E0793A;--L3:#D8534F;--L4:#C9A227;--L5:#79C089;--L6:#9B7FD4;--L7:#E8E3D4;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;--sans:"Helvetica Neue",Helvetica,Arial,sans-serif;--mono:ui-monospace,Menlo,Consolas,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--ground);color:var(--ink);font-family:var(--serif);
 background-image:linear-gradient(rgba(255,255,255,.014) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.014) 1px,transparent 1px);background-size:44px 44px}
.wrap{max-width:1240px;margin:0 auto;padding:56px 28px 90px}
.plate-num{font-family:var(--sans);font-size:10px;letter-spacing:.3em;text-transform:uppercase;color:var(--faint);font-weight:700}
h1{font-family:var(--sans);font-weight:200;text-transform:uppercase;letter-spacing:.06em;font-size:clamp(30px,5vw,56px);margin:10px 0 0;line-height:1.05}
.deck{font-style:italic;color:var(--dim);font-size:19px;max-width:62ch;margin:16px 0 0}
.stats{display:flex;flex-wrap:wrap;gap:10px 30px;margin:26px 0 0;font-family:var(--mono);font-size:12px;letter-spacing:.06em;color:var(--dim)}
.stats b{color:var(--ink);font-weight:400}
.tabs{display:flex;gap:0;margin:36px 0 0;border-bottom:1px solid var(--rule)}
.tab{font-family:var(--sans);font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--faint);padding:12px 18px;cursor:pointer;border:1px solid transparent;border-bottom:none;background:none}
.tab.on{color:var(--ink);border-color:var(--rule);background:var(--ground);margin-bottom:-1px}
.view{display:none;padding-top:28px}.view.on{display:block}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:30px;align-items:start}
.panel{position:sticky;top:20px;border-left:1px solid var(--rule);padding-left:22px;min-height:300px}
.panel .k{font-family:var(--sans);font-size:10px;letter-spacing:.22em;text-transform:uppercase;color:var(--faint)}
.panel .num{font-family:var(--mono);font-size:30px;margin-top:6px}
.panel .route{font-family:var(--mono);font-size:12px;color:var(--faint);letter-spacing:.12em;margin-top:2px}
.panel .hero{font-size:21px;line-height:1.3;margin:14px 0 0}
.panel .g{display:inline-block;margin-top:12px;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;border:1px solid currentColor;padding:2px 8px}
.panel ul{list-style:none;padding:0;margin:14px 0 0;font-size:14px;color:var(--dim);line-height:1.6}
.panel ul i{font-family:var(--sans);font-style:normal;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--faint);margin-right:6px}
.panel .hint{font-style:italic;color:var(--faint);font-size:15px;line-height:1.5}
svg text{font-family:var(--serif)}
.legend{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:18px;font-family:var(--sans);font-size:11px;letter-spacing:.1em;color:var(--dim)}
.legend span::before{content:"";display:inline-block;width:10px;height:10px;margin-right:7px;vertical-align:-1px;background:var(--c);border-radius:2px}
/* grid view */
.mx{display:grid;grid-template-columns:120px repeat(8,minmax(0,1fr));gap:2px;font-family:var(--sans)}
.mx .h{font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--dim);padding:8px 6px;text-align:center}
.mx .rh{text-align:right;padding-right:12px;align-self:center}
.mx .h b{display:block;font-family:var(--mono);font-size:13px;font-weight:400;letter-spacing:.04em}
.cell{min-height:58px;background:rgba(255,255,255,.018);padding:6px;display:flex;flex-wrap:wrap;gap:3px;align-content:flex-start;border:1px solid transparent}
.cell.diag{background:rgba(255,255,255,.04);border-color:var(--rule)}
.cell .cnt{width:100%;font-family:var(--mono);font-size:9px;color:var(--faint);text-align:right;margin-bottom:2px}
.tile{font-family:var(--mono);font-size:10.5px;padding:2px 4px;border-radius:2px;border:1px solid var(--gc);color:var(--ink);cursor:pointer;text-decoration:none;line-height:1.2}
.tile.new{background:color-mix(in srgb,var(--gc) 22%,transparent)}
.tile:hover,.tile.hl{background:var(--gc);color:#0C161C}
.mxnote{font-style:italic;color:var(--faint);font-size:14px;margin-top:14px}
@media(max-width:900px){.layout{grid-template-columns:1fr}.panel{position:static;border-left:none;border-top:1px solid var(--rule);padding:18px 0 0}.mx{grid-template-columns:52px repeat(8,minmax(0,1fr))}.mx .rh span{display:none}.tile{font-size:9px;padding:1px 2px}}
</style></head><body><div class="wrap">
<div class="plate-num">The Operator-First Atlas · closing plate</div>
<h1>The Web of Bridges</h1>
<p class="deck">Every bridge, where it starts, where it lands, and which other bridges it leans on. Hover anything to isolate its connections; click a bridge to open its card.</p>
<div class="stats" id="stats"></div>
<div class="tabs"><button class="tab on" data-v="web">The Web</button><button class="tab" data-v="grid">The Grid</button></div>
<section class="view on" id="v-web"><div class="layout">
 <div><svg id="web" viewBox="-480 -480 960 960" style="width:100%;height:auto;display:block"></svg>
 <div class="legend" id="leg1"></div></div>
 <aside class="panel" id="p1"><p class="hint">Each dot is a bridge, placed on the stratum it starts from. Its curve runs to the stratum it lands on. Gold threads are links between bridges. Hover a dot or a stratum name.</p></aside>
</div></section>
<section class="view" id="v-grid"><div class="layout">
 <div><div class="mx" id="mx"></div>
 <p class="mxnote">Rows: where a bridge starts. Columns: where it lands. The diagonal holds bridges inside one stratum. Filled tiles are the newest additions.</p>
 <div class="legend" id="leg2"></div></div>
 <aside class="panel" id="p2"><p class="hint">Every join between two strata is one cell, so the grid never runs out of room. Hover a tile to read its bridge.</p></aside>
</div></section>
</div>
<script>
```
