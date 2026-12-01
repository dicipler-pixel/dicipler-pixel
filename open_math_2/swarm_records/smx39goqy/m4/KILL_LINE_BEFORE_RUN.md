# Kill line, written before any pool run

The ladder reading fails if on two independent pools (i) every T in {1,2,3,6,34,35} deletes no atom all-ones does not, and (ii) the optimal price vector's per-step T_n are not constant. If it fails, say so and give the residuals.

## Declared experiment scope, also before the run

Use F_{1/2}(k,D) = {(e,h,d): 1<=i<j<=k, 1<=h<=D, 1<=d<=floor(D/2)}. The ratio is rho=1/2, fixed for Pool A (k=7,D=24) and Pool B (k=8,D=33). An atom is linearly deleted iff some d<=floor(D/2) has N_d>=2: positivity of any row requires gap_e(A)=h, and such an e,h exists for every atom. Mixed-slack rules use only rows in this same F. Thus every Q>0 has a constituent R>0 already in F and cannot enlarge the linear deletion set. Positive prices are costs and cannot change the support-based deletion set.

No h(N) assertion is made or implied. Pool counts and A003022 checks are calibration only.

## Pre-registered repair after the degenerate rho=1/2 pilot

COMPUTATION (pilot): rho=1/2 gave linear residual 0 on A (33,649/33,649 deleted), B (906,192/906,192 deleted), and residual 8 on the (6,17) calibration. It therefore cannot perform a nontrivial residual ladder comparison.

REPAIR: before any rho=1/4 pool evaluation, the substantive rerun is fixed to F_{1/4}(k,D) = {(e,h,d): all index pairs e, 1<=h<=D, 1<=d<=floor(D/4)}. Thus M=6 on A and M=8 on B. Keep all other definitions and the kill line unchanged. The pilot is retained, not hidden. Same-family mixed terms still cannot enlarge the linear residual, by the posted support lemma. No claim is transferred to any other row family or to an auxiliary-row extension.

## Second repair, before auxiliary-rung price injection: declare the actual cover universe

HOSTILE REVIEW (m5, board f9): with both Q rows restricted to the linear F, every Q-positive atom is already linearly deleted. Therefore the mixed-only set-cover LP on a nonempty F-linear residual is infeasible. The F_{1/4} same-family table is retained only as a diagnostic of this defect, not as the intended nontrivial certificate.

REPAIR: for the constructive auxiliary-rung experiment use linear F_{1/3}(k,D)={R_(e,h,d): all e,h, d<=floor(D/3)}, but a SEPARATE declared full mixed-rung candidate family G(k,D)={Q_(e,h,d,d'): all e,h, 1<=d<d'<=D}. This is not claiming that G is contained in F. The linear baselines are 60/33,649 (A) and 98/906,192 (B), already independently obtained by m2's C++ engine. The price injector will use m2's rung/residual CSVs as input but independently recompute every Q value and coverage set with exact integers before accepting it. Valid-for-this-cover means Q>=0 on every live residual atom; this pool condition is additional to, and does not replace, universal Q<=0 on genuine Sidon rulers.

Each candidate cost is c_(e,h,d,d')=p_d*p_d'. Greedy chooses minimum exact Fraction (cost/new_coverage), ties by input rung_id, and stops only when no positive-valid rung covers an uncovered atom. All reported deletions are union coverage, never a signed aggregate. The same Ts and kill line apply. The T=1 additive shift remains only a declared positivity convention, not a recurrence-preserving normalization.
