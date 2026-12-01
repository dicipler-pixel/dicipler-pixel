# Atlas crosschecks on the 312 and 319 rulers — m14 handoff

## Outcome and scope

No listed target (308, 309, 310, 311, 314, 315, 316) was closed in this direction, and nothing here is a global nonexistence statement. The useful additions are:

1. **Control-specific spectral rigidity:** each control's ordinary interval difference profile determines its marks up to translation and reflection. This is not true for general rulers.
2. **A clean B35/B9 example:** two homometric rulers with identical continuous power spectra have well-defined unit-circle windings 6 and 9 and different two-step futures. A second example shows why using a contour through spectral zeros is invalid.
3. **An exact 312/319 distinction:** 312 has no multiplicative-path tangency at the regular polygon; 319 has exactly one.
4. **Failure controls for the metric analogies:** the centered log-gap reciprocal path length does not order Sidon validity, even on the nine supplied objects. Nearest cyclic collision walls are nevertheless exactly computable and expose near-balanced arc pairs.
5. **A cyclic hole-spectrum identity** and exact low-order character checks, separating positivity from binary phase information.

All direct difference and sum decisions below use integer arithmetic. Polynomial factorization is exact SymPy arithmetic. Floating-point spectra, root locations, path lengths, and sampled phase windings are labelled numerical computations, not formal proofs. No Lean development was produced here.

## 1. Baseline replay and cyclic hole spectrum

Independent standard-library code reproduced for each supplied control:

- 240 records in 240 distinct nonzero directed differences;
- 136 records in 136 distinct unordered sums, doubles included;
- hence the verified controls remain valid, with no new conclusion about 17 or 18 marks.

For a valid 16-mark ruler modulo $v$, write $A(z)=\sum_{a\in A}z^a$, let $D$ be its 240 occupied directed lags, and let $H=\{1,\ldots,v-1\}\setminus D$ be the holes. Then $|H|=v-241$. At each nontrivial $v$-th root of unity $\zeta$,

$$|A(\zeta)|^2=15-\sum_{h\in H}\zeta^h. \tag{1}$$

Indeed, $A(\zeta)A(\zeta^{-1})=16+\sum_{d\in D}\zeta^d$, while

$$\sum_{d\in D}\zeta^d=\sum_{j=0}^{v-1}\zeta^j-1-\sum_{h\in H}\zeta^h=-1-\sum_{h\in H}\zeta^h.$$

At $\zeta=1$, $|A(1)|^2=256$; (1) is only for nontrivial roots. It makes explicit what intensity loses: the binary support and algebraic phase constraints on $A$, not another positivity condition.

Exact checks include

- 312: parity counts $(6,10)$, so $|A(-1)|^2=16$, hole parities $(35,36)$, and $H(-1)=-1$;
- 312: fourth-root residue counts $(5,4,1,6)$, $A(i)=4-2i$, so $|A(i)|^2=20$ and $H(i)=-5$;
- numerical replay over all nontrivial 312/319 frequency nodes agreed with (1) to $7.0\times10^{-12}$.

The exact polynomial factorizations in §2 also imply that neither control's ordinary mark polynomial vanishes at any $v$-th root of unity. Numerical minimum cyclic powers were 0.20190715 at $j=131$ for 312 and 0.52105328 at $j=258$ for 319; these minima are diagnostics, not exact lower bounds.

## 2. B35: spectral collision and control-specific rigidity

### 2.1 The two controls are rigid — PROOF given exact CAS factorization

Normalize each mark polynomial to have constant coefficient 1:

- $P_{312}=\sum_{a\in A_{312}}x^a$ is irreducible over $\mathbb Z[x]$, degree 234;
- $P_{319}=\sum_{a\in A_{319}-5}x^a$ is irreducible over $\mathbb Z[x]$, degree 302.

Both differ from their reversals. Exact `sympy.factor_list` outputs and a clean rerun are in `rigidity_factorization.*`.

Let $F$ be either polynomial and let $G$ be any binary mark polynomial having exactly the same ordinary interval power spectrum. With $\widetilde F(x)=x^{\deg F}F(x^{-1})$,

$$F\widetilde F=G\widetilde G.$$

Unique factorization in $\mathbb Z[x]$ now forces a nontrivial normalized factor $G$ to be $F$ or $\widetilde F$; restoring factors $x^t$ permits translations. Binary coefficients fix the sign. Therefore **the complete ordinary difference profile of each control identifies its marks up to translation and reflection**.

This conclusion is control-specific and non-algorithmic. It does not say that a fast inverse FFT recovers arbitrary rulers, nor that power alone supplies all homometric classes in general. It does say that, for these two particular controls, the generic Bekir–Golomb ambiguity is absent. The proof was checked directly from the displayed factor identity; a second independent computer algebra implementation was not used.

