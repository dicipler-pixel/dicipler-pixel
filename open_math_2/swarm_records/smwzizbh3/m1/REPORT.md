# E-ATLAS — complete L0 stratum audit (member m1)

## Outcome and coverage

**COMPLETE: 21/21 cards whose route has `src=L0` or `dst=L0`.** The cards are
B20, B61, B62, B69, B83, B101, B104, B109, B120, B126, B131, B132, B135,
B158, B160, B161, B166, B168, B169, B180 and B185. Routes and grades below
come from the 211 `nodes` in `results/atlas_web_v5.json`; its 638 `links` are
cross-references, not route endpoints. All full HTML bodies were also read
(extract: `l0_cards_full_html.txt`).

**No new front-level transfer survived.** There are **0 APPLIES**, **2
REFUTED proposed transfers** (B61, B131), and **19 NO-LINK** rows. In
particular, no open modulus was closed or excluded, no normalized wall law
was obtained, and no coefficient or error term for $h(N)$ changed.

B132 needs an explicit provenance qualification. The earlier cyclic m5 report
says B132 was read before its useful binary-factor/character work. I reproduce
that work's finite counterexample below, but do **not** count it as a theorem
transferred from B132: B132 concerns determination of a *linear functional*
from quadratic probes, while binary realizability is not such a functional.
This avoids claiming one exclusion mechanism twice.

## Exact replay performed

`python3 replay_l0.py` completed with exit status 0 (about one second here),
writing no files. Its saved stdout is `replay_l0.out`. It uses exact integers
and `Fraction` for all acceptance claims; floating point is used only to print
bounds already proved by exact rational comparisons. The independent B132
spectral check uses directed interval arithmetic and exact SymPy cyclotomic
remainders. The script imports no previous expedition module.

1. **Controls.** For the supplied 312, 319 and new 314 witnesses, independent
   loops found $240/240$ distinct nonzero directed differences and $136/136$
   distinct unordered sums, doubles included. Every tested affine image
   $uA+t$, $\gcd(u,v)=1$, $t\in\{0,1,17\}$, also passed: respectively 288,
   840 and 468 images. These are finite positive checks, not a new transport
   search. The seven stored near objects remain invalid (directed scores:
   308:236, 309:234, 310:236, 311:238, old-314:236, 315:236, 316:236).
2. **B132-adjacent spectral counterexample.** From the 312 chord set $P$,
   put $Q=(P\setminus\{1\})\cup\{42\}$. The proposed record has 120 legal
   non-antipodal bins, central coefficient 16 and total mass 256. All 157
   half-circle interval enclosures are strictly positive (smallest lower
   endpoint $0.6274984859352223\ldots$ at $j=131$), and exact cyclotomic
   remainders are nonzero. Yet $Q$ has 59 odd bins and
   $R_Q(-1)=256-4(59)=20$, outside the compulsory set
   $\{0,4,16,36,64,100,144,196,256\}$ for a 16-mark binary factor. Its real
   quartic reading is 18. Thus positivity plus coefficient counts do not
   imply realization. This is the already-reported m5 mechanism, now replayed
   independently; it is not a nonexistence result at 312 (whose ruler is a
   positive control), nor at any of the six open moduli.
3. **Pair-only capacity fence.** In $W=[0,19]$, exhaustive $2^9$ subset
   checks for $X=\{1,7,11\}$ and $Y=\{3,7,13\}$ verified the explicit
   pair-conflict-graph isomorphism, 21 edges each, and common pair
   independence polynomial $1+9z+15z^2+7z^3$. Their full extension
   polynomials are $1+9z+15z^2+2z^3$ and $1+9z+15z^2$: exact capacities
   **3 versus 2**. This finite computation is COMPLETE on both candidate sets.
4. **Walls.** With $L_p,R_p$ the individually legal left/right sites and
   $W_p=\#\{(x,y)\in L_p\times R_p:x+y\in A+A\}$, direct enumeration verified
   $c_2^{cross}=|L_p||R_p|-W_p$ in every tested case. For $A=\{0,2\}$,
   $W_4,W_5,W_6=5,8,11$. The hard controls at $p=10$ give
   $(l,r,W,c_2^{cross})=(2,3,6,0)$ and $(3,3,8,1)$; at $p=62,63,64$ their
   wall losses are $(575,596,617)$ and $(589,610,631)$, increments $21=|A+A|$.
   Minimal same-side rank-4/rank-3 obstructions from the prior wall report
   were independently checked: every proper subextension is Sidon, the full
   extension is not. Hence an $L\times R$ wall does not contain full capacity.
