# A test of the increasing-gap adversary after imposing subset inequalities pointwise

**PROOF • upper-side relaxation • the translated monotone mod-three family and its reflection.** To apply the old lower subset inequalities inside one actual configuration of marks, every group of m labelled positive spans must have sum at least m(m+1)/2. For each u>0, summing u−d over all spans d<u therefore gives at most u²/2 by completing the square. For F the sum of the indicators of length-u intervals based at each mark, this implies ∫F²≤ku+u². This step uses classical interval counting only to check a new adversarial input; it is not a proposed improvement of the smoothing coefficient.

Partition the marks into disjoint consecutive index blocks of cardinalities n_j and respective diameters d_j. Each block's count function has integral n_j u and support length d_j+u. Cauchy–Schwarz for the blocks and positivity of their cross terms give the necessary inequality

    Σ n_j²/(d_j+u) ≤ 1+k/u.

For gaps 3 floor(i/2)+1+(i mod 2)+3b, suppose 3b/k tends along a subsequence to c. If c is unbounded the diameter ratio is already unbounded. Otherwise, uniformly after division by k, the gap profile tends to c+(3/2)t at relative index t. Take u=k^(3/2) and partition [0,1] into finitely many equal index blocks. Send k to infinity first. Each summand tends to the squared block width divided by the integral of c+3t/2 there. Refining these blocks gives ∫₀¹dt/(c+3t/2)≤1. At c=0 use blocks bounded away from zero then take the lower endpoint to zero, giving a contradiction. Otherwise integration gives c≥(3/2)/(exp(3/2)−1). Hence

    liminf D/k² ≥ 3/4+(3/2)/(exp(3/2)−1) > 1.

This bound explains why the reflected monotone-gap obstruction to mean-only rows cannot also obstruct the pointwise model at signed prize scale. The statement is confined to this explicit adversary. It gives no improved lower bound on actual Sidon diameters. The script finds the exact smallest common shift for both pointwise tails by binary search: increasing every gap raises every positive span and raises every complementary span D+1−d, apart from the fixed endpoint complement. All validations use integers; ratios in its last column are for display.