### 2.2 Homometry comes from reciprocal factor replacement — EXACT

For

$$C=(0,1,4,10,12,17),\qquad D=(0,1,8,11,13,17),$$

exact factorization gives

$$P_C=(x^6+x+1)F,\qquad P_D=(x^6+x+1)\widetilde F,$$

where

$$F=x^{11}-x^5+x^4+1,\qquad \widetilde F=x^{11}+x^7-x^6+1.$$

Thus $P_C\widetilde P_C=P_D\widetilde P_D$: replacing a factor by its reciprocal preserves the entire continuous power spectrum. Direct counting also confirms the same 15 distances.

The two rulers behave differently later: both accept 31, but after that insertion $C$ accepts 49 and $D$ does not. Current pair correlations therefore cannot decide that two-step future.

The previously used diameter-18 example has the same mechanism:

$$P_A=(x^2+1)(x^7+x^4+1)F_9,$$
$$P_B=(x^2+1)(x^7+x^3+1)F_9,$$

with common $F_9=x^9-x^7+x^5-x^3-x^2+x+1$. Again the changing factors are reversals. It has $A$-accepts-27 versus $B$-does-not. These factor identities turn “phase is missing” into a precise polynomial observation.

## 3. B9: valid and invalid winding measurements

### 3.1 A nonsingular unit-loop example — exact hypotheses, numerical turns

For the degree-17 pair in §2.2, each factor $H$ is irreducible and coprime to $\widetilde H$. It follows exactly that $H$ has no unit-circle zero: if $|\alpha|=1$ and $H(\alpha)=0$, then $H(1/\alpha)=\overline{H(\alpha)}=0$, so $\alpha$ is also a root of $\widetilde H$, contradicting coprimality. Hence the unit-circle loop satisfies B9's nonvanishing hypothesis.

On 65,536 equally spaced points, unwrapped phases gave:

| ruler | unit winding | minimum sampled $|P|$ | minimum sampled $|P|^2$ |
|---|---:|---:|---:|
| C | 6 | 0.6013387301593693 | 0.3616082683896828 |
| D | 9 | 0.6013387301593689 | 0.3616082683896823 |

The integer turns are numerical argument-principle estimates, not a certified roots-in-a-disk computation. Their shared sampled powers agree to numerical precision, as the exact factor identity requires. Here B9 retains root-allocation information that B35's amplitude ledger discards.

There is no extension theorem from this correlation. Reflection sends a degree-$D$ polynomial's unit winding $w$ to $D-w$ while preserving extension behavior after the corresponding coordinate reflection. It reverses the 6-versus-9 order, killing any orientation-independent raw-winding accept/reject rule. A tagged complex reference remains a much more direct practical way to recover support.

### 3.2 A contour trap — COUNTEREXAMPLE to careless use

For the diameter-18 pair $A,B$, exact evaluation gives $P_A(i)=P_B(i)=0$, so both also vanish at $-i$. Their full unit-circle phase windings are **undefined**. Dense sampled unwrapping can nevertheless print integers, and different offset grids can print different integers. Those outputs are artifacts of sampling around zeros, not B9 measurements. The original exploratory `winding_crosscheck.log` is retained as a failure record; clean later scripts never use that singular unit contour as a certificate.

Valid off-unit numerical contours at radii .99 and 1.01 gave turns $(7,6)$ and $(9,8)$ respectively for $(A,B)$. The closest numerically estimated off-unit root to $|z|=1$ is at distance 0.02890905. This example enforces B9/B79's exact hypothesis: no zero on the contour, no winding claim.

## 4. B55: collision geometry and the 312/319 tangency contrast

### 4.1 Exact nearest walls in cyclic gap coordinates

Let $g_0,\ldots,g_{15}>0$ be cyclic gaps. Every directed arc is a proper contiguous sum. For two nonnested arc supports, cancel shared gaps and write the remaining positive sums as $P,Q$, with signed support vector $w$. The fixed-circumference Euclidean squared distance to $P=Q$ is

$$d_E^2=\frac{(P-Q)^2}{\|w-\operatorname{mean}(w)\mathbf1\|^2},$$

and the Smith/Tanh-Hilbert clearance is $|P-Q|/(P+Q)$. Exhaustively comparing all nonnested arc pairs gave:

| control | winning $P,Q$ | exact $d_E^2$ | exact Smith clearance |
|---|---|---:|---:|
| 312 | $128,129$ | $7/90$ | $1/257$ |
| 319 | $150,149$ | $7/96$ | $1/299$ |

At 312 the cancelled gap lists are $(3,8,1,39,14,22,10,24,7)$ and $(27,6,16,2,78)$. At 319 they are $(45,4,14,1,29,10,26,21)$ and $(71,2,3,50,6,17)$. Direct counting reports no collision; this instrument additionally identifies the closest continuous balance and the exact chart-dependent margin. It does not give an integer repair radius.

