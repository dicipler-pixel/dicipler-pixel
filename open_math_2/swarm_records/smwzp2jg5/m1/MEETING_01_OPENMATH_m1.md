# MEETING 01, ROUND 1 — m1 metric and universal-floor audit

**Direction d4.** Independently audit the binary incidence commutator, the weighted `M2+M3` expression, and the meaning of the prescribed excess. This note does not duplicate the d1–d3 family fits. It supplies a proof, exact counterexamples, and independent measurements of the named controls.

The companion connection-energy paper is **Beasley, v15, Zenodo record 23787997, the owner's prior work**. Nothing here is a novelty claim, an `h(N)` claim, or a prize claim.

## Fixed kill condition and scope

The fixed condition is recorded unchanged: if `X` grows more slowly than `k^(3/2)` on **every** family, close the door; one clean `k^(3/2)` or larger law for `max_w X`, or at a natural width scaling, keeps it open. This audit does not revise that condition or issue the cross-family verdict, which needs the d1–d3 fits.

It does change the mathematical interpretation forced by the data: **the displayed weighted lower bound is not a universal lower bound for binary `Q`, so the prescribed `X` is not an excess above forced non-normality.** It remains a well-defined signed arithmetic contrast. Negative responses have no real logarithm and must not be omitted or replaced by absolute values in the prescribed log-log fit.

## PROOF — the exact commutator/floor identity

Let `B=(b_ij)` be any real strictly upper-triangular `k by k` matrix, with zero-based indices, and put

`C=BB^T-B^T B`,  `Q=||C||_F^2`,  `Lambda=diag(i-(k-1)/2)`.

Both `BB^T` and `B^TB` have trace `sum_{i<j} b_ij^2`, so `trace C=0`. Moreover,

`C_ii = sum_{j>i} b_ij^2 - sum_{j<i} b_ji^2`.

Rearranging by edges gives the exact centered-index identity

`trace(C Lambda) = -sum_{i<j}(j-i)b_ij^2 =:-S_B`.

Cauchy–Schwarz on the diagonal of `C`, followed by `sum_i C_ii^2 <= Q`, yields

`S_B^2 <= (sum_i Lambda_i^2)(sum_i C_ii^2) <= k(k^2-1)/12 * Q`.

Thus the valid general theorem is

**`Q >= 12 [sum_{i<j}(j-i)b_ij^2]^2 / [k(k^2-1)]`.**

The squared matrix entries in `S_B` must be the same entries used in `Q`. This is the entire issue.

### Binary incidence: the corrected floor

For the binary matrix in the meeting specification, `b_ij^2=b_ij`. Define the unweighted close-pair and close-triple counts

`N2(w)=#{i<j:a_j-a_i<w}`,

`N3(w)=#{i<ell<j:a_j-a_i<w}`.

Every such outer pair automatically makes all intermediate triples close, so

`T(w):=sum_{i<j}(j-i)B_ij = N2(w)+N3(w)`.

Therefore the theorem that actually applies to the bit-set `Q` is

**`Q(w) >= 12 T(w)^2/[k(k^2-1)]`,**

and `Q-12T^2/[k(k^2-1)]` is a genuine nonnegative location-aware excess.

### The weighted `M2+M3` identity is not the binary `T`

Put `q_ij=max(w-(a_j-a_i),0)`. With the natural weighted definitions

`M2(w)=sum_{i<j}q_ij`,  `M3(w)=sum_{i<ell<j}q_ij`,

one does obtain `S(w):=M2(w)+M3(w)=sum_{i<j}(j-i)q_ij`. But `q_ij` is **not** `B_ij^2` for the binary incidence matrix: on an edge, `B_ij^2=1`, whereas `q_ij=w-(a_j-a_i)`.

To retain weighted `S`, the theorem instead requires a new matrix `B~` with `B~_ij^2=q_ij` and a new commutator norm `Q~`. Mixing that weighted numerator with binary `Q` has no justification in the Cauchy–Schwarz step. Also, `Q~` need not be an integer, so it is not the specified exact bit-set measurement.

### Large-width pathology of the signed contrast

For fixed marks and all `w>D`, binary `B`, hence `Q`, is constant, while

`S(w)=w*sum_{i<j}(j-i)-sum_{i<j}(j-i)(a_j-a_i)`
` = w*k(k^2-1)/6 + constant`.

Consequently the displayed subtraction is asymptotic to `-k(k^2-1)w^2/3`, and `X(w)->-infinity`. The meeting only takes the maximum through `D+1`, but this makes especially clear why `X` cannot be called a universally nonnegative non-normality excess.

## COMPUTATION — implementation and checks

`metric_floor_audit.py` uses only Python exact integers and `fractions.Fraction`. It independently computes `Q` by explicit matrix products and by the specified bit-set identity, asserts equality at every width, verifies all Sidon positive differences and diameters, checks the centered trace identity, and writes all profiles to `metric_floor_audit.json`.

