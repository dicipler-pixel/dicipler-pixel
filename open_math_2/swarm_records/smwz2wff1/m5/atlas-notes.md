# m5 Atlas notes - all 211 cards of Jeromie Beasley's Operator-First Atlas

Source: attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html (3 182 434 bytes).
`const D=` at byte 3057037; blob ends at the first `;` + newline (95161 bytes of JSON after html.unescape).
Extraction verified against results/atlas_web.json: nodes EQUAL, links EQUAL, stats identical
({bridges 211, internal 37, crossing 174, links 638, joins 53, grades T153 V34 D6 C10 H8}).
So the reference extraction is trustworthy; I still rebuilt it from source (`atlas_web_src.json`).

Read: all 211 hero lines (cards.txt), plus the full two-way link neighbourhood (638 links,
verbs builds on/pairs with/feeds/same form as/contrasts/extends/sharpens/cites) of every card
whose hero touches a keyword. Grades: T 153, V 34, D 6, C 10, H 8.

## Honest summary of what the Atlas contains
The Atlas is an operator-first atlas of *operator/quantum geometry*: metric, curvature, transport,
exceptional points, defect/rigidity walls, censuses, packing numbers, coboundary of the complete
complex, Frobenius edges. No card mentions Sidon, Golomb, difference sets, Sidon groups, modular
rulers, Z_v, Singer, Bose-Chowla, or counting of difference classes. The applicability to our
problem is therefore by *operator analogy*: the Atlas names the mechanism (a budget, a wall, a
packing number, a finite certificate, a rigidity/tightness criterion), and those mechanisms have
exact counterparts in the cyclic Sidon problem. I list them below with the counterpart, and I mark
where the analogy is only an analogy.

## The eight bridges I actually used (with the counterpart in Z_v)
- #77 (C, L4>L6) "The dictionary's extremal limit is a packing number." -> C(v) is exactly the
  packing number of the difference dictionary: 16 marks = 120 pairs; (v-1)/2 = 155 classes exist at
  v=311, so the extremal limit is a *packing* of 120 of 155 classes. Route 16-77-76-18 (16: "a
  direction costs one channel"; 18: "a capped capacity forces full dimension"; 76 C: "a degenerate
  point is a count in hiding"). This is the bridge under which my rarity computation sits.
- #133 (T, L1>L4) "The off-diagonal block counts the mixed channels." with #208 (T) "A record moves
  no faster than twice the square root of the weight." -> the parity split. Off-diagonal = the
  even/odd mixed pairs 2eo; the sqrt law is the wall k(k-1) <= v-1 i.e. k ~ sqrt(v). The settled
  parity inequality e(e-1)+o(o-1) <= v/2-1, 2eo <= v/2 is exactly bridge 133 under 208.
- #209 (T) "The bound is tight exactly when the velocity lies along the projected gradient." and
  #60 (T) "Saturation flags a hidden rank-one structure." -> tightness forces structure: equality
  in k(k-1) <= v-1 is the perfect difference set (Singer) regime. Route 209-208-210, 209-60.
  This is the bridge under which the "no naive transfer of a perfect set" facts sit.
- #104 (T) "Silence is certified by finitely many moments." and #132 (T) "A probe set either
  certifies the target or leaves an invisible perturbation." -> finite certificates: 240 directed
  differences certify a 16-mark witness; the negation side is a finite obstruction. Route
  104-103-126-135-161, 132-20-126-130.
- #148 (T) "Under a tensor product the misses multiply." -> *the* bridge for the composition-lemma
  refutation: a product construction multiplies the deficiency, so the product of two Sidon sets
  cannot be Sidon. Route 148-6, 148-134, 148 contrasts 137. My kernel-checked counterexample
  ({0,1} in Z_4, {0,1} in Z_3, product {0,1,4,5} in Z_12) is an instance of 148.
- #92 (T) "The determinant discards exactly one wrap." with #128 (T) "The defect and the branch
  guard share one budget: delta + g^2 <= 4" and #100 (T) "The echo crosses a circle, not a radius
  cutoff." -> the modular-vs-integer distinction that every construction in this problem turns on:
  one wrap (mod v) versus a radius cutoff (integer ruler). Route 92-9-68-78-93-128-178, 100-55-98-101.
- #42 (T) "Interlacing keeps the interior real." -> block/interlacing decomposition (two-block
  cut profile: X, gap, Y). Route 42-3-43-86-121-143.
