# Atlas notes: every one of the 211 cards

Read: all 211 cards' hero lines, route, grade, equation, `why it holds`, `how to cross`, `closed when`, and link chips (extracted from the single-file HTML with `work/parse_cards.py`, stripping the inline SVG figures); 43 cards additionally read in full and hand-annotated below. `work/cards.json` holds the extracted text of all 211.

Automated flags: S=Sidon/Golomb/cyclic/modular/difference/permutation, K=rank/kernel/matrix/Gram, T=tree/graph/edge/vertex, B=count/bound/capacity/threshold, P=packing/code/dictionary, C=finite/certificate, X=combinatorics/design/Frobenius/subgroup/projective. Flags are keyword hits in the full card text; they are **not** claims of relevance -- the hand verdict column is.

| B# | route | grade | hero | flags | hand verdict |
|---|---|---|---|---|---|
| B1 | L1 → L2 | T | Curvature cannot exceed what the metric affords. | K5 T1 B2 C3 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B2 | L2 → L2 | T | Normality is exactly commutation. | K2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B3 | L2 → L3 | V | Rigidity diverges as the fourth power. | K4 C2 | rigidity ~ 1/cos^4: a measured power law. No transfer. |
| B4 | L1 → L3 | C | One metric, or five coincidences. | K1 C1 | 'one metric, or five coincidences' (conjecture): no transfer. |
| B5 | L3 → L4 | H | Without a boundary there is no list to count. | K2 B3 C1 | without a boundary there is no list to count: the census needs a boundary. Conceptual: a finite modulus is what makes the difference census finite. |
| B6 | L4 → L5 | T | Entropy is membership ambiguity, counted. | K2 B3 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B7 | L5 → L5 | T | Unit-circle roots are where the integer may step. | K2 T1 B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B8 | L5 → L2 | V | A spectral question becomes a lattice question. | K2 B1 C3 | eigenvalue = 2*pi*dist(holonomy, Z^2): a lattice-distance formula. Conceptual analogue: a Sidon set in Z_v is a set whose difference multiset hits each residue at most once -- the modulus is the lattice. |
| B9 | L1 → L5 | T | Around a defect, the winding is what survives. | K1 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B10 | L5 → L6 | V | Memory is stored in the moduli space. | B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B11 | L6 → L6 | T | Volume is a sum of dilogarithms. | B1 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B12 | L3 → L7 | T | Entropy production is exported misalignment. | K1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B13 | L2 → L7 | V | Going around swaps the pair; twice restores it. | K2 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B14 | L4 → L7 | H | The budget is written on horizons. | B2 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B15 | L1 → L7 | V | More does not buy proportionally more. | T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B16 | L1 → L4 | T | A direction costs one channel. | S1 K5 T1 B4 P2 C2 X3 | distinctness is a threshold (sin^2 theta >= eps); a census of directions = a census of differences. Method transfers: the counting bound B(v) is a threshold statement, the extremal value C(v) is not. |
| B17 | L4 → L3 | V | Overflow builds the wall it overflows. | K4 B5 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B18 | L4 → L6 | T | A capped capacity forces full dimension. | B5 P2 C1 | capped capacity forces a dimension bound: exponential demand vs capacity C_0 gives a logarithmic deficit. Counting-genre only. |
| B19 | L3 → L2 | T | The wall stiffens as fast as it is stressed. | K1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B20 | L0 → L7 | T | Some questions are closed to their own instrument. | K1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B21 | L1 → L4 | C | The census is the third face. | K3 T1 B3 C1 | 'the census is the third face' (conjecture): no transfer. |
| B22 | L1 → L2 | T | Leakage out of a channel is the capacity. | K2 B2 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B23 | L1 → L2 | V | The bound breaks at any non-Hermiticity. | K2 B1 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B24 | L1 → L6 | V | The gaps cancel in the ledger. | K1 T1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B25 | L1 → L2 | T | The gaps belong to the susceptibility. | K2 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B26 | L3 → L2 | T | Coalescence alone is not enough. | K3 B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B27 | L1 → L7 | T | Turning costs, and the geometry says how much. | B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B28 | L1 → L1 | T | It does not need pure states. | K5 T2 B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B29 | L2 → L6 | T | The coefficients meet the classical ones. | K1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B30 | L3 → L3 | T | Refraction is kinematics, not force. | K1 T1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B31 | L1 → L1 | T | Change has only one place to go. | K2 T1 B1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B32 | L1 → L2 | T | The two-band case sits hard against the bound. | K1 B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B33 | L1 → L7 | V | It returns a measured topological number. | K1 T1 B1 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B34 | L3 → L6 | D | A shape space carries a state-space metric. | K2 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B35 | L3 → L5 | V | Phase crosses what amplitude cannot. | K3 T2 B1 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B36 | L3 → L3 | T | One fold, read three ways. | K3 T1 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B37 | L4 → L7 | T | A finite count makes it finite. | S1 K2 T1 B3 C2 X1 | a finite count makes the operator finite rank: finiteness bookkeeping only. |
| B38 | L2 → L7 | T | Stress relaxes without touching the spectrum. | K2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B39 | L3 → L7 | T | Past the critical angle nothing gets through. | C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B40 | L3 → L7 | V | A prediction placed on the resolution floor. | C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B41 | L2 → L7 | V | A wave born at a defective collision. | K1 T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B42 | L2 → L3 | T | Interlacing keeps the interior real. | K4 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B43 | L6 → L1 | T | The last metric choice is removed. | K1 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B44 | L2 → L2 | T | Five keeps the sectors apart; the small block drives the large one. | K2 B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B45 | L1 → L6 | T | Curvature over a provably flat connection. | K2 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B46 | L1 → L3 | T | The failure to close is the mechanism. | K2 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B47 | L3 → L7 | V | The same operator rebuilds the choreography. | T2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B48 | L3 → L2 | D | The seam is a Schur complement. | K2 B1 C4 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B49 | L5 → L5 | C | One locus, three names. | S1 B1 C1 X1 | 'one locus, three names' (conjecture): no transfer. |
| B50 | L5 → L6 | V | Which factor stops the arc sets the class. | C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B51 | L5 → L5 | T | The whole classification is one comparison. | C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B52 | L5 → L5 | V | The endpoint decides, not the size. | B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B53 | L5 → L6 | C | Two curves, one source. | B1 C2 | 'two curves, one source' (conjecture): no transfer. |
| B54 | L1 → L2 | V | Three ways for the bound to fail, and they are nested. | K2 B2 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B55 | L1 → L3 | T | Where the geometry fails is a wall of its own. | K2 B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B56 | L1 → L3 | T | A curve and a point do not meet. | K1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B57 | L1 → L1 | T | Zero length, and still moving. | K3 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B58 | L3 → L7 | C | A collective cone exceeds its parts. | T1 B1 C2 X1 | joining is subadditive; the composite carries less obstruction than its parts. Nearest thing to a 'product construction' statement in the atlas, and it is a strict inequality, not an identity. It does not give a Sidon product. |
| B59 | L3 → L3 | H | Two cones, deliberately not identified. | C1 | two cones deliberately not identified: 'a word that happens to fit is not a bridge'. Read as a warning: the Sidon problem is not the operator geometry of the other cards. |
| B60 | L1 → L1 | T | Saturation flags a hidden rank-one structure. | K3 B2 C2 | saturation flags hidden rank-one structure: equality in a bound is a structural statement. Analogue: equality k(k-1)=v-1 in the counting bound forces a perfect difference set (Singer/Bose-Chowla). |
| B61 | L0 → L6 | T | Size and mass cannot scale the same way. | B1 P1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B62 | L0 → L7 | C | The station travels twice. | B1 C1 | 'the station travels twice' (conjecture): no transfer. |
| B63 | L6 → L7 | H | A rescaling can only be seen as a running. | K2 B2 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B64 | L2 → L2 | T | One operator, five names. | K4 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B65 | L2 → L1 | T | Two diagnostics, not two views. | K2 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B66 | L3 → L1 | T | The wall is branched, and squareness is why. | K2 T2 B1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B67 | L1 → L5 | T | A record that is a group element. | K3 T3 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B68 | L2 → L5 | T | Paired spectrum is where the integers come from. | K1 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B69 | L2 → L0 | V | A gap predicts a rate, and picks the route. | K3 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B70 | L1 → L2 | T | Two null-space questions, and confusing them costs a programme. | K4 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B71 | L1 → L5 | V | Distance is blind to orientation; holonomy is not. | K3 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B72 | L2 → L1 | T | The gap is a stiffness. | K3 B2 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B73 | L2 → L1 | T | An exponent derived, not fitted. | K1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B74 | L3 → L3 | T | A degenerate stratum repels. | K1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B75 | L2 → L5 | T | The middle of an ordered spectrum cancels. | K1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B76 | L3 → L4 | C | A degenerate point is a count in hiding. | B3 P2 C1 | a degenerate point is a count in hiding (unfolding). No transfer. |
| B77 | L4 → L6 | C | The dictionary’s extremal limit is a packing number. | B4 P3 C1 | THE most directly relevant card: 'threshold statements are safe; extremal ones sit on a moving floor' -- exactly the B(v) (counting, safe) vs C(v) (extremal, open) split of delta(v)=B(v)-C(v). No construction transfers. |
| B78 | L2 → L1 | T | One contour, any function, no eigenvectors. | K2 T1 C4 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B79 | L5 → L1 | T | When the vector is unavailable, take the phase. | K2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B80 | L4 → L6 | V | The running is measured from two sides. | B3 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B81 | L2 → L1 | T | The transport is flat; the bundle keeps the curvature. | K2 B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B82 | L2 → L2 | D | The recessive constant crosses the collision. | K1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B83 | L0 → L2 | V | The frame is part of the instrument. | K1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B84 | L2 → L3 | T | Two sectors say what, one says why. | K1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B85 | L1 → L1 | T | The real part of a rank-one complex form is never definite. | K3 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B86 | L1 → L3 | T | The pairing that pins the geometry shut degenerates on the divisor. | K3 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B87 | L2 → L3 | T | A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical. | K1 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B88 | L3 → L7 | T | Shape space is a crystal: uniaxial when protected, biaxial when not. | K1 T2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B89 | L5 → L7 | T | Reciprocity breaks at first order; conductance can only see it at second. | K1 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B90 | L1 → L7 | T | The clock exponent says whether a system is open. | K2 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B91 | L1 → L2 | T | The licence lapses before the metric degenerates. | K2 B2 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B92 | L2 → L5 | T | The determinant discards exactly one wrap. | K1 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B93 | L4 → L5 | C | A branch condition is not a positivity condition. | K1 B3 C3 X1 | branch condition vs positivity condition (Atiyah-Patodi-Singer); nothing transfers. |
| B94 | L5 → L3 | T | A ledger that is Lipschitz in the forgiving metric cannot mark a wall. | S1 K2 T1 B3 C2 X2 | — (no transfer: operator/spectral geometry; read hero above) |
| B95 | L4 → L5 | T | The threshold profile reads the cycle type. | S1 K3 T2 B3 C1 X3 | a cycle's Gram spectrum is 2 sin^2(pi k/L); the threshold profile reads the cycle type. Cyclic-spectral; adjacent only. |
| B96 | L5 → L7 | H | The gap between the rails is the supply. | T1 B3 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B97 | L7 → L6 | T | A threshold ratio is a Smith coordinate. | T1 B3 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B98 | L7 → L7 | T | The atom and the film share an addition law. | T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B99 | L7 → L3 | T | A shell wall separates into two contributions. | B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B100 | L7 → L3 | T | The echo crosses a circle, not a radius cutoff. | B2 C3 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B101 | L7 → L0 | T | The thin end is a shunt with a reference plane. | K1 B2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B102 | L6 → L5 | T | Ratios need an anchor to recover binding. | K1 T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B103 | L4 → L2 | T | Three cumulants recover three transmissions. | B3 C4 | — (no transfer: operator/spectral geometry; read hero above) |
| B104 | L5 → L0 | T | Silence is certified by finitely many moments. | K2 B1 C5 | finitely many moments (q of them, Cayley-Hamilton) certify silence exactly. Same genre as 'k(k-1) differences decide Sidon-ness'. |
| B105 | L1 → L5 | T | Discarded products return as an associator. | K2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B106 | L4 → L4 | V | One more color resolves this blind census. | S1 B1 C3 | certificate principle: 'a single differing residue certifies difference; an equal residue certifies nothing'. Transfers exactly: one repeated difference refutes Sidon-ness; a complete difference table certifies it. (This is the principle behind every computation in this report.) |
| B107 | L5 → L7 | D | A knot does not fix its field loading. | B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B108 | L5 → L7 | V | The same local record can lead to opposite futures. | C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B109 | L1 → L0 | T | The moving subspace has a Fisher speed. | K4 T1 B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B110 | L1 → L2 | T | A silent direction can change the next response. | K2 T1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B111 | L2 → L7 | T | The bath reads a response at its own rate. | C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B112 | L1 → L3 | T | The kernel decides whether the SLD exists. | K4 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B113 | L2 → L1 | T | The outer gap holds what the inner gap cannot. | K3 B1 C3 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B114 | L1 → L1 | T | The first surviving derivative is still tangent. | K2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B115 | L7 → L3 | T | Three distances lose the triangle’s orientation. | K4 T2 C1 X3 | — (no transfer: operator/spectral geometry; read hero above) |
| B116 | L4 → L1 | T | A permutation count is a projector distance. | S1 K3 T2 B2 C2 X1 | permutation <-> projector distance; a cycle of length k contributes k/2 to //P_U-P_V//_F^2. Cyclic-cycle algebra relevant to 'cyclic' questions, not to Sidon sets. |
| B117 | L1 → L4 | T | Swaps are the extremal shuffle. | S1 K3 T1 B4 C2 X1 | swaps are the extremal shuffle: equality in d_H/2 <= L^2/n <= (pi^2/8) d_H exactly when every cycle has length 1 or 2. An equality-characterisation of the same genre as 'Singer sets are the perfect/difference-set equality case'. |
| B118 | L1 → L1 | D | Every spin gives a larger saturated band. | K1 B2 C1 X1 | structured families (degree-2j Veronese) saturate both geometric bounds at every point: the atlas's own example of 'a structured family meets the bound'. The analogue here is Singer/Bose-Chowla difference sets meeting k(k-1)=v-1. |
| B119 | L1 → L7 | T | The metric dipole also bends the path. | K1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B120 | L0 → L1 | V | The data decide which grain can be named. | K4 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B121 | L3 → L2 | T | At the coplanar wall the transport splits into a shape pair and three shears. | K4 T1 C2 X2 | — (no transfer: operator/spectral geometry; read hero above) |
| B122 | L2 → L7 | T | A Jordan block grows before it decays exactly when κ = /μ//b > 2. | K2 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B123 | L1 → L1 | T | Leave the orthogonal projectors and the overlap can exceed the rank. | K3 T1 B1 C3 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B124 | L1 → L3 | T | A metric wall can sit where no eigenvalues meet. | K3 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B125 | L2 → L6 | C | The trace-log of the imported form-space operator starts with the Einstein term. | K2 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B126 | L2 → L0 | T | The selected trace-log answers every source probe; finitely many fix it. | K4 T2 C4 X1 | finitely many probes recover the subspace; a ledger that can be probed. Certificate principle again. |
| B127 | L1 → L7 | T | Regularised response caps at 1/η and saturates only on a kernel. | K2 B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B128 | L5 → L5 | T | The defect and the branch guard share one budget: δ + g² ≤ 4. | K1 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B129 | L1 → L7 | T | Which-path knowledge and visibility are two entries of one Gram. | K5 T1 B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B130 | L1 → L7 | T | Below the gap, the optical response and the quantum metric share a null space. | B1 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B131 | L0 → L1 | T | Two optical readings bound the metric from both sides. | K1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B132 | L0 → L1 | T | A probe set either certifies the target or leaves an invisible perturbation. | K2 B1 C4 X1 | either a probe set certifies the target or it leaves an invisible perturbation. Certificate principle. |
| B133 | L1 → L4 | T | The off-diagonal block counts the mixed channels. | K4 B5 C1 X1 | the off-diagonal block counts the mixed channels, <= //B//_F^2/(eps(1-eps)): a Markov-type counting bound. Counting genre. |
| B134 | L2 → L1 | T | A gapped Gram limit selects a line; the minimal solution is that line. | K4 B1 P1 C1 | a gapped Gram limit selects a line; the minimal solution is that line (Casoratian/continued-fraction). Continued-fraction asymptotics; nothing for Sidon sets. |
| B135 | L5 → L0 | T | Dual transport conserves the pairing, not the Euclidean metric. | K1 B1 C4 | — (no transfer: operator/spectral geometry; read hero above) |
| B136 | L2 → L1 | T | The eigenline curvature is certified from the spectrum, and the bands sum to zero. | K3 C3 | — (no transfer: operator/spectral geometry; read hero above) |
| B137 | L2 → L5 | T | Non-normality is connection energy. | K1 T4 C2 X2 | — (no transfer: operator/spectral geometry; read hero above) |
| B138 | L4 → L4 | T | Join edges force thickness three: C₇[K₄] is not biplanar. | T3 B3 C1 X4 | the only card with a genuine combinatorial counting bound: triangle-free planar /E/<=2N-4, biplanar 4N-8, join edges nr^2>4nr-8 => Theta(C_n[K_r])>=3. Same double-counting genre as k(k-1)<=v-1; no transfer of the statement. |
| B139 | L2 → L5 | T | A traceless perturbation enters the zeta ledger at second order. | T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B140 | L2 → L1 | T | The projector is Lipschitz while the gap holds; its eigenvectors need not be. | K2 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B141 | L4 → L6 | V | A gapped census obeys an area law and ignores the region size. | K1 B4 C2 | gapped census obeys an area law: a counting/decay statement, no transfer. |
| B142 | L6 → L6 | T | The cubic form of the volume metric is its Christoffel data; geodesics close in form. | K1 B1 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B143 | L6 → L3 | T | Boundary rates split on the smooth divisor and merge at its corner. | K3 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B144 | L3 → L2 | T | Gluing keeps the resolvent bound when the coupling is small. | B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B145 | L3 → L2 | T | The pseudospectrum of a coupled block bulges like √(ε/μ/), not ε. | K1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B146 | L4 → L5 | T | The permutation coboundary constant of the complete complex is k/3. | S1 T2 B4 C1 X3 | permutation coboundary constant k/3 = min <= mean, plus the replication rule N(alpha[q])=q^3 N, D(alpha[q])=q^2 D. This multiplicative replication is the atlas's nearest analogue of a 'product' of certificates -- and it does NOT transfer to Sidon sets: see theory.md, Lemma P is false. |
| B147 | L4 → L5 | T | A cycle’s entropy deficit scales to 2ζ(3). | S1 K3 B3 C2 X2 | cycle entropy deficit -> 2 zeta(3); spectral sums over a cycle. Adjacent only. |
| B148 | L5 → L5 | T | Under a tensor product the misses multiply. | K3 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B149 | L2 → L2 | V | Apéry’s polynomial sits inside the Catalan transport. | K1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B150 | L6 → L7 | T | The constant is recovered, not chosen. | S1 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B151 | L4 → L5 | T | The offset is the log-odds of empty against full. | B3 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B152 | L4 → L5 | T | A particle–hole symmetry pins the offset at zero. | K1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B153 | L5 → L7 | T | The offset is a rapidity: τ = 2 artanh a. | T1 B2 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B154 | L4 → L5 | T | One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant. | K2 T1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B155 | L3 → L1 | T | On the shape sphere the Gram spectrum is cos²ϑ and 1. | K3 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B156 | L3 → L5 | T | No global most-rigid direction on the shape sphere: the poles sum to χ(S²). | K2 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B157 | L5 → L7 | T | Knot complements carry an integer record; a mirror-symmetric knot records zero. | K1 T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B158 | L0 → L7 | T | A large weak value is paid for in success probability. | B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B159 | L5 → L5 | T | A path ledger is a potential exactly when every loop is silent. | T3 B1 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B160 | L2 → L0 | T | Common time is a covariant generator equivalence; projector geometry cannot set the seconds. | K2 C4 | — (no transfer: operator/spectral geometry; read hero above) |
| B161 | L5 → L0 | T | A hidden preservation shows as a finite return. | K1 B1 C4 | — (no transfer: operator/spectral geometry; read hero above) |
| B162 | L5 → L7 | T | Entropy produced = correlation built + heat exported. | T1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B163 | L5 → L7 | T | A torus knot’s Dirac-time arcs are its eta window. | K1 T1 B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B164 | L2 → L7 | T | A static magnetic zero mode cannot source its own field. | C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B165 | L3 → L7 | V | Tilting the field into the shear trades amplification for stored stress. | K1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B166 | L7 → L0 | V | One ratio, λ/d = 13.96, predicts the vortex growth rates. | C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B167 | L2 → L7 | V | The dynamo wave is born at an exceptional point. | S1 K1 T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B168 | L0 → L7 | V | A constant fit to an evolving target overshoots its campaign mean. | B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B169 | L0 → L0 | V | No counting precision separates the evolving-state parameters. | K1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B170 | L7 → L7 | H | Russell’s universe is the inverse-cube world. | T1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B171 | L1 → L2 | T | The transport is normal in its own metric; its non-normality belongs to the frame. | K4 T1 C1 X2 | — (no transfer: operator/spectral geometry; read hero above) |
| B172 | L3 → L5 | T | The cover keeps a sign the Gram observer cannot see. | K2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B173 | L7 → L2 | T | Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D. | K2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B174 | L5 → L7 | V | A mirror-fixed object keeps only its even readings. | K1 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B175 | L3 → L7 | T | A boundary that returns nothing is a matched load; the horizon is one. | T1 B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B176 | L5 → L7 | T | The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/T H . | K1 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B177 | L2 → L7 | T | The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube. | K1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B178 | L2 → L5 | V | Climb or swap: how loops permute a family of exceptional points labels the family. | S1 K1 B1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B179 | L3 → L7 | H | A horizon’s static base and the coplanar wall share one fold normal form; only κ differs. | T2 B1 C2 | — (no transfer: operator/spectral geometry; read hero above) |
| B180 | L1 → L0 | T | Fisher information is eight times the shape kinetic energy. | K2 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B181 | L3 → L7 | V | Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃. | K2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B182 | L5 → L7 | T | Delay is not trapping: a slow return and no return differ only in the limit. | B1 C5 | — (no transfer: operator/spectral geometry; read hero above) |
| B183 | L2 → L5 | T | Non-normality has an opposite: the energy of the anti-parallel field. | K1 T3 C2 X3 | — (no transfer: operator/spectral geometry; read hero above) |
| B184 | L2 → L6 | T | The two books are the halves of one product: a fixed budget and a signed trace form. | K3 T3 C3 X2 | — (no transfer: operator/spectral geometry; read hero above) |
| B185 | L1 → L0 | T | Both books are Born sums over the transport. | S1 K4 T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B186 | L2 → L2 | T | The sector flip is a quarter turn, and it swaps the two halves. | K3 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B187 | L5 → L3 | T | Odd loops frustrate the opposite; the double cover holds both books as one. | K1 T3 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B188 | L1 → L7 | T | Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5. | K3 T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B189 | L3 → L7 | T | One scalar edge is one reflecting step. | T1 B3 C2 X2 | — (no transfer: operator/spectral geometry; read hero above) |
| B190 | L1 → L1 | T | Every edge obeys a complementarity relation, P² + V² + L² = 1. | K2 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B191 | L2 → L5 | T | A constant is invisible to the connection energy; the opposite records it. | K2 T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B192 | L4 → L4 | T | The opposite has a gap exactly when every component holds an odd cycle. | K3 T3 B3 C2 X1 | odd-cycle criterion (signless Laplacian singular iff a bipartite component): the atlas's parity/odd-cycle phenomenon, analogous to the q=2 capacity (parity) constraint e(e-1)+o(o-1)<=v/2-1, 2eo<=v/2. |
| B193 | L3 → L5 | T | On an odd ring the two books take turns, and together they cut the worst frustration to a quarter. | K2 T1 B1 C1 | twisted ring, frustration cut to a quarter; cyclic twist sums. Adjacent only. |
| B194 | L3 → L1 | T | One loop never frustrates a complex subspace field; two incompatible loops do. | S1 K3 T4 C1 X1 | frustration needs two loops with no common invariant subspace; rank-one P pays 2(1+n_y^2)>=2. Adjacent only. |
| B195 | L5 → L2 | T | The two ends of one zeta pencil are the two books. | K2 T2 C2 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B196 | L2 → L5 | T | A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution. | S1 K1 T1 B2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B197 | L5 → L4 | T | The triangle’s first prime keeps the cubic record that both books erase. | K2 T1 B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B198 | L7 → L5 | T | At a good prime the Frobenius edge keeps a p ² and erases its sign; the twist count keeps it. | K2 T1 B2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B199 | L3 → L3 | T | One wall where the trace form vanishes: the spinning key, critical damping, the ISCO. | K4 T2 B1 C3 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B200 | L3 → L7 | D | Koide’s relation is the balance of the centered books on one plane. | K1 C1 | 'Koide's relation' (derived): no transfer. |
| B201 | L2 → L7 | T | Along the relaxation flow both books fall, and the total drained is the departure from normality. | K2 T2 B1 C2 X2 | — (no transfer: operator/spectral geometry; read hero above) |
| B202 | L1 → L7 | T | Both books are blind to which way an edge runs; the resolvent is not. | T1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B203 | L5 → L5 | T | The book ratios fix the route; the signs fix the endpoint. | T1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B204 | L4 → L5 | T | The boundary sets the sign of the offset: it flips when the two residuals trade places. | B2 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B205 | L5 → L7 | V | Rice–Mele and Kitaev are opposite chains for the self-dual mode. | B1 C1 | — (no transfer: operator/spectral geometry; read hero above) |
| B206 | L1 → L4 | T | Three overlaps of two subspaces, and the books see only the first. | K2 B2 C1 | three overlaps of two subspaces; the books see the first. No transfer. |
| B207 | L3 → L7 | H | The doubled Schwarzschild slice reads as the two books of one scalar edge. | T2 B1 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B208 | L4 → L5 | T | A record moves no faster than twice the square root of the weight. | K3 T1 B3 C1 X1 | a record moves no faster than twice the sqrt of the weight: Cauchy-Schwarz plus an inverse of a Gram matrix. Method only. |
| B209 | L4 → L4 | T | The bound is tight exactly when the velocity lies along the projected gradient. | K1 T1 B3 C1 X1 | the bound is tight exactly when the velocity is along the projected gradient: an equality characterisation by Cauchy-Schwarz. Analogue: equality in the counting bound characterises perfect difference sets. |
| B210 | L5 → L3 | T | Without self-adjointness the bound fails, and S stops being a norm. | K1 T1 B2 C1 X1 | — (no transfer: operator/spectral geometry; read hero above) |
| B211 | L3 → L4 | T | Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level. | K1 T1 B3 C1 | — (no transfer: operator/spectral geometry; read hero above) |