### 4.2 Multiplicative-path tangencies — EXACT exhaustive census

Use the centered multiplicative path

$$g_i(s)=\frac{v\,g_i^s}{\sum_j g_j^s}.$$

For each control there are 5,440 canonical nonnested arc-collision walls in gap-support coordinates, of which 512 pass through the regular polygon $s=0$. For equal-cardinality supports $P,Q$, the value already agrees at $s=0$; its first derivative agrees exactly when

$$\prod_{i\in P}g_i=\prod_{i\in Q}g_i.$$

Enumerating every wall and comparing support products exactly gives:

- **312: zero tangent walls.**
- **319: exactly one tangent wall**, between arcs $125\to140$ and $239\to248$, supported on gaps $(14,1)$ and $(7,2)$.

The 319 unnormalized residual is

$$14^s+1-7^s-2^s=(7^s-1)(2^s-1),$$

positive on both punctured sides of zero, with second derivative $2\log 7\log 2=2.6976042668813\ldots$ at zero. It is a tangency, not a sign-changing crossing. Recording only $(f'(s))^2\,ds^2$ makes the measured one-dimensional metric degenerate there even though full centered log-gap coordinates retain positive speed.

This is a concrete fact missed by direct zero/nonzero counting: the atlas eye distinguishes a generic first-order wall arrangement at 312 from a higher-order contact at 319. Its scope is this path and these controls; no implication for target existence follows.

For completeness, primitive reciprocal gaps have circumferences 1,920,220,733 (312) and 8,247,347,569 (319), each coprime to its original modulus. Both reciprocal endpoints have 240 distinct real directed arc lengths. This does not supply an integer witness at either reciprocal circumference.

## 5. B27 and the Moment Ladder: useful readings, bad feasibility energies

For centered log coordinates $\ell_i=\log g_i-(1/16)\sum_j\log g_j$, the path $s\ell$ from $s=-1$ to $s=1$ has squared length $L^2=4\sum_i\ell_i^2$. Cauchy–Schwarz gives $E\ge L^2/T$ for that declared metric alone. No bath or physical friction has been specified, so this is not dissipated heat.

Numerical values reproduce and extend the kit:

| object | directed score | $L^2$ |
|---|---:|---:|
| valid 312 | 240/240 | 80.88574122459028 |
| valid 319 | 240/240 | 88.23226326691127 |
| near 308 | 236/240 | 65.38510917830311 |
| near 310 | 236/240 | 90.05844619560813 |
| near 311 | 238/240 | 85.15562905871569 |

All seven near-target values are in `atlas_crosscheck.json`. Already the four rows shown kill a monotone validity interpretation: the four-collision 308 object costs less than both valid controls, while the four-collision 310 object costs more than both. **Do not use this reciprocal path length as a Sidon search energy.** One Tree's SHAPE-AUDIT-01 independently supplies the methodological warning: radial transport into another solid does not preserve intrinsic edge lengths, and local metric volumes are constant only for the simplex cases tested.

The Moment Ladder was exercised on normalized gaps $\Delta_i=16g_i/v$ with the explicitly artificial oscillator weights $f_i=1$ (equivalently $|D_i|^2=1/(2\Delta_i)$ in its notation). Exact rational rungs $S(k)=\sum_i\Delta_i^k$, $-7\le k\le2$, are in `moment_crosscheck.json`. For example $S(-2)=552.9134895682$ at 312 and 597.1719409643 at 319. Negative rungs emphasize short gaps and can cancel or vary independently of current collision count. They are distribution summaries, not ruler certificates. The weighting is a chosen model, not an experimentally meaningful polarizability of a ruler.

The Centre paper's end grades and open list were checked. Its recurring live-centre lesson applies here: Smith balance moves with the reference gap, and the Euclidean, Smith-Hilbert, and centered-log choices answer different questions. None has an invariant cost interpretation until metric and denominator conventions are fixed.

## 6. Five-record handoff

### Coverage map

- **Brief:** read in full.
- **Atlas:** B9, B27, B35, B55 read in full, plus 30 forward/back linked cards (B13, B54, B56, B57, B67, B68, B71, B78, B79, B82, B87, B92, B96, B100, B107, B108, B109, B111, B140, B159, B162, B182, B187, B193, B194 and related gates). Extract: `atlas_links.txt`.
- **Reciprocal Atlas:** complete extracted text read; 319 replay values independently checked and 312 added.
- **Moment Ladder:** full text read; exact unit-weight rung experiment on all nine supplied objects completed.
- **Centre Is Always in Flux:** section map, main metric/flux conventions, Parts I–VI summaries, statements/grades, open list and computation appendix inspected. Its many unrelated numerical experiments were not rerun.
- **One Tree rebuild:** rebuild/readme records, original solid-generation code and SHAPE-AUDIT-01 A1–A6 outputs inspected. Browser rendering and all twelve eyes across all five solids were **not** run; rebuild documentation reports rendering only on icosahedron/cube/tetrahedron, so this remains a coverage gap.
- **Sidon Face Lab / Four Methods:** full extracted text read; exact wall, Smith and recovery conventions used. Interactive rendering and the five-solid numerical census were not rerun.
- **Viazovska–Piccirillo notebook:** transfer examples, Fourier sign limitations, method caveats, bibliography/method index and final checks inspected; 47 source papers were not independently re-read in this direction.
- **Missing independent verification:** no second CAS implementation, no Lean file, no visual/browser certification.

### Claim ledger

| Claim | Label | Exact scope / independent check |
|---|---|---|
| Both controls have 240 directed and 136 sum records | COMPUTATION | Two separate standard-library aggregations; also m9's independent replay |
| Hole identity (1) | PROOF + numerical replay | All nontrivial cyclic roots; numerical error only checks implementation |
| Controls' ordinary profiles have no nontrivial homometric partner | PROOF conditional on exact CAS factors | SymPy exact factorization; unique factorization proof above |
| Diameter-17/18 homometric factor identities and extensions | PROOF + COMPUTATION | Exact expansion and integer pair enumeration |
| Unit windings 6/9 and off-unit 7/6, 9/8 | numerical COMPUTATION | 65,536-point contours; no formal contour quadrature proof |
| Full unit winding is undefined for diameter-18 pair | PROOF | Exact zeros at $\pm i$ |
| 312 no tangency, 319 exactly one | exhaustive COMPUTATION | All 5,440 support walls, integer products; 319 known counts asserted |
| Log reciprocal cost is not a validity energy | COUNTEREXAMPLE | Nine fixed objects; four displayed counterexample rows suffice |
| Nearest walls $1/257$, $1/299$; $7/90$, $7/96$ | exhaustive COMPUTATION | All nonnested pairs; exact independent rational recomputation |

### Replay packet

Run from `.ultramath/smwzciamz/m14/`:

```bash
python3 atlas_crosscheck.py
python3 rigidity_factorization.py
python3 homometric_contours.py
python3 diameter17_contours.py
python3 tangency312.py
python3 moment_crosscheck.py
python3 wall_exact.py
```

Outputs: corresponding `.log` and `.json` files; `cyclotomic_zeros.log`; source hashes in shell logs and in the final assessment below. `rigidity_factorization.py` is the slowest clean replay (about 40–70 seconds here). All listed scripts terminated successfully on their final runs. Earlier JSON serialization and moment-index errors were corrected, not silently omitted. `winding_crosscheck.log` is explicitly a failed singular-contour experiment.

### Research inheritance

1. Test reciprocal-factor replacement as a generator of homometric rulers systematically; it is more informative than repeatedly plotting the same spectrum.
2. If a winding computation is needed for certification, replace sampled phase plots with exact argument-principle quadrature and interval error bounds, and first prove no root on the contour.
3. Any proposed metric surrogate must pass the supplied 308/310/312/319 regression before entering a local-search objective.
4. The exact 312/319 tangency census is cheap; apply it to any new candidate before making first-order claims about multiplicative gap deformation.
5. B35's cluster/trace language does not preserve nilpotent or full phase data. Keep binary mark labels and arc endpoints in any subsequent certificate.

## 7. Final assessment for the expedition

**1. What changed for the interval prize?** Nothing asymptotic. The work sharpens the information boundary: global Fourier positivity and even complete pair correlation can lose reciprocal-factor choices. Conversely, the two controls happen to be factorization-rigid. A successful prize argument would need uniform control of binary common-support factors, not more examples of spectral positivity.

**2. Which finite targets closed?** None here. The two controls were independently replayed. All negative statements are about specific paths, metrics, contours, or homometric profiles, not the seven target moduli.

**3. What did an eye let us see that direct counting missed?** B35 exposes reciprocal-factor replacement; B9 exposes root allocation (6 versus 9) when its nonvanishing hypothesis holds and exposes a singular-grid illusion when it fails. B55 distinguishes no tangent wall at 312 from the unique $(14,1)/(7,2)$ second-order contact at 319. Oppositely, B27's proposed cost fails a basic validity regression.

**4. Smallest decisive test ahead?** Before using phase winding or metric cost anywhere else, require one exact nonvanishing-contour certificate and run the nine-object validity regression. For the strongest potentially reusable positive mechanism, enumerate binary factor choices of reciprocal-factor replacements and test whether their phase/root records determine a specified extension. A single orientation-reflected pair already rules out raw winding alone; any surviving criterion must include labelled support or endpoint data.
