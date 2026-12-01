# Semantics audit for E-INTEGER

**Status: COMPLETE for the three formal readings below; no claim about the owner's unstated encoding.**
All constructions below are genuine finitely supported probability distributions, so their raw level-2 moment matrices are PSD without any numerical approximation. Exact checks for every `n=2,...,29` are in `semantics_check.py` and `semantics_check.out`.

Let `n=k-1`, let `g_i=X_{i,i+1}`, and identify an interval `I={i,...,j-1}` with its span `X_I=X_{ij}`. Zero mean square triangle violation gives, for every pseudo-distribution atom,
`X_I=sum_{t in I} g_t`, and `D=X_{1k}=sum_i g_i`.

## 1. The semantic issue

For a finitely supported distribution `mu=sum_s lambda_s delta_{x_s}`,
`E_mu[f]=sum_s lambda_s f(x_s)`. Consequently,

* `E[f^2]=0` does imply `f(x_s)=0` at every positive-weight atom;
* `E[f]>=0` does **not** imply `f(x_s)>=0` at every atom.

The proposed separation constraint is of the second form:
`E[(X_I-X_J)^2-1]>=0`. It allows collisions on some atoms to be compensated by large separations on others.

This is also visible in the standard localizing-matrix formulation. For moments through degree two, the moment matrix is `M_1(y)` in the usual monomial basis `{1,X}`. For a constraint `g>=0`, the localizer is `M_{1-d_g}(g y)`, `d_g=ceil(deg(g)/2)`; hence for either a linear support constraint or a quadratic separation constraint it is the scalar `E[g]>=0`. Laurent states the localizing conditions as necessary conditions for a representing measure on the original support, then explicitly calls the truncated program a weaker relaxation (Section 4.2, especially (4.3)--(4.7)). Finite PSD/localizer conditions are not, without an extra support or flatness hypothesis, the assertion that every atom lies in the original feasible set.

Sources:

* J. B. Lasserre, *Global Optimization with Polynomials and the Problem of Moments*, SIAM J. Optim. 11(3), 796--817 (2001), DOI: https://doi.org/10.1137/S1052623400366802 .
* H. D. Sherali and W. P. Adams, *A Hierarchy of Relaxations between the Continuous and Convex Hull Representations for Zero-One Programming Problems*, SIAM J. Discrete Math. 3(3), 411--430 (1990), DOI: https://doi.org/10.1137/0403036 .
* M. Laurent, *Sums of Squares, Moment Matrices and Optimization over Polynomials*, updated 2009, Sections 4.1--4.2 and 6.1: https://homepages.cwi.nl/~monique/files/moment-ima-update.pdf . Bibliographic data for the first two records were checked through Crossref; the displayed formulas were checked in Laurent's text.

## 2. Exact outcomes under the different readings

### A. Only scalar mean support is imposed

Assume `1<=E[X_I]<=D`, but not atomwise support. Then the exact optimum is

`D_bound = n`.

**Lower bound.** Mean additivity and `E[g_i]>=1` give `D=sum_i E[g_i]>=n`.

**Attainment.** Put `D=n` and take the uniform distribution on the `n` permutations of the integer gap vector `(n,0,...,0)`. These atoms intentionally do not satisfy the original atomwise support; they are witnesses only for the scalar-moment program. Every length-`r` span has mean `r`, so all mean support constraints hold. For distinct spans `I,J`, with `r=|I|`, `s=|J|` and `u=|I triangle J|`,

* if `r != s`, exchangeability gives `E[X_I-X_J]=r-s`, hence `E[(X_I-X_J)^2]>=(r-s)^2>=1`;
* if `r=s`, the second moment is `n*u>=2n>=1` (for `n>=2`).

The raw moment matrix is `sum_t (1/n) z_t z_t^T`, hence PSD. Here the atoms are integer, so this counterexample is not avoided by an integer-grid support assumption alone.

At `k=9,D=48`, permutations of `(48,0,...,0)` analogously give `E[g_i]=6` and `E[L]=36`.

### B. Atomwise support, but only averaged separation

Assume every atom satisfies `1<=X_I<=D`, but separation remains the single averaged quadratic inequality. For real-valued atoms, the argument posted by m1 gives

`D_bound = n+sqrt(n/2)`.

For completeness, the lower bound follows by summing just adjacent-gap constraints. Pointwise support gives `g_i>=1`; with `A=D-n>=0`, convexity on the simplex gives
`sum_{i<j}(g_i-g_j)^2 = n sum_i g_i^2-D^2 <= (n-1)A^2`.
Comparing its expectation with `binom(n,2)` yields `A^2>=n/2`. The uniform distribution on permutations of `(1+A,1,...,1)`, with `A=sqrt(n/2)`, attains it and satisfies every span-pair separation.