- #75 (T) "The middle of an ordered spectrum cancels." -> in Z_v the two halves of a difference
  pair {d, v-d} cancel: a realised difference d and v-d are *one* class; collisions in the modular
  world are exactly the pairing d + d' = v. Route 75-73-82.

## Cards whose hero is adjacent to our vocabulary (hunted, with verdicts)
wall: 17,19,55,66,99,121,124,177,179,199 -> the density wall k(k-1) <= v-1 (bridge 208/209 pair).
census: 5,21,106,141,211 -> counting bounds; 5 (H) "without a boundary there is no list to count"
  is the reason a finite modulus v is needed for any census.
defect/deficit: 9,41,128,147 -> defect budgeting; 128 is the budget inequality analogue.
rigidity: 3,156 -> 3 (V) "rigidity diverges as the fourth power" has no counterpart here.
threshold: 95,97 -> threshold profiles; no counterpart (spectral thresholds).
packing: 77 only (grade C).
dictionary: 77 only.
Delsarte / LP bound / association scheme / constant-weight / copositive / laminar / biplanar /
  thickness / join / Frobenius / coboundary / complete complex: only 138 (join edges force
  thickness three), 146 (permutation coboundary constant of the complete complex is k/3),
  198 (Frobenius edge keeps a_p^2). 146 is the only one with a real counterpart: it is a *constant
  attached to the complete complex on k vertices*, i.e. an average over the k(k-1)/2 pairs, which is
  the same object as our 120 pairs; but the Atlas gives no inequality for it that transfers.
rank/kernel: 60,85,112,123 -> 112 "the kernel decides whether the SLD exists" = null-space
  dichotomy; no numerical counterpart.
metric/distance/cut/edge/vertex/graph/permutation/count/finite: all many; only the numeric ones
  (116 "a permutation count is a projector distance", 37 "a finite count makes it finite",
  146, 208, 209) carry content usable here.

## Grade-C hunt (all ten, as required)
4 "One metric, or five coincidences." / 21 "The census is the third face." / 49 "One locus, three
names." / 53 "Two curves, one source." / 58 "A collective cone exceeds its parts." / 62 "The station
travels twice." / 76 "A degenerate point is a count in hiding." / 77 "The dictionary's extremal limit
is a packing number." / 93 "A branch condition is not a positivity condition." / 125 "The trace-log
of the imported form-space operator starts with the Einstein term."
Only 77 and 76 bear on the open band, and only by analogy (packing number / degenerate point as a
hidden count). None of the ten is an open question about Sidon sets.

