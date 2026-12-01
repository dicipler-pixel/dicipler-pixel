# Atlas census - member m9, swarm smwz2wff1

Source: attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html, embedded JSON blob at byte 3057037 (`const D=`), html-unescaped and json.loads-ed.
Extracted nodes=211 links=638; stats {"bridges": 211, "internal": 37, "crossing": 174, "links": 638, "joins": 53, "grades": {"T": 153, "V": 34, "D": 6, "C": 10, "H": 8}}.
Cross-check: results/atlas_web.json is byte-identical to the blob I extracted (`D==R` True). All 211 cards read.

Fields per card in the blob: n, src, dst, grade, hero. The hero line IS the card text; there is no longer payload for a card.

Legend of applicability tags: S=cyclic Sidon / modular Golomb ; D=difference direction & parity ; K=counting bounds ; P=packing limits ; F=finite certificates ; O=obstruction/wall ; L=lifting / modular wrap ; C=grade-C open card

## Table of all 211 cards

| n | route | grade | hero | tags | why it bears (or not) |
|---|---|---|---|---|---|
| 1 | L1->L2 | T | Curvature cannot exceed what the metric affords. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 2 | L2->L2 | T | Normality is exactly commutation. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 3 | L2->L3 | V | Rigidity diverges as the fourth power. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 4 | L1->L3 | C | One metric, or five coincidences. | S? | grade C; "five coincidences" = the exact failure mode of a Sidon set: a collision of two differences |
| 5 | L3->L4 | H | Without a boundary there is no list to count. | K? | "without a boundary there is no list to count": the modulus is the boundary that makes the census finite |
| 6 | L4->L5 | T | Entropy is membership ambiguity, counted. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 7 | L5->L5 | T | Unit-circle roots are where the integer may step. | S1 | unit-circle roots = units of Z_v; "where the integer may step" = the dilation normal form x->ux (units act on differences) |
| 8 | L5->L2 | V | A spectral question becomes a lattice question. | S? | "a spectral question becomes a lattice question": our problem is exactly a lattice (Z_v) question |
| 9 | L1->L5 | T | Around a defect, the winding is what survives. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 10 | L5->L6 | V | Memory is stored in the moduli space. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 11 | L6->L6 | T | Volume is a sum of dilogarithms. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 12 | L3->L7 | T | Entropy production is exported misalignment. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 13 | L2->L7 | V | Going around swaps the pair; twice restores it. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 14 | L4->L7 | H | The budget is written on horizons. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 15 | L1->L7 | V | More does not buy proportionally more. | K1 | "more does not buy proportionally more": the k^2 ~ v law, k(k-1) <= v-1 |
| 16 | L1->L4 | T | A direction costs one channel. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 17 | L4->L3 | V | Overflow builds the wall it overflows. | K? | "overflow builds the wall it overflows": crossing B(v) is impossible - the wall is the counting bound |
| 18 | L4->L6 | T | A capped capacity forces full dimension. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 19 | L3->L2 | T | The wall stiffens as fast as it is stressed. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 20 | L0->L7 | T | Some questions are closed to their own instrument. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 21 | L1->L4 | C | The census is the third face. | KC | grade C; census card, the counting of a finite object |
| 22 | L1->L2 | T | Leakage out of a channel is the capacity. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 23 | L1->L2 | V | The bound breaks at any non-Hermiticity. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 24 | L1->L6 | V | The gaps cancel in the ledger. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 25 | L1->L2 | T | The gaps belong to the susceptibility. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 26 | L3->L2 | T | Coalescence alone is not enough. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 27 | L1->L7 | T | Turning costs, and the geometry says how much. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 28 | L1->L1 | T | It does not need pure states. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 29 | L2->L6 | T | The coefficients meet the classical ones. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 30 | L3->L3 | T | Refraction is kinematics, not force. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 31 | L1->L1 | T | Change has only one place to go. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 32 | L1->L2 | T | The two-band case sits hard against the bound. | K1 | "the two-band case sits hard against the bound": band structure vs the bound |
| 33 | L1->L7 | V | It returns a measured topological number. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 34 | L3->L6 | D | A shape space carries a state-space metric. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 35 | L3->L5 | V | Phase crosses what amplitude cannot. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 36 | L3->L3 | T | One fold, read three ways. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 37 | L4->L7 | T | A finite count makes it finite. | K1 | "a finite count makes it finite": B(v) is a finite count; delta is defined by one |
| 38 | L2->L7 | T | Stress relaxes without touching the spectrum. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 39 | L3->L7 | T | Past the critical angle nothing gets through. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 40 | L3->L7 | V | A prediction placed on the resolution floor. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 41 | L2->L7 | V | A wave born at a defective collision. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 42 | L2->L3 | T | Interlacing keeps the interior real. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 43 | L6->L1 | T | The last metric choice is removed. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 44 | L2->L2 | T | Five keeps the sectors apart; the small block drives the large one. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 45 | L1->L6 | T | Curvature over a provably flat connection. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 46 | L1->L3 | T | The failure to close is the mechanism. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 47 | L3->L7 | V | The same operator rebuilds the choreography. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 48 | L3->L2 | D | The seam is a Schur complement. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 49 | L5->L5 | C | One locus, three names. | C? | grade C card, no applicable content |
| 50 | L5->L6 | V | Which factor stops the arc sets the class. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 51 | L5->L5 | T | The whole classification is one comparison. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 52 | L5->L5 | V | The endpoint decides, not the size. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 53 | L5->L6 | C | Two curves, one source. | C? | grade C card, no applicable content |
| 54 | L1->L2 | V | Three ways for the bound to fail, and they are nested. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 55 | L1->L3 | T | Where the geometry fails is a wall of its own. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 56 | L1->L3 | T | A curve and a point do not meet. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 57 | L1->L1 | T | Zero length, and still moving. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 58 | L3->L7 | C | A collective cone exceeds its parts. | C? | grade C card, no applicable content |
| 59 | L3->L3 | H | Two cones, deliberately not identified. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 60 | L1->L1 | T | Saturation flags a hidden rank-one structure. | S2 | saturation: the equality case k(k-1)=v-1 exists only at Singer parameters; saturating Sidon sets are projective lines |
| 61 | L0->L6 | T | Size and mass cannot scale the same way. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 62 | L0->L7 | C | The station travels twice. | C? | grade C card, no applicable content |
| 63 | L6->L7 | H | A rescaling can only be seen as a running. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 64 | L2->L2 | T | One operator, five names. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 65 | L2->L1 | T | Two diagnostics, not two views. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 66 | L3->L1 | T | The wall is branched, and squareness is why. | O1 | walls are branched and "squareness is why": Bruck-Ryser-Chowla square condition k-lambda square, the classical nonexistence wall |
| 67 | L1->L5 | T | A record that is a group element. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 68 | L2->L5 | T | Paired spectrum is where the integers come from. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 69 | L2->L0 | V | A gap predicts a rate, and picks the route. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 70 | L1->L2 | T | Two null-space questions, and confusing them costs a programme. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 71 | L1->L5 | V | Distance is blind to orientation; holonomy is not. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 72 | L2->L1 | T | The gap is a stiffness. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 73 | L2->L1 | T | An exponent derived, not fitted. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 74 | L3->L3 | T | A degenerate stratum repels. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 75 | L2->L5 | T | The middle of an ordered spectrum cancels. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 76 | L3->L4 | C | A degenerate point is a count in hiding. | OC | grade C; a degenerate point is a count in hiding: the perfect (saturating) case hides a count |
| 77 | L4->L6 | C | The dictionary’s extremal limit is a packing number. | PKC | grade C; "the extremal limit is a packing number": C(v) IS a packing number of the difference-distinct family |
| 78 | L2->L1 | T | One contour, any function, no eigenvectors. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 79 | L5->L1 | T | When the vector is unavailable, take the phase. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 80 | L4->L6 | V | The running is measured from two sides. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 81 | L2->L1 | T | The transport is flat; the bundle keeps the curvature. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 82 | L2->L2 | D | The recessive constant crosses the collision. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 83 | L0->L2 | V | The frame is part of the instrument. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 84 | L2->L3 | T | Two sectors say what, one says why. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 85 | L1->L1 | T | The real part of a rank-one complex form is never definite. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 86 | L1->L3 | T | The pairing that pins the geometry shut degenerates on the divisor. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 87 | L2->L3 | T | A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 88 | L3->L7 | T | Shape space is a crystal: uniaxial when protected, biaxial when not. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 89 | L5->L7 | T | Reciprocity breaks at first order; conductance can only see it at second. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 90 | L1->L7 | T | The clock exponent says whether a system is open. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 91 | L1->L2 | T | The licence lapses before the metric degenerates. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 92 | L2->L5 | T | The determinant discards exactly one wrap. | L1 | "the determinant discards exactly one wrap": the mod-v wrap that the lifting lemma has to control |
| 93 | L4->L5 | C | A branch condition is not a positivity condition. | C? | grade C card, no applicable content |
| 94 | L5->L3 | T | A ledger that is Lipschitz in the forgiving metric cannot mark a wall. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 95 | L4->L5 | T | The threshold profile reads the cycle type. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 96 | L5->L7 | H | The gap between the rails is the supply. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 97 | L7->L6 | T | A threshold ratio is a Smith coordinate. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 98 | L7->L7 | T | The atom and the film share an addition law. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 99 | L7->L3 | T | A shell wall separates into two contributions. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 100 | L7->L3 | T | The echo crosses a circle, not a radius cutoff. | S? | "crosses a circle": the cyclic group Z_v |
| 101 | L7->L0 | T | The thin end is a shunt with a reference plane. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 102 | L6->L5 | T | Ratios need an anchor to recover binding. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 103 | L4->L2 | T | Three cumulants recover three transmissions. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 104 | L5->L0 | T | Silence is certified by finitely many moments. | F1 | "silence is certified by finitely many moments": a finite certificate (240 differences) certifies the global property |
| 105 | L1->L5 | T | Discarded products return as an associator. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 106 | L4->L4 | V | One more color resolves this blind census. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 107 | L5->L7 | D | A knot does not fix its field loading. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 108 | L5->L7 | V | The same local record can lead to opposite futures. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 109 | L1->L0 | T | The moving subspace has a Fisher speed. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 110 | L1->L2 | T | A silent direction can change the next response. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 111 | L2->L7 | T | The bath reads a response at its own rate. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 112 | L1->L3 | T | The kernel decides whether the SLD exists. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 113 | L2->L1 | T | The outer gap holds what the inner gap cannot. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 114 | L1->L1 | T | The first surviving derivative is still tangent. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 115 | L7->L3 | T | Three distances lose the triangle’s orientation. | D1 | "three distances lose the triangle orientation": distances vs directed differences - the sign/direction loss |
| 116 | L4->L1 | T | A permutation count is a projector distance. | K? | a permutation count is a distance: counting by a distance statistic |
| 117 | L1->L4 | T | Swaps are the extremal shuffle. | K? | "swaps are the extremal shuffle": extremal counting |
| 118 | L1->L1 | D | Every spin gives a larger saturated band. | K1 | "every spin gives a larger saturated band": the band structure where B(v) is constant is a saturated band |
| 119 | L1->L7 | T | The metric dipole also bends the path. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 120 | L0->L1 | V | The data decide which grain can be named. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 121 | L3->L2 | T | At the coplanar wall the transport splits into a shape pair and three shears. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 122 | L2->L7 | T | A Jordan block grows before it decays exactly when κ = \|μ\|/b > 2. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 123 | L1->L1 | T | Leave the orthogonal projectors and the overlap can exceed the rank. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 124 | L1->L3 | T | A metric wall can sit where no eigenvalues meet. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 125 | L2->L6 | C | The trace-log of the imported form-space operator starts with the Einstein term. | C? | grade C card, no applicable content |
| 126 | L2->L0 | T | The selected trace-log answers every source probe; finitely many fix it. | F1 | "finitely many fix it": finite determining set |
| 127 | L1->L7 | T | Regularised response caps at 1/η and saturates only on a kernel. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 128 | L5->L5 | T | The defect and the branch guard share one budget: δ + g² ≤ 4. | D1 | "the defect and the branch guard share one budget": two competing difference budgets - exactly the even/odd budget pair |
| 129 | L1->L7 | T | Which-path knowledge and visibility are two entries of one Gram. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 130 | L1->L7 | T | Below the gap, the optical response and the quantum metric share a null space. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 131 | L0->L1 | T | Two optical readings bound the metric from both sides. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 132 | L0->L1 | T | A probe set either certifies the target or leaves an invisible perturbation. | F1 | "a probe set either certifies the target or leaves an invisible perturbation": completeness of a certificate |
| 133 | L1->L4 | T | The off-diagonal block counts the mixed channels. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 134 | L2->L1 | T | A gapped Gram limit selects a line; the minimal solution is that line. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 135 | L5->L0 | T | Dual transport conserves the pairing, not the Euclidean metric. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 136 | L2->L1 | T | The eigenline curvature is certified from the spectrum, and the bands sum to zero. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 137 | L2->L5 | T | Non-normality is connection energy. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 138 | L4->L4 | T | Join edges force thickness three: C₇[K₄] is not biplanar. | O1 | finite nonexistence certificate by exhaustive case analysis (C7[K4] not biplanar): template for a rigorous small negative |
| 139 | L2->L5 | T | A traceless perturbation enters the zeta ledger at second order. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 140 | L2->L1 | T | The projector is Lipschitz while the gap holds; its eigenvectors need not be. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 141 | L4->L6 | V | A gapped census obeys an area law and ignores the region size. | K? | census obeys an area law: census scaling |
| 142 | L6->L6 | T | The cubic form of the volume metric is its Christoffel data; geodesics close in form. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 143 | L6->L3 | T | Boundary rates split on the smooth divisor and merge at its corner. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 144 | L3->L2 | T | Gluing keeps the resolvent bound when the coupling is small. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 145 | L3->L2 | T | The pseudospectrum of a coupled block bulges like √(ε\|μ\|), not ε. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 146 | L4->L5 | T | The permutation coboundary constant of the complete complex is k/3. | K? | exact combinatorial constant k/3 for the complete complex: exact constants for complete structures |
| 147 | L4->L5 | T | A cycle’s entropy deficit scales to 2ζ(3). | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 148 | L5->L5 | T | Under a tensor product the misses multiply. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 149 | L2->L2 | V | Apéry’s polynomial sits inside the Catalan transport. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 150 | L6->L7 | T | The constant is recovered, not chosen. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 151 | L4->L5 | T | The offset is the log-odds of empty against full. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 152 | L4->L5 | T | A particle–hole symmetry pins the offset at zero. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 153 | L5->L7 | T | The offset is a rapidity: τ = 2 artanh a. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 154 | L4->L5 | T | One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 155 | L3->L1 | T | On the shape sphere the Gram spectrum is cos²ϑ and 1. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 156 | L3->L5 | T | No global most-rigid direction on the shape sphere: the poles sum to χ(S²). | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 157 | L5->L7 | T | Knot complements carry an integer record; a mirror-symmetric knot records zero. | D2 | "a mirror-symmetric knot records zero": mirror (negation) fixed differences record zero |
| 158 | L0->L7 | T | A large weak value is paid for in success probability. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 159 | L5->L5 | T | A path ledger is a potential exactly when every loop is silent. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 160 | L2->L0 | T | Common time is a covariant generator equivalence; projector geometry cannot set the seconds. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 161 | L5->L0 | T | A hidden preservation shows as a finite return. | S1 | "a hidden preservation shows as a finite return": hidden symmetry = affine/unital symmetry of a difference set |
| 162 | L5->L7 | T | Entropy produced = correlation built + heat exported. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 163 | L5->L7 | T | A torus knot’s Dirac-time arcs are its eta window. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 164 | L2->L7 | T | A static magnetic zero mode cannot source its own field. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 165 | L3->L7 | V | Tilting the field into the shear trades amplification for stored stress. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 166 | L7->L0 | V | One ratio, λ/d = 13.96, predicts the vortex growth rates. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 167 | L2->L7 | V | The dynamo wave is born at an exceptional point. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 168 | L0->L7 | V | A constant fit to an evolving target overshoots its campaign mean. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 169 | L0->L0 | V | No counting precision separates the evolving-state parameters. | K2 | "no counting precision separates...": the counting bound B(v) alone does not force attainment, delta>0 is possible |
| 170 | L7->L7 | H | Russell’s universe is the inverse-cube world. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 171 | L1->L2 | T | The transport is normal in its own metric; its non-normality belongs to the frame. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 172 | L3->L5 | T | The cover keeps a sign the Gram observer cannot see. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 173 | L7->L2 | T | Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 174 | L5->L7 | V | A mirror-fixed object keeps only its even readings. | D2 | "a mirror-fixed object keeps only its even readings": the mirror d -> -d has a fixed point iff v is even - the v/2 obstruction |
| 175 | L3->L7 | T | A boundary that returns nothing is a matched load; the horizon is one. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 176 | L5->L7 | T | The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 177 | L2->L7 | T | The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 178 | L2->L5 | V | Climb or swap: how loops permute a family of exceptional points labels the family. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 179 | L3->L7 | H | A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 180 | L1->L0 | T | Fisher information is eight times the shape kinetic energy. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 181 | L3->L7 | V | Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 182 | L5->L7 | T | Delay is not trapping: a slow return and no return differ only in the limit. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 183 | L2->L5 | T | Non-normality has an opposite: the energy of the anti-parallel field. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 184 | L2->L6 | T | The two books are the halves of one product: a fixed budget and a signed trace form. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 185 | L1->L0 | T | Both books are Born sums over the transport. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 186 | L2->L2 | T | The sector flip is a quarter turn, and it swaps the two halves. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 187 | L5->L3 | T | Odd loops frustrate the opposite; the double cover holds both books as one. | D1 | "odd loops frustrate the opposite": parity of v controls the anti-symmetric part |
| 188 | L1->L7 | T | Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 189 | L3->L7 | T | One scalar edge is one reflecting step. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 190 | L1->L1 | T | Every edge obeys a complementarity relation, P² + V² + L² = 1. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 191 | L2->L5 | T | A constant is invisible to the connection energy; the opposite records it. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 192 | L4->L4 | T | The opposite has a gap exactly when every component holds an odd cycle. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 193 | L3->L5 | T | On an odd ring the two books take turns, and together they cut the worst frustration to a quarter. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 194 | L3->L1 | T | One loop never frustrates a complex subspace field; two incompatible loops do. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 195 | L5->L2 | T | The two ends of one zeta pencil are the two books. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 196 | L2->L5 | T | A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 197 | L5->L4 | T | The triangle’s first prime keeps the cubic record that both books erase. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 198 | L7->L5 | T | At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 199 | L3->L3 | T | One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 200 | L3->L7 | D | Koide’s relation is the balance of the centered books on one plane. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 201 | L2->L7 | T | Along the relaxation flow both books fall, and the total drained is the departure from normality. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 202 | L1->L7 | T | Both books are blind to which way an edge runs; the resolvent is not. | D1 | "blind to which way an edge runs; the resolvent is not": undirected distance vs directed difference |
| 203 | L5->L5 | T | The book ratios fix the route; the signs fix the endpoint. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 204 | L4->L5 | T | The boundary sets the sign of the offset: it flips when the two residuals trade places. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 205 | L5->L7 | V | Rice–Mele and Kitaev are opposite chains for the self-dual mode. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 206 | L1->L4 | T | Three overlaps of two subspaces, and the books see only the first. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 207 | L3->L7 | H | The doubled Schwarzschild slice reads as the two books of one scalar edge. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 208 | L4->L5 | T | A record moves no faster than twice the square root of the weight. | K1 | "no faster than twice the square root of the weight": the sqrt(v) law for a record (mark) count |
| 209 | L4->L4 | T | The bound is tight exactly when the velocity lies along the projected gradient. | S2 | "the bound is tight exactly when ...": tightness characterisation = delta(v)=0 exactly at Singer parameters |
| 210 | L5->L3 | T | Without self-adjointness the bound fails, and S stops being a norm. | - | no bearing: spectral/geometric content, no combinatorial difference structure |
| 211 | L3->L4 | T | Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level. | K2 | "off the orthogonal locus the census has no quarter bound": without the parity (orthogonality) split no half-budget bound |
