# Pre-run specification — bounded ruler-guarded signed dual search

This is a separate repair test after SIGNED_LIFT_TEST_SPEC.md; it does not alter that frozen test.

## Object

Use the same H=3, k=4, D=8, LGGG kernels and six labelled edges as the minimal S9 test. For each labelled edge e, ∑δ x_eδ=1, zδ=∑e x_eδ≤1 and zδ+sδ=1. Let C_eδ be its channel correlation and let Δ=3c_G+c_L. A signed price vector λ∈Z^8 and free equality multipliers μ_e must satisfy μ_e+λδ≥2C_eδ. If additionally G_λ(A)=λᵀs(A)≥0 for every actual ruler A in the declared ruler class, then on that class
E≤U(λ)=Δ+∑δλδ+∑eμ_e.
For fixed λ the least choice is μ_e=maxδ(2C_eδ−λδ), so U(λ) is evaluated exactly with Fraction arithmetic.

The declared ruler class is every four-mark Sidon ruler A=(0,a,b,8), 1≤a<b≤7, with labels LGGG by sorted index. The candidate family is all 3^8 vectors λδ∈{−1,0,1}. The majority allocation and its value V are those frozen in SIGNED_LIFT_TEST_SPEC.md. The guard is permitted to fail on relaxed allocations: validity is required only on the declared true-ruler class, and every such exception will be recorded.

## First test and predeclared kill/success

Enumerate every candidate, check its guard on every ruler in the declared class, compute U(λ), and direct-cost every ruler as an independent upper-bound control. Record the best admissible signed vector, whether it cuts the original majority allocation, and whether the endpoint-repaired majority allocation also survives.

KILL K4: if every guard-admissible signed λ has U(λ)≥V, this bounded signed-price family does not beat the majority value and is dead on this instance. If its best bound is also ≥B_fix, it cannot claim even the fixed-kernel gain. No larger coefficient box or other label word is refuted.

SUCCESS: an exact λ with a negative entry, every ruler guard nonnegative, every direct ruler energy ≤U(λ), and U(λ)<V. It must then be independently replayed before any further test; no asymptotic statement follows.

## Fence comparison

This differs from the closed same-cone signed lift because validity uses new ruler-only slack inequalities, precisely the geometry missing from S9. It differs from m5's quadratic mixed-slack row by staying in the two-kernel energy/dual setting. It is only a finite computation and does not itself answer the position–label–separation opening uniformly.
