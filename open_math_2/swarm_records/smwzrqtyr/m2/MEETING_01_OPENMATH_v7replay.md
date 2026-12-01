# MEETING-01 / Open Math member m2: independent LEAD_v7 replay

## Results

- **Diameter (PROOF):** $D_{\rm V7}(6,\ldots,10)=(17,24,33,43,54)$.
  Against the mean model the lift moves the floor **only at $k=8$**, from
  $32$ to $33$.
- **Calibration (PROOF):** at $(9,48)$ both MEAN and V7 have
  $\max E[L]=83/2=41.5$. My independent full lifted HiGHS LP returned
  $41.49999999999915$; an exact feasible law and the independently derived
  22-span bound establish the rational value.
- **Fixed kill condition:** clause 1 (adds nothing) does **not** fire;
  clause 2 (deficit still tracks $k^{1.6}$) **does fire as a finite-table trend
  judgment**. Hence the fixed OR condition fires on these data. The best
  short-window log-log slope is actually $1.71748$, not $1.6$; no asymptotic
  exponent is inferred.

No $h(N)$, prize, or novelty claim is made. The reused exact witnesses are
explicitly credited below; the independent contributions here are the sparse
LP implementation and runs, exhaustive mean scans, generalized span-selection
search, exact cross-audits, scaling analysis, and mechanism derivation.

## 0. Implementation, equivalence, and proof convention

Runs used Python 3.12.14, numpy 2.5.3, scipy 1.18.1/HiGHS, and sympy 1.14.0
([environment](out/environment.txt)). The independent sparse implementation is
[v7_lp.py](v7_lp.py). Variables have lexicographic span/triple ordering, and
$z$ is kept only for $d,e\ge1$, $d+e\le D$, $d\ne e$. The last condition is
(V3), while the support cap follows from (V2).

Although (M4) is omitted from the reduced V7 matrix, this is exactly equivalent
(**PROOF**): (V2) gives

$$
\sum_f f\,y_{ij,f}=\sum_{d,e}(d+e)z_{d,e}
 =\sum_d d\,y_{im,d}+\sum_e e\,y_{mj,e},
$$

where the last equality uses both rows of (V1). In particular V7 $\subset$ MEAN,
so $D_{\rm V7}(k)\ge D_{\rm mean}(k)$ once the mean minimum is certified.

`PROOF` below means a displayed exact argument or a Python-`Fraction`
certificate checked in this directory. `COMPUTATION` means float LP/MILP
search evidence. `CITED` marks external premises, not rederived results. A
feasible float point is never used as the final certificate.

For the Farkas convention, the primal is $x\ge0$, $A_{eq}x=b_{eq}$,
$A_{ub}x\le b_{ub}$. A certificate has free equality multipliers, nonnegative
capacity multipliers, $A^T\lambda\ge0$ componentwise, and
$b^T\lambda=-1$. Any primal point would imply
$0\le\lambda^TAx\le\lambda^Tb=-1$, a contradiction.

## 1. Mean calibration and diameter decisions

### 1.1 Required calibration and extension

The independent MEAN LP is feasible at each published value and infeasible at
its immediate predecessor:

| $k$ | published $D_{\rm mean}$ | LP at value | LP at $D-1$ |
|---:|---:|---|---|
| 8 | 32 | feasible | infeasible |
| 9 | 43 | feasible | infeasible |
| 10 | 54 | feasible | infeasible |
| 11 | 67 | feasible | infeasible |
| 12 | 82 | feasible | infeasible |

Raw statuses and residuals are in [calibration_mean.log](out/calibration_mean.log)
and [calibration_mean_below.log](out/calibration_mean_below.log). This is
**COMPUTATION** reproducing the calibration; the exact minima at $k=8,\ldots,12$
remain **CITED** certified mean minima from the lead's team.

The extension is:

