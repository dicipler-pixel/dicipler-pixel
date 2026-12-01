# Interval Sidon: additive-energy obstruction and certificate audit

**Direction:** m7 / d11, interval prize only  
**Date of replay:** 2026-11-27  
**Scope:** This is a completed scoped research audit, not a solution of Erdős Problem 30 and not a global exclusion for any cyclic target.

## 1. Exact question and updated baseline

Let `h(N)` be the largest cardinality of a Sidon subset of `{1,...,N}`, with unordered sums including doubles, equivalently with all nonzero directed differences distinct. The prize asks whether, for every `epsilon>0`,

`h(N) = N^(1/2) + O_epsilon(N^epsilon)`.

An upper-bound argument must control `h(N)-sqrt(N)`; a lower-bound construction must control the deficiency `sqrt(N)-h(N)`. A finite cyclic construction, or a sequence at special moduli only, settles neither side by itself.

Primary source: <https://www.erdosproblems.com/30>. That page currently displays the published CHO25 coefficient `0.98183`, but this is no longer an adequate research baseline.

| Claim | Value | Status in this audit |
|---|---:|---|
| Carter--Hunter--O'Bryant, published 2025 | `0.98183 N^(1/4)` | Published previous record, arXiv:2310.20032 |
| Hou--Zhao, v3, 4 Sep 2026 | `0.94349... N^(1/4)` | Preprint, arXiv:2607.01169v3 |
| Carter--O'Bryant--Tao, 26 Oct 2026 | `0.94304 N^(1/4)` for large `k` | Preprint, arXiv:2610.36207 |
| Varlamov certificate replayed here | `gamma <= 0.942809491151629` | Exact computation below, using Hou--Zhao Theorem 2.1 |
| Vector-smoothing barrier | `gamma >= 2*sqrt(2)/3 = 0.942809041582...` | Unrefereed external theorem; not used as an input to my certificate checks |

The constants page <https://teorth.github.io/optimizationproblems/constants/5a.html> records further unrefereed work. Akwei's report also mentions certificates closer to the barrier. The barrier/pair-level discussion here was checked against `johnakwei/Science` commit `6142ad44cd053022990be0df695b1ce1f784d0b2`, `limit_vector_smoothing.pdf`, an unrefereed manuscript. I therefore do **not** claim a world record; I claim independent verification of one precisely identified certificate.

HZ26 also records the lower-side estimate `h(N) >= sqrt(N)-O(N^(21/80))`, using finite-field constructions and prime gaps. Thus both sides remain very far from the requested subpolynomial error.

## 2. Independently replayed exact smoothing certificate (COMPUTATION)

Artifact: Varlamov, commit `091844ea70a50bd042d6687ca0004ec7c9f1849f`, certificate SHA-256

`fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab`.

The certificate uses 512 centred uniform kernels, resolution `m=1024`, boundary depth `L=12`, and the exact integer definitions in `work/smoothing_certificate.json`. My checker `work/independent_smooth_check.py` does not import the upstream constructor or verifier. It reconstructs every boundary vector by pulse/prefix sums, evaluates all covering constraints with rolling integer sums, uses `Fraction` for the energy coefficients, and uses integer cross multiplication for every accepted comparison.

Result, reproduced in `work/independent_smooth_check.json`:

- **12289/12289** covering inequalities pass; there are zero failures.
- The minimum covering value is exactly 1, with equality only at shift `q=12288`.
- `a = 349525/262144`.
- `b = 1172814639933515173834491879581015223161385476153 / 1759218604441600000000000000000000000000000000000`.
- `ab = 16397121480910475645380030968422173835019330342095093 / 18446744073709551616000000000000000000000000000000000`.
- Exact comparisons give `ab > 8/9`,
  `ab <= (942809491151629/10^15)^2`, and
  `ab < (9428095/10^7)^2`.

The initial independent run took 68.19 seconds; the final replay from the preserved artifact took 62.39 seconds in this VM. The upstream verifier and its mutation audit also passed: 54 small direct-rational covering comparisons, 600 lifted endpoint covering checks, and rejection of a deliberately corrupted certificate.

