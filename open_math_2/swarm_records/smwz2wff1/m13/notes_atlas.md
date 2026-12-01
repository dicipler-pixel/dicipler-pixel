# m13 — Atlas census: all 211 bridge cards read (hero + full body)

Source: attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html.
Extraction: `const D=` JSON blob at unescaped byte 3046693 of the HTML-unescaped document (3,182,434 raw bytes).
211 nodes, 638 links, stats {bridges 211, internal 37, crossing 174, joins 53, grades T153 V34 D6 C10 H8}.
My independent extraction is byte-identical to results/atlas_web.json (checked: nodes, links, have, stats all equal).

Keyword screen over hero+equation+math+body (211 cards): sidon 0, code 0, golomb 0, cyclic 0, subgroup 0, singer 0,
F2 0, combinatoric 0, copositive 0, laminar 0, delsarte 0, association 0, tree 1 (B194, a spanning tree),
packing 1 (B77, kissing number), projective 1 (B118, complex projective space), modular 1 (B106, modular evaluation),
distinct 4 (ordinary language), permutation 6, difference 16 (all ordinary language: 'difference' as a comparison).

## Verdict

**No Atlas bridge is about Sidon sets, modular Golomb rulers, difference sets, finite-field combinatorics, or
rank-kernel quadratic forms.** The 211 cards are operator-first statements in non-Hermitian spectral theory,
quantum metric/geometry, shape space and knot invariants. Nothing in the Atlas bears on the open problem as
mathematical content, and the 638 link threads do not reach such content either (I followed links both ways
from every keyword hit: B15 B21 B37 B60 B77 B106 B116 B117 B118 B138 B146 B190 B194 B208 B209 and their
in/out neighbourhoods). The honest count is therefore: 211 cards read, 0 applicable as content, 18 carrying a
method-level (not mathematical) adjacency, listed below with what each actually says. Every construction and obstruction in results_m13.md is justified by
mathematics, not by a bridge; where I name a bridge it is an analogy and I say so.

## The eighteen method-adjacent cards (what each actually says, and what it does/does not give)

- **B5** [L3 → L4, reading] *Without a boundary there is no list to count.* — reading; 'no boundary, no list to count' = the census needs a modulus boundary; analogy only
- **B15** [L1 → L7, measured] *More does not buy proportionally more.* — measured; sublinear returns: analogue of k(k-1) <= v-1 giving k ~ sqrt(v), no transfer
- **B21** [L1 → L4, conjecture] *The census is the third face.* — conjecture; census as third face; no combinatorial content for difference sets
- **B37** [L4 → L7, theorem] *A finite count makes it finite.* — theorem; finite rank/projection: finite certificate idea, shape only
- **B60** [L1 → L1, theorem] *Saturation flags a hidden rank-one structure.* — theorem; saturation => hidden rank-one structure; analogy: equality in a bound forces structure
- **B77** [L4 → L6, conjecture] *The dictionary’s extremal limit is a packing number.* — CONJECTURE, closest card: threshold count vs EXACT extremal maximum; says sharpening a counting statement to an exact maximum rests on moving records. This is exactly B(v) (count) vs C(v) (exact Sidon number) and why delta(v) is the interesting quantity
- **B106** [L4 → L4, measured] *One more color resolves this blind census.* — measured; one differing residue certifies difference, an equal residue certifies nothing: exactly the certificate logic (a collision refutes, absence of collision proves nothing)
- **B116** [L4 → L1, theorem] *A permutation count is a projector distance.* — theorem; count vs arrangement (Hamming count vs cycle structure); analogy: 240 differences vs their 120 negation pairs
- **B117** [L1 → L4, theorem] *Swaps are the extremal shuffle.* — theorem; swaps are the extremal shuffle: extremal case of a metric sandwich; analogy only
- **B118** [L1 → L1, derived] *Every spin gives a larger saturated band.* — derived; equality does not count levels; analogy to Singer equality at v=q^2+q+1 only
- **B128** [L5 → L5, theorem] *The defect and the branch guard share one budget: δ + g² ≤ 4.* — theorem; a budget identity delta + g^2 <= 4; none
- **B138** [L4 → L4, theorem] *Join edges force thickness three: C₇[K₄] is not biplanar.* — THEOREM, closest method card: a counting inequality (|E(H)| > 4N-8) plus a structural argument makes an embedding impossible - the same shape as the counting obstruction v >= k(k-1)+1 and the mod-9 second-moment obstruction
- **B146** [L4 → L5, theorem] *The permutation coboundary constant of the complete complex is k/3.* — theorem; base seed + balanced replication attaining a constant at every multiple: the replication pattern, NOT a valid Sidon product (see results_m13.md 4.4)
- **B184** [L2 → L6, theorem] *The two books are the halves of one product: a fixed budget and a signed trace form.* — theorem; two books; none
- **B190** [L1 → L1, theorem] *Every edge obeys a complementarity relation, P² + V² + L² = 1.* — theorem; complementarity budget; none
- **B194** [L3 → L1, theorem] *One loop never frustrates a complex subspace field; two incompatible loops do.* — theorem; uses a spanning tree; 'tree' is a graph tree, none
- **B208** [L4 → L5, theorem] *A record moves no faster than twice the square root of the weight.* — theorem; Cauchy-Schwarz bound + equality case; pattern of a bound with a sharp equality characterisation
- **B209** [L4 → L4, theorem] *The bound is tight exactly when the velocity lies along the projected gradient.* — theorem; saturation characterisation; pattern only