| $k$ | $D_{\rm mean}$ | status and scope |
|---:|---:|---|
| 6 | 17 | **PROOF**; exact feasible atom and exact rays at $D=15,16$ |
| 7 | 24 | **PROOF**; exact feasible atom and exact rays at $D=21,22,23$ |
| 8--12 | 32, 43, 54, 67, 82 | **CITED** minima, with the float calibration above |
| 13 | 98 | **COMPUTATION**; exhaustive float scan from the counting floor |
| 14 | 116 | **COMPUTATION**; exhaustive float scan from the counting floor |
| 15 | 136 | **COMPUTATION**; exhaustive float scan from the counting floor |
| 16 | 157 | **COMPUTATION**; exhaustive float scan from the counting floor |

Summing (M1) over spans and using (M2) proves $D\ge\binom k2$. For $k=6,7$, the
listed exact Farkas cells plus this counting floor exclude every smaller $D$.
For $k=13,\ldots,16$, [mean_sweep.py](mean_sweep.py) tested **every** integer
$D$ from $\binom k2$ through the first feasible value; the raw 21, 26, 32, and
38 decisions respectively are in [mean_exhaustive_13_16.json](out/mean_exhaustive_13_16.json).
No exact duals were generated for those four extensions.

### 1.2 Diameter table

