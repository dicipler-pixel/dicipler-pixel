# Preregistration — signed C matrix (m2)

Written after reading the definition of the existing Q replay, but before computing any sign statistic or diameter association.

## Objects and exact conventions

For sorted marks `a`, the primary window is the exact real `w=k^(3/2)`: `B[i,j]=1` iff `i<j` and `(a[j]-a[i])^2 < k^3`. No floating threshold is used. `C=BB^T-B^T B`; all entries are integers. For `i<j`, write `u=C[i,j]` and record `(npos,nneg,nzero)`, `nz=npos+nneg`, and `imbalance=abs(npos-nneg)`. Also record `Q`, `Qdiag`, `Qoff`, `m=sum(B)`, and `T=sum((j-i)*B[i,j])`.

The complete sign pattern is canonicalized under reflection: compare `sign(C)` with `sign(-P C P)`, where `P` reverses mark order, and take the lexicographically smaller row-major integer tuple. This gives exactly the same code to a ruler and its reflection. Scalar signed summaries are secondary; the complete pattern is primary.

## Populations

1. All 66,457 reflection-representative six-mark Sidon rulers, recovered from the saved census marks and independently checked. Primary width is the exact real `6^(3/2)`, not the legacy strict integer `d<14` convention.
2. The existing independent Q-replay sample: two seeds, 1,500 rulers per seed for every `k=8,...,20` (39,000 total). Analyze each seed-by-k cell separately; no pooling across k. These data were generated for Q before this sign analysis and their mark tuples are preserved.
3. All 61 named rulers in `RULERS_01.txt`: descriptive exact sign/Q table only, not a correlation population.

Genuine Sidon rulers have every used span multiplicity one, so `R_d-1` and `C_2` vanish. The zero/one support of `R_d` still records the distance set and is not exhausted by the preregistered baselines; incremental claims here are specifically relative to `m`, `Q`, and `T`.

## Primary null and statistic

For each population cell and each baseline `b` in `(m,)`, `(m,Q)`, `(m,Q,T)`, test exchangeability of the complete canonical sign pattern with `D` within exact baseline strata. The primary baseline is `(m,Q)`; the others are sensitivity analyses.

For stratum `b`, pattern `p`, size `n_bp`, and diameter sum `S_bp`, define the exact within-baseline explained sum of squares

`A = sum_{b,p} S_bp^2/n_bp - sum_b S_b^2/n_b`,

and `R2 = A / (sum D^2 - sum_b S_b^2/n_b)` when the denominator is positive. Use 199 deterministic random permutations of `D` within each baseline stratum (seed 2026112802), with two-sided not applicable because the statistic is nonnegative: `p=(1+#( permutation A >= observed A ))/200`. Report the observed R2, permutation mean, and excess over that mean. Sparse-pattern inflation is judged against this permutation distribution, not against zero.

## Held-out guard against rare-pattern overfit

Within each cell use a fixed hash split and then reverse the folds (two-fold cross-fitting). Fit an exact rational mean `D` per baseline stratum. The sign model uses the mean for `(baseline,pattern)` only when that training group has at least five rows, otherwise the baseline prediction. Report exact two-fold summed squared and absolute errors for baseline and sign models, and `MSE_base-MSE_pattern`. The primary held-out baseline is `(m,Q)`; `(m,Q,T)` is a sensitivity check. No tuning of the threshold on results.

## Dwelling checks and limits

* Verify dense matrix multiplication against independent bit/neighbour calculations and the reflection law on deterministic and sampled rulers.
* Report sign counts for near-extremal named seeds without treating them as a random ensemble.
* Find within-census witnesses having the same `(m,Q,T,canonical sign pattern)` but different `D`, if they exist.
* Replay the fixed-absolute-window translation fence: moving a suitably isolated final mark leaves the entire `B`, hence the entire signed `C`, unchanged while changing `D`.
* Correlations and predictions are descriptive finite-population results. No diameter inequality, asymptotic `h(N)`, prize, priority, or causal claim follows.
