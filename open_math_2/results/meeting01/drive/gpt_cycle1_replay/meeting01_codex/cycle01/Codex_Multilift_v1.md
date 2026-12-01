# Signed diameter test for copying a spaced block from a cyclic Sidon ruler
27 November 2026. Codex flux collaborator, Cycle 01. Upper side of Erdős 30.

**Decision.** Copying a spaced block gives positive signed deficits in individual examples, including some that satisfy all bounded subset inequalities. It has not given an infinite family with a positive quarter-power coefficient. For the three parent families, the proof below limits any such success to a critical number of copies. It analytically excludes one of the three tested bands at one copy per square root of the parent cardinality.

**Preregistered tests.** Reject the proposed rank-window rule upon an unpredicted repeat, a repeated length of the wrong multiplicity, or any repeat inside the prescribed band. A finite positive signed deficit does not establish a positive asymptotic coefficient.

## All repeats and their labels

**PROOF, any cyclic Sidon seed.** Let n points be sorted in [0,v), starting at 0. Copy t≥2 of them to positions v+x, including the first one. Denote their original zero-based indices i₀=0<i₁<…<i_(t−1), terminal coordinate ℓ, final cardinality K=n+t and diameter D=v+ℓ. The exact signed deficit in diameter is

    K²−D = n²−v+2nt+t²−ℓ.

Any nonzero ordered difference modulo v fixes the ordered pair of residues. An equal positive interval length can occur twice only when both endpoints were translated by v. Hence every difference between two copied sites occurs exactly twice, and there are no other repeated positive lengths except v, which occurs t times. For two selected sites of indices i_r<i_s, their own repeated difference and the corresponding two copies of v both have rank separation (i_s−i_r)−(s−r). Consequently **all repetitions have separation >b if and only if successive selected indices differ by at least b+2**. Within each possible starting chart, the least terminal coordinate arises from taking successive jumps exactly b+2, up to ties only in the choice of starting chart. Minimize over all n circular starts. This is complete over all such selections from the supplied fixed circular seed; other affine images of a seed are outside the enumeration unless present in the input.

## Variance bound on a compressed arc

**PROOF, every cyclic Sidon seed of modulus v=n²+O(n).** Let s=b+2 with b≥1 fixed. Any selected run of t copied points contains at least m=s(t−1)+1 original marks in an integer arc of length ℓ, where length is the difference of endpoints. For W consecutive residue slots let X_x count original marks in the W slots starting at x, with μ=nW/v. Distinct nonzero modular differences give

    Σ_x (X_x−μ)² ≤ nW+W(W−1)−n²W²/v.

Indeed each ordered pair of slot offsets contributes at most once to the off-diagonal squared sum. If ℓ<W≤v and μ<m, at least W−ℓ translations contain the whole arc. Thus

    (W−ℓ)(m−μ)² ≤ nW+W(W−1)−n²W²/v.                 (1)

For t=o(√n) the positive part of K²−D is at most O(n+nt+t²)=o(n^(3/2)). For t/√n→∞ and t=o(n), a nonnegative signed gain would require ℓ≤(2+o(1))nt. Choose W≈λnt with 2<λ<s. Then (1) has left side at least a positive constant times nt³ and right side O(n²t+nt²). This contradicts t/√n→∞. For t of positive linear order, an exception to this paragraph's t=o(n) hypothesis, near-uniform distribution at macroscopic arc lengths and the term t² must be checked separately. Indeed t≤(n−1)/s+1 from rank spacing and then ℓ must be asymptotically at least snt for positive linear t, whereas 2nt+t²<(2+1/s+o(1))nt<snt. To justify macroscopic uniformity directly, put W just larger than (2+1/s)nt and strictly below both snt and v, choosing a margin depending on the limiting ratio t/n>0; (1) would have order n⁴ at left and O(n³) at right. This also contradicts nonnegative gain. Subsequences cover general t.

At the remaining scale t/√n→c>0, a nonnegative signed gain implies ℓ≤(2c+o(1))n^(3/2). Set W≈λc n^(3/2), 2<λ<s. Dividing (1) by n^(5/2) gives

    c² ≤ λ/[(λ−2)(s−λ)²].

The minimizing λ satisfies λ²−λ=s. Therefore c≤1/[√λ (λ−2)^(3/2)]. For b=1,2,3 these bounds are respectively 3.955422, 1.484781 and 0.850347. In particular b=3 with t/√n→1 cannot give positive signed gain at sufficiently large n in this construction. These are necessary conditions; existence below them remains unproved. The variance argument is the classical sliding-window pair-count idea applied to this finite circular copy construction.

## Computation

Using 153 supplied Singer, Bose and Ruzsa circle representatives through prime 251, exact shortest arcs were computed for b=1,2,3 and every valid integer 2≤t≤2√n. The raw file gives arc length, cardinality, diameter and signed gain for all 8,409 rows. At the best scaled gain and at t closest in squared value to n for each family, prime and b, 908 direct checks enumerated every pair difference, checked all predicted multiplicities and separation exclusions, and tested all lower/upper bounded-subset tails on the individual sample. At a tied shortest arc the first minimizing residue index is used. The member of a tie can affect the tail test. The scaled gain denominator is K^(3/2), and sorting the candidates for the winner uses rational squared ratios with signs retained.

