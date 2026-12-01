# Atlas reading notes — all 211 bridge cards of the Operator-First Atlas (v5-2)

Source: `attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html`; JSON blob `const D=` found at byte offset 3075804,
html-unescaped and json-parsed. Compared field by field with the reference extraction `results/atlas_web.json`:
`nodes`, `links`, `have` and `stats` all compare **equal** (211 nodes, 638 links; grades T153 V34 D6 C10 H8).

Grade key: T = theorem (153), V = measured (34), D = derived (6), C = conjecture (10), H = reading (8).
Tags: **A** = bears on the Sidon / modular-Golomb-ruler question through an argument template or through the same open/closed status;
**B** = structural analogy only (counting, saturation, deficit); **C** = adjacent keyword, no transferable content; **-** = none seen.

**Headline negative finding.** A full-text sweep of all 211 cards (hero line + equation block + explanatory paragraph + reference rows) returns
**0 occurrences of "Sidon", 0 of "Golomb", 0 of "difference set", 0 of "design", 0 of "constant-weight", 0 of "Delsarte", 0 of "association scheme".**
The three "Singer" hits are *Atiyah–Patodi–Singer* (index theory); the two "finite field" hits are the phrase "finite energy field"; the single
"projective" hit is complex projective space; the six "modular" hits are quantum modularity, unimodular gravity and unimodular spectrum; the nine
"packing" hits are all indexing references to card B77. So **no Atlas bridge states a Sidon, difference-set or Golomb-ruler theorem**, and no route
in this Atlas supplies a construction or an obstruction for the open band directly. What the Atlas does supply is eight argument *templates*
(B1, B18, B23, B37, B60, B77, B133, B138) of the shape our argument must have; they are tagged A below and used in `main.md` §3.

