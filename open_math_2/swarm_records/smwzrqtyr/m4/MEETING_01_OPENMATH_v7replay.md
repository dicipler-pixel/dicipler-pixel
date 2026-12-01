# MEETING-01 / Open Math member m4: independent LEAD_v7 replay

## Bottom line

- **Diameter table (PROOF, with the cited certified mean floors as premises):**
  \(D_{\rm V7}(6,\ldots,10)=(17,24,33,43,54)\). The lift moves the floor **only at
  \(k=8\)**, from \(32\) to \(33\). At \(k=6,7,9,10\) it equals the mean floor.
- **Calibration (PROOF):** both MEAN and V7 at \((9,48)\) have maximum
  \(E[L]=83/2=41.5\). The lower bound is a new full rational V7 point; the upper
  bound is the independently rederived 22-span argument below.
- **Literal kill condition:** “it adds nothing over the mean model, or its deficit
  still tracks k^1.6.” The first clause does **not** fire, because of the exact
  one-mark gain at \(k=8\). The second **does fire on the computed finite table**:
  V7 deficit/\(k^{1.6}\) changes only from 1.0807 to 1.1555. Hence the fixed OR
  condition fires on this evidence. This is a finite-window trend judgment, not an
  asymptotic exponent claim.

No \(h(N)\), prize, or novelty claim is made. Codex's atom laws were read as
cross-checks, but **no Codex atom or weight was used to construct this replay's
certificates**. The witnesses here are full \((y,z)\) points independently
obtained from the LP and exactified.

## 0. Implementation and proof convention

Environment run in the VM: Python 3.12.14, numpy 2.5.3, scipy 1.18.1 (HiGHS),
sympy 1.14.0. The sparse constructors are in
[openmath_v7_lp.py](openmath_v7_lp.py).

For V7 the code keeps only \(d,e\ge1\), \(d+e\le D\), \(d\ne e\). The last
restriction is exactly (V3); the support cap is exactly the content of (V2) when
there is no \(y[(i,j),f]\) for \(f>D\). Also (M4) is redundant once (V1,V2) hold:
\[
\sum_f f\,y_{ij,f}=\sum_{d,e}(d+e)z_{d,e}
 =\sum_d d\,y_{im,d}+\sum_e e\,y_{mj,e}.
\]
Thus checking the reduced rows checks the original V7 system (**PROOF** of
equivalence by the displayed algebra).

A Farkas JSON stacks all original equality rows followed by the (M2) rows. If
\(x\ge0\), \(A_{eq}x=b_{eq}\), \(A_{ub}x\le b_{ub}\), its multipliers
\(\lambda\) are free on equalities and nonnegative on capacities, and satisfy
\(A^T\lambda\ge0\), \(b^T\lambda=-1\). A putative feasible \(x\) would imply
\(0\le\lambda^TAx\le\lambda^Tb=-1\). This is the exact contradiction checked by
[verify_all.py](verify_all.py) using only standard-library `Fraction`.

The exact feasible points were manufactured by selecting the support and active
slot rows of a HiGHS point and performing rational RREF with python-flint in
[exactify_flint.py](exactify_flint.py). Float arithmetic was used only to select
that linear face. The **certificate itself is the subsequent exact verification**
of every original row, all capacities, and all bounds. The generator dependency
is not needed for verification.

`PROOF` below means a short self-contained argument and/or one of these exact
rational certificates. `COMPUTATION` means float LP/MILP evidence within its
stated scope. `CITED` means taken as an external premise, not rederived.

## 1. Mean calibration and diameter decisions

### 1.1 Required calibration

[mean_boundary_check.py](mean_boundary_check.py) and
[mean_boundary_check.json](mean_boundary_check.json) reproduce
\[
D_{mean}(8,9,10,11,12)=(32,43,54,67,82).
\]
At each stated floor the LP is feasible; at its immediate predecessor it is
infeasible. The entire run took 4.55 seconds after scaling each (M4) row by
\(1/D\), which does not change the row. This is **COMPUTATION**; the exact status
of these five reference minima remains **CITED** from the lead's certified mean
minima.

The same implementation gives:
- \(D_{mean}(6)=17,D_{mean}(7)=24\) (**PROOF**): full feasible V7 points below
  give feasible mean points; exact mean Farkas rays exclude \(D=15,16\) and
  \(D=21,22,23\), respectively. Summing (M1) over spans and (M2) over distances
  gives \(D\ge\binom k2\), covering all smaller \(D\).