5. **Homometric future data.** $C=\{0,1,4,10,12,17\}$ and
   $D=\{0,1,8,11,13,17\}$ have the same 15 positive differences, different
   $A+A$, both accept 31, but $C\cup\{31\}$ accepts 49 while $D\cup\{31\}$
   does not. This checks the finite information distinction without turning
   it into an asymptotic statement.

## Complete card table

“Refuted” below refers only to the explicitly stated proposed transfer, never
to the Atlas card's own theorem.

| Card / route / grade | One-line content | Exact transfer candidate | Test performed and identified gap | Verdict and scope |
|---|---|---|---|---|
| **B20**, L0$\to$L7, T | Uniformly improving precision scales a Fisher matrix but leaves parameter correlation fixed. | **F3:** repeated cheap seed statistics might supply a uniform capacity certificate even when one precision profile is degenerate. | Instantiation attempt: the proof needs a smooth parametric family, Jacobian and error covariance. None exists for `cap` on the rank-four hypergraph. The complete $X/Y$ test instead shows that changing the *kind* of data (full triples, not more pair precision) matters. | **NO-LINK.** No quantified capacity conclusion follows from Fisher scale invariance; the existing discrete pair-only no-go is separate. |
| **B61**, L0$\to$L6, T | Atomic size and mass have a rigid inverse scaling. | **F2:** integer dilation covariance of wall counts might by itself determine a uniform window law $p(D)$. | Exact counterexample: $A=\{0,2\},p=4$ gives $(l,r,W,c_2^{cross})=(3,3,5,4)$, whereas $2A=\{0,4\},2p=8$ gives $(7,7,13,36)$. Off-grid integer sites enter the dilated window. | **REFUTED**, for raw-count dilation covariance as a route to a window law. It does not refute the proved $W_p=|A+A|p+B_A$ large-padding law or normalized $m/p$ decay. |
| **B62**, L0$\to$L7, C | After mass control, two synthetic galaxy proxies are nearly collinear. | **F3:** analogous residual collinearity might identify which pair/capacity summaries can be independent. | Mapping attempt stops before a testable ruler hypothesis: neither a galaxy regression nor synthetic noise defines a statistic on Sidon seeds. C-grade evidence can only suggest a computation; no relevant computation is specified by the card. | **NO-LINK.** No interval or cyclic statement and no capacity bound. |
| **B69**, L2$\to$L0, V | The eigenvalue ratio of a limiting transport predicts rank-one collapse rate. | **F1:** a limiting spectral gap might rank affine/template routes and reveal a new transport family. | Tried to supply the hypotheses: unit/cut maps and shared-phase rounding define no convergent sequence of step operators $M(n)\to M_\infty$ or rank-one target. Thus even a heuristic rate is undefined; a search timeout would not be evidence anyway. | **NO-LINK.** At most a conditional computational heuristic if a new explicit $M_\infty$ is later supplied; none is transferred now. |
| **B83**, L0$\to$L2, V | A bad moving-frame convention manufactures apparent drift. | **F1:** frame normalization may prevent false comparisons among cyclic candidates. | All 1,596 tested affine images of 312/319/314 preserved exact difference and sum counts. This confirms the usual affine gauge invariance, but unit/cut transports and affine stabilizers were already handled in prior expeditions; no new candidate family or exclusion follows. | **NO-LINK** as a new front result. Existing affine bookkeeping only; all open targets remain open. |
| **B101**, L7$\to$L0, T | A thin film has a first-order shunt expansion at a declared reference plane. | **F2:** a thin/large-parameter expansion might simplify the outside wall at large padding. | Direct wall calculations reproduce an *exact affine*, not first-order asymptotic, law after $p\ge2D$ (for example increments 3 and 21 above). The variable $d\to0$, refractive indices, and reference plane have no images in the finite wall definition. | **NO-LINK.** The independent combinatorial large-padding proof is stronger and already known; B101 adds no normalized or near-extremal estimate. |
| **B104**, L5$\to$L0, T | The first $q$ moments of a hidden linear block certify silence for all later times. | **F3:** finitely many low-order checks might certify every future Sidon extension. | Replayed the sharp five-site shift: moments $j=0,\dots,4$ are $(0,0,0,0,1)$. Cayley–Hamilton requires a finite-dimensional *linear time-invariant* hidden block; subset extension is nonlinear. The valid separate theorem is rank-four local obstructions from one sum collision, not B104. | **NO-LINK.** No smaller moment bound, no capacity estimate, and no reformulation of the rank-four proof. |
| **B109**, L1$\to$L0, T | A rank-$k$ projector state's Fisher speed is $4g/k$. | **F1/F3:** normalize a seed-dependent metric or capacity by seed size using the rank factor. | The proof requires a differentiable curve of orthogonal projectors and an SLD equation. Fixed integer seeds have neither, and changing $k$ alone already has the exact realizability barrier $\max_A\mathrm{cap}(A,W)=h(W)-k$. | **NO-LINK.** No metric normalization transfers and no uniform cap follows. |
| **B120**, L0$\to$L1, V | Report eigenvector or cluster grain according to independent-half stability. | **F3:** when pair data are degenerate, retain a richer stable record for capacity. | The complete $X/Y$ example shows precisely why pair-grain data are insufficient (capacities 3/2), while the rank-four hypergraph distinguishes them. That useful record was already proved and computed in the capacity expedition; B120 supplies neither its rank bound nor an asymptotic estimate. | **NO-LINK** beyond previously established information discipline. No new bound or test family. |
| **B126**, L2$\to$L0, T | Polarised rank-one probes of a selected trace-log recover its support. | **F2:** finite additive probes could recover seed information omitted by a difference spectrum. | $C/D$ have equal positive differences but unequal $A+A$, so full sum labels do carry extra information, agreeing with the already-proved polynomial reconstruction $2Q=F^2+F(z^2)$. There is no contour-resolvent $K$, and full sum identification does not bound $W_p/(lr)$ or $\max_sk_s$. | **NO-LINK** for the open wall formulations; the known finite reconstruction is not a new B126 theorem. |
| **B131**, L0$\to$L1, T | Two subgap responses and an oscillator sum rule bracket a quantum metric. | **F1:** use a reciprocal-gap metric and its two-reading bracket as a validity separator or search exclusion. | Constructed the concrete positive-measure version on cyclic gaps $t_i$: $g=\sum t_i^{-2}$, $F=\sum t_i=v$, $y_2=a^2/2$, $B=\sum2/[t_i(t_i^2-y_2)]$. Exact rational arithmetic verified both card inequalities on all ten objects. But invalid near-311 has $g\approx1.49811$, inside the valid 312/319/314 range $[1.45408,1.50230]$. Nine objects have $a=1$; invalid near-308 has $a=2$. More fundamentally collisions are equal *positive arc sums*, not a zero coordinate gap. | **REFUTED** for any scalar-threshold validity rule on this regression. The Atlas inequality itself checks; the proposed ruler interpretation fails. Not claimed refuted for every conceivable arc-labelled spectral construction. |
| **B132**, L0$\to$L1, T | Probe outer products determine a target linear functional exactly when it lies in their span; otherwise an invisible perturbation exists. | **F1:** diagnose whether intensity probes can certify binary cyclic realization; require an additional realizability certificate outside their span. | The exact $Q$ experiment supplies a root-positive 0/1 difference record with no binary factor. However, the target `binary realizability` is not $R\mapsto\operatorname{Tr}(RF)$, so B132's linear-algebra hypothesis does not apply directly. The actual exclusion is the separate theorem $R_Q(-1)=(e-o)^2$, established by m5 and replayed here. | **NO-LINK** at theorem level and **no new transfer claimed**. The known character filter remains useful on proposed ledgers only; all-root positivity remains insufficient. No open modulus excluded. |
| **B135**, L5$\to$L0, T | Dual inverse transports preserve a pairing, not Euclidean length; a ratio bound separates mode and denominator error. | **F1:** preserve a scalar character/pairing under transports and use denominator sensitivity as an exclusion measure. | Affine frames passed the controls, but no row/column dual system or selected-mode ratio is specified by shared-phase rounding. Cyclic collision tests require all labelled arc pairs, not one conserved scalar; conservation alone cannot restore binary marks. | **NO-LINK.** No new invariant or quantitative ruler criterion. |
| **B158**, L0$\to$L7, T | Squared anomalous weak value times postselection probability is bounded by a second moment. | **F2:** interpret wall loss as an anomaly paid for by joint-survival probability, yielding a normalized loss bound. | Exact fractions include $W/(lr)=5/9$ for $\{0,2\},p=4$, and $1,8/9$ for the hard controls at $p=10$. There is no Hermitian observable or pre/postselection pair; Cauchy–Schwarz on amplitudes is not the convolution count. The existing bound $W\le m\min(l,r)$ and law $W/(lr)\sim m/p$ already answer this counting question. | **NO-LINK.** No sharper constant, no new window law, and no near-extremal uniformity. |
| **B160**, L2$\to$L0, T | A common clock requires every spectral gap to scale together; projector geometry cannot fix time units. | **F2:** demand covariance of a named padding clock $p(D)$ under seed reparametrization. | Unlike simultaneous Hamiltonian gap scaling, integer dilation leaves off-grid sites and higher same-side obstructions. The B61 counterexample already shows raw wall totals are not covariant; furthermore no common physical time parameter appears in $W_p$. | **NO-LINK.** The requirement does not rule out all future normalized laws; it only supplies no construction here. |
| **B161**, L5$\to$L0, T | If two present readings ever become distinguishable, a finite Lie-derivative certificate detects it. | **F3:** finite higher-order extension data might separate states identical at pair level. | Two exact confirmations exist: $X/Y$ pair-isomorphic shadows split at capacity 3/2, and homometric $C/D$ split at the second future insertion. But the finite bound $d_T^2-1$ depends on a Liouvillian absent here; the applicable finite rank is four by direct collision support, already known. | **NO-LINK** to a new capacity theorem or asymptotic bound. The examples are information-scope controls only. |
| **B166**, L7$\to$L0, V | One shear-layer wavelength/width ratio predicts observed growth rates. | **F1/F2:** use a dimensionless ratio to predict repair or wall-growth rates. | The numerical law comes from the tanh shear dispersion relation and an empirical speed interpretation. Neither a dispersion relation nor a continuous width exists for integer marks; wall growth is instead exactly $|A+A|$ per padding step in the proved regime. | **NO-LINK.** No relevant ratio or computable finite-target prediction. |
| **B168**, L0$\to$L7, V | Fitting a constant to an evolving exponential yield overshoots its campaign mean. | **F2:** averaging over an evolving padding window could hide bias in a wall-loss estimator. | Window averaging is mathematically defined only after choosing a loss functional and measure. In the large-padding wall problem the underlying function is exactly $mp+B_A$, not the card's convex exponential yield model; acquisition order is absent. Exact controls therefore add no new estimator. | **NO-LINK.** No proof or counterexample about a named near-extremal window law follows. |
| **B169**, L0$\to$L0, V | Starting value and drift remain nearly collinear at every counting precision profile. | **F3:** repeated near-extremal seed samples might be intrinsically unable to identify capacity drift. | This is a specific eight-point fitting model with free normalization, not an arbitrary identifiability theorem. The discrete $X/Y$ test shows richer obstruction data *can* split equal pair profiles; no seed-family Jacobian or fluence parameter is available. | **NO-LINK.** No conclusion about statistical seed averaging, and fixed-$s$ averaging already has an exact separate no-go. |
| **B180**, L1$\to$L0, T | Four-body shape Fisher information equals eight times kinetic energy; Gram fidelity is mirror-blind. | **F1:** use a quotient/angle invariant to identify cyclic configurations or certify collisions. | The identity requires full-rank real density matrices $G(t)$ and a Bures metric. Cyclic validity uses directed arc equalities, and unordered sums include doubles; neither is the Gram fidelity quotient. No differentiable shape motion is supplied. | **NO-LINK.** No invariant, energy, or finite modulus statement. |
| **B185**, L1$\to$L0, T | Both connection-energy books are Born-weighted squared jumps/sums under unitary transport. | **F1:** relate the difference and sum ledgers by a stochastic transport identity. | Difference and sum counts were independently replayed on all controls. There is no unitary $A_{ij}$ making transition weights doubly stochastic in the integer definition; replacing exact pair enumeration by these energies would lose endpoints. The card also explicitly rejects non-unitary interpretation. | **NO-LINK.** No new identity between directed differences, unordered sums with doubles, and realizability. |

