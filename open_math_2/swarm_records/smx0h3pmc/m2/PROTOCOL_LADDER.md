# Frozen spectral-ladder protocol (m2)

Frozen before generating either m2 confirmatory sample. Existing smx0gillp/m1 geometric-gap data and the complete six-mark census are discovery data only. **Pre-generation mathematical correction:** an initial draft wrongly omitted the nonzero Frobenius cross term; the pure-Python self-test rejected it. The corrected identity and the resulting 24-test (not 20-test) multiplicity below were fixed before any m2 fresh ruler was generated.

## Objects and exact computation
For sorted marks $a_0=0<\cdots<a_{k-1}=D$, $B_{ij}=1$ iff $i<j$ and $a_j-a_i<w$, and $M=B^TB$. Compute $T_j=\operatorname{tr}(M^j)$ for $j=1,\dots,6$ in exact integer arithmetic. Widths are `D4` ($4d<D$), `D2` ($2d<D$), `k15` ($d^2<k^3$), and `D` ($d<D$). Also compute $Q,Q_{diag},Q_{off}$ from the literal commutator convention, and $P_2=\|B^2\|_F^2$. Every row must satisfy $T_1=m$ and $Q=2(T_2-P_2)$.

The complete strong-$B_2$ census (all sums $a_i+a_j$, $i\le j$, distinct), reflection/translation canonical, $k=6$, $D=15,\dots,40$, must contain 329,108 tested and 66,457 accepted rulers. The 61 supplied RULERS_01 rows are tabulated descriptively and verified as in their source convention.

## Discovery
Compute all four-width six-rung tables on the complete census and on the existing 39,000-ruler smx0gillp/m1 raw sample. Per fixed $(seed,k)$ cell estimate ordinary partial Spearman $\rho(T_j,D\mid m)$ by average-ranking all variables and residualizing rank($T_j$) and rank($D$) on $[1,\operatorname{rank}(m)]$. The Q baseline is $\rho(Q,D\mid m)$.

For incremental information, estimate $\rho(T_j,D\mid m,Q)$ for $j=1,\dots,6$ by residualizing on $[1,\operatorname{rank}(m),\operatorname{rank}(Q)]$. All six rungs are eligible; rung 2 has the exact decomposition $T_2=Q/2+P_2$, so its incremental coefficient tests the two-step-path correction. These fitted coefficients are numeric floating-point analyses of exact integer inputs, not exact-rational estimates.

## Confirmatory samples
Two fresh independently seeded samples, seeds 202611280211 and 202611280223; $k=8,\dots,20$; $n=1000$ rulers per $(seed,k)$. For each $k$ use NumPy PCG64 initialized with `default_rng([seed,k])`. A DIFFERENT generator from discovery: start at 0; propose each next gap independently and uniformly from the integers $1,\dots,4k$; accept the proposed mark iff all its new positive differences are absent from the existing difference set; otherwise continue from the last proposed point. Stop at $k$ marks. No cap, restart, selection on $D$, $m$, $Q$, or a rung. Every result is checked to have $k(k-1)/2$ distinct positive differences (Golomb/Sidon-ruler convention). Save every mark tuple and exact metric.

## Confirmatory decision
For every replicate and width compute the 13 across-$k$ Fisher-$z$ meta estimates for each rung's incremental coefficient $\rho(T_j,D\mid m,Q)$, weighting cell $z$ by its residual degrees of freedom. This is a 24-test family (six rungs by four widths). A rung/width is declared to carry replicated incremental diameter information only if (i) its meta coefficient has the same nonzero sign in BOTH fresh replicates and (ii) each two-sided meta $p$ is below $0.05/24$. Report all estimates and signs, not only passing ones. Simple $\rho(T_j,D\mid m)$ and Q's coefficient are secondary and receive their own 24-test multiplicity label if thresholded. A constant statistic gives NA, never zero correlation.

At `D`, the entire matrix and hence all rungs depend only on $k$; the protocol expects NA within each fixed-$k$ cell. This is a negative control. No optimal-percentile or out-of-support near-optimal comparison is made. No diameter inequality, asymptotic growth law, $h(N)$, prize, or priority claim is licensed by correlations.

## Sensitivity and controls
Also compute an exact-$m$-fixed-effect rank correlation for each simple coefficient as a descriptive sensitivity. Cross-check a deterministic sample against literal dense commutator and independently implemented matrix powers, including non-Sidon binary-matrix controls. Verify the full-window identity and the universal $w=D$ null result. A separate shuffled-$D$ implementation control is descriptive only and is not a conditional-null test.