- \(D_{mean}(13,14,15,16)=(98,116,136,157)\) (**COMPUTATION**, not exact dual
  certificates): first feasible cells in the sequential searches, with boundary
  decisions independently repeated in `mean_boundary_check.json`.

### 1.2 Diameter table

| \(k\) | \(D_{mean}\) | \(D_{V7}\) | \(D_{true}\) (CITED) | V7 floor movement |
|---:|---:|---:|---:|---:|
| 6 | 17 | **17** | 17 | 0 |
| 7 | 24 | **24** | 25 | 0 |
| 8 | 32 | **33** | 34 | **+1** |
| 9 | 43 | **43** | 44 | 0 |
| 10 | 54 | **54** | 55 | 0 |

The true Golomb values \(17,25,34,44,55\) are **CITED** from OEIS
[A003022](https://oeis.org/A003022), as requested; they were not re-proved.
The exact V7 lower-bound logic is \(D_{V7}\ge D_{mean}\), since V7 is a subset of
MEAN. At \(k=8\), \(D=32\) is additionally excluded by my exact V7 Farkas ray.
Every displayed V7 value has an exact feasible point:

| cell | exact witness | nonzeros | original rows exactly checked |
|---|---|---:|---:|
| (6,17) | [v7_exact_6_17.json](v7_exact_6_17.json) | 423 | 1,053 |
| (7,24) | [v7_exact_7_24.json](v7_exact_7_24.json) | 844 | 2,566 |
| (8,33) | [v7_exact_8_33.json](v7_exact_8_33.json) | 1,148 | 5,606 |
| (9,43) | [v7_exact_9_43.json](v7_exact_9_43.json) | 1,922 | 10,916 |
| (10,54) | [v7_exact_10_54.json](v7_exact_10_54.json) | 2,050 | 19,540 |

The crucial exact infeasibility is
[v7_farkas_8_32.json](v7_farkas_8_32.json): 4,566 nonzero rational duals, 5,437
rows, and all 27,776 combined column coefficients checked nonnegative. Its maker
is [v7_farkas.py](v7_farkas.py). The new mean-floor rays are
`mean_farkas_6_15.json`, `mean_farkas_6_16.json`,
`mean_farkas_7_21.json`, `mean_farkas_7_22.json`, and
`mean_farkas_7_23.json`, made independently by
[mean_farkas.py](mean_farkas.py).

For the requested float decision audit,
[diameter_decisions.json](diameter_decisions.json) records HiGHS-IPM feasible at
(6,17),(7,24),(8,33),(9,43),(10,54), and infeasible at (8,32), the latter in
1.18 seconds. The table's **PROOF** label rests on the Fraction certificates,
not these solver statuses. All 13 final certificates passed
[verification_summary.out](verification_summary.out).

## 2. Calibration at (9,48)

HiGHS-IPM returned 41.500000000000014 for MEAN and 41.499999999982585 for V7
([calibration_float.json](calibration_float.json), **COMPUTATION**). The exact
point [v7_exact_9_48_L.json](v7_exact_9_48_L.json) has 3,329 nonzeros, satisfies
all 12,181 reduced original V7 rows, and has \(E[L]=83/2\) exactly.

### 2.1 Independent 22-span upper derivation

Write a span \((i,j)\) as the sum of consecutive gaps
\(g_i+\cdots+g_{j-1}\), with one-based indices. Select all spans of index ranks
1, 2, and 3 (\(8+7+6=21\) spans), and add \((3,7)\). For ranks 1--3 alone the
gap crossing counts are \((3,5,6,6,6,6,5,3)\); the added span crosses gaps
3,4,5,6. Hence the selected 22 spans have crossing vector
\[
c=(3,5,7,7,7,7,5,3)=7\mathbf1-2(2,1,0,0,0,0,1,2).
\]
Consequently their total expected length is
\[
Q=7D-2E[L].
\]
Across these spans there are 22 units of probability mass. For each integer
length \(d\), (M2) gives at most one unit occupying slot \(d\). Therefore
\(Q\ge1+2+\cdots+22=253\). At \(D=48\),
\(336-2E[L]\ge253\), so **\(E[L]\le83/2\)**. This upper argument already applies
to MEAN, hence also to its subset V7. The exact V7 point attains it and is also a
mean-feasible point. Thus
\[
\boxed{\max_{\rm MEAN}E[L]=\max_{\rm V7}E[L]=83/2}
\]
at (9,48) (**PROOF**).

### 2.2 Other span selections and duals

For a set \(S\) of \(N\) distinct spans, write its crossing vector as
\(c+t\mathbf1\). On \(\sum g_r=48\) this says
\(Q=48(7+t)-2E[L]\), i.e. it allows the requested constant \(48t\). The same
slot argument gives
\[
E[L]\le \frac{48(7+t)-N(N+1)/2}{2}.
\]
[span_selection_bound.py](span_selection_bound.py) solves one 37-variable binary
MILP per \(N=1,\ldots,36\), minimizing \(t\) and retaining a witness. This covers
every span subset: \(t\ge-3\) by nonnegativity of the crossing vector and
\(t\le30\) by its total, so the computational bounds \([-10,40]\) add no
restriction. No case is below \(83/2\) (**COMPUTATION**;
[span_selection_bound.json](span_selection_bound.json) has every cardinality,
selection, and raw status). The neighborhood of the optimum is:

| \(N\) | minimum feasible \(t\) | best resulting bound |
|---:|---:|---:|
| 19 | -1 | 49 |
| 20 | 0 | 63 |
| 21 | 0 | 105/2 |
| 22 | 0 | **83/2** |
| 23 | 1 | 54 |
| 24 | 1 | 42 |

There is also a simple **PROOF** that no valid selection or direct LP dual can go
strictly below \(83/2\): it would contradict the exact feasible point attaining
\(83/2\). Thus the requested stronger calibration separation is **refuted**;
V7 leaves the calibration optimum exactly equal to MEAN.

## 3. Deficit tables, fits, and the fixed kill condition

Deficit is \(k^2-D_{bound}\). Ordinary least squares was applied to
\(\log(deficit)=a+p\log k\). Everything below is from
[deficit_fit.py](deficit_fit.py); machine-readable raw rows and residuals are in
[deficit_fit.json](deficit_fit.json), and the full printout is
[deficit_fit.out](deficit_fit.out).

### 3.1 Raw table (no fit substituted for data)

| k | Dmean | mean def. | def./k^1.5 | def./k^1.6 | DV7 | V7 def. | def./k^1.5 | def./k^1.6 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6  | 17  | 19 | 1.29278625 | 1.08071605 | 17 | 19 | 1.29278625 | 1.08071605 |
| 7  | 24  | 25 | 1.34987312 | 1.11117675 | 24 | 25 | 1.34987312 | 1.11117675 |
| 8  | 32  | 32 | 1.41421356 | 1.14869835 | 33 | 31 | 1.37001939 | 1.11280153 |
| 9  | 43  | 38 | 1.40740741 | 1.12978442 | 43 | 38 | 1.40740741 | 1.12978442 |
| 10 | 54  | 46 | 1.45464772 | 1.15546776 | 54 | 46 | 1.45464772 | 1.15546776 |
| 11 | 67  | 54 | 1.48014660 | 1.16456964 | — | — | — | — |
| 12 | 82  | 62 | 1.49148820 | 1.16332670 | — | — | — | — |
| 13 | 98  | 71 | 1.51475823 | 1.17205768 | — | — | — | — |
| 14 | 116 | 80 | 1.52720710 | 1.17296521 | — | — | — | — |
| 15 | 136 | 89 | 1.53198008 | 1.16854110 | — | — | — | — |
| 16 | 157 | 99 | 1.54687500 | 1.17231203 | — | — | — | — |

The source scopes are exactly those in section 1: mean 6--10 has exact/cited
floors, mean 11--12 is cited calibration data, and mean 13--16 is float-search
**COMPUTATION**. V7 values are exact-certificate results.

| fit | points | scale \(e^a\) | exponent | OLS SE | naive 95% interval | \(R^2\) |
|---|---:|---:|---:|---:|---:|---:|
| V7, 6--10 | 5 | 0.87711670 | **1.71748005** | 0.01789883 | [1.66051797, 1.77444213] | 0.99967428 |
| MEAN, 6--10 | 5 | 0.87702462 | **1.72060827** | 0.03389172 | [1.61274969, 1.82846686] | 0.99883738 |
| MEAN, 6--16 | 11 | 0.96306430 | **1.67490452** | 0.01161001 | [1.64864085, 1.70116818] | 0.99956775 |

These are **COMPUTATION** fits to deterministic, rounded integer thresholds, not
samples from a stochastic model. In particular, the naive interval is displayed
but is not an asymptotic uncertainty guarantee. Five values at \(k\le10\) cannot
robustly separate 1.5 from 1.6 by themselves; nested-window point estimates and
small-\(k\) transients matter. On raw ratio flatness, \(k^{1.6}\) is merely the
better finite-window normalization: V7's ratio rises about 6.9%, versus about
12.5% for \(k^{1.5}\). No extrapolated exponent is asserted (**GUESS** would be
the appropriate label for such an extrapolation, and none is used below).

### 3.2 Apply LEAD_v7 verbatim, without revising it

> “it adds nothing over the mean model, or its deficit still tracks k^1.6”

- **Clause 1, “adds nothing”: DOES NOT FIRE.** There is an exact diameter gain
  \(32\to33\) at \(k=8\). It is true that the other four diameter cells and the
  (9,48) endpoint calibration show no gain, but that is not “nothing” over the
  whole computed test.
- **Clause 2, “deficit still tracks k^1.6”: FIRES ON THE COMPUTED NUMBERS.**
  V7 deficit/\(k^{1.6}\) stays in the narrow finite-window range
  1.08071605--1.15546776, closely following the mean model's 1.08071605--
  1.15546776 over the same six--ten range. This is a descriptive trend decision,
  not the claim that the fitted exponent is exactly 1.6 (the point fit is 1.7175)
  or that an asymptotic power has been identified.

Therefore the fixed **OR condition fires via clause 2, not clause 1**, on the
computed finite-window evidence. No asymptotic kill conclusion is claimed.

## 4. Mechanism of the k=8 floor movement in the diameter front at D=32

The exact mean point [mean_exact_8_32.json](mean_exact_8_32.json) has all 117 mean
rows verified. [mechanism_k8.py](mechanism_k8.py) tests each of its 56 triangles:

| local test | failed triangles | interpretation |
|---|---:|---|
| pair-marginal, off-diagonal transportation, no (V2) | 0/56 | (V3) alone does not block this mean point |
| (V1)+(V2), diagonal **allowed** | 51/56 | the full parent law is already obstructive |
| full (V1)+(V2)+(V3) | 51/56 | no additional failing triangle at this point |

These counts are **COMPUTATION**. One small exact example makes the mechanism
transparent. At one-based triangle \((1,3,7)\), the exact mean witness gives
\[
y_{13}(8)=17/45,\qquad y_{37}(23)=2/3,\quad y_{37}(28)=1/3,
\qquad y_{17}(31)=1.
\]
(Mean additivity is consistent: the two expected parts are \(19/3\) and
\(74/3\), summing to 31.) But (V2) with parent deterministic at 31 forces the
only possible mass in right column 23 to be \(z(8,23)\). Then (V1)'s right
marginal forces \(z(8,23)=2/3\), whereas its left marginal at length 8 has only
mass \(17/45<2/3\). This is impossible **even with diagonal \(z\)** (**PROOF**
for this particular mean point). The blocker exposed by the diameter movement
is therefore (V2)'s full additive parent distribution, not merely (V3)'s
progression-free diagonal ban. This witness-specific mechanism does not assert
that every mean point fails this same way; global non-extendability at (8,32) is
separately proved by the full V7 Farkas certificate.

## 5. Reproduction and certificate index

Authoritative final scripts (all begin with `# SCRIPT: NAME`):

- models/searches: `openmath_v7_lp.py`, `mean_boundary_check.py`,
  `diameter_decisions.py`, `run_calibration.py`;
- exact manufacture: `exactify_flint.py`, `exactify_mean_point.py`,
  `mean_farkas.py`, `v7_farkas.py`;
- exact independent verification: `certificate_tools.py`, `verify_all.py`;
- calibration/mechanism/fits: `span_selection_bound.py`, `mechanism_k8.py`,
  `deficit_fit.py`.

The essential final run is:

```bash
python3 verify_all.py
python3 mean_boundary_check.py
python3 diameter_decisions.py
python3 run_calibration.py
python3 span_selection_bound.py
python3 mechanism_k8.py
python3 deficit_fit.py
```

The final verifier needs only the Python standard library and the included JSON;
it rechecks seven feasible certificates and six Farkas certificates. Recreating
points with `exactify_flint.py` additionally needs python-flint, which was kept
in `.scratch/pydeps`; float searches need numpy/scipy. Exploratory solver files
and saved `.npz` points are retained for provenance, but none is a substitute
for the exact JSON verification.

**References (CITED):** LEAD_v7 text by the lead
(`results/meeting01/drive/LEAD_v7.md`); Codex's independently coordinator-checked
certificates in `results/meeting01/drive/codex_v7_replay/` (cross-check/credit
only, no atoms reused here); OEIS A003022 for true Golomb values; the lead team's
certified mean minima 32/43/54/67/82 at \(k=8,\ldots,12\).