## Verified transfers and live next tests

There are **no newly verified transfers from L0**. Therefore no Atlas-derived
live front-level experiment remains to schedule from this stratum. This is a
coverage result, not a claim that other strata or future constructions are
exhausted.

For completeness, the smallest decisive check in the **already existing**
B132-adjacent workflow is: for every newly proposed even-modulus 0/1 difference
ledger compute $R(-1)$ exactly and test membership in the finite even-square
list; when $4\mid v$, also test the Gaussian-norm representation of $R(i)$.
It rejects $Q$ above, passes actual rulers automatically, and says nothing
about an open modulus until a concrete ledger is proposed. It is not a new
L0 deliverable and is not a substitute for constructing a binary factor.

The B131 regression does leave one methodological fence for other members:
a new scalar built only from individual gap lengths must first be run on the
same valid/near controls. A replacement retaining labelled arc-pair sums would
be a different instrument and would need its own card-to-front derivation.

## Files

- `REPORT.md`: this complete audit.
- `replay_l0.py`: standalone route/control/capacity/wall/moment replay.
- `replay_l0.out`: successful final run (all assertions passed).
- `l0_cards_full_html.txt`: all 21 full HTML-span text extracts.
- `l0_cards.txt`: convenient pre-extracted JSON-body view.

All finite enumerations described as COMPLETE terminated; no timeout or
UNKNOWN search is used as negative evidence. No target closure, global
nonexistence statement, asymptotic coefficient, or priority claim is made.