`work/SmoothingArithmetic.lean` checks the three rational comparisons with `norm_num`, with no `sorry`. Lean reported all three theorem types successfully. **The Lean file does not formalize convolution, Cauchy--Schwarz, or the asymptotic theorem.** `work/SmoothingArithmetic.log` is the compiler output.

### Why the finite certificate implies an interval bound (PROOF, using the standard Hou--Zhao convolution argument)

For completeness, this is the logical bridge being used. Let `K_r` be a probability kernel supported on `{0,...,H-1}`, `u_r=1_A*K_r`, and `C_r(d)=sum_s K_r(s)K_r(s+d)`. Since `A` is Sidon and `C_r` is nonnegative, even, and of total mass 1,

`||u_r||_2^2 <= 1+(k-1)C_r(0)`.

The centred-uniform certificate and its boundary weights `Q_r` give weighted boundary norms

`sum_r lambda_r ||Q_r||_2^2 = N+bH-1`

and, for every `x` in `{0,...,N-1}`, a covering inequality

`sum_r lambda_r sum_(s=0)^(H-1) K_r(s)Q_r(x+s) >= 1`.

The left and right boundary cases are convex combinations of the checked finite covering inequalities; the right case uses kernel symmetry. Summing over `x in A`, applying weighted Cauchy--Schwarz, and averaging the kernel-energy bound yield, for admissible `H=mh`,

`k^2 <= (N+bH-1)(1+a(k-1)/H)`.  (HZ)

Choose `H` within `O(1)` of `sqrt(a/b) N^(3/4)`. The elementary difference count gives `k=O(sqrt(N))`. Substitution into (HZ) first gives `k=sqrt(N)+O(N^(1/4))`; substituting that back yields

`k^2 <= N+2*sqrt(ab) N^(3/4)+O(N^(1/2))`,

and hence

`h(N) <= sqrt(N)+sqrt(ab) N^(1/4)+O(1)`.

Therefore this replay supports

`h(N) <= sqrt(N)+0.942809491151629 N^(1/4)+O(1)`,

with the rational square-root enclosure making the numerical comparison rigorous. This changes no exponent.

## 3. Additive moments cannot supply the missing mechanism (PROOF)

For a finite Sidon set `A`, define `r_A(d)=#{(a,b) in A^2:a-b=d}` and `k=|A|`. Then

- `r_A(0)=k`;
- `r_A(d)` is either 0 or 1 for every `d != 0`;
- the total number of ordered nonzero pairs is `k(k-1)`.

Consequently, for every real `s>0`,

`sum_(d != 0) r_A(d)^s = k(k-1)`,

and the full additive energy is

`E^+(A)=sum_d r_A(d)^2 = k^2+k(k-1)=2k^2-k`.

Thus unweighted higher representation moments are identical for every `k`-mark Sidon set. They cannot distinguish controls, detect obstruction, or improve the asymptotic bound. This kills the naive `fourth-moment` version of my initial route.

### The informative exact identity

Let `Delta(A)` be the set of positive differences of `A`. For any even, nonnegative, mass-one kernel autocorrelation `C`, direct expansion gives

`||1_A*K||_2^2 = k C(0)+2 sum_(d in Delta(A)) C(d)`

and therefore the exact missing-difference identity

`||1_A*K||_2^2 = 1+(k-1)C(0) - 2 sum_(d>=1, d not in Delta(A)) C(d)`.  (MISS)

The smoothing bound simply discards the last, nonnegative term. The Cauchy--Schwarz step also discards a variance term. An improvement must retain arithmetic information about **which** differences are missing, or exploit another genuinely global constraint; changing raw moment exponents is insufficient.

This is consistent with, but weaker than, Akwei's unrefereed Theorem 7.7: that theorem says even a semidefinite pair-statistics relaxation retaining covariance has the same `sqrt(N)+(2 sqrt(2)/3)N^(1/4)+O(1)` second-order value. I did not independently formalize that external theorem, and it is not needed for (MISS).

## 4. Moment-ladder adaptation on the two controls (COMPUTATION)

`work/moment_demo.py` independently checks integer directed differences and unordered sums, evaluates representation moments, and computes exact triangular-window missing mass. The two interval cuts were posted independently by m13; my script re-verifies both sets.

