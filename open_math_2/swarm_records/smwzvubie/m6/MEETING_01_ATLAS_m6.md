# MEETING 01 — ATLAS / One Tree Every Shape, m6

## Outcome

**The owner's kit runs, but its native commutative endpoint and its three-distinct-arm ball endpoint are not complete Sidon solvers.** This is proved by explicit rulers, not inferred from an analogy. At the current order, sorting the labelled steps of the verified 14-mark optimum at $D=127$ gives a non-Sidon ruler with exactly the same native flat endpoint. Independently, the held-out $(14,126)$ U-atom certificate was recomputed exactly and agrees with the verified state.

This is a **scoped no-go for endpoint-only readings**, not a refutation of the full path, shape, or matrix/tree quadratic-form machinery. The supplied kit has no ruler/slot-budget input contract, so I did not invent an unexamined matrix encoding or claim a diameter bound. There is no $h(N)$ or prize claim here.

The source kit and checkers are the owner's prior work: *One Tree, Every Shape v2* (23 Nov 2026), `WHAT-BENDS-01/01b`, `SHAPE-AUDIT-01`, `CHECK-16MATRIX-01`, and `CHECK-512MATRIX-01`. I copied them unchanged into `kit/` and `owner_check16.py`, `owner_check512.py`; only the explicitly labelled thin adapter in `otes_frontier_probe.py` is new test harness code.

## 1. Native end-to-end run ledger

| Native item | Command/result | Grade and exact scope |
|---|---|---|
| Page rebuild | `python3 build_v2.py ... rebuilt_run.html` succeeded. Rebuilt and supplied v2 SHA-256 both `26b29068280a8836eb70cb4bcfff454436308f397ce179078b0de894151a6f54`. | **COMPUTATION:** byte identity for these supplied files. |
| Recompute page data | `data.py` completed; `data.json` is byte-identical to supplied data. Both SHA-256 `961055289ac00430c037575e9fa2e5be05b04d781975910568a962ce69c485bb`. It found 239,099 qualifying twin pairs below 50,000,000. | **COMPUTATION:** this sieve/data set only; not a proof of the conjectural prime models displayed by the page. |
| `CHECK-16MATRIX-01` | Flat maxima $3/2,7/4,15/8$ at $\mu=2,3,4$; exhaustive star maximum $5/3$ with 12 maximizers; hyperbolic value 1.662399 at leg 40. | **COMPUTATION:** exactly the matrix/character/tree tests in the source. |
| `CHECK-512MATRIX-01` | Rank counts $1,49,294,168$; 0 closed-form mismatches on 69 subsets times two kernels; no negative Q in its specified adversarial and random trees. | **COMPUTATION:** finite tested trees, **not** a universal tree-bound proof and not a ruler test. |
| `SHAPE-AUDIT-01` | All native kill checks passed. A5 floating values were $1.3\mathrm e{-13},1.4\mathrm e{-12},2.7\mathrm e{-13}$ versus recorded $2.3\mathrm e{-13},9.7\mathrm e{-12},5.3\mathrm e{-13}$. | **COMPUTATION:** numerical thresholds on the fixed samples. The small A5 differences are recorded, not hidden as exact identities. |
| `WHAT-BENDS-01/01b` | Both completed and are byte-for-byte equal to their recorded `.out` files. Whole-step runs: outside at 600/2400 pairs, inside at 9600; arm-only runs: inside throughout. | **COMPUTATION:** exact replay of these scripts and seeds, not an asymptotic statement. |
| Browser render | **Not run:** `node` is unavailable in this VM, hence Playwright cannot be invoked. | Unverified item; the HTML build itself was checked as above. |

Raw logs: [owner_check16.out](owner_check16.out), [owner_check512.out](owner_check512.out), [native_shape_audit.out](native_shape_audit.out), [native_what_bends.out](native_what_bends.out), [native_what_bends_b1b.out](native_what_bends_b1b.out), and [native_data/data_run.out](native_data/data_run.out). The runnable byte-identity/path audit is [replay_hashes.py](replay_hashes.py) with [replay_hashes.out](replay_hashes.out).

## 2. Interface audit: what “run it as a ruler solver” can mean

The supplied native APIs take three different kinds of data:

- `chainSteps()` in `page/v2_eyes.js` takes twin-prime chain values and constructs `(arm, log-ratio)` steps;
- `SHAPE-AUDIT-01` takes points in polygons/polyhedra and their face books;
- `check16.py` and `check512.py` take matrices over $\mathbb F_2$, subsets of them, and weighted tree metrics.

None of the supplied functions accepts an anchored integer mark set $A$, its distance counts $N_d$, the U statistic, or a Rule-R slot system. Therefore a literal U/Rule-R solver invocation is undefined without a new encoding. The tests below use only the native chain formulas and say precisely which readings they exclude; they do not silently identify matrix rank with ruler-span rank.

## 3. PROOF: minimal shared-step Sidon/non-Sidon counterexample

Take identical positive step sizes $1,2,3$, with distinct arms $0,1,2$ attached to those step identities. Two orders give

$$A_{\rm bad}=(0,1,3,6),\qquad A_{\rm good}=(0,1,4,6).$$

The first is non-Sidon because distance 3 occurs both as the last elementary gap and as $1+2$. The second has distance multiset exactly $\{1,2,3,4,5,6\}$, hence is Sidon. The orders are $(1,2,3)$ and $(1,3,2)$, a whole-step permutation with arms kept attached.