| # | route | grade | hero line | tag | relevance |
|---:|---|---|---|---|---|
| B1 | L1->L2 | T (theorem) | Curvature cannot exceed what the metric affords. | B | capacity bounds a geometric quantity (4 det g >= |Om|^2): template for the counting bound k(k-1) <= v-1. Form only. |
| B2 | L2->L2 | T (theorem) | Normality is exactly commutation. | C | normality = commutation: unrelated. |
| B3 | L2->L3 | V (measured) | Rigidity diverges as the fourth power. | C | rigidity diverges as the fourth power: exponent bookkeeping. |
| B4 | L1->L3 | C (conjecture) | One metric, or five coincidences. | - |  |
| B5 | L3->L4 | H (reading) | Without a boundary there is no list to count. | C | "without a boundary there is no list to count": loose. |
| B6 | L4->L5 | T (theorem) | Entropy is membership ambiguity, counted. | - |  |
| B7 | L5->L5 | T (theorem) | Unit-circle roots are where the integer may step. | - |  |
| B8 | L5->L2 | V (measured) | A spectral question becomes a lattice question. | C | lattice distance to nearest integer point: proximity reduction, unrelated. |
| B9 | L1->L5 | T (theorem) | Around a defect, the winding is what survives. | - |  |
| B10 | L5->L6 | V (measured) | Memory is stored in the moduli space. | - |  |
| B11 | L6->L6 | T (theorem) | Volume is a sum of dilogarithms. | - |  |
| B12 | L3->L7 | T (theorem) | Entropy production is exported misalignment. | - |  |
| B13 | L2->L7 | V (measured) | Going around swaps the pair; twice restores it. | - |  |
| B14 | L4->L7 | H (reading) | The budget is written on horizons. | - |  |
| B15 | L1->L7 | V (measured) | More does not buy proportionally more. | - |  |
| B16 | L1->L4 | T (theorem) | A direction costs one channel. | - |  |
| B17 | L4->L3 | V (measured) | Overflow builds the wall it overflows. | - |  |
| B18 | L4->L6 | T (theorem) | A capped capacity forces full dimension. | A | "a capped capacity forces full dimension": a deficit bounded by capacity/cutoff. Template for delta(v)=B(v)-C(v) as a deficit. No Sidon content. |
| B19 | L3->L2 | T (theorem) | The wall stiffens as fast as it is stressed. | - |  |
| B20 | L0->L7 | T (theorem) | Some questions are closed to their own instrument. | - |  |
| B21 | L1->L4 | C (conjecture) | The census is the third face. | - |  |
| B22 | L1->L2 | T (theorem) | Leakage out of a channel is the capacity. | - |  |
| B23 | L1->L2 | V (measured) | The bound breaks at any non-Hermiticity. | A | "a saturated bound has no slack, so the first step off it breaks the bound" — exactly the 307->308 phenomenon: a perfect difference set at 307 saturates k(k-1)=v-1; the next modulus has no slack. Structural match only. |
| B24 | L1->L6 | V (measured) | The gaps cancel in the ledger. | - |  |
| B25 | L1->L2 | T (theorem) | The gaps belong to the susceptibility. | - |  |
| B26 | L3->L2 | T (theorem) | Coalescence alone is not enough. | - |  |
| B27 | L1->L7 | T (theorem) | Turning costs, and the geometry says how much. | - |  |
| B28 | L1->L1 | T (theorem) | It does not need pure states. | - |  |
| B29 | L2->L6 | T (theorem) | The coefficients meet the classical ones. | - |  |
| B30 | L3->L3 | T (theorem) | Refraction is kinematics, not force. | - |  |
| B31 | L1->L1 | T (theorem) | Change has only one place to go. | - |  |
| B32 | L1->L2 | T (theorem) | The two-band case sits hard against the bound. | - |  |
| B33 | L1->L7 | V (measured) | It returns a measured topological number. | - |  |
| B34 | L3->L6 | D (derived) | A shape space carries a state-space metric. | - |  |
| B35 | L3->L5 | V (measured) | Phase crosses what amplitude cannot. | - |  |
| B36 | L3->L3 | T (theorem) | One fold, read three ways. | - |  |
| B37 | L4->L7 | T (theorem) | A finite count makes it finite. | B | "a finite count makes it finite": finite-certificate language. |
| B38 | L2->L7 | T (theorem) | Stress relaxes without touching the spectrum. | - |  |
| B39 | L3->L7 | T (theorem) | Past the critical angle nothing gets through. | - |  |
| B40 | L3->L7 | V (measured) | A prediction placed on the resolution floor. | - |  |
| B41 | L2->L7 | V (measured) | A wave born at a defective collision. | - |  |
| B42 | L2->L3 | T (theorem) | Interlacing keeps the interior real. | - |  |
| B43 | L6->L1 | T (theorem) | The last metric choice is removed. | - |  |
| B44 | L2->L2 | T (theorem) | Five keeps the sectors apart; the small block drives the large one. | - |  |
| B45 | L1->L6 | T (theorem) | Curvature over a provably flat connection. | - |  |
| B46 | L1->L3 | T (theorem) | The failure to close is the mechanism. | - |  |
| B47 | L3->L7 | V (measured) | The same operator rebuilds the choreography. | - |  |
| B48 | L3->L2 | D (derived) | The seam is a Schur complement. | - |  |
| B49 | L5->L5 | C (conjecture) | One locus, three names. | - |  |
| B50 | L5->L6 | V (measured) | Which factor stops the arc sets the class. | - |  |
| B51 | L5->L5 | T (theorem) | The whole classification is one comparison. | - |  |
| B52 | L5->L5 | V (measured) | The endpoint decides, not the size. | - |  |
| B53 | L5->L6 | C (conjecture) | Two curves, one source. | - |  |
| B54 | L1->L2 | V (measured) | Three ways for the bound to fail, and they are nested. | - |  |
| B55 | L1->L3 | T (theorem) | Where the geometry fails is a wall of its own. | - |  |
| B56 | L1->L3 | T (theorem) | A curve and a point do not meet. | - |  |
| B57 | L1->L1 | T (theorem) | Zero length, and still moving. | - |  |
| B58 | L3->L7 | C (conjecture) | A collective cone exceeds its parts. | - |  |
| B59 | L3->L3 | H (reading) | Two cones, deliberately not identified. | - |  |
| B60 | L1->L1 | T (theorem) | Saturation flags a hidden rank-one structure. | A | Saturation of a bound <=> hidden structure. Sidon analogue: delta(v)=0 <=> perfect difference set <=> Singer parameters. Equality-case analogy only. |
| B61 | L0->L6 | T (theorem) | Size and mass cannot scale the same way. | - |  |
| B62 | L0->L7 | C (conjecture) | The station travels twice. | - |  |
| B63 | L6->L7 | H (reading) | A rescaling can only be seen as a running. | - |  |
| B64 | L2->L2 | T (theorem) | One operator, five names. | - |  |
| B65 | L2->L1 | T (theorem) | Two diagnostics, not two views. | - |  |
| B66 | L3->L1 | T (theorem) | The wall is branched, and squareness is why. | - |  |
| B67 | L1->L5 | T (theorem) | A record that is a group element. | - |  |
| B68 | L2->L5 | T (theorem) | Paired spectrum is where the integers come from. | - |  |
| B69 | L2->L0 | V (measured) | A gap predicts a rate, and picks the route. | - |  |
| B70 | L1->L2 | T (theorem) | Two null-space questions, and confusing them costs a programme. | - |  |
| B71 | L1->L5 | V (measured) | Distance is blind to orientation; holonomy is not. | - |  |
| B72 | L2->L1 | T (theorem) | The gap is a stiffness. | - |  |
| B73 | L2->L1 | T (theorem) | An exponent derived, not fitted. | - |  |
| B74 | L3->L3 | T (theorem) | A degenerate stratum repels. | - |  |
| B75 | L2->L5 | T (theorem) | The middle of an ordered spectrum cancels. | - |  |
| B76 | L3->L4 | C (conjecture) | A degenerate point is a count in hiding. | - |  |
| B77 | L4->L6 | C (conjecture) | The dictionary’s extremal limit is a packing number. | A | GRADE C (open). The only packing-number card, and it is a conjecture: threshold statements are "safe", extremal ones "sit on a moving floor". Exactly the status of our band: delta<=2 for v>=355 is proved (ruler lifting), the extremal range 307..342 is not. |
| B78 | L2->L1 | T (theorem) | One contour, any function, no eigenvectors. | - |  |
| B79 | L5->L1 | T (theorem) | When the vector is unavailable, take the phase. | - |  |
| B80 | L4->L6 | V (measured) | The running is measured from two sides. | - |  |
| B81 | L2->L1 | T (theorem) | The transport is flat; the bundle keeps the curvature. | - |  |
| B82 | L2->L2 | D (derived) | The recessive constant crosses the collision. | - |  |
| B83 | L0->L2 | V (measured) | The frame is part of the instrument. | - |  |
| B84 | L2->L3 | T (theorem) | Two sectors say what, one says why. | - |  |
| B85 | L1->L1 | T (theorem) | The real part of a rank-one complex form is never definite. | - |  |
| B86 | L1->L3 | T (theorem) | The pairing that pins the geometry shut degenerates on the divisor. | - |  |
| B87 | L2->L3 | T (theorem) | A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. | - |  |
| B88 | L3->L7 | T (theorem) | Shape space is a crystal: uniaxial when protected, biaxial when not. | - |  |
| B89 | L5->L7 | T (theorem) | Reciprocity breaks at first order; conductance can only see it at second. | - |  |
| B90 | L1->L7 | T (theorem) | The clock exponent says whether a system is open. | - |  |
| B91 | L1->L2 | T (theorem) | The licence lapses before the metric degenerates. | - |  |
| B92 | L2->L5 | T (theorem) | The determinant discards exactly one wrap. | - |  |
| B93 | L4->L5 | C (conjecture) | A branch condition is not a positivity condition. | - |  |
| B94 | L5->L3 | T (theorem) | A ledger that is Lipschitz in the forgiving metric cannot mark a wall. | - |  |
| B95 | L4->L5 | T (theorem) | The threshold profile reads the cycle type. | - |  |
| B96 | L5->L7 | H (reading) | The gap between the rails is the supply. | - |  |
| B97 | L7->L6 | T (theorem) | A threshold ratio is a Smith coordinate. | - |  |
| B98 | L7->L7 | T (theorem) | The atom and the film share an addition law. | - |  |
| B99 | L7->L3 | T (theorem) | A shell wall separates into two contributions. | - |  |
| B100 | L7->L3 | T (theorem) | The echo crosses a circle, not a radius cutoff. | - |  |
| B101 | L7->L0 | T (theorem) | The thin end is a shunt with a reference plane. | - |  |
| B102 | L6->L5 | T (theorem) | Ratios need an anchor to recover binding. | - |  |
| B103 | L4->L2 | T (theorem) | Three cumulants recover three transmissions. | - |  |
| B104 | L5->L0 | T (theorem) | Silence is certified by finitely many moments. | - |  |
| B105 | L1->L5 | T (theorem) | Discarded products return as an associator. | - |  |
| B106 | L4->L4 | V (measured) | One more color resolves this blind census. | - |  |
| B107 | L5->L7 | D (derived) | A knot does not fix its field loading. | - |  |
| B108 | L5->L7 | V (measured) | The same local record can lead to opposite futures. | - |  |
| B109 | L1->L0 | T (theorem) | The moving subspace has a Fisher speed. | - |  |
| B110 | L1->L2 | T (theorem) | A silent direction can change the next response. | - |  |
| B111 | L2->L7 | T (theorem) | The bath reads a response at its own rate. | - |  |
| B112 | L1->L3 | T (theorem) | The kernel decides whether the SLD exists. | - |  |
| B113 | L2->L1 | T (theorem) | The outer gap holds what the inner gap cannot. | - |  |
| B114 | L1->L1 | T (theorem) | The first surviving derivative is still tangent. | - |  |
| B115 | L7->L3 | T (theorem) | Three distances lose the triangle’s orientation. | - |  |
| B116 | L4->L1 | T (theorem) | A permutation count is a projector distance. | B | permutation count = projector distance: combinatorial identity, no arithmetic content. |
| B117 | L1->L4 | T (theorem) | Swaps are the extremal shuffle. | - |  |
| B118 | L1->L1 | D (derived) | Every spin gives a larger saturated band. | - |  |
| B119 | L1->L7 | T (theorem) | The metric dipole also bends the path. | - |  |
| B120 | L0->L1 | V (measured) | The data decide which grain can be named. | - |  |
| B121 | L3->L2 | T (theorem) | At the coplanar wall the transport splits into a shape pair and three shears. | - |  |
| B122 | L2->L7 | T (theorem) | A Jordan block grows before it decays exactly when κ = \|μ\|/b > 2. | - |  |
| B123 | L1->L1 | T (theorem) | Leave the orthogonal projectors and the overlap can exceed the rank. | - |  |
| B124 | L1->L3 | T (theorem) | A metric wall can sit where no eigenvalues meet. | - |  |
| B125 | L2->L6 | C (conjecture) | The trace-log of the imported form-space operator starts with the Einstein term. | - |  |
| B126 | L2->L0 | T (theorem) | The selected trace-log answers every source probe; finitely many fix it. | - |  |
| B127 | L1->L7 | T (theorem) | Regularised response caps at 1/η and saturates only on a kernel. | - |  |
| B128 | L5->L5 | T (theorem) | The defect and the branch guard share one budget: δ + g² ≤ 4. | - |  |
| B129 | L1->L7 | T (theorem) | Which-path knowledge and visibility are two entries of one Gram. | - |  |
| B130 | L1->L7 | T (theorem) | Below the gap, the optical response and the quantum metric share a null space. | - |  |
| B131 | L0->L1 | T (theorem) | Two optical readings bound the metric from both sides. | - |  |
| B132 | L0->L1 | T (theorem) | A probe set either certifies the target or leaves an invisible perturbation. | - |  |
| B133 | L1->L4 | T (theorem) | The off-diagonal block counts the mixed channels. | B | census counting: an inequality counting eigenvalues against a norm. Template for count <= capacity. |
| B134 | L2->L1 | T (theorem) | A gapped Gram limit selects a line; the minimal solution is that line. | - |  |
| B135 | L5->L0 | T (theorem) | Dual transport conserves the pairing, not the Euclidean metric. | - |  |
| B136 | L2->L1 | T (theorem) | The eigenline curvature is certified from the spectrum, and the bands sum to zero. | - |  |
| B137 | L2->L5 | T (theorem) | Non-normality is connection energy. | - |  |
| B138 | L4->L4 | T (theorem) | Join edges force thickness three: C₇[K₄] is not biplanar. | A | "join edges force thickness three": a triangle-free subgraph too dense for two planes. The density-overflow pattern: structure forced by an edge count against a capacity. Closest Atlas analogue of the Sidon counting bound. |
| B139 | L2->L5 | T (theorem) | A traceless perturbation enters the zeta ledger at second order. | - |  |
| B140 | L2->L1 | T (theorem) | The projector is Lipschitz while the gap holds; its eigenvectors need not be. | - |  |
| B141 | L4->L6 | V (measured) | A gapped census obeys an area law and ignores the region size. | - |  |
| B142 | L6->L6 | T (theorem) | The cubic form of the volume metric is its Christoffel data; geodesics close in form. | - |  |
| B143 | L6->L3 | T (theorem) | Boundary rates split on the smooth divisor and merge at its corner. | - |  |
| B144 | L3->L2 | T (theorem) | Gluing keeps the resolvent bound when the coupling is small. | - |  |
| B145 | L3->L2 | T (theorem) | The pseudospectrum of a coupled block bulges like √(ε\|μ\|), not ε. | - |  |
| B146 | L4->L5 | T (theorem) | The permutation coboundary constant of the complete complex is k/3. | C | permutation coboundary constant k/3: sharp combinatorial constant, but for group cochains, not difference sets. |
| B147 | L4->L5 | T (theorem) | A cycle’s entropy deficit scales to 2ζ(3). | C | entropy deficit -> 2 zeta(3): deficit language only. |
| B148 | L5->L5 | T (theorem) | Under a tensor product the misses multiply. | - |  |
| B149 | L2->L2 | V (measured) | Apéry’s polynomial sits inside the Catalan transport. | - |  |
| B150 | L6->L7 | T (theorem) | The constant is recovered, not chosen. | - |  |
| B151 | L4->L5 | T (theorem) | The offset is the log-odds of empty against full. | - |  |
| B152 | L4->L5 | T (theorem) | A particle–hole symmetry pins the offset at zero. | - |  |
| B153 | L5->L7 | T (theorem) | The offset is a rapidity: τ = 2 artanh a. | - |  |
| B154 | L4->L5 | T (theorem) | One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant. | - |  |
| B155 | L3->L1 | T (theorem) | On the shape sphere the Gram spectrum is cos²ϑ and 1. | - |  |
| B156 | L3->L5 | T (theorem) | No global most-rigid direction on the shape sphere: the poles sum to χ(S²). | - |  |
| B157 | L5->L7 | T (theorem) | Knot complements carry an integer record; a mirror-symmetric knot records zero. | - |  |
| B158 | L0->L7 | T (theorem) | A large weak value is paid for in success probability. | - |  |
| B159 | L5->L5 | T (theorem) | A path ledger is a potential exactly when every loop is silent. | - |  |
| B160 | L2->L0 | T (theorem) | Common time is a covariant generator equivalence; projector geometry cannot set the seconds. | - |  |
| B161 | L5->L0 | T (theorem) | A hidden preservation shows as a finite return. | - |  |
| B162 | L5->L7 | T (theorem) | Entropy produced = correlation built + heat exported. | - |  |
| B163 | L5->L7 | T (theorem) | A torus knot’s Dirac-time arcs are its eta window. | - |  |
| B164 | L2->L7 | T (theorem) | A static magnetic zero mode cannot source its own field. | - |  |
| B165 | L3->L7 | V (measured) | Tilting the field into the shear trades amplification for stored stress. | - |  |
| B166 | L7->L0 | V (measured) | One ratio, λ/d = 13.96, predicts the vortex growth rates. | - |  |
| B167 | L2->L7 | V (measured) | The dynamo wave is born at an exceptional point. | - |  |
| B168 | L0->L7 | V (measured) | A constant fit to an evolving target overshoots its campaign mean. | - |  |
| B169 | L0->L0 | V (measured) | No counting precision separates the evolving-state parameters. | - |  |
| B170 | L7->L7 | H (reading) | Russell’s universe is the inverse-cube world. | - |  |
| B171 | L1->L2 | T (theorem) | The transport is normal in its own metric; its non-normality belongs to the frame. | - |  |
| B172 | L3->L5 | T (theorem) | The cover keeps a sign the Gram observer cannot see. | - |  |
| B173 | L7->L2 | T (theorem) | Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. | - |  |
| B174 | L5->L7 | V (measured) | A mirror-fixed object keeps only its even readings. | - |  |
| B175 | L3->L7 | T (theorem) | A boundary that returns nothing is a matched load; the horizon is one. | - |  |
| B176 | L5->L7 | T (theorem) | The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH. | - |  |
| B177 | L2->L7 | T (theorem) | The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. | - |  |
| B178 | L2->L5 | V (measured) | Climb or swap: how loops permute a family of exceptional points labels the family. | - |  |
| B179 | L3->L7 | H (reading) | A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. | - |  |
| B180 | L1->L0 | T (theorem) | Fisher information is eight times the shape kinetic energy. | - |  |
| B181 | L3->L7 | V (measured) | Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃. | - |  |
| B182 | L5->L7 | T (theorem) | Delay is not trapping: a slow return and no return differ only in the limit. | - |  |
| B183 | L2->L5 | T (theorem) | Non-normality has an opposite: the energy of the anti-parallel field. | - |  |
| B184 | L2->L6 | T (theorem) | The two books are the halves of one product: a fixed budget and a signed trace form. | - |  |
| B185 | L1->L0 | T (theorem) | Both books are Born sums over the transport. | - |  |
| B186 | L2->L2 | T (theorem) | The sector flip is a quarter turn, and it swaps the two halves. | - |  |
| B187 | L5->L3 | T (theorem) | Odd loops frustrate the opposite; the double cover holds both books as one. | - |  |
| B188 | L1->L7 | T (theorem) | Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. | - |  |
| B189 | L3->L7 | T (theorem) | One scalar edge is one reflecting step. | - |  |
| B190 | L1->L1 | T (theorem) | Every edge obeys a complementarity relation, P² + V² + L² = 1. | - |  |
| B191 | L2->L5 | T (theorem) | A constant is invisible to the connection energy; the opposite records it. | - |  |
| B192 | L4->L4 | T (theorem) | The opposite has a gap exactly when every component holds an odd cycle. | - |  |
| B193 | L3->L5 | T (theorem) | On an odd ring the two books take turns, and together they cut the worst frustration to a quarter. | - |  |
| B194 | L3->L1 | T (theorem) | One loop never frustrates a complex subspace field; two incompatible loops do. | - |  |
| B195 | L5->L2 | T (theorem) | The two ends of one zeta pencil are the two books. | - |  |
| B196 | L2->L5 | T (theorem) | A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. | - |  |
| B197 | L5->L4 | T (theorem) | The triangle’s first prime keeps the cubic record that both books erase. | - |  |
| B198 | L7->L5 | T (theorem) | At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it. | - |  |
| B199 | L3->L3 | T (theorem) | One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. | - |  |
| B200 | L3->L7 | D (derived) | Koide’s relation is the balance of the centered books on one plane. | - |  |
| B201 | L2->L7 | T (theorem) | Along the relaxation flow both books fall, and the total drained is the departure from normality. | - |  |
| B202 | L1->L7 | T (theorem) | Both books are blind to which way an edge runs; the resolvent is not. | - |  |
| B203 | L5->L5 | T (theorem) | The book ratios fix the route; the signs fix the endpoint. | - |  |
| B204 | L4->L5 | T (theorem) | The boundary sets the sign of the offset: it flips when the two residuals trade places. | - |  |
| B205 | L5->L7 | V (measured) | Rice–Mele and Kitaev are opposite chains for the self-dual mode. | - |  |
| B206 | L1->L4 | T (theorem) | Three overlaps of two subspaces, and the books see only the first. | - |  |
| B207 | L3->L7 | H (reading) | The doubled Schwarzschild slice reads as the two books of one scalar edge. | - |  |
| B208 | L4->L5 | T (theorem) | A record moves no faster than twice the square root of the weight. | - |  |
| B209 | L4->L4 | T (theorem) | The bound is tight exactly when the velocity lies along the projected gradient. | - |  |
| B210 | L5->L3 | T (theorem) | Without self-adjointness the bound fails, and S stops being a norm. | - |  |
| B211 | L3->L4 | T (theorem) | Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level. | B | "the census survives as an algebraic identity and nothing more": a bound that fails off the locus where it was proved. Analogy for delta<=2 outside the lifting range. |

Reading protocol. Every card was read at four levels (number, route, grade, hero line). For the 98 cards scoring >= 4 on the keyword sweep
(Sidon, tree, rank, kernel, metric, distance, packing, code, difference, cut, projective, finite field, F2, matrix, count, finite, combinatoric,
golomb, cyclic, modular, permutation, edge, vertex, graph, subgroup, singer, distinct, wall, census, threshold, defect, deficit, rigidity,
saturation, copositive, laminar, constant-weight, Delsarte, LP bound, association scheme, Frobenius, coboundary, complete complex, biplanar,
thickness, join, packing number, dictionary) the equation block and the explanatory paragraph were read too, and two-way links were followed
(D.links, 638 threads) from each of them. The ten grade-C cards were hunted individually: B4, B21, B49, B53, B58, B62, B76, B77, B93, B125;
**B77 is the only one about packing numbers**, and it concerns kissing numbers at a fixed threshold, not difference packings. **None of the ten
grade-C cards maps onto the open band.**