| Set | Diameter | Integer directed differences | Integer sums incl. doubles | Full additive energy |
|---|---:|---:|---:|---:|
| `[0,5,15,29,55,61,63,88,99,106,127,168,180,181,184,203]` (312 cut) | 203 | 240 | 136 | 496 |
| `[0,34,56,65,84,86,100,110,113,125,133,171,203,207,208,214]` (319 cut) | 214 | 240 | 136 | 496 |

For the triangular kernel `C_H(d)=(H-|d|)/H^2` on `|d|<H`, the pair budget is `1+15/H`. At `H=16`:

- the 319 cut contains every difference `1,...,15`, so its missing mass is **0**;
- the 312 cut misses exactly difference **9**, so its missing mass is `2*C_16(9)=7/128`.

At `H=32`, the missing masses are respectively `53/512` and `29/512`; at `H=64`, `155/1024` and `45/512`. Exact coordinates and rational values are in `work/moment_demo.json`.

This is a concrete answer to the instrument question: global collision counts and all unweighted representation-power moments are the same, while a localized weight read through (MISS) exposes a different difference distribution. It is only a fixed-input diagnostic, not a ranking theorem for cyclic repairs and not an asymptotic improvement.

## 5. Claim ledger, inheritance, and next test

### Claims

1. **PROOF:** Raw nonzero representation moments are `k(k-1)` and full additive energy is `2k^2-k` for every `k`-mark Sidon set.
2. **PROOF:** (MISS) identifies exactly what nonnegative-kernel energy counting discards.
3. **COMPUTATION + standard theorem:** The identified certificate passes all 12289 exact covering checks and supports the coefficient `0.942809491151629` through (HZ).
4. **COMPUTATION:** The two displayed cuts pass independent 240-difference/136-sum checks and have the stated short-window profiles.
5. **EXTERNAL, unrefereed:** The precise vector-smoothing floor `2 sqrt(2)/3`, the pair-level relaxation theorem, and still closer certificates were not proved anew here.

### What did not work / should not be repeated

- More unweighted representation moments: they are algebraically fixed by the Sidon condition.
- Further fine optimization of this exact kernel family merely to approach `2 sqrt(2)/3`: it does not alter the `N^(1/4)` exponent and leaves almost no constant room.
- Quoting `0.98183` as the current baseline: later preprints and exact certificates supersede it.
- Inferring an interval asymptotic from isolated cyclic targets, or global target impossibility from fixed-seed repair shells.

### Smallest meaningful next test

Audit the announced **general triple-level extension** of the pair-level lower-feasible construction: either a complete proof that its second-order constant remains `2 sqrt(2)/3`, or an explicit triple-feasible sequence with a strictly smaller second-order constant together with a proof of that separation. This would decide whether triple statistics revive the moment route. A single small SDP, another raw moment, or another cyclic repair shell is not asymptotically decisive. If triple statistics are also saturated, the next attempt needs design-type/global arithmetic constraints on the entire difference set, as the cyclic near-perfect-difference-set examples suggest.

## 6. Four expedition questions, scoped to this direction

1. **What changed for the prize?** The usable upper-bound baseline moved from the stale published `0.98183` to an independently replayed `0.942809491151629`; a naive higher-moment route was killed rigorously. The prize itself remains open and the exponent remains `1/4` on the upper side.
2. **Which finite targets closed?** None by this direction. No global negative assertion is made for 308, 309, 310, 311, 314, 315, or 316.
3. **What did an instrument reveal?** The moment/weight view (MISS) showed that the 319 cut fills every lag below 16 while the 312 cut misses only lag 9, information invisible to their identical global moment counts.
4. **What remains unverified?** The full Hou--Zhao theorem is presented as an ordinary proof, not Lean. The unrefereed method barrier and pair/triple relaxation claims were not independently formalized. I did not re-render the interactive kit or replicate every Atlas eye; source archaeology is covered by other directions. The new bounds should be cited with their preprint/certificate status, not as a solution of Erdős Problem 30.

## 7. Replay

From `.ultramath/smwzciamz/m7/`:

```bash
python3 work/independent_smooth_check.py work/smoothing_certificate.json
python3 work/moment_demo.py
lean work/SmoothingArithmetic.lean
```

The primary exact outputs, source hashes, and compiler logs are beside the scripts in `work/`. The independent checker uses only the Python standard library and the preserved JSON certificate; no network access is needed for replay.