True Golomb values are **CITED** from OEIS
[A003022](https://oeis.org/A003022), not re-proved.

| $k$ | $D_{\rm mean}$ | $D_{\rm V7}$ | $D_{\rm true}$ | V7 movement |
|---:|---:|---:|---:|---:|
| 6 | 17 | **17** | 17 | 0 |
| 7 | 24 | **24** | 25 | 0 |
| 8 | 32 | **33** | 34 | **+1** |
| 9 | 43 | **43** | 44 | 0 |
| 10 | 54 | **54** | 55 | 0 |

The decisions within the stated windows are:

- $k=6$: the exact $(6,17)$ law meets the exact mean floor.
- $k=7$: the exact $(7,24)$ law meets the exact mean floor, so $D=25$ is not
  needed.
- $k=8$: the exact V7 Farkas ray excludes $D=32$; the exact $(8,33)$ law gives
  feasibility, so $D=34$ is not needed.
- $k=9,10$: exact laws at $D=43,54$ respectively meet the cited mean floors.

The exact upper witnesses are AP-free common-atom laws constructed by **Open
Math member m1, direction d2** (independent weights, not Codex atoms):

| cell | atoms | exact total mass | maximum distance-slot load | m2 verification |
|---|---:|---:|---:|---|
| (6,17) | 1 | 1 | 1 | PASS |
| (7,24) | 14 | 1 | 1 | PASS |
| (8,33) | 19 | 1 | 1 | PASS |
| (9,43) | 26 | 1 | 1 | PASS |
| (10,54) | 33 | 1 | 1 | PASS |
| (9,48), calibration | 25 | 1 | 1 | PASS; $E[L]=83/2$ |

[verify_witnesses.py](verify_witnesses.py) independently rebuilt every dense
(M1)--(M3), (V1)--(V3) row in `Fraction` arithmetic. It checked that every atom
is ordered, has endpoints $0,D$, and contains no three-term progression; all
weights are positive and sum to one; all capacity loads are at most one; and
all marginal, parent-additivity, and diagonal rows hold exactly. Outputs are in
[exact_witness_audit.jsonl](out/exact_witness_audit.jsonl).

The exact lower-ray cross-checks, constructed by **Open Math member m4,
direction d1**, were also checked against this member's own matrices:

| infeasible cell | model | dual nonzeros | $A^T\lambda$ checks | result |
|---|---|---:|---:|---|
| (6,15), (6,16) | MEAN | 40, 30 | 225, 240 columns | PASS |
| (7,21), (7,22), (7,23) | MEAN | 53, 46, 37 | 441, 462, 483 columns | PASS |
| (8,32) | V7 | 4,566 | all 27,776 columns | PASS |

Every column minimum is exactly zero (hence nonnegative), every capacity
multiplier is nonnegative, and $b^T\lambda=-1$. See
[verify_farkas.py](verify_farkas.py) and [farkas_audit.jsonl](out/farkas_audit.jsonl).
Thus the whole displayed V7 table is **PROOF**, while the certificate provenance
is not misrepresented as m2 construction.

## 2. Calibration at $(9,48)$

The objective in $y$ was coded as

$$
E[L]=2E[g_1]+E[g_2]+E[g_7]+2E[g_8]
$$

using adjacent span expectations. Independent full LP runs returned:

| model | solver value of $\max E[L]$ | raw run |
|---|---:|---|
| MEAN | 41.499999999999986 | [mean_9_48_L.log](out/mean_9_48_L.log) |
| V7 | 41.49999999999915 | [v7_9_48_L.log](out/v7_9_48_L.log) |

These are **COMPUTATION** search values; the exact 25-atom V7 law above attains
$83/2$ (**PROOF**).

### 2.1 Independent 22-span upper derivation

Use zero-based gaps $g_0,\ldots,g_7$ and spans. Select every span of ranks
1, 2, and 3, i.e. $(i,i+1)$ for $0\le i\le7$, $(i,i+2)$ for $0\le i\le6$, and
$(i,i+3)$ for $0\le i\le5$. These are $8+7+6=21$ spans; add the one further span
$(2,6)$. The first 21 have crossing vector $(3,5,6,6,6,6,5,3)$, and $(2,6)$
crosses gaps $2,3,4,5$. Hence the 22-span set $S$ has crossing vector

$$
c(S)=(3,5,7,7,7,7,5,3)
 =7\mathbf1-2(2,1,0,0,0,0,1,2).
$$

Therefore

$$
Q:=\sum_{I\in S}E[\operatorname{len}_I]=7D-2E[L].
$$

Each selected span contributes one unit of probability by (M1). If
$q_d=\sum_{I\in S}y[I,d]$, then $\sum_dq_d=22$ and $0\le q_d\le1$ by (M2).
Consequently $\sum_ddq_d$ is minimized by filling the 22 cheapest distance
slots:

$$
Q=\sum_ddq_d\ge1+2+\cdots+22=253.
$$

At $D=48$, $336-2E[L]\ge253$, so $E[L]\le83/2$. This argument already applies
to MEAN and therefore to V7. With the exact attaining V7 law,

$$
\boxed{\max_{\rm MEAN}E[L]=\max_{\rm V7}E[L]=83/2}\qquad\text{(PROOF)}.
$$

[calibration_bound.py](calibration_bound.py) checks this selection and every
integer in the calculation.

### 2.2 General other-span and dual test

The search was not restricted to rank-1/2/3 variations. Let an $N$-span set have
an identity $\sum_{I\in S}E[\operatorname{len}_I]=aD-bE[L]$, where
$b>0$; at fixed $D$ this also covers the requested additive constant. Its
crossing vector must have the exact integer form

$$
c=(c_0,c_1,a,a,a,a,c_1,c_0),\qquad c_0+a=2c_1,\qquad b=(a-c_0)/2.
$$

The same slot argument gives, at $D=48$,

$$
E[L]\le \frac{96a-N(N+1)}{2b}.
$$

It is strictly below $83/2$ exactly when the integer improvement margin

$$
2N(N+1)-\bigl(109a+83c_0\bigr)>0.
$$

For every $N=1,\ldots,36$, the code solved a 36-variable binary MILP minimizing
$109a+83c_0$ subject to these exact crossing identities. All runs were optimal
or proved the identity infeasible; **no positive margin occurred**
(**COMPUTATION**). Near the optimum, the best bounds were:

| $N$ | best bound from a crossing identity |
|---:|---:|
| 21 | 57 |
| 22 | **83/2** |
| 23 | 54 |
| 24 | 42 |
| 25 | 107/2 |
| 26 | 43 |
| 27 | 50 |

Every cardinality, optimizing selection, raw margin, and bound is in
[calibration_bound.json](out/calibration_bound.json). Independently of the MILP
search, there is a proof that no valid selection argument or direct LP dual can
go below $83/2$: that would contradict the exact feasible V7 point attaining
$83/2$. Hence the proposed stronger calibration separation is **refuted**.

## 3. Deficit tables, fits, and the verbatim kill condition

Deficit means $k^2-D_{\rm bound}$. All values and fits below were generated by
[deficit_fit.py](deficit_fit.py); complete machine-readable output is in
[deficit_fit.json](out/deficit_fit.json).

### 3.1 Raw table

| $k$ | MEAN $D$ | deficit | def./$k^{1.5}$ | def./$k^{1.6}$ | V7 $D$ | deficit | def./$k^{1.5}$ | def./$k^{1.6}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 17 | 19 | 1.292786 | 1.080716 | 17 | 19 | 1.292786 | 1.080716 |
| 7 | 24 | 25 | 1.349873 | 1.111177 | 24 | 25 | 1.349873 | 1.111177 |
| 8 | 32 | 32 | 1.414214 | 1.148698 | 33 | 31 | 1.370019 | 1.112802 |
| 9 | 43 | 38 | 1.407407 | 1.129784 | 43 | 38 | 1.407407 | 1.129784 |
| 10 | 54 | 46 | 1.454648 | 1.155468 | 54 | 46 | 1.454648 | 1.155468 |
| 11 | 67 | 54 | 1.480147 | 1.164570 | — | — | — | — |
| 12 | 82 | 62 | 1.491488 | 1.163327 | — | — | — | — |
| 13 | 98 | 71 | 1.514758 | 1.172058 | — | — | — | — |
| 14 | 116 | 80 | 1.527207 | 1.172965 | — | — | — | — |
| 15 | 136 | 89 | 1.531980 | 1.168541 | — | — | — | — |
| 16 | 157 | 99 | 1.546875 | 1.172312 | — | — | — | — |

The source scopes are exactly those in section 1: MEAN 6--10 and V7 6--10 have
exact/cited floors; MEAN 11--12 is cited calibration; MEAN 13--16 is exhaustive
float-search **COMPUTATION**.

Ordinary least squares on $\log(deficit)=A+p\log k$ gives:

| fit | points | scale $e^A$ | exponent $p$ | nominal SE | nominal 95% interval | $R^2$ |
|---|---:|---:|---:|---:|---|---:|
| V7, 6--10 | 5 | 0.87711670 | **1.71748005** | 0.01789883 | [1.66051797, 1.77444213] | 0.99967428 |
| MEAN, 6--10 | 5 | 0.87702462 | **1.72060827** | 0.03389172 | [1.61274969, 1.82846686] | 0.99883738 |
| MEAN, 6--16 | 11 | 0.96306430 | **1.67490452** | 0.01161001 | [1.64864085, 1.70116818] | 0.99956775 |

These are **COMPUTATION** fits to deterministic rounded integer thresholds, not
stochastic observations. The nominal intervals are printed but are not
asymptotic uncertainty guarantees. V7 leave-one-out exponents range from
$1.700763$ to $1.725470$. Five points through $k=10$ cannot robustly identify
an asymptotic power or make a model-selection claim about 1.5 versus 1.6; in
particular the point estimate itself is above both. On raw finite-window ratio
flatness, $k^{1.6}$ is the better normalization, but its ratio is still not
exactly constant.

### 3.2 Apply LEAD_v7 verbatim

> “it adds nothing over the mean model, or its deficit still tracks k^1.6”

- **Clause 1, “it adds nothing over the mean model”: DOES NOT FIRE.** The exact
  diameter result moves $32\to33$ at $k=8$. The four unchanged diameter cells
  and unchanged endpoint calibration do not turn that into “nothing.”
- **Clause 2, “or its deficit still tracks k^1.6”: FIRES ON THE COMPUTED
  FINITE TABLE.** V7 deficit/$k^{1.6}$ stays between $1.08071605$ and
  $1.15546776$, with no systematic departure from the MEAN trend. The
  corresponding $k^{1.5}$ range is wider, $1.29278625$ to $1.45464772$.
  This is deliberately a ratio-trend statement, not a claim that the fitted
  exponent is exactly 1.6 (it is 1.71748005) or an asymptotic conclusion.

Therefore the fixed **OR condition fires via clause 2**, on the computed
finite-window evidence. The condition has not been revised.

## 4. Mechanism of the $k=8$ floor movement

The exact $(8,32)$ MEAN point in
[mean_8_32_local.json](witnesses/mean_8_32_local.json) was constructed by m1
and independently checked by [mechanism_8_32.py](mechanism_8_32.py): every
(M1)--(M4) row holds in `Fraction` arithmetic.

On the zero-based triangle $(0,2,4)$ (one-based $(1,3,5)$), this point has

$$
y_{02}(6)=1,\qquad y_{24}(13)=1,
$$

while

$$
y_{04}(17)=1/3,\qquad y_{04}(20)=2/3.
$$

MEAN additivity sees only the mean:
$17(1/3)+20(2/3)=19=6+13$. But in V7, the two deterministic (V1) marginals
force all joint mass into $z[0,2,4,6,13]$, with mass one. Hence the (V2) row at
$f=19$ forces $y_{04}(19)=1$, contradicting the exact parent distribution.
Since $6\ne13$, this obstruction persists with the diagonal allowed: **(V2)'s
full additive parent law, not merely (V3), blocks this mean point**
(**PROOF**, witness-specific).

This example is not a claim that every possible MEAN optimum has the same local
pattern. Global nonextendability at $(8,32)$ is independently proved by the
full exact V7 Farkas ray above. The machine-readable mechanism audit is
[mechanism_8_32.json](out/mechanism_8_32.json).

## 5. Reproduction, limitations, and certificate index

Main commands, from this directory:

```bash
python3 verify_witnesses.py
python3 verify_farkas.py
python3 calibration_bound.py
python3 mechanism_8_32.py
python3 deficit_fit.py
```

The model CLI is illustrated by:

```bash
python3 v7_lp.py --model mean --k 9 --D 48 --objective L
python3 v7_lp.py --model v7 --k 9 --D 48 --objective L --method highs-ds --time-limit 600
```

All authored scripts begin with `# SCRIPT: NAME`:

- `v7_lp.py` (mean/V7 sparse models), `mean_sweep.py` (exhaustive extension);
- `calibration_bound.py` (exact bound and general binary selection search);
- `deficit_fit.py` (raw tables, ratios, OLS and leave-one-out fits);
- `mechanism_8_32.py` (exact mean rows and local obstruction);
- `verify_witnesses.py`, `verify_farkas.py` (independent exact audits).

The [witness directory](witnesses/PROVENANCE.md) contains every JSON used,
checksums are in [witness_sha256.txt](out/witness_sha256.txt), and provenance is
explicit. **Codex credit:** the coordinator-confirmed certificates under
`results/meeting01/drive/codex_v7_replay/` are cited context only; no Codex atom
or weight is used here. **Other cross-check credit:** AP-atom and exact mean
point construction is m1/d2; Farkas-ray construction is m4/d1.

Some exploratory zero-objective, default-HiGHS runs at $(8,33)$, $(9,43)$,
$(9,44)$, and $(10,54)$ reached their 600-second limits without a decision;
they are retained in [v7_windows.log](out/v7_windows.log) and are not treated
as infeasibility. A global no-(V3) diagnostic at $(8,32)$ returned unrecognized
HiGHS status 15 twice and is likewise not used as evidence. Final feasibility
and infeasibility claims rest on the exact certificates, while the successful
m2 V7 calibration LP and mean sweeps are separately reported computations.

**References (CITED):** the lead's `LEAD_v7` text at
`results/meeting01/drive/LEAD_v7.md`; the cited coordinator-verified Codex
certificates; OEIS A003022 for $D_{\rm true}$; and the lead team's certified
MEAN minima $32,43,54,67,82$ for $k=8,\ldots,12$.