If, in addition, each atom's gaps must be integers, then `D` and `A` are integers and the exact optimum is

`D_bound_Z = n+ceil(sqrt(n/2))`.

The lower bound is the integer rounding of the same inequality; the same construction with `A=ceil(sqrt(n/2))` attains it. The unrounded excess is integral exactly when `n=2m^2`, not merely when `n` is even. In both versions the deficit is

`k^2-D_bound = k^2-k+1+O(sqrt(k)) = Theta(k^2)`.

This is an asymptotic proof, not a fitted-exponent claim.

### C. Separation and integrality are imposed atomwise

If every atom also obeys `(X_I-X_J)^2>=1` for every distinct pair of spans and has integer gaps, then every atom is already an ordinary integer Sidon ruler of diameter `D`. Conversely, a Dirac distribution at any such ruler is feasible. Mixing rulers at the same fixed `D` creates no new feasible diameter. Under this reading the supposedly relaxed diameter is exactly the original finite optimal-ruler problem; there is no new level-2 diameter bound to fit.

## 3. Calibration consequence

The counterexample does not depend on the mean-only reading. At `k=9,D=48`, use all eight permutations of the atomwise-supported integer gaps `(41,1,1,1,1,1,1,1)`, uniformly. Each atom has diameter 48, exact additive spans, and every span lies in `[1,48]`. The minimum over all $\binom{36}{2}=630$ unordered pairs of averaged squared span differences is exactly 211. Every adjacent gap has mean 6, so

`E[L] = E[2(g_1+g_8)+g_2+g_7] = 6*6 = 36`.

Thus the displayed relaxation **cannot imply `L<=32`**. This is an explicit feasible witness, not a numerical solver result. It satisfies atomwise support and averaged separation, and every additional moment inequality that is valid merely from atomwise triangle additivity and support.

A sharper exact witness uses the same atoms with weight `1597/3200` on each atom whose large gap is `g_1` or `g_8`, and weight `1/3200` on each of the other six. Scanning all 630 pairs gives minimum averaged separation exactly 1, while the gap means are `1677/80` at the two ends and `81/80` at the other six positions. Therefore `E[L]=687/8=85.875`. Conversely, atomwise support gives `L<=6+2(48-8)=86`, because the sum of the coefficients in `L` is 6, the total gap excess over 1 is 40, and the largest coefficient is 2. Hence the fixed-`D` relaxed maximization value lies in `[85.875,86]`: **neither 32 nor 36 is a valid upper bound for this encoding**. The rational check in `../m1/verify.py` was rerun successfully; its output is saved here as `m1_rerun_output.txt`.

Per the task's calibration rule, the proposed encoding/claimed level-2 computation must be corrected; this is not evidence for or against the actual Sidon-ruler `L<=32` enumeration.

## 4. What must change to encode Sidon samples

One must explicitly require the representing distribution to be supported on

`K_D = {integer additive X : 1<=X_I<=D, X_{1k}=D, (X_I-X_J)^2>=1 for all I!=J}`,

or impose an equivalent formulation that makes collision events zero-probability. Replacing the single scalar inequality by `E[(X_I-X_J)^2]>=c` cannot do this at any fixed finite `c`: a zero-collision event can still be compensated by other atoms. Higher-degree localizing matrices strengthen necessary conditions, but by themselves are not a logical atomwise-support assertion without an appropriate extraction/flatness theorem.

The standard exact-support modeling choice makes `L<=32` at `(9,48)` follow immediately from exhaustive enumeration of the genuine rulers, rather than demonstrating a four-unit improvement produced by the displayed level-2 averaged constraints.

**Ground-truth COMPUTATION (independent of the relaxation).** I reran the exhaustive increasing-mark backtracking enumerator with exact integer arithmetic. It returned exactly 80 rulers, minimum `L=14`, maximum `L=32`, with two reflection-related maximizers `(0,4,12,17,23,38,39,41,48)` and `(0,7,9,10,25,31,36,44,48)`. Output and the complete ruler list are saved as `ground_truth_enum.out` and `rulers_9_48.json`; a separate C++ implementation by m4 independently reports the same count and maximum. Thus the owner's actual-ruler count/`L<=32` calibration is verified. This does not rescue the displayed moment encoding, whose feasible weighted distribution has `E[L]=85.875`. The distinct, owner-described "equal-means relaxation" value 36 is not the optimum of the program specified here and is not certified by this audit.

## 5. Consequence for the requested decision

Under both moment-based readings A and B, `D_bound=Theta(k)` and the deficit is `Theta(k^2)`, so the stipulated fitted ranges `[1.35,1.65]` and `<=1.2` do not apply. Reading C is just the original finite optimization. None of these outcomes licenses an `h(N)` statement or any claim about the owner's connection-energy framework. The demonstrated mismatch identifies the encoding as the object that must first be repaired.
