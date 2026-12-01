# A test for the bridge from geometric flux to interval Sidon bounds
27 November 2026. Fresh-collaborator report. Upper side of Erdős 30.

## Decision

The matrix calculation in Beasley’s v5 paper suggests testing which observable is derived from which coordinates before coupling it to the diameter. This audit finds an exact centroid identity and an infinite obstruction in the candidate joint rule. Neither yields a new bound on the prize.

**Prespecified tests.** Reject a deterministic interpretation of flat means if a mixture of actual rulers has those means. Reject a prize bound from fixed-rank distinctness and global constraints on the means if ordered integer phase ensembles satisfy all these conditions at a diameter with positive quarter-power deficit in cardinality. Run exact finite checks to attack the construction.

**Source trace.** In the supplied v5 archive, FluxCharge/Seam.lean derives the Pauli-projector curvature and integrates the prescribed sphere family. Topology.lean proves the latitude-cut formula and complementary-band cancellation. Bridge.lean makes the identification of a physical reading a separate hypothesis. We inspected those statements and the paper. The following mathematics is a separate derivation.

## What a natural Sidon phase projector measures

**PROOF, all interval rulers.** Let ψ_j(w,θ)=b_j(w) exp(i a_j θ), where b_j are real smooth functions, Σ b_j²=1, and a_j are fixed integer marks in [0,D]. With P=ψψ*, the convention i Tr(P[∂wP,∂θP]) gives minus the derivative of Σ a_j b_j². Indeed ⟨ψ,∂wψ⟩=0 and ⟨∂wψ,∂θψ⟩=iΣ a_j b_j b'_j. Multiply twice its imaginary part by −1. Consequently the normalized flux on the phase cylinder equals the initial centroid minus the final centroid. Its absolute value is at most D. A transfer of all weight between extremal marks attains D on any configuration containing 0,D. This bridge reads a real displacement, with no extra sensitivity to Sidon uniqueness. The statement concerns this choice of state and parameterization.

## A rigorous combined obstruction

**PROOF, infinitely many orders.** Write k=p+1 for primes p≡3 mod 4. There are infinitely many such p (apply the prime-factor argument to 4 times a proposed complete product minus 1). Let G₀(k) be the constant-gap integer threshold of the previous fractional swap report, for both the distinct-assignment lower and upper inequalities on the means. Specifically let T(n)=n(n+1)/2, s_r=rk−r(r+1)/2 and R_r=r(r+1)(3k−2r−1)/6. Then

    G₀(k) = ceil(max{3(k+1)/8, max_{1≤r<k} T(s_r)/R_r})
          = k−(2/√3)√k+O(1).

For the lower tail, the r shortest rank blocks have total multiplicity s_r and sum G R_r. On each constant block subtracting T from its linear partial sums gives a concave function, so checking block endpoints suffices. Apply the same argument to D+1 minus each mean for the upper tail. The expansion and its uniform remainder appear in Codex_Swap_Fractional_v1.md.

Let r_i be the least nonnegative residue of i² modulo p, periodically in i. Put

    G = max{G₀(k), p−⌊√(3p)⌋+2},
    x_i(s) = iG+r_(i+s)−r_s,     i=0,…,p,     s uniform mod p.

Every sample starts at zero and ends at D=pG. To prove strict ordering, let u be the least residue of 2j+1 mod p. If r_(j+1)−r_j is negative, it equals u−p and hence r_j+u≥p. For odd u, r_j is at most (u−1)²/4. For even u, r_j is at most ((u−1)²+p)/4, an integer because p≡3 mod4. Both candidates are nonnegative representatives of j². Thus a negative jump requires (u+1)²≥3p. This proves all gaps strictly positive with the chosen G.

For fixed rank h=1,…,p−1, the span x_(i+h)−x_i minus hG reduces modulo p to 2h(i+s)+h². Multiplication by 2h is invertible and there are at most p starting indices. The p-rank span is unique. Thus **every sample has strict distinctness within every rank**. Averaging the two periodic residue terms gives E[x_i]=iG and hence E[d_ij]=(j−i)G. The definition of G₀ guarantees **every global distinct-assignment lower and upper subset inequality on those means**, including the diameter cap.

Eventually G=G₀, since 2/√3<√3. Hence D=k²−(2/√3)k^(3/2)+O(k), which permits k−√D=(1/√3)D^(1/4)+O(1). This refutes any prize upper estimate in the relaxed model combining all the above conditions. Pair differences of *different* ranks can collide within each phase. A condition controlling those collisions in the same sample could exclude this model. No theorem about all joint relaxations or actual prize counterexample follows. Prior method credit: the quadratic residues in the marks are the classical Erdős–Turán construction idea. This adaptation changes the spacing, uses a periodic phase and deliberately allows inter-rank collisions. No novelty claim.

## Direct calibration

**COMPUTATION.** Codex_flux_flat_rank_joint_v1.py and .out check all phases at the eight displayed orders through k=252 with integer arithmetic. At k=252 they give G=234, D=58,734 and 4,119–4,334 excess repeated-distance entries across ranks per phase. These data are supplementary to the proof.

**PROOF, individual pair of actual rulers.** At k=5,D=12 the gap vectors (1,2,4,5) and (5,4,2,1) are both Sidon. Their equal-weight mixture has every mean gap equal to 3 and all mean spans equal to those of the deterministic repeated-gap configuration. The script Codex_flux_rank_spread_v1.py checks the witness.

**PROOF, all interval Sidon rulers.** For any affine slope β put e_i=a_i−iβ. At rank h the k−h distinct integer spans have sum of squared deviations from hβ at least n(n²−1)/12, n=k−h (sorted distinct integers have pairwise separations at least their index differences). Summing and using Σ_(i<j)(e_j−e_i)²=kΣ_i(e_i−mean e)² gives Σ_i(e_i−mean e)²≥(k−1)(k−2)(k+1)/48. The combined obstruction satisfies this inequality in every phase. Codex_flux_rank_spread_v1.py checks the rational least-squares version on the standard controls.

**Next falsification target.** A candidate bridge must exclude the periodic phase ensemble with a measurable constraint involving different ranks in the same sample. Checking only uniform flat means, each individual rank, or the total centroid flux is insufficient in the stated domains.
