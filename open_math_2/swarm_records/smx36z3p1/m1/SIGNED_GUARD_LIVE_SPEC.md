# Pre-run specification — minimal potentially live signed-guard instance

## Selected object and precondition test

A bounded exact selection sweep (H=3, k=4, D=6, label word LGGG, rational symmetric kernels on a six-point grid) identified K_G=(1/6,2/3,1/6), K_L=(0,1,0). This test first re-proves the selection, rather than trusting the sweep: enumerate all 6!=720 assignments of the six labelled edges to distances 1,…,6; evaluate the S9 energy exactly; verify that the majority assignment (GG at 1,2,3 and GL at 4,5,6) has value V equal to the relaxed maximum. Enumerate all four-mark diameter-6 rulers, retain the Sidon ones, and require their maximum direct energy to be <V. If either precondition fails, this is the wrong instance and the signed search is inconclusive.

The majority hypotheses hold: H−1=2≤C(3,2), rad=floor(6/4)=1≤2, and D=C(4,2)=6. The fixed comparator is B_fix=1+3min(c_G,c_L).

## Signed dual object

Exactly as in SIGNED_GUARD_SEARCH_SPEC.md, signed capacity prices λδ and free edge-equality multipliers μ_e must satisfy μ_e+λδ≥2C_eδ. For every actual ruler in the declared class require λᵀs(A)≥0, where zδ+sδ=1. Then E≤U(λ)=Δ+∑δλδ+∑e maxδ(2C_eδ−λδ). Enumerate every λ∈{−1,0,1}^6 with Fraction arithmetic. Direct-cost every actual ruler under every accepted λ as a hard soundness control. Also compute the best nonnegative vector in the box; its bound must be ≥V because the majority allocation is feasible and no ruler-only guard is needed for λ≥0.

## Predeclared decision

KILL K5: if no guard-admissible λ having a negative coordinate has U(λ)<V, this exact bounded signed-guard family dies on the minimal potentially live instance. If the best bound is ≥B_fix, no fixed-kernel gain is claimed either.

SUCCESS: an exact signed λ with all actual-ruler guards nonnegative, all direct actual energies ≤U(λ), and U(λ)<V. Independently replay every inequality before calling this a finite signed-guard gain. U<B_fix is not expected and is not needed for the narrower success of beating the majority value; beating B_fix remains a separate requirement.

## Fence and scope

The unchanged signed lift is already closed by Farkas. This test differs only by using slack guards valid on actual ruler geometry but allowed to fail on relaxed allocations, the precise S9 opening. Success is a fact about two actual rulers and 720 relaxed assignments, not a uniform position–label–separation lemma, an h(N) statement, or a prize path.