## Per-card table (n, route src>dst, grade, hero, keyword tags)
The tag field marks hero words from the two keyword lists of the task. Full data in cards.txt.

  1 L1>L2 T Curvature cannot exceed what the metric affords.  [<metric|>]
  2 L2>L2 T Normality is exactly commutation.
  3 L2>L3 V Rigidity diverges as the fourth power.  [<|rigid>]
  4 L1>L3 C One metric, or five coincidences.  [<metric|>]
  5 L3>L4 H Without a boundary there is no list to count.  [<count|bound>]
  6 L4>L5 T Entropy is membership ambiguity, counted.  [<count|>]
  7 L5>L5 T Unit-circle roots are where the integer may step.
  8 L5>L2 V A spectral question becomes a lattice question.
  9 L1>L5 T Around a defect, the winding is what survives.  [<|defect>]
 10 L5>L6 V Memory is stored in the moduli space.
 11 L6>L6 T Volume is a sum of dilogarithms.
 12 L3>L7 T Entropy production is exported misalignment.
 13 L2>L7 V Going around swaps the pair; twice restores it.
 14 L4>L7 H The budget is written on horizons.
 15 L1>L7 V More does not buy proportionally more.
 16 L1>L4 T A direction costs one channel.
 17 L4>L3 V Overflow builds the wall it overflows.  [<|wall>]
 18 L4>L6 T A capped capacity forces full dimension.
 19 L3>L2 T The wall stiffens as fast as it is stressed.  [<|wall>]
 20 L0>L7 T Some questions are closed to their own instrument.
 21 L1>L4 C The census is the third face.  [<|census>]
 22 L1>L2 T Leakage out of a channel is the capacity.
 23 L1>L2 V The bound breaks at any non-Hermiticity.  [<|bound>]
 24 L1>L6 V The gaps cancel in the ledger.  [<edge|>]
 25 L1>L2 T The gaps belong to the susceptibility.
 26 L3>L2 T Coalescence alone is not enough.
 27 L1>L7 T Turning costs, and the geometry says how much.
 28 L1>L1 T It does not need pure states.
 29 L2>L6 T The coefficients meet the classical ones.
 30 L3>L3 T Refraction is kinematics, not force.
 31 L1>L1 T Change has only one place to go.
 32 L1>L2 T The two-band case sits hard against the bound.  [<|bound>]
 33 L1>L7 V It returns a measured topological number.
 34 L3>L6 D A shape space carries a state-space metric.  [<metric|>]
 35 L3>L5 V Phase crosses what amplitude cannot.
 36 L3>L3 T One fold, read three ways.
 37 L4>L7 T A finite count makes it finite.  [<finite/count|>]
 38 L2>L7 T Stress relaxes without touching the spectrum.
 39 L3>L7 T Past the critical angle nothing gets through.
 40 L3>L7 V A prediction placed on the resolution floor.
 41 L2>L7 V A wave born at a defective collision.  [<|defect>]
 42 L2>L3 T Interlacing keeps the interior real.
 43 L6>L1 T The last metric choice is removed.  [<metric|>]
 44 L2>L2 T Five keeps the sectors apart; the small block drives the large one.
 45 L1>L6 T Curvature over a provably flat connection.
 46 L1>L3 T The failure to close is the mechanism.
 47 L3>L7 V The same operator rebuilds the choreography.  [<graph|>]
 48 L3>L2 D The seam is a Schur complement.
 49 L5>L5 C One locus, three names.
 50 L5>L6 V Which factor stops the arc sets the class.
 51 L5>L5 T The whole classification is one comparison.
 52 L5>L5 V The endpoint decides, not the size.
 53 L5>L6 C Two curves, one source.
 54 L1>L2 V Three ways for the bound to fail, and they are nested.  [<|bound>]
 55 L1>L3 T Where the geometry fails is a wall of its own.  [<|wall>]
 56 L1>L3 T A curve and a point do not meet.
 57 L1>L1 T Zero length, and still moving.
 58 L3>L7 C A collective cone exceeds its parts.
 59 L3>L3 H Two cones, deliberately not identified.
 60 L1>L1 T Saturation flags a hidden rank-one structure.  [<rank|saturat>]
 61 L0>L6 T Size and mass cannot scale the same way.
 62 L0>L7 C The station travels twice.
 63 L6>L7 H A rescaling can only be seen as a running.
 64 L2>L2 T One operator, five names.
 65 L2>L1 T Two diagnostics, not two views.
 66 L3>L1 T The wall is branched, and squareness is why.  [<|wall>]
 67 L1>L5 T A record that is a group element.
 68 L2>L5 T Paired spectrum is where the integers come from.
 69 L2>L0 V A gap predicts a rate, and picks the route.
 70 L1>L2 T Two null-space questions, and confusing them costs a programme.
 71 L1>L5 V Distance is blind to orientation; holonomy is not.  [<distance|>]
 72 L2>L1 T The gap is a stiffness.
 73 L2>L1 T An exponent derived, not fitted.
 74 L3>L3 T A degenerate stratum repels.
 75 L2>L5 T The middle of an ordered spectrum cancels.
 76 L3>L4 C A degenerate point is a count in hiding.  [<count|>]
 77 L4>L6 C The dictionary’s extremal limit is a packing number.  [<packing|dictionary>]
 78 L2>L1 T One contour, any function, no eigenvectors.
 79 L5>L1 T When the vector is unavailable, take the phase.
 80 L4>L6 V The running is measured from two sides.
 81 L2>L1 T The transport is flat; the bundle keeps the curvature.
 82 L2>L2 D The recessive constant crosses the collision.
 83 L0>L2 V The frame is part of the instrument.
 84 L2>L3 T Two sectors say what, one says why.
 85 L1>L1 T The real part of a rank-one complex form is never definite.  [<rank/finite|complex>]
 86 L1>L3 T The pairing that pins the geometry shut degenerates on the divisor.
 87 L2>L3 T A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical.
 88 L3>L7 T Shape space is a crystal: uniaxial when protected, biaxial when not.
 89 L5>L7 T Reciprocity breaks at first order; conductance can only see it at second.
 90 L1>L7 T The clock exponent says whether a system is open.
 91 L1>L2 T The licence lapses before the metric degenerates.  [<metric|>]
 92 L2>L5 T The determinant discards exactly one wrap.
 93 L4>L5 C A branch condition is not a positivity condition.
 94 L5>L3 T A ledger that is Lipschitz in the forgiving metric cannot mark a wall.  [<metric/edge|wall>]
 95 L4>L5 T The threshold profile reads the cycle type.  [<|threshold>]
 96 L5>L7 H The gap between the rails is the supply.
 97 L7>L6 T A threshold ratio is a Smith coordinate.  [<|threshold>]
 98 L7>L7 T The atom and the film share an addition law.
 99 L7>L3 T A shell wall separates into two contributions.  [<|wall>]