## Full census (n, route, grade, hero, bearing)

  1 L1->L2 T | Curvature cannot exceed what the metric affords. | no bearing on Sidon/MGR/difference sets
  2 L2->L2 T | Normality is exactly commutation. | no bearing on Sidon/MGR/difference sets
  3 L2->L3 V | Rigidity diverges as the fourth power. | no bearing on Sidon/MGR/difference sets
  4 L1->L3 C | One metric, or five coincidences. | no bearing on Sidon/MGR/difference sets
  5 L3->L4 H | Without a boundary there is no list to count. | reading; 'no boundary, no list to count' = the census needs a modulus boundary; analogy only
  6 L4->L5 T | Entropy is membership ambiguity, counted. | no bearing on Sidon/MGR/difference sets
  7 L5->L5 T | Unit-circle roots are where the integer may step. | no bearing on Sidon/MGR/difference sets
  8 L5->L2 V | A spectral question becomes a lattice question. | no bearing on Sidon/MGR/difference sets
  9 L1->L5 T | Around a defect, the winding is what survives. | no bearing on Sidon/MGR/difference sets
 10 L5->L6 V | Memory is stored in the moduli space. | no bearing on Sidon/MGR/difference sets
 11 L6->L6 T | Volume is a sum of dilogarithms. | no bearing on Sidon/MGR/difference sets
 12 L3->L7 T | Entropy production is exported misalignment. | no bearing on Sidon/MGR/difference sets
 13 L2->L7 V | Going around swaps the pair; twice restores it. | no bearing on Sidon/MGR/difference sets
 14 L4->L7 H | The budget is written on horizons. | no bearing on Sidon/MGR/difference sets
 15 L1->L7 V | More does not buy proportionally more. | measured; sublinear returns: analogue of k(k-1) <= v-1 giving k ~ sqrt(v), no transfer
 16 L1->L4 T | A direction costs one channel. | no bearing on Sidon/MGR/difference sets
 17 L4->L3 V | Overflow builds the wall it overflows. | no bearing on Sidon/MGR/difference sets
 18 L4->L6 T | A capped capacity forces full dimension. | no bearing on Sidon/MGR/difference sets
 19 L3->L2 T | The wall stiffens as fast as it is stressed. | no bearing on Sidon/MGR/difference sets
 20 L0->L7 T | Some questions are closed to their own instrument. | no bearing on Sidon/MGR/difference sets
 21 L1->L4 C | The census is the third face. | conjecture; census as third face; no combinatorial content for difference sets
 22 L1->L2 T | Leakage out of a channel is the capacity. | no bearing on Sidon/MGR/difference sets
 23 L1->L2 V | The bound breaks at any non-Hermiticity. | no bearing on Sidon/MGR/difference sets
 24 L1->L6 V | The gaps cancel in the ledger. | no bearing on Sidon/MGR/difference sets
 25 L1->L2 T | The gaps belong to the susceptibility. | no bearing on Sidon/MGR/difference sets
 26 L3->L2 T | Coalescence alone is not enough. | no bearing on Sidon/MGR/difference sets
 27 L1->L7 T | Turning costs, and the geometry says how much. | no bearing on Sidon/MGR/difference sets
 28 L1->L1 T | It does not need pure states. | no bearing on Sidon/MGR/difference sets
 29 L2->L6 T | The coefficients meet the classical ones. | no bearing on Sidon/MGR/difference sets
 30 L3->L3 T | Refraction is kinematics, not force. | no bearing on Sidon/MGR/difference sets
 31 L1->L1 T | Change has only one place to go. | no bearing on Sidon/MGR/difference sets
 32 L1->L2 T | The two-band case sits hard against the bound. | no bearing on Sidon/MGR/difference sets
 33 L1->L7 V | It returns a measured topological number. | no bearing on Sidon/MGR/difference sets
 34 L3->L6 D | A shape space carries a state-space metric. | no bearing on Sidon/MGR/difference sets
 35 L3->L5 V | Phase crosses what amplitude cannot. | no bearing on Sidon/MGR/difference sets
 36 L3->L3 T | One fold, read three ways. | no bearing on Sidon/MGR/difference sets
 37 L4->L7 T | A finite count makes it finite. | theorem; finite rank/projection: finite certificate idea, shape only
 38 L2->L7 T | Stress relaxes without touching the spectrum. | no bearing on Sidon/MGR/difference sets
 39 L3->L7 T | Past the critical angle nothing gets through. | no bearing on Sidon/MGR/difference sets
 40 L3->L7 V | A prediction placed on the resolution floor. | no bearing on Sidon/MGR/difference sets
 41 L2->L7 V | A wave born at a defective collision. | no bearing on Sidon/MGR/difference sets
 42 L2->L3 T | Interlacing keeps the interior real. | no bearing on Sidon/MGR/difference sets
 43 L6->L1 T | The last metric choice is removed. | no bearing on Sidon/MGR/difference sets
 44 L2->L2 T | Five keeps the sectors apart; the small block drives the large one. | no bearing on Sidon/MGR/difference sets
 45 L1->L6 T | Curvature over a provably flat connection. | no bearing on Sidon/MGR/difference sets
 46 L1->L3 T | The failure to close is the mechanism. | no bearing on Sidon/MGR/difference sets
 47 L3->L7 V | The same operator rebuilds the choreography. | no bearing on Sidon/MGR/difference sets
 48 L3->L2 D | The seam is a Schur complement. | no bearing on Sidon/MGR/difference sets
 49 L5->L5 C | One locus, three names. | no bearing on Sidon/MGR/difference sets
 50 L5->L6 V | Which factor stops the arc sets the class. | no bearing on Sidon/MGR/difference sets
 51 L5->L5 T | The whole classification is one comparison. | no bearing on Sidon/MGR/difference sets
 52 L5->L5 V | The endpoint decides, not the size. | no bearing on Sidon/MGR/difference sets
 53 L5->L6 C | Two curves, one source. | no bearing on Sidon/MGR/difference sets
 54 L1->L2 V | Three ways for the bound to fail, and they are nested. | no bearing on Sidon/MGR/difference sets
 55 L1->L3 T | Where the geometry fails is a wall of its own. | no bearing on Sidon/MGR/difference sets
 56 L1->L3 T | A curve and a point do not meet. | no bearing on Sidon/MGR/difference sets
 57 L1->L1 T | Zero length, and still moving. | no bearing on Sidon/MGR/difference sets
 58 L3->L7 C | A collective cone exceeds its parts. | no bearing on Sidon/MGR/difference sets
 59 L3->L3 H | Two cones, deliberately not identified. | no bearing on Sidon/MGR/difference sets
 60 L1->L1 T | Saturation flags a hidden rank-one structure. | theorem; saturation => hidden rank-one structure; analogy: equality in a bound forces structure
 61 L0->L6 T | Size and mass cannot scale the same way. | no bearing on Sidon/MGR/difference sets
 62 L0->L7 C | The station travels twice. | no bearing on Sidon/MGR/difference sets
 63 L6->L7 H | A rescaling can only be seen as a running. | no bearing on Sidon/MGR/difference sets
 64 L2->L2 T | One operator, five names. | no bearing on Sidon/MGR/difference sets
 65 L2->L1 T | Two diagnostics, not two views. | no bearing on Sidon/MGR/difference sets
 66 L3->L1 T | The wall is branched, and squareness is why. | no bearing on Sidon/MGR/difference sets
 67 L1->L5 T | A record that is a group element. | no bearing on Sidon/MGR/difference sets
 68 L2->L5 T | Paired spectrum is where the integers come from. | no bearing on Sidon/MGR/difference sets
 69 L2->L0 V | A gap predicts a rate, and picks the route. | no bearing on Sidon/MGR/difference sets
 70 L1->L2 T | Two null-space questions, and confusing them costs a programme. | no bearing on Sidon/MGR/difference sets
 71 L1->L5 V | Distance is blind to orientation; holonomy is not. | no bearing on Sidon/MGR/difference sets
 72 L2->L1 T | The gap is a stiffness. | no bearing on Sidon/MGR/difference sets
 73 L2->L1 T | An exponent derived, not fitted. | no bearing on Sidon/MGR/difference sets
 74 L3->L3 T | A degenerate stratum repels. | no bearing on Sidon/MGR/difference sets
 75 L2->L5 T | The middle of an ordered spectrum cancels. | no bearing on Sidon/MGR/difference sets
 76 L3->L4 C | A degenerate point is a count in hiding. | no bearing on Sidon/MGR/difference sets
 77 L4->L6 C | The dictionary’s extremal limit is a packing number. | CONJECTURE, closest card: threshold count vs EXACT extremal maximum; says sharpening a counting statement to an exact maximum rests on moving records. This is exactly B(v) (count) vs C(v) (exact Sidon number) and why delta(v) is the interesting quantity
 78 L2->L1 T | One contour, any function, no eigenvectors. | no bearing on Sidon/MGR/difference sets
 79 L5->L1 T | When the vector is unavailable, take the phase. | no bearing on Sidon/MGR/difference sets
 80 L4->L6 V | The running is measured from two sides. | no bearing on Sidon/MGR/difference sets
 81 L2->L1 T | The transport is flat; the bundle keeps the curvature. | no bearing on Sidon/MGR/difference sets
 82 L2->L2 D | The recessive constant crosses the collision. | no bearing on Sidon/MGR/difference sets
 83 L0->L2 V | The frame is part of the instrument. | no bearing on Sidon/MGR/difference sets
 84 L2->L3 T | Two sectors say what, one says why. | no bearing on Sidon/MGR/difference sets
 85 L1->L1 T | The real part of a rank-one complex form is never definite. | no bearing on Sidon/MGR/difference sets
 86 L1->L3 T | The pairing that pins the geometry shut degenerates on the divisor. | no bearing on Sidon/MGR/difference sets
 87 L2->L3 T | A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. | no bearing on Sidon/MGR/difference sets
 88 L3->L7 T | Shape space is a crystal: uniaxial when protected, biaxial when not. | no bearing on Sidon/MGR/difference sets
 89 L5->L7 T | Reciprocity breaks at first order; conductance can only see it at second. | no bearing on Sidon/MGR/difference sets
 90 L1->L7 T | The clock exponent says whether a system is open. | no bearing on Sidon/MGR/difference sets
 91 L1->L2 T | The licence lapses before the metric degenerates. | no bearing on Sidon/MGR/difference sets
 92 L2->L5 T | The determinant discards exactly one wrap. | no bearing on Sidon/MGR/difference sets
 93 L4->L5 C | A branch condition is not a positivity condition. | no bearing on Sidon/MGR/difference sets
 94 L5->L3 T | A ledger that is Lipschitz in the forgiving metric cannot mark a wall. | no bearing on Sidon/MGR/difference sets
 95 L4->L5 T | The threshold profile reads the cycle type. | no bearing on Sidon/MGR/difference sets
 96 L5->L7 H | The gap between the rails is the supply. | no bearing on Sidon/MGR/difference sets
 97 L7->L6 T | A threshold ratio is a Smith coordinate. | no bearing on Sidon/MGR/difference sets
 98 L7->L7 T | The atom and the film share an addition law. | no bearing on Sidon/MGR/difference sets
 99 L7->L3 T | A shell wall separates into two contributions. | no bearing on Sidon/MGR/difference sets