At the largest Singer seed (n=252), the t=16, b=1 construction has K=268,D=71,363, signed gain +461 and scaled gain +0.105075. Its bounded subset tails fail. With b=2 and 3 at the same t the signed gains are −3,477 and −7,074. At the largest Bose and Ruzsa seeds all three bands have negative gain at t=16. The largest-prime best-t results are in the raw table. One finite positive case that passes both tails is Bose n=251, b=3, t=2, K=253,D=63,299, gain 710. Among the 908 directly checked candidates, 217 have positive gain and pass both tails. These are finite assertions; the raw data neither prove nor refute a positive critical-scale subsequence below the proved ceiling.

**Replay.** Codex_multilift_v1.py reads RULERS_01.txt and Codex_supplement_v1.txt from its parent directory, confirms modular injectivity for each seed, then emits Codex_multilift_v1.out. For inherited classical seed provenance see Martin–O’Bryant, https://doi.org/10.1016/j.jcta.2005.04.011 .

## Exhaustive affine test at prime 251 and bounded-tail certificates

**COMPUTATION, each specified source orbit.** For each of the three p=251 seeds, take every invertible residue multiplier and every circular start, at t=4,8,16,24 and b=1,2,3. This examines 61,740 multipliers for Singer, 14,400 for Bose and 25,000 for Ruzsa. A cyclic translation is absorbed by the choice of start. The precise shortest arcs occur in Codex_multilift_affine_v1.out. At b=1, t=16 all three minimum-diameter non-Sidon witnesses pass every adjacent-rank exclusion with strictly positive signed gain. At b=2 and 3, no affine representative of any of the three seeds has positive gain at t=16.

Each b=1, t=16 diameter minimizer fails a subset-tail check on its individual span lengths. Reflection gives an explicit stronger certificate: select the displayed sample and its reflection about D/2 with equal probability. All per-sample rank exclusions persist under reflection. At label (i,j) the doubled mean difference is the integer d_ij+d_(K−1−j,K−1−i). Sort those integers; verify every lower prefix against twice T(m), and upper prefixes using complements relative to 2(D+1). The three ensembles pass both full tail systems on the labelled means. They meet the team's combined mean and sample conditions at a strictly positive signed deficit.

| Parent | K | D | K²−D | Gain / K^(3/2) | Minimum doubled lower / upper slack |
|---|---:|---:|---:|---:|---:|
| Singer | 268 | 69,657 | 2,167 | 0.493920 | 11 / 0 |
| Bose | 267 | 69,210 | 2,079 | 0.476527 | 35 / 0 |
| Ruzsa | 266 | 69,867 | 889 | 0.204918 | 15 / 0 |

A separate bounded search of 6,000 positive-gain b=1, t=16 candidates per family finds samples passing *both* tails individually. Its best observed gains are 851 at Singer K=268, D=70,973; 1,144 at Bose K=267, D=70,145; and 358 at Ruzsa K=266, D=70,398. Each sample fails Sidon uniqueness precisely in the predicted farther-rank classes. The search reports its multipliers and offsets, so no random search is needed to reconstruct the witnesses.

**Replay order.** Codex_multilift_affine_v1.py computes the complete arc census for the stated families, prime, t and b. Codex_multilift_reflected_v1.py reads that output and checks reflected two-state mean certificates. Codex_multilift_tail_seek_v1.py performs the separately bounded positive-gain search without reflection. All three raw outputs are beside the scripts. These checks improve the finite combined-model evidence and leave the critical asymptotic question open.

## Uniform ceiling on the gain of this construction

**PROOF, all t and all starts or affine choices for these seeds.** For fixed b≥1, write s=b+2 and y=√[s/(s−2)]. Then

    limsup (K²−D)/K^(3/2) ≤ 2/√[b(b+2)].

If t=o(√n) or t≫√n, the earlier scale reductions suffice for a positive-limit subsequence. Pass to a further subsequence with t/√n→c∈(0,∞). If sc≤y, the gain is at most (2c+o(1))n^(3/2)≤(2y/s+o(1))n^(3/2). Otherwise choose W nearest (sc−y)n^(3/2). The lower bound on m gives m−μ≥(y+o(1))√n. If W exceeds ℓ, inequality (1) forces ℓ/n^(3/2)≥(sc−y)(1−1/y²)+o(1). The same lower bound holds if W≤ℓ. Since 1−1/y²=2/s, subtracting this arc length from the potential gain 2c leaves at most 2y/s=2/√[b(b+2)]. Finally K/n→1 on the critical subsequence. This ceiling is 2/√3, 1/√2, and 2/√15 respectively for b=1,2,3. The proof supplies no matching construction and no upper bound for actual Sidon cardinality.

**Corollary, all diverging rank windows.** If the prescribed b(K) tends to infinity, each fixed B eventually satisfies B≤b(K). The preceding proof used only a lower bound on the number of original marks in the copied arc, at least (B+2)(t−1)+1, so it applies even when the spacings exceed B+2. Take the upper limit first and then let B tend to infinity. The positive part of the signed gain is o(K^(3/2)). Thus the multiple-copy family cannot produce a genuine positive prize-scale obstruction against *any* diverging rank window, although two-copy examples at leading density still pass every prescribed sublinear window.
