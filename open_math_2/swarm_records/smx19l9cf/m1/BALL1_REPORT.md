# BALL 1 — the ruler-owned Face Lab map

## Outcome and prize path

**Ball 1 reads position-aware information that the matched scalar reading provably does not contain.** On the preserved two-ruler test, the ordinary integer distance ladders (and hence power spectra) are identical, but the exact nearest fixed-span wall clearances and their labelled supports differ. Ball 1 also preserves information discarded by the One Tree kit's *flat/order-free* reader: ordered gaps, LEFT/RIGHT supports, rank pairs, and shared marks.

This is a **representation/separation result, not a prediction result and not an integer-extension or deletion-coefficient theorem**. Continuous wall clearance is not integer validity. The prediction experiment belongs to Ball 2 plus the separately frozen rule and coordinate-only Checker; Ball 1 makes no fresh-set hit-rate or $h(N)$ claim.

## Method of record replayed

The supplied `Sidon_Face_Lab.html.txt` is visible text/method, not executable JavaScript. I used its definitions literally for five marks:

- gaps $g=(g_1,g_2,g_3,g_4)$ and consecutive-support interval sums;
- every pair of distinct intervals with nonnested supports gives $w$, plus four coordinate collapse walls;
- $H$ has rows $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$, each halved;
- true squared distance is exactly $(w\cdot g)^2/\lVert wH\rVert^2$;
- interval enumeration order resolves ties; integer validity is checked independently on all ten mark pairs.

I verified $HH^T=I-J/4$. Thus, on every exported wall, $\lVert wH\rVert^2=\lVert w\rVert^2-(\sum w)^2/4$. The six-mark controls use the labelled **generalization** $Q=I-J/5$ to the same fixed-span tangent space; they are not represented as five-mark UI fixtures.

Each five-mark chart has 20 labelled nonnested comparisons, 15 collision walls up to sign, and 17 projected tangent axes. Taking both orientations gives 34 face normals. For the aligned face containing $s=wH/\lVert wH\rVert$, Cauchy–Schwarz proves

$$\max_s |(wH)\cdot s|=\lVert wH\rVert.$$

Therefore **sampled distance = true distance exactly on every wall**, with zero overestimate, without a numerical approximation.

From those exact normals I constructed $P=\{x:|s\cdot x|\le1\}$. A separate finite incidence computation on the unit-normal slab solid recovered **58 vertices, 90 edges, 34 planar facets**, matching the page. `ball1_3d.html` displays this actual wireframe; it is not an icosahedral or generic ball. Vertex coordinates and colors are display numerics only.

The Snell/Smith readings were deliberately not used as evidence: the source itself says they supply no interval Sidon bound.

## Two-ruler wall test (exact replay)

The explicit homometric pair in the preserved Reciprocal Atlas is:

- $A=(0,1,5,7,15,18)$, gaps $(1,4,2,8,3)$;
- $B=(0,1,3,8,14,18)$, gaps $(1,2,5,6,4)$.

Their 15 positive ordinary distances have exactly the same multiplicities. Nevertheless:

| ruler | nearest distance² | labelled winning wall(s), LEFT vs RIGHT |
|---|---:|---|
| $A$ | $5/16$ | ranks $(0,3)$, marks $(0,7)$, distance 7 vs ranks $(3,4)$, marks $(7,15)$, distance 8; $w=(1,1,1,-1,0)$, $w\cdot g=-1$, $\lVert wH\rVert^2=16/5$ |
| $B$ | $5/14$ | three labelled ties: $(0,3)$ vs $(14,18)$; $(0,14)$ vs $(3,18)$; $(1,8)$ vs $(8,14)$ |

These reproduce the published $5/16$ and $5/14$ values exactly. The first map therefore exposes both a geometric scalar split and, more importantly for Ball 2, different labelled rank-gap patterns behind the walls. It does **not** infer insertion feasibility from the clearance alone.

## Orientation and collision incidence

Every exported wall stores its LEFT and RIGHT rank pair, coordinates, rank gap, gap support, $w$, offset, exact projected norm, and aligned axis. Reflection data are explicit ($x\mapsto D-x$, rank $i\mapsto k-1-i$). An unlabelled wall-distance multiset is reflection invariant; the oriented incidence chart is what retains the left/right information. Consequently, the unlabelled wall profile alone must not be sold as a one-sided deletion-coefficient oracle.

The chosen five-mark collision control $C=(0,1,4,7,9)$ has exactly one repeated distance: $3$, multiplicity 2, realized by marks $(1,4)$ and $(4,7)$, ranks $(1,2)$ and $(2,3)$, sharing mark 4. Its winning wall has $w\cdot g=0$ and distance² $0$. Every actual linear repeated-distance comparison in every chart is asserted to occur as a zero-offset exported wall.

`FACE11=(0,1,4,9,11)` is fixed by the source's stated gaps $(1,3,5,2)$. The source names a diameter-16 button but preserves no coordinates for it; `FACE16=(0,1,4,9,16)` is a **disclosed chosen companion**, not a claimed recovery of hidden JavaScript. Likewise `COLLIDE09` is a chosen control. The accepted N=24 and N=14 coordinate pairs are exported for Ball 2; their wall differences are not used to re-derive $\rho$. **Ball 1 is linear/non-wrapping throughout.** The accepted controls' cyclic repeats are deliberately absent from this integer-validity label and are handled in Ball 2's separately marked cyclic layer.