100 L7->L3 T | The echo crosses a circle, not a radius cutoff. | no bearing on Sidon/MGR/difference sets
101 L7->L0 T | The thin end is a shunt with a reference plane. | no bearing on Sidon/MGR/difference sets
102 L6->L5 T | Ratios need an anchor to recover binding. | no bearing on Sidon/MGR/difference sets
103 L4->L2 T | Three cumulants recover three transmissions. | no bearing on Sidon/MGR/difference sets
104 L5->L0 T | Silence is certified by finitely many moments. | no bearing on Sidon/MGR/difference sets
105 L1->L5 T | Discarded products return as an associator. | no bearing on Sidon/MGR/difference sets
106 L4->L4 V | One more color resolves this blind census. | measured; one differing residue certifies difference, an equal residue certifies nothing: exactly the certificate logic (a collision refutes, absence of collision proves nothing)
107 L5->L7 D | A knot does not fix its field loading. | no bearing on Sidon/MGR/difference sets
108 L5->L7 V | The same local record can lead to opposite futures. | no bearing on Sidon/MGR/difference sets
109 L1->L0 T | The moving subspace has a Fisher speed. | no bearing on Sidon/MGR/difference sets
110 L1->L2 T | A silent direction can change the next response. | no bearing on Sidon/MGR/difference sets
111 L2->L7 T | The bath reads a response at its own rate. | no bearing on Sidon/MGR/difference sets
112 L1->L3 T | The kernel decides whether the SLD exists. | no bearing on Sidon/MGR/difference sets
113 L2->L1 T | The outer gap holds what the inner gap cannot. | no bearing on Sidon/MGR/difference sets
114 L1->L1 T | The first surviving derivative is still tangent. | no bearing on Sidon/MGR/difference sets
115 L7->L3 T | Three distances lose the triangle’s orientation. | no bearing on Sidon/MGR/difference sets
116 L4->L1 T | A permutation count is a projector distance. | theorem; count vs arrangement (Hamming count vs cycle structure); analogy: 240 differences vs their 120 negation pairs
117 L1->L4 T | Swaps are the extremal shuffle. | theorem; swaps are the extremal shuffle: extremal case of a metric sandwich; analogy only
118 L1->L1 D | Every spin gives a larger saturated band. | derived; equality does not count levels; analogy to Singer equality at v=q^2+q+1 only
119 L1->L7 T | The metric dipole also bends the path. | no bearing on Sidon/MGR/difference sets
120 L0->L1 V | The data decide which grain can be named. | no bearing on Sidon/MGR/difference sets
121 L3->L2 T | At the coplanar wall the transport splits into a shape pair and three shears. | no bearing on Sidon/MGR/difference sets
122 L2->L7 T | A Jordan block grows before it decays exactly when κ = |μ|/b > 2. | no bearing on Sidon/MGR/difference sets
123 L1->L1 T | Leave the orthogonal projectors and the overlap can exceed the rank. | no bearing on Sidon/MGR/difference sets
124 L1->L3 T | A metric wall can sit where no eigenvalues meet. | no bearing on Sidon/MGR/difference sets
125 L2->L6 C | The trace-log of the imported form-space operator starts with the Einstein term. | no bearing on Sidon/MGR/difference sets
126 L2->L0 T | The selected trace-log answers every source probe; finitely many fix it. | no bearing on Sidon/MGR/difference sets
127 L1->L7 T | Regularised response caps at 1/η and saturates only on a kernel. | no bearing on Sidon/MGR/difference sets
128 L5->L5 T | The defect and the branch guard share one budget: δ + g² ≤ 4. | theorem; a budget identity delta + g^2 <= 4; none
129 L1->L7 T | Which-path knowledge and visibility are two entries of one Gram. | no bearing on Sidon/MGR/difference sets
130 L1->L7 T | Below the gap, the optical response and the quantum metric share a null space. | no bearing on Sidon/MGR/difference sets
131 L0->L1 T | Two optical readings bound the metric from both sides. | no bearing on Sidon/MGR/difference sets
132 L0->L1 T | A probe set either certifies the target or leaves an invisible perturbation. | no bearing on Sidon/MGR/difference sets
133 L1->L4 T | The off-diagonal block counts the mixed channels. | no bearing on Sidon/MGR/difference sets
134 L2->L1 T | A gapped Gram limit selects a line; the minimal solution is that line. | no bearing on Sidon/MGR/difference sets
135 L5->L0 T | Dual transport conserves the pairing, not the Euclidean metric. | no bearing on Sidon/MGR/difference sets
136 L2->L1 T | The eigenline curvature is certified from the spectrum, and the bands sum to zero. | no bearing on Sidon/MGR/difference sets
137 L2->L5 T | Non-normality is connection energy. | no bearing on Sidon/MGR/difference sets
138 L4->L4 T | Join edges force thickness three: C₇[K₄] is not biplanar. | THEOREM, closest method card: a counting inequality (|E(H)| > 4N-8) plus a structural argument makes an embedding impossible - the same shape as the counting obstruction v >= k(k-1)+1 and the mod-9 second-moment obstruction
139 L2->L5 T | A traceless perturbation enters the zeta ledger at second order. | no bearing on Sidon/MGR/difference sets
140 L2->L1 T | The projector is Lipschitz while the gap holds; its eigenvectors need not be. | no bearing on Sidon/MGR/difference sets
141 L4->L6 V | A gapped census obeys an area law and ignores the region size. | no bearing on Sidon/MGR/difference sets
142 L6->L6 T | The cubic form of the volume metric is its Christoffel data; geodesics close in form. | no bearing on Sidon/MGR/difference sets
143 L6->L3 T | Boundary rates split on the smooth divisor and merge at its corner. | no bearing on Sidon/MGR/difference sets
144 L3->L2 T | Gluing keeps the resolvent bound when the coupling is small. | no bearing on Sidon/MGR/difference sets
145 L3->L2 T | The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε. | no bearing on Sidon/MGR/difference sets
146 L4->L5 T | The permutation coboundary constant of the complete complex is k/3. | theorem; base seed + balanced replication attaining a constant at every multiple: the replication pattern, NOT a valid Sidon product (see results_m13.md 4.4)
147 L4->L5 T | A cycle’s entropy deficit scales to 2ζ(3). | no bearing on Sidon/MGR/difference sets
148 L5->L5 T | Under a tensor product the misses multiply. | no bearing on Sidon/MGR/difference sets
149 L2->L2 V | Apéry’s polynomial sits inside the Catalan transport. | no bearing on Sidon/MGR/difference sets
150 L6->L7 T | The constant is recovered, not chosen. | no bearing on Sidon/MGR/difference sets
151 L4->L5 T | The offset is the log-odds of empty against full. | no bearing on Sidon/MGR/difference sets
152 L4->L5 T | A particle–hole symmetry pins the offset at zero. | no bearing on Sidon/MGR/difference sets
153 L5->L7 T | The offset is a rapidity: τ = 2 artanh a. | no bearing on Sidon/MGR/difference sets
154 L4->L5 T | One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant. | no bearing on Sidon/MGR/difference sets
155 L3->L1 T | On the shape sphere the Gram spectrum is cos²ϑ and 1. | no bearing on Sidon/MGR/difference sets
156 L3->L5 T | No global most-rigid direction on the shape sphere: the poles sum to χ(S²). | no bearing on Sidon/MGR/difference sets
157 L5->L7 T | Knot complements carry an integer record; a mirror-symmetric knot records zero. | no bearing on Sidon/MGR/difference sets
158 L0->L7 T | A large weak value is paid for in success probability. | no bearing on Sidon/MGR/difference sets
159 L5->L5 T | A path ledger is a potential exactly when every loop is silent. | no bearing on Sidon/MGR/difference sets
160 L2->L0 T | Common time is a covariant generator equivalence; projector geometry cannot set the seconds. | no bearing on Sidon/MGR/difference sets
161 L5->L0 T | A hidden preservation shows as a finite return. | no bearing on Sidon/MGR/difference sets
162 L5->L7 T | Entropy produced = correlation built + heat exported. | no bearing on Sidon/MGR/difference sets
163 L5->L7 T | A torus knot’s Dirac-time arcs are its eta window. | no bearing on Sidon/MGR/difference sets
164 L2->L7 T | A static magnetic zero mode cannot source its own field. | no bearing on Sidon/MGR/difference sets
165 L3->L7 V | Tilting the field into the shear trades amplification for stored stress. | no bearing on Sidon/MGR/difference sets
166 L7->L0 V | One ratio, λ/d = 13.96, predicts the vortex growth rates. | no bearing on Sidon/MGR/difference sets
167 L2->L7 V | The dynamo wave is born at an exceptional point. | no bearing on Sidon/MGR/difference sets
168 L0->L7 V | A constant fit to an evolving target overshoots its campaign mean. | no bearing on Sidon/MGR/difference sets
169 L0->L0 V | No counting precision separates the evolving-state parameters. | no bearing on Sidon/MGR/difference sets
170 L7->L7 H | Russell’s universe is the inverse-cube world. | no bearing on Sidon/MGR/difference sets
171 L1->L2 T | The transport is normal in its own metric; its non-normality belongs to the frame. | no bearing on Sidon/MGR/difference sets
172 L3->L5 T | The cover keeps a sign the Gram observer cannot see. | no bearing on Sidon/MGR/difference sets
173 L7->L2 T | Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. | no bearing on Sidon/MGR/difference sets
174 L5->L7 V | A mirror-fixed object keeps only its even readings. | no bearing on Sidon/MGR/difference sets
175 L3->L7 T | A boundary that returns nothing is a matched load; the horizon is one. | no bearing on Sidon/MGR/difference sets
176 L5->L7 T | The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH. | no bearing on Sidon/MGR/difference sets
177 L2->L7 T | The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. | no bearing on Sidon/MGR/difference sets
178 L2->L5 V | Climb or swap: how loops permute a family of exceptional points labels the family. | no bearing on Sidon/MGR/difference sets
179 L3->L7 H | A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. | no bearing on Sidon/MGR/difference sets
180 L1->L0 T | Fisher information is eight times the shape kinetic energy. | no bearing on Sidon/MGR/difference sets
181 L3->L7 V | Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃. | no bearing on Sidon/MGR/difference sets
182 L5->L7 T | Delay is not trapping: a slow return and no return differ only in the limit. | no bearing on Sidon/MGR/difference sets
183 L2->L5 T | Non-normality has an opposite: the energy of the anti-parallel field. | no bearing on Sidon/MGR/difference sets
184 L2->L6 T | The two books are the halves of one product: a fixed budget and a signed trace form. | theorem; two books; none
185 L1->L0 T | Both books are Born sums over the transport. | no bearing on Sidon/MGR/difference sets
186 L2->L2 T | The sector flip is a quarter turn, and it swaps the two halves. | no bearing on Sidon/MGR/difference sets
187 L5->L3 T | Odd loops frustrate the opposite; the double cover holds both books as one. | no bearing on Sidon/MGR/difference sets
188 L1->L7 T | Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. | no bearing on Sidon/MGR/difference sets
189 L3->L7 T | One scalar edge is one reflecting step. | no bearing on Sidon/MGR/difference sets
190 L1->L1 T | Every edge obeys a complementarity relation, P² + V² + L² = 1. | theorem; complementarity budget; none
191 L2->L5 T | A constant is invisible to the connection energy; the opposite records it. | no bearing on Sidon/MGR/difference sets
192 L4->L4 T | The opposite has a gap exactly when every component holds an odd cycle. | no bearing on Sidon/MGR/difference sets
193 L3->L5 T | On an odd ring the two books take turns, and together they cut the worst frustration to a quarter. | no bearing on Sidon/MGR/difference sets
194 L3->L1 T | One loop never frustrates a complex subspace field; two incompatible loops do. | theorem; uses a spanning tree; 'tree' is a graph tree, none
195 L5->L2 T | The two ends of one zeta pencil are the two books. | no bearing on Sidon/MGR/difference sets
196 L2->L5 T | A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. | no bearing on Sidon/MGR/difference sets
197 L5->L4 T | The triangle’s first prime keeps the cubic record that both books erase. | no bearing on Sidon/MGR/difference sets
198 L7->L5 T | At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it. | no bearing on Sidon/MGR/difference sets
199 L3->L3 T | One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. | no bearing on Sidon/MGR/difference sets
200 L3->L7 D | Koide’s relation is the balance of the centered books on one plane. | no bearing on Sidon/MGR/difference sets
201 L2->L7 T | Along the relaxation flow both books fall, and the total drained is the departure from normality. | no bearing on Sidon/MGR/difference sets
202 L1->L7 T | Both books are blind to which way an edge runs; the resolvent is not. | no bearing on Sidon/MGR/difference sets
203 L5->L5 T | The book ratios fix the route; the signs fix the endpoint. | no bearing on Sidon/MGR/difference sets
204 L4->L5 T | The boundary sets the sign of the offset: it flips when the two residuals trade places. | no bearing on Sidon/MGR/difference sets
205 L5->L7 V | Rice–Mele and Kitaev are opposite chains for the self-dual mode. | no bearing on Sidon/MGR/difference sets
206 L1->L4 T | Three overlaps of two subspaces, and the books see only the first. | no bearing on Sidon/MGR/difference sets
207 L3->L7 H | The doubled Schwarzschild slice reads as the two books of one scalar edge. | no bearing on Sidon/MGR/difference sets
208 L4->L5 T | A record moves no faster than twice the square root of the weight. | theorem; Cauchy-Schwarz bound + equality case; pattern of a bound with a sharp equality characterisation
209 L4->L4 T | The bound is tight exactly when the velocity lies along the projected gradient. | theorem; saturation characterisation; pattern only
210 L5->L3 T | Without self-adjointness the bound fails, and S stops being a norm. | no bearing on Sidon/MGR/difference sets
211 L3->L4 T | Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level. | no bearing on Sidon/MGR/difference sets
