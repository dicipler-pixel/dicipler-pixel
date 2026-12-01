# Gap-simplex and collision-cell handoff (m10 / d16)

## Outcome

This route found no new target witness. It independently certified the modulus-314 witness found by m2, and gave exact local rigidity results in two geometric representations: total-order collision chambers and bounded boxes in cyclic gap space. None of the local negative results is a nonexistence claim for a modulus.

There is no change to the asymptotic Erdős interval problem from this route.

## 1. Exact model

Put a 16-mark cyclic ruler in clockwise order and let $g_i>0$ be its gaps, so $\sum_i g_i=v$. Every directed difference is the length of one of the 240 proper oriented contiguous arcs. Conversely, all 240 such arc lengths are directed differences. Define $L_a(g)$ for each arc $a$.

If a valid control has arc order $L_{\pi_1}<\cdots<L_{\pi_{240}}$, its **order cell** at target $v$ is

$$g_i\in\mathbb Z_{>0},\qquad \sum_i g_i=v,\qquad
L_{\pi_{j+1}}(g)\ge L_{\pi_j}(g)+1\quad(1\le j<240).$$

The 239 adjacent constraints imply all other comparisons. Any solution has 240 distinct nonzero directed differences and is therefore a full cyclic Sidon witness. Conversely, a valid ruler belongs to the cell given by its own arc order. This proves model completeness for each named cell; it does not reduce global existence to finitely many known cells.

An adjacent transposition of $\pi$ crosses one collision wall. At depth two, distinct nonidentity orders consist of two disjoint transpositions or a three-cycle on three consecutive entries. Their number is

$$\left(\binom{239}{2}-238\right)+2\cdot238=28{,}679,$$

which is exactly the number of separately solved models in each depth-two census. This is the completeness argument for that enumeration.

For a **bounded gap box**, fix a source gap vector $c$, a coordinate bound $b$, and an $\ell^1$ cap $r$. The domain is

$$\max(1,c_i-b)\le g_i\le c_i+b,\qquad
\sum_i|g_i-c_i|\le r,\qquad\sum_i g_i=v.$$

For each pair of arcs, interval arithmetic computes independent coordinate-wise lower and upper ranges. If the ranges are strictly disjoint, equality is impossible in the box and no constraint is needed. Otherwise the model imposes the exact disjunction $L_a<L_b$ or $L_b<L_a$. Every valid ruler in the declared box satisfies every generated constraint, and every solver output is checked against all 240 differences and 136 sums by separate code. An `INFEASIBLE` status therefore covers the whole declared box, subject to the stated CP-SAT computation; an `UNKNOWN` status covers nothing.

These are exact integer models, not floating collision energies. Solver infeasibility is not accompanied by a DRAT proof, so the trusted computation includes OR-Tools CP-SAT 9.15.6755.

## 2. Independent 314 certification (COMPUTATION)

The set

$$A_{314}=\{0,58,62,80,81,94,106,109,147,193,242,249,269,279,303,312\}$$

was checked by `certify314.py`, a standalone implementation not importing the search or gap verifier. Row-major directed differences give 240/240 nonzero residues modulo 314. A separate forward-triangle sum loop, including doubles, gives 136/136 sums. Both assertions pass; see `certificate314.json` and `certification314.log`.

Script SHA-256: `12c1414d6a2dbd4ecb98263f83de39dff5458107ab10530eaab1f5857354676e`.

This supplies a different-member check for f50; it does not imply that 16 is the maximum $C(314)$. m2 supplied the construction. m11 also independently certified it and provided a separate Lean certificate.

My gap implementation additionally replayed 312, 319 and the posted 317 set at 240/240 directed and 136/136 unordered sums before using them as cells.

## 3. Completed computations and exact scopes

### 3.1 Fixed order cells and wall neighbours

All statuses below are `INFEASIBLE`, except the positive regression at a source modulus.

| Source cell | Target/domain | Completed result |
|---|---|---|
| 312 control | Its own cell at every original target | No solution in that cell |
| 319 control | Its own cell at every original target | No solution in that cell |
| 312 control | Its own cell for every $v=241,\ldots,340$ | Feasible only at 273 and 312 |
| 319 control | Its own cell for every $v=241,\ldots,340$ | Feasible only at 319 |
| 312 and 319 cells | All 239 one-wall neighbours at each original target | 239/239 infeasible for every source/target pair |
| Valid 317 cell | Own cell and all 239 one-wall neighbours at each original target | All infeasible |
| Valid 317 cell | All 28,679 distinct two-adjacent-swap cells at 316 | All infeasible |
| Valid 314 cell | Own cell at 308,309,310,311,315,316 | All infeasible |
| Valid 314 cell | All 239 one-wall neighbours at 315 and at 316 | All infeasible |
| Valid 314 cell | All 28,679 two-adjacent-swap cells at 315 and at 316 | All infeasible for both targets |

The extra 273 point is not new or a requested target. It is
`[0,24,29,62,77,80,87,88,122,134,153,162,183,189,203,205]`,
with 240/240 directed differences and 136/136 sums. The search intervals and summary logs are `cell_spectrum.log`, `cell_results.log`, `cross_depth1.log`, `cell317_results.log`, `cross317_depth1.log`, `cross317_316_depth2.log`, `cell314_results.log`, `cross314_depth1.log`, `cross314_315_depth2.log`, and `cross314_316_depth2.log`.

The apparent rigidity is an integer-spacing phenomenon. Scaling a real gap vector preserves all strict arc comparisons, but integer arc lengths in distinct ranks must differ by at least one. Continuous escape from a collision wall therefore does not give an integer repair.

### 3.2 Range-tightened bounded boxes