## FFT integer audit

The only FFT shortcut in this port computes the positive-lag autocorrelation of the mark indicator. It is zero-padded to exactly $2D+1$, then **every coefficient**, including lag zero, is compared with direct Python-integer pair enumeration. Roundoff is reported but never accepted as the count oracle.

- All nine detailed charts: rounded FFT = exact integer counts at every lag.
- Full calibration population: all **27,195** endpoint-containing five-mark candidates with $D=11,\dots,30$ were generated exhaustively; exactly **12,178** ordered Sidon gap vectors, reflections retained, matching the source.
- All 12,178 Sidon charts' FFT coefficients: rounded FFT = exact integer counts at every lag.
- Worst absolute pre-rounding error over that census: $2.6645352591003757\times10^{-15}$ (a numerical observation, not an exact count).

No unpadded cyclic result is mixed into linear truth, and no tagged-reference/insertion FFT from other instruments is claimed to have been replayed.

## Reproduction and verification

```bash
python3 ball1.py
python3 render_ball1.py
python3 -m unittest -v test_ball1.py
```

Artifacts:

- `ball1.py`: exact model, census, assertions and static map generator;
- `ball1.json`: complete exact audit data, all labelled faces/walls, solid incidence and comparisons;
- `ball1.html`: dependency-free complete tables and collision ledgers;
- `render_ball1.py`, `ball1_3d.html`: interactive five-mark 58/90/34 solid maps;
- `test_ball1.py`: unit and randomized integer/FFT tests;
- `ball1_summary.md`: generated result table.

**Named second-worker verification:** m2's `atlas_from_ball1.py` / `test_atlas.py` (f24) independently audited all 300 collision-wall support vectors, offsets, exact distance formulas and all nine direct integer distance ladders. More comprehensively, m5's `ball1_replay.py` and `ball1_independent_audit.json` (f32), which do not import m1 code, independently derived literal $wH$ and the disclosed six-mark projection, every wall/axis/label/nearest tie, all integer ladders, and the full census/FFT: **zero mismatches and PASS**. The audited `ball1.json` SHA-256 is `9a9e5ee8d6e5b01e9c125833ec09a2c6f66abd48292941174f7efb16f84a3182`. The separate 58/90/34 display-solid incidence was not included in m5's check.

Grades: the projector/sample equality is **PROOF, all rulers in the stated fixed-span model**; exported values and the exhaustive census are **COMPUTATION with exact integer/Fraction decisions**; FFT residuals and display coordinates are numerical diagnostics only. There is no **GUESS** presented as a result.

## What Ball 1 handed to Ball 2

A generic intensity or flat/order-free ball cannot recover which labelled marks support a wall or collision. Ball 1 retains exactly that layer. In particular, the matched two-ruler spectra do not determine the labelled nearest-wall rank gaps, and the collision control identifies the shared mark responsible for the repeat. This motivates, but does not by itself validate, Ball 2's gap-between-labelled-ranks layer and any frozen inspection rule.

## Downstream Ball 2 and the actual fresh-set verdict

m2 built the second, rank-gap-labelled map directly on these faces in `../m2/ball2_atlas.html` / `ball2_atlas.json`; its separate linear/cyclic control map is `../m2/ball2.html`. m5's independent R1 scorecard (`../m5/R1_SCORECARD.md` and `unseen_linear_r1_scorecard.json`) establishes that genuine pre-answer predictions occurred, but **the frozen DIG-8 rule lost the equal-budget comparison: 19/64 hits versus the fixed list's 30/64**. It had one ruler win, six losses and one tie. R08 supplies a real rule win, including a predicted cross-rank-gap repeat, so the experiment is not merely a post-count display; nevertheless no discovery advantage is demonstrated.

The **smallest comparative failures in that supplied adversarial suite** are tied R02 and R06: five marks, diameter 9, eight inspections, each 3 rule hits versus 4 fixed-list hits. This is a suite-local minimum, not a global minimum; broader census and prefix claims require their own independent checks.

## Limits

I did not recover executable Face Lab JavaScript or the unnamed diameter-16 fixture coordinates, and did not rely on the blocked Google Doc body. The visible method and the explicit preserved two-ruler coordinates were sufficient for the computations above. The 58/90/34 solid combinatorics are a finite replay, not a claim that all higher-mark aligned solids have the same combinatorics. Browser rendering was generated with Plotly but not independently screenshot-tested here.

NEEDS: an independent replay of the 58/90/34 display-solid incidence (the exact walls, H geometry, census and FFT are already m5-verified); any prediction advantage needs a new rule and fresh frozen suites because DIG-8 lost R1, and any global smallest failure needs an exhaustive replayed search.

FOR THE OWNER: Ball 1 exposes labelled, oriented deformation channels invisible to the matched scalar control, and Ball 2 turns those channels into a pre-answer inspection rule. The independent R1 verdict is negative on advantage: 19/64 versus 30/64 for the fixed list, smallest suite-local loss $D=9$. Wall proximity alone never substitutes for integer verification; the informative representation survives, this selector does not.
