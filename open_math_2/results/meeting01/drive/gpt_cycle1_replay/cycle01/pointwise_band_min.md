# First feasible integral diameter under bounded rank conflicts and samplewise subset tails

An object consists of increasing integer marks 0=a₀<⋯<aₖ₋₁=D. Two distinct endpoint pairs with index gaps r,s must have distinct lengths whenever |r−s|≤b. Let x be the list of all binom(k,2) lengths with multiplicities retained. For x and for D+1−x the sum of the q smallest entries must be at least T(q)=q(q+1)/2, for every q. These conditions are imposed on the individual sample. Collisions between distant ranks can occur.

## Exhaustive procedure

The within-rank condition on adjacent marks implies D≥T(k−1). For a further lower bound take every pair whose rank is at most t. There are M=t k−T(t) pairs, with total length at least T(M) by the sample's lower tail. The load at any cut is at most C=Σᵣ≤ₜ min(r,k−r), so their total length is at most CD. Start at the maximum of T(k−1) and the rounded-up T(M)/C, over t=1,…,k−1. Every smaller diameter is thereby excluded analytically.

At each subsequent diameter the search fixes 0 and D and appends all candidate marks in increasing order. It retains all prefix pairs and all pairs from assigned marks to D, and tracks their individual rank and length. A candidate is pruned on a prohibited rank-band collision, a subset-tail violation on already assigned pairs, or insufficient residual length for the remaining distinct adjacent gaps. Pruning a partial subset-tail violation is valid because each partial subset is itself a subset of the final list. For reflection symmetry retain the orientation with the first adjacent gap at most the last adjacent gap. Rejected diameters have complete DFS traversal; a single passing object ends the search at the first feasible diameter.

Reproduction: build pointwise_band_min.cpp with g++ -std=c++17 -O3. Supply the two integer arguments k,b. The per-diameter logs pointwise_min_k_b.out include node counts and the first successful marks. Independently, pointwise_band_crosscheck.cpp implements a direct anchored recursion using a different representation, without partial tail tests, without reserving D, and without reflection pruning. It takes arguments k,b,Dmin,Dmax. The independent Python verifier pointwise_band_check.py checks each recorded witness using sorted rank lists per distance and all sorted lower and upper tails. No floating arithmetic is used.

## Results

| k | b=1 | b=2 |
|---|---:|---:|
| 8 | 34 | 34 |
| 9 | 44 | 44 |
| 10 | 55 | 55 |
| 11 | 70 | 72 |
| 12 | 85 | 85 |

The b=1 witness at 11 is 0,1,3,15,20,28,38,44,59,66,70. Its 55 positive spans include 51 distinct values. The b=2 witness at 11 is 0,1,4,13,28,33,47,54,64,70,72 and has all 55 distinct. Thus an additional rank constraint raises the minimum diameter when the subset-tail inequalities are already imposed on every individual integral sample, with a finite two-site gap here.

The independent recursion reproduced every diameter classification in the two bands at k=8 through 11. At k=12 the negative decisions use the primary exhaustive solver; both positive witnesses passed the independent direct checker.