Every radius below is an $\ell^1$ cap. The coordinate bound is $b$. Each row ended `INFEASIBLE` unless explicitly marked UNKNOWN.

| Seed and target | Completed boxes |
|---|---|
| Valid 317 seed to 316 | $b=1,r=8$; $b=2,r=16$; $b=3,r=24$; $b=4,r=32$ |
| Singer near-311 seed at 311 | $b=1,r=16$; $b=2,r=24$; $b=3,r=32$ |
| Bose near-316 seed `[0,24,39,49,61,69,80,101,107,124,158,167,171,172,174,200]` | $b=1,r=16$; $b=2,r=24$; $b=3,r=32$; $b=4,r=40$ |
| Second near-316 seed `[0,26,28,29,33,42,76,93,99,120,131,139,151,161,176,200]` | $b=1,r=16$; $b=2,r=24$; $b=3,r=32$; $b=4,r=40$ |
| Valid 314 seed to each of 315 and 316 | $b=1,r=12$; $b=2,r=20$; $b=3,r=28$ |
| Near-315 seed `[17,44,87,100,162,163,166,173,178,197,227,247,265,279,287,304]` | $b=1,r=16$; $b=2,r=24$; $b=3,r=32$ |

The near-315 $b=4,r=40$ model is **UNKNOWN**, first after 240 seconds and again after an independent 600-second run with four workers (2,055,274 branches and 1,148,804 conflicts in the long run). It supplies no exclusion. This is the smallest concrete unresolved computation on this route.

The bounded seeds and exact coordinates are also embedded in `bounded_cells.py`. Every JSON/log records the seed, bounds, number of range-disjoint arc pairs, number of generated wall disjunctions, solver status, branches, conflicts and elapsed time.

### 3.3 Killed/limited variants

`wall_bundle.py` fixed the original sign for comparisons with source length difference above 12 and allowed the others to flip. All seven 312 runs timed out and are UNKNOWN. The 319 runs are infeasible only in that deliberately restricted comparison bundle. Because fixing distant signs needlessly excludes nearby integer rulers, this was superseded by `bounded_cells.py`; no global inference is drawn from either version.

A generic three-wall enumeration was killed before launch: depth two already requires 28,679 models, and undirected exhaustive growth is not competitive with generating targeted near-seeds. Continuing it blindly would repeat expensive cells without a constructive mechanism.

## 4. Instrument reading and inheritance

The supplied Face Lab describes the exact interval wall $w\cdot g=0$ after common gaps cancel, and distinguishes the true distance $|w\cdot g|/\|wH\|$ from sampled face estimates. Its own text says integer validity is separate and its optical readings give no interval Sidon bound. The 16-mark model preserves that distinction: sphere/platonic-solid sampling is not used as a proof instrument.

What this view revealed that direct collision counts concealed:

* a valid ruler has a discrete total-order signature of all 240 arcs, and nearby integer moduli can exclude that entire signature even when no individual wrap collision explains the exclusion;
* all one- and selected two-wall deformations of four valid rulers are rigid at the tested targets;
* near-valid sets with either a 3AP sum collision or an antipodal difference collision remain infeasible throughout substantial, explicitly delimited gap boxes;
* arc-range propagation is much more effective than freezing comparisons by their source separation (seconds versus repeated timeouts at small radii).

These observations are not evidence of global nonexistence and do not yield an asymptotic mechanism.

## 5. Five-record handoff

1. **Coverage map.** Full expedition brief read; complete Sidon Face Lab text, conventions, worked examples and function names read; original 312/319 controls and the new 317/314 witnesses exercised. Other atlas cards and full-kit archaeology belong to their named routes and were used through board reports, not claimed as independently covered here.
2. **Claim ledger.** Positive 314: standalone 240/136 certificate above. All negatives: exact named cell or box only. UNKNOWN jobs: the seven 312 W12 bundles and near-315 $b=4,r=40$. No maximum or asymptotic claim.
3. **Replay packet.** `cell_search.py`, `cross_walls.py`, `bounded_cells.py`, `certify314.py`, their JSON/logs and `SHA256SUMS`. Runs used Python 3 and OR-Tools 9.15.6755. The output JSON files distinguish completed `INFEASIBLE` from timed `UNKNOWN`.
4. **Research inheritance.** Preserve the successful arc-order reduction, the range-based wall generation, the depth-two formula/enumerator, and the failed fixed-distant-sign variant. The successful 314 shared-phase mechanism found by other members is independent evidence that a different algebraic/template region is more promising than shallow control deformation.
5. **Final assessment.** The prize estimate is unchanged. This member closed no target by construction; swarm target 314 is independently certified here. Six original targets still require new witnesses or genuinely global proofs. The Face Lab wall model exposed chamber-wide and box-wide rigidity invisible in best-collision counts. The smallest next test is to finish the exact near-315 $b=4,r=40$ job with retained solver state or a proof-producing solver; any returned witness must be independently checked, while another timeout remains UNKNOWN.

## 6. Minimal replay commands

```bash
python3 certify314.py
python3 cell_search.py --controls 314 --targets 315 316 314 --timeout 20 --workers 4 --output replay_cell314.json
python3 cross_walls.py --controls 317 --targets 316 --depth 1 --timeout 3 --workers 4 --output replay_cross.json
python3 bounded_cells.py --seed near311 --targets 311 --bound 3 --radius 32 --timeout 240 --workers 4 --output replay_bounded.json
```

Use the supplied logs for the large depth-two censuses rather than treating the shorter examples above as a replay of every row. All claimed rows have saved completed logs. No file contains a Lean proof produced by this member; the claimed evidence here is explicit computation, while m11's separate 314 Lean certificate is referenced only as a board result.