**Flat reader.** Its endpoint is the sum of radii by arm, so it is exactly invariant under whole-step permutation. Here both endpoints are $(1,2,3)$, with norm $\sqrt{14}$. Thus no threshold on this vector or its norm can separate the two rulers.

**Ball end scalar.** Write $B_a(r)$ for the native boost acting on coordinates $(0,a+1)$. For three steps with pairwise distinct arms, the final time component is

$$e_0^{T}B_{a_1}(r_1)B_{a_2}(r_2)B_{a_3}(r_3)e_0
=\cosh r_1\cosh r_2\cosh r_3. \tag{1}$$

Indeed, reading the product from the right, each new arm has zero spatial component before its first boost; that boost therefore multiplies the time component by $\cosh r_i$ and receives no sine contribution. Transposition handles the page's opposite matrix-product convention. Since $\operatorname{arcosh}$ is strictly increasing on $[1,\infty)$, the native end distance is also permutation-invariant. `three_arm_symbolic.py` checks (1) symbolically for all six orders and both native code conventions; every difference is zero.

For radii $(1,2,3)$ both native runs print end distance `4.7611860698297823`. Their full final states do differ in spatial coordinates. **Consequently this proof kills the end scalar, not the full path or state.**

**Minimality.** Distance 6 is least possible for such a mixed permutation class. Elementary gaps of a Sidon ruler are pairwise distinct, so four or more gaps require diameter at least $1+2+3+4=10$. Through diameter 6 only one to three gaps need checking. Exhaustive code checked all 107 labelled ordered gap sequences in that range and found the unique unordered mixed class $\{1,2,3\}$ at $D=6$. This minimality is **PROOF by the elementary bound plus exhaustive finite computation**.

## 4. Current-frontier test: the 14-mark optimum loses Sidon status under sorting, not its flat endpoint

The verified optimal ruler in `b_census/14_127.txt` is

$$A=(0,4,6,20,35,52,59,77,78,86,89,99,122,127),$$

with gaps

$$(4,2,14,15,17,7,18,1,8,3,10,23,5).$$

Attach arms cyclically by original step index (any other arm assignment works equally for the equality below), then sort the whole `(radius, arm)` steps. The resulting gap order and ruler are

$$(1,2,3,4,5,7,8,10,14,15,17,18,23),$$

$$A_{\rm sorted}=(0,1,3,6,10,15,22,30,40,54,69,86,104,127).$$

The original is Sidon; the sorted ruler has 16 repeated distance values in the raw table and is non-Sidon. Nevertheless both native flat vectors are exactly $(45,30,52)$ and both norms are `75.026661927610775`. The particular vector depends on the illustrative arm assignment, but its equality under permutation does not: it holds for every assignment because each is an armwise sum of the same labelled radii.

**Grade: PROOF for this flat-reader no-go at $k=14,D=127$; COMPUTATION for the exact ruler checks.** This does **not** assert the same failure for the ball scalar on this 13-step assignment, for full trajectories, or for matrix/tree Q.

## 5. Independent exact replay of the held-out U atom

For

$$A_{126}=(0,1,3,22,29,37,65,76,81,85,95,108,120,126),$$

`otes_frontier_probe.py` recomputes all spans from the coordinates using integers only:

| Quantity | Recomputed value |
|---|---:|
| number of marks / spans / distinct lengths | 14 / 91 / 84 |
| $U=\sum_{d=1}^{125}(X(d)+X(126-d))(N_d-1)$ | 0 |
| $N_{27},N_{63}$ | 1, 1 |
| endpoint distances with $N_d\ne1$ | none |
| equal-span pairs with rank separation at most 1 | none |
| minimum slack of lower / complement pointwise tails | 0 / 0 (nonnegative everywhere) |

All seven collision rows have interior spans and rank separation exactly two:

| length | first span indices | second span indices | ranks | separation |
|---:|---:|---:|---:|---:|
| 19 | (2,3) | (7,10) | 1,3 | 2 |
| 28 | (1,4) | (5,6) | 3,1 | 2 |
| 36 | (1,5) | (4,6) | 4,2 | 2 |
| 39 | (5,7) | (8,12) | 2,4 | 2 |
| 43 | (3,6) | (6,11) | 3,5 | 2 |
| 44 | (5,8) | (7,12) | 3,5 | 2 |
| 73 | (2,7) | (3,10) | 5,7 | 2 |

**Grade: exact integer COMPUTATION on this single atom.** It is a target sanity check, not a new exclusion at $D=126$ and not evidence about all near-extremal laws.

## 6. Decision and live boundary

- **PROOF:** whole-step-permutation invariance makes the native flat endpoint unable to decide Sidon status; the three-distinct-arm native ball end scalar has the same obstruction. The explicit pairs settle these scoped claims.
- **COMPUTATION:** all available native numerical scripts ran; the page and data rebuild exactly; the actual $D=127$ flat-reader pair and $D=126$ U certificate were checked. Browser rendering remains unrun because `node` is absent.
- **GUESS:** none used for a conclusion.

The live question is therefore narrower and better posed: if the full trajectory or `check512` Q is to attack U, supply a **canonical, independently auditable encoding** from anchored integer configurations to labels/weighted trees and pre-register a kill condition on this exact atom. Without that encoding, calling those routines “the U solver” would be forcing the kit. No new uniform diameter inequality or asymptotic exponent emerged.

Artifacts: [otes_frontier_probe.py](otes_frontier_probe.py), [otes_frontier_probe.out](otes_frontier_probe.out), [three_arm_symbolic.py](three_arm_symbolic.py), [three_arm_symbolic.out](three_arm_symbolic.out).