100 L7>L3 T The echo crosses a circle, not a radius cutoff.  [<cut|>]
101 L7>L0 T The thin end is a shunt with a reference plane.
102 L6>L5 T Ratios need an anchor to recover binding.
103 L4>L2 T Three cumulants recover three transmissions.
104 L5>L0 T Silence is certified by finitely many moments.  [<finite|>]
105 L1>L5 T Discarded products return as an associator.
106 L4>L4 V One more color resolves this blind census.  [<|census>]
107 L5>L7 D A knot does not fix its field loading.  [<field|>]
108 L5>L7 V The same local record can lead to opposite futures.
109 L1>L0 T The moving subspace has a Fisher speed.
110 L1>L2 T A silent direction can change the next response.
111 L2>L7 T The bath reads a response at its own rate.
112 L1>L3 T The kernel decides whether the SLD exists.  [<kernel|>]
113 L2>L1 T The outer gap holds what the inner gap cannot.
114 L1>L1 T The first surviving derivative is still tangent.
115 L7>L3 T Three distances lose the triangle’s orientation.  [<distance|>]
116 L4>L1 T A permutation count is a projector distance.  [<distance/count/permutation|>]
117 L1>L4 T Swaps are the extremal shuffle.
118 L1>L1 D Every spin gives a larger saturated band.  [<|saturat>]
119 L1>L7 T The metric dipole also bends the path.  [<metric|>]
120 L0>L1 V The data decide which grain can be named.
121 L3>L2 T At the coplanar wall the transport splits into a shape pair and three shears.  [<|wall>]
122 L2>L7 T A Jordan block grows before it decays exactly when κ = |μ|/b > 2.
123 L1>L1 T Leave the orthogonal projectors and the overlap can exceed the rank.  [<rank|>]
124 L1>L3 T A metric wall can sit where no eigenvalues meet.  [<metric|wall>]
125 L2>L6 C The trace-log of the imported form-space operator starts with the Einstein term.
126 L2>L0 T The selected trace-log answers every source probe; finitely many fix it.  [<finite|>]
127 L1>L7 T Regularised response caps at 1/η and saturates only on a kernel.  [<kernel|saturat>]
128 L5>L5 T The defect and the branch guard share one budget: δ + g² ≤ 4.  [<|defect>]
129 L1>L7 T Which-path knowledge and visibility are two entries of one Gram.  [<edge|>]
130 L1>L7 T Below the gap, the optical response and the quantum metric share a null space.  [<metric|>]
131 L0>L1 T Two optical readings bound the metric from both sides.  [<metric|bound>]
132 L0>L1 T A probe set either certifies the target or leaves an invisible perturbation.
133 L1>L4 T The off-diagonal block counts the mixed channels.  [<count|>]
134 L2>L1 T A gapped Gram limit selects a line; the minimal solution is that line.
135 L5>L0 T Dual transport conserves the pairing, not the Euclidean metric.  [<metric|>]
136 L2>L1 T The eigenline curvature is certified from the spectrum, and the bands sum to zero.
137 L2>L5 T Non-normality is connection energy.
138 L4>L4 T Join edges force thickness three: C₇[K₄] is not biplanar.  [<edge|biplanar/thickness/join>]
139 L2>L5 T A traceless perturbation enters the zeta ledger at second order.  [<edge|>]
140 L2>L1 T The projector is Lipschitz while the gap holds; its eigenvectors need not be.
141 L4>L6 V A gapped census obeys an area law and ignores the region size.  [<|census>]
142 L6>L6 T The cubic form of the volume metric is its Christoffel data; geodesics close in form.  [<metric|>]
143 L6>L3 T Boundary rates split on the smooth divisor and merge at its corner.  [<|bound>]
144 L3>L2 T Gluing keeps the resolvent bound when the coupling is small.  [<|bound>]
145 L3>L2 T The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε.
146 L4>L5 T The permutation coboundary constant of the complete complex is k/3.  [<permutation|bound/coboundary/complex>]
147 L4>L5 T A cycle’s entropy deficit scales to 2ζ(3).  [<|deficit>]
148 L5>L5 T Under a tensor product the misses multiply.
149 L2>L2 V Apéry’s polynomial sits inside the Catalan transport.
150 L6>L7 T The constant is recovered, not chosen.
151 L4>L5 T The offset is the log-odds of empty against full.
152 L4>L5 T A particle–hole symmetry pins the offset at zero.
153 L5>L7 T The offset is a rapidity: τ = 2 artanh a.
154 L4>L5 T One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant.
155 L3>L1 T On the shape sphere the Gram spectrum is cos²ϑ and 1.
156 L3>L5 T No global most-rigid direction on the shape sphere: the poles sum to χ(S²).  [<|rigid>]
157 L5>L7 T Knot complements carry an integer record; a mirror-symmetric knot records zero.  [<metric|>]
158 L0>L7 T A large weak value is paid for in success probability.
159 L5>L5 T A path ledger is a potential exactly when every loop is silent.  [<edge|>]
160 L2>L0 T Common time is a covariant generator equivalence; projector geometry cannot set the seconds.
161 L5>L0 T A hidden preservation shows as a finite return.  [<finite|>]
162 L5>L7 T Entropy produced = correlation built + heat exported.
163 L5>L7 T A torus knot’s Dirac-time arcs are its eta window.
164 L2>L7 T A static magnetic zero mode cannot source its own field.  [<field|>]
165 L3>L7 V Tilting the field into the shear trades amplification for stored stress.  [<field|>]
166 L7>L0 V One ratio, λ/d = 13.96, predicts the vortex growth rates.
167 L2>L7 V The dynamo wave is born at an exceptional point.
168 L0>L7 V A constant fit to an evolving target overshoots its campaign mean.
169 L0>L0 V No counting precision separates the evolving-state parameters.  [<count|>]
170 L7>L7 H Russell’s universe is the inverse-cube world.
171 L1>L2 T The transport is normal in its own metric; its non-normality belongs to the frame.  [<metric|>]
172 L3>L5 T The cover keeps a sign the Gram observer cannot see.
173 L7>L2 T Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D.
174 L5>L7 V A mirror-fixed object keeps only its even readings.
175 L3>L7 T A boundary that returns nothing is a matched load; the horizon is one.  [<|bound>]
176 L5>L7 T The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH.
177 L2>L7 T The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube.  [<|wall>]
178 L2>L5 V Climb or swap: how loops permute a family of exceptional points labels the family.
179 L3>L7 H A horizon’s static base and the coplanar wall share one fold normal form; only κ differs.  [<|wall>]
180 L1>L0 T Fisher information is eight times the shape kinetic energy.
181 L3>L7 V Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃.
182 L5>L7 T Delay is not trapping: a slow return and no return differ only in the limit.
183 L2>L5 T Non-normality has an opposite: the energy of the anti-parallel field.  [<field|>]
184 L2>L6 T The two books are the halves of one product: a fixed budget and a signed trace form.
185 L1>L0 T Both books are Born sums over the transport.
186 L2>L2 T The sector flip is a quarter turn, and it swaps the two halves.
187 L5>L3 T Odd loops frustrate the opposite; the double cover holds both books as one.
188 L1>L7 T Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5.
189 L3>L7 T One scalar edge is one reflecting step.  [<edge|>]
190 L1>L1 T Every edge obeys a complementarity relation, P² + V² + L² = 1.  [<edge|>]
191 L2>L5 T A constant is invisible to the connection energy; the opposite records it.
192 L4>L4 T The opposite has a gap exactly when every component holds an odd cycle.
193 L3>L5 T On an odd ring the two books take turns, and together they cut the worst frustration to a quarter.  [<cut|>]
194 L3>L1 T One loop never frustrates a complex subspace field; two incompatible loops do.  [<field|complex>]
195 L5>L2 T The two ends of one zeta pencil are the two books.
196 L2>L5 T A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution.
197 L5>L4 T The triangle’s first prime keeps the cubic record that both books erase.
198 L7>L5 T At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it.  [<count/edge|frobenius>]
199 L3>L3 T One wall where the trace form vanishes: the spinning key, critical damping, the ISCO.  [<|wall>]
200 L3>L7 D Koide’s relation is the balance of the centered books on one plane.
201 L2>L7 T Along the relaxation flow both books fall, and the total drained is the departure from normality.
202 L1>L7 T Both books are blind to which way an edge runs; the resolvent is not.  [<edge|>]
203 L5>L5 T The book ratios fix the route; the signs fix the endpoint.
204 L4>L5 T The boundary sets the sign of the offset: it flips when the two residuals trade places.  [<|bound>]
205 L5>L7 V Rice–Mele and Kitaev are opposite chains for the self-dual mode.
206 L1>L4 T Three overlaps of two subspaces, and the books see only the first.
207 L3>L7 H The doubled Schwarzschild slice reads as the two books of one scalar edge.  [<edge|>]
208 L4>L5 T A record moves no faster than twice the square root of the weight.
209 L4>L4 T The bound is tight exactly when the velocity lies along the projected gradient.  [<|bound>]
210 L5>L3 T Without self-adjointness the bound fails, and S stops being a norm.  [<|bound/join>]
211 L3>L4 T Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level.  [<|census/bound>]
