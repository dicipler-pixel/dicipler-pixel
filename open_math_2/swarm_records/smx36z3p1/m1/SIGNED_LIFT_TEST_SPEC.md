# Pre-run specification — signed lift and minimal S9 adversary

## Source moves

Moment Ladder, “What it says”: “A light probe can go silent while the tensor stays finite, because the tensor adds the same transitions with positive weights and cannot cancel.”

Exact Transfer Tests §3: “If λ≥0 and q=Rᵀλ≥0, then every feasible w≥0 satisfies qᵀw≤0.” Section 2 separately warns: “For Sidon inequalities, retain the nonnegative cone. Signed row-span certificates alone do not transfer.”

## Frozen objects and validity rules

For a finite real matrix R define W={w≥0:Rw≤0} and its exact slack lift F={(w,s)≥0:Rw+s=0}. A signed lifted row uses λ∈R^r, q=Rᵀλ and the identity qᵀw+λᵀs=0 on F. It is a valid exclusion row on the support of q only with a separate proof that λᵀs≥0 for every (w,s)∈F. Requiring the coefficient row (q,λ) itself to be nonnegative is the stricter special case λ≥0. q≥0 alone is not a certificate.

The S9 test uses H=3, k=4, D=8, rad=floor(D/k)=2, label word LGGG, and symmetric unit-mass kernels
K_G=(1/2,0,1/2), K_L=(1/4,1/2,1/4).
Its six oriented labelled edges are assigned by the majority adversary as follows: the three GG edges go to δ=1,2,3 and the three GL edges go to δ=4,5,6. The score is E=3c_G+c_L+2ΣC_st(δ). The fixed-kernel comparator is B_fix=1+(k−1)min(c_G,c_L). The allocation must satisfy distance uniqueness, all oriented label quotas, the pair-count and majority hypotheses, and the incident budget. The real Sidon ruler (0,1,5,8) is a parameter control only; the adversary is not asserted to arise from its coordinates.

For each inequality slack, forced tightness means zero on every feasible allocation. To disprove forced tightness of a per-distance row, the test must exhibit a feasible allocation leaving that distance unused; for the incident row, a feasible allocation with fewer than rad short pairs suffices. Signed multipliers on original equalities are already free and are not new freedom.

The separate ruler-only endpoint guard is −s_D≥0, where s_D=1−z_D: every diameter-D ruler has its endpoint pair at D. The guard fails the S9-gain test if another feasible relaxed allocation uses the actual endpoint edge at D while retaining the majority energy.

## Predeclared kill conditions

K1 (signed lift): the idea is killed by either (a) a feasible toy point with q>0 and a negative λᵀs, which invalidates q-only certification; or (b) an exact feasible S9 allocation with E≥B_fix remaining feasible after the lift. Either blocks a same-cone signed-gain claim; (b) specifically blocks every sound upper bound below E, regardless of multiplier signs. A surviving idea would require an exact signed certificate below E on this unchanged feasible set.

K2 (new signs from forced slacks): this variant dies if every lifted inequality slack is shown non-forced and no new equality is added. Negative multipliers then have no newly justified slack-free row; original equality multipliers were already signed in S9.

K3 (endpoint slack guard): the endpoint-only repair dies if the endpoint edge can be placed at D without reducing E. It survives this minimal test only if every feasibility-preserving placement at D reduces the attainable certified upper bound below B_fix; a mere change of one witness is not a gain.

## Scope and fence distinction

This is a finite certificate/duality test, not an h(N) claim. It differs from the S9 fence by auditing the proposed signed equality-lift extension itself rather than retuning two nonnegative kernels. It does not claim to close new ruler-only position–label–separation inequalities. If K1–K3 fire, stop signed-price LP tuning on the unchanged lift; only a new proved ruler-only guard remains open.