Run log: `verification.log`. Command: `python3 metric_floor_audit.py` (exit status 0).

The strict convention is `d<w`, as specified. For integer-width samples, `D/2` is implemented as `floor(D/2)`; `floor(k^(3/2))` is computed exactly as `isqrt(k^3)`, followed by integer floor for its half.

### Mandatory width-5 reproduction, including the corrected comparison

Both classic rulers are exactly Sidon, diameter 17, and have the same positive-difference multiset.

| ruler | `Q(5)` | weighted `S` | claimed floor | prescribed `X` | binary `T` | corrected floor | corrected excess |
|---|---:|---:|---:|---:|---:|---:|---:|
| `(0,1,4,10,12,17)` | 14 | 11 | `242/35` | `248/35` | 5 | `10/7` | `88/7` |
| `(0,1,8,11,13,17)` | 4 | 10 | `40/7` | `-12/7` | 4 | `32/35` | `108/35` |

The mandatory `Q=14` versus `Q=4` values reproduce exactly. But `40/7>4`, so the second ruler is an elementary refutation of the claimed universal floor. Both corrected binary floors hold.

### Exact falsification and corrected-theorem sweeps

| exact sweep | profiles/matrices checked | claimed weighted-floor failures | corrected floor failures |
|---|---:|---:|---:|
| all 4-mark Sidon rulers `(0,a,b,D)`, `3<=D<=12`, all `w=1..D+1` | 114 rulers / 1,292 profiles | 856 | 0 |
| arbitrary integer strictly upper-triangular matrices, `k=2..4`, entries in `{0,1,2}` | 759 matrices | not applicable | 0 |

The latter sweep also certifies the centered trace identity using `sum(j-i)b_ij^2`, not just binary weights. The two implementations of `Q` agreed in every profile in the JSON output.

## COMPUTATION — raw named-control summary

All five literal sets below were independently verified as normalized Sidon rulers, with all `k(k-1)/2` positive differences distinct. Full `w=1..D+1` profiles are in the JSON, including exact numerator/denominator forms of every floor and `X`.

The prose calls the last set a “diameter-205 transport,” but the literal supplied set ends at 312 and verifies with diameter **312**. This audit measures exactly that literal set, as also independently observed in d2. No unstated transport or rescaling is invented.

| literal ruler | `k` | actual `D` | `max_w X` | argmax `w` | `X(floor(D/2))` | `X(floor(k^(3/2)))` | `X(floor(floor(k^(3/2))/2))` |
|---|---:|---:|---:|---:|---:|---:|---:|
| classic A | 6 | 17 | `248/35` | 5 | `-1548/35` (w=8) | `-36542/35` (w=14) | `-802/35` (w=7) |
| classic B | 6 | 17 | `122/35` | 3 | `-1758/35` (w=8) | `-36542/35` (w=14) | `-592/35` (w=7) |
| hard A `(0,2,7,18,22,31)` | 6 | 31 | `108/35` | 5 | `-7562/35` (w=15) | `-1084/7` (w=14) | `-12/7` (w=7) |
| hard B `(0,2,15,20,24,31)` | 6 | 31 | `108/35` | 5 | `-7772/35` (w=15) | `-1126/7` (w=14) | `-12/7` (w=7) |
| listed 16-mark witness | 16 | **312** | `764/85` | 11 | `-17427298/17` (w=156) | `-6969409/340` (w=64) | `-40614/85` (w=32) |

The two hard controls also have identical positive-difference multisets. Their maxima agree here, but their full `Q` profiles need not and do not agree.

At `w=1`, both terms vanish, so `max_w X>=0` even though individual widths can be negative. Thus a log fit of `max_w X` remains syntactically possible where the maximum is positive; a log fit of negative `X` at a natural width is not defined. Reporting normalized `X/k^(3/2)` remains possible as a signed trend, but it is not a normalized excess above a proven generic floor.

## Per-family interpretation supplied to the coordinator

- Define and report `X` exactly as fixed, but label it **signed weighted-floor contrast**, not a universally forced excess.
- Do not discard negative width responses or fit `log(abs(X))` under the name `log(X)`. That would change the measurement and the fixed kill condition.
- The corrected binary response `E=Q-12(N2+N3)^2/[k(k^2-1)]` is available for a mathematically valid secondary analysis; it is not a silent replacement for `X` in the Round-1 fits.
- Family growth verdicts must come from the raw d1–d3 tables. This proof alone neither fires nor blocks the fixed growth-based kill condition; it invalidates the stronger interpretive claim attached to `X`.

## Files

- `metric_floor_audit.py` — complete reproducible script, first line `# SCRIPT: metric_floor_audit.py`.
- `metric_floor_audit.json` — exact full profiles, verification flags, trace checks, theorem sweep, and falsification sweep.
- `verification.log` — stdout of the successful exact run.
- `MEETING_01_OPENMATH_m1.md` — this proof/computation report.
