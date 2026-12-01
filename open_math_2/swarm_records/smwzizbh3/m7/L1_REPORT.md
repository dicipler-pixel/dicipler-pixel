# Operator-First Atlas E-ATLAS — complete L1 stratum audit

## Outcome and scope

**COMPLETE: all 68 cards whose route has source or destination L1 are tabulated below.**
The cards are B1, B4, ..., B206 in document order, exactly as enumerated from
`results/atlas_web_v5.json`; their full visible bodies were extracted from
`operator_first_atlas_continuous_v5-3.html`, not inferred from the heroes.

* **APPLIES: 0.** No card supplied a proved construction, exclusion, wall-loss
  inequality, or capacity inequality beyond what the three front packets already
  contain. In particular this audit gives no $h(N)$ coefficient and closes none
  of 308, 309, 310, 311, 315, 316.
* **REFUTED: 13 proposed transfers** (B24, B25, B46, B65, B71, B72, B73, B105,
  B113, B140, B171, B185, B190). A refutation concerns only the precisely stated
  proposed transfer, never the Atlas theorem itself.
* **NO-LINK: 55.** The usual obstruction is a missing mathematical object: no
  Sidon conflict Gram operator, no nondegenerate spectral gap, no holomorphic
  deformation, or no associative reduced product. Generic resemblance between
  “wall”, “gap”, “census”, or “curvature” was not counted as a link.

This is a negative mining result with explicit failure certificates, not a
claim that spectral or higher-order methods can never work.

## Exact replay and reusable decisive gates

Run, using only the Python standard library:

```bash
python3 replay_tests.py --out test_results.json
```

`replay.log` records the successful run. Every search below is **COMPLETE for
its stated finite scope**, uses exact integers (and `Fraction` where a ratio is
needed), and tests Sidonicity with **unordered sums including doubles**.

* **R1 — cyclic controls.** The supplied 312, 314 and 319 rulers each pass
  $240/240$ distinct nonzero directed differences and $136/136$ unordered sums
  modulo the stated modulus. No claim follows about an unresolved modulus.
* **R2 — capacity controls.** In $[0,19]$, $X=\{1,7,11\}$ and
  $Y=\{3,7,13\}$ have isomorphic full pair-conflict graphs, 21 edges, common
  pair-independence polynomial $1+9z+15z^2+7z^3$, but exact capacities $3$ and
  $2$. Their exact extension polynomials are $1+9z+15z^2+2z^3$ and
  $1+9z+15z^2$, and their minimal obstruction arity histograms are
  $[21,5,0]$ and $[21,7,0]$. The displayed bijection is checked explicitly.
  The script also checks $P=\{0,1,11\}$ and $Q=\{2,7,14\}$ in $[0,17]$:
  both have $(|U|,\#E_2)= (11,36)$, pair-independence coefficient 19 in degree
  two, and arity histogram $[36,5,0]$, but capacities $3$ and $2$.
* **R3 — homometry/wall census.** The independent enumeration gives 66,457
  normalized six-mark rulers, 66,426 positive-difference classes and 31
  ambiguous families, all of size two. At padding $p=21$, **all 31** pairs have
  identical positive-difference gap data but distinct $A+A$ and distinct killed
  placement maps; **28/31** also have distinct normalized losses. The killed
  set is
  $\mathcal K_p(A)=\{(x,y)\in L_p\times R_p:x+y\in A+A\}$, and
  $W_p=|\mathcal K_p(A)|$.
* **R4 — a same-“two-books” counterexample.** For
  $A=(0,1,3,9,14,21)$ and $B=(0,2,3,7,15,21)$, direct enumeration gives
  $(D,M_1,M_2)=(21,48,728)$ for both, hence both have the same uniform
  ordered-pair quantities
  $E^-=2kM_2-2M_1^2=4128$ and $E^+=2kM_2+2M_1^2=13344$.
  With the doubly stochastic weights $W_{ab}=1/k$, these become
  $(E^-,E^+)=(688,2224)$ for both, and B190's quantities are also identical:
  $P=0$, $V=48/91$, $L^2=1-V^2=5977/8281$. Nevertheless, at $p=21$,
  $A$ has $L=(-16)$, $R=(31,36,37,38,40)$ and four killed placements, while
  $B$ has $L=(-20)$, $R=(31,32,37,38,41)$ and three. Thus
  $W/(|L||R|)=4/5$ versus $3/5$. The complete-killed-list and joint-Sidon
  checks are in the JSON. At $p=42,43$, the respective $W$ values are
  $(282,303)$ and $(281,302)$, so both increments are exactly
  $21=|A+A|$.

The smallest reusable next tests are therefore:

* **G1 (Front 1):** reproduce R1, then run the proposed construction/exclusion
  completely over a sharply declared domain at the six targets. A timeout is
  UNKNOWN, not an exclusion.
* **G2 (Front 2):** compute the proposed invariant on all 31 R3 pairs and on
  R4, including exact $W/(|L||R|)$ and $\max_s k_s$, before considering any
  asymptotic window law.
* **G3 (Front 3):** evaluate the certificate on R2. A pair-graph invariant
  cannot separate the isomorphic controls; a formula using only the displayed
  cheap scalars cannot separate $P,Q$. Thereafter a uniform quantifier proof is
  still required.

## Complete stratum table

“Direct audit” below means a proof attempt with its precise missing object,
not an unrun numerical experiment. R1–R4 and G1–G3 are defined above.

| Card | Route | Grade | One-line content | Transfer candidate (front and exact statement) | Test performed | Verdict and smallest live test |
|---|---|:---:|---|---|---|---|
| B1 | L1→L2 | T | PSD quantum geometric tensor gives $4\det g\ge|\Omega|^2$. | F3: derive the universal $C_\varepsilon N^\varepsilon$ capacity cap from a conflict Gram determinant. | Direct audit: no Gram operator whose determinant counts independent extensions is defined; R2 blocks a pair-only version. | NO-LINK — Cauchy–Schwarz supplies no obstruction hypergraph bound. G3 only after such an operator is explicit. |
| B4 | L1→L3 | C | Identifies squared principal-angle sine with a refraction metric (conjectural identification). | F1: turn ruler packing into an angular packing certificate. | Direct audit: no metric embedding of nonzero modular differences or squares was supplied; grade permits at most a lead. | NO-LINK — no finite congruence obstruction follows. G1 after an embedding is defined. |
| B9 | L1→L5 | T | Phase winding detects an enclosed codimension-two degeneracy. | F1: exclude a modulus by nonzero winding of a collision scalar. | Proof attempt stops at constructing a loop on which a scalar built from the ruler is nonvanishing; no such scalar exists in the card-to-ruler translation. | NO-LINK — residue collisions are not a spectral-flow loop. G1 for any explicit winding candidate. |
| B15 | L1→L7 | V | Square-root log-det divergence is locally metric and globally subadditive. | F3: bound capacity growth by subadditivity under unions. | Direct audit: `cap` is a maximum extension size, not this divergence; no contrast variable or log-det budget exists for seeds. | NO-LINK — diminishing returns do not yield an extension bound. G3 for a genuine additive capacity functional. |
| B16 | L1→L4 | T | One resolvable direction costs one channel; resolution depth is logarithmic in angle. | F3: infer $cap(A,W_N)\le C_\varepsilon N^\varepsilon$ from a threshold-flat channel count. | Direct audit: threshold-flat capacity is an input, and no directional demand $e^{(n-d)t}$ exists for a one-dimensional Sidon seed. | NO-LINK — the linked B18 argument would assume the flat cap needed here. G3 only with independent demand/cap estimates. |
| B21 | L1→L4 | C | Qubit predictability/visibility/entanglement triality is interpreted as a census. | F3: use the third budget component as extension capacity. | Direct audit: the theorem is two-qubit algebra; the census interpretation and rank comparison are source-specific and not polynomial in $N$. | NO-LINK — no capacity variable is identified. No justified next test without a seed state model. |
| B22 | L1→L2 | T | Cross-subspace leakage equals a projector trace/commutator norm. | F2: read cross-wall loss as a Frobenius leakage norm. | For the 0–1 matrix $B_{xy}=1_{x+y\in A+A}$, R3 verifies the tautology $W=\|B\|_F^2$; no projector $P$ gives the card's additional trace bound. | NO-LINK — a useful rewriting but no new loss inequality. G2 for any proposed singular-value improvement. |
| B23 | L1→L2 | V | Biorthogonality immediately destroys the saturated two-band bound. | F3: use this as a failure test for Gram capacity certificates. | Direct audit: it deletes unjustified PSD assumptions but constructs neither a Sidon Gram nor a replacement bound. | NO-LINK — a licence warning only. G3 applies to any later certificate. |
| B24 | L1→L6 | V | Log-det pair weights cancel spectral gaps in the second ledger coefficient. | F2: signed cancellation lowers $W_{p+1}-W_p$ below $|A+A|$ for $p\ge2D$. | The outside-wall law has positive increment exactly $|A+A|$; R4 recomputes increments $303-282=21$ and $302-281=21$. | REFUTED — there are no opposite-sign wall terms to cancel. No further version without a new signed functional. |
| B25 | L1→L2 | T | Fidelity susceptibility has inverse-square eigenvalue-gap weights. | F2: determine wall response from reciprocal positive-difference gaps. | R3: each homometric pair has identical difference multisets, hence identical every such gap, but distinct p=21 wall maps. | REFUTED — gap data do not determine the sum-labelled wall. G2 for any enriched operator input. |
| B27 | L1→L7 | T | Slow-driving dissipation is bounded below by squared metric length over time. | F3: obtain capacity decay by interpreting padding as time. | Direct audit: no bath friction, relaxation time, or differentiable capacity path is present; dimensional analogy cannot supply the constant. | NO-LINK — Cauchy–Schwarz has no identified energy integrand. No justified next test. |
| B28 | L1→L1 | T | Mixed-state SLD forms retain the same Gram positivity. | F3: relax pure conflict states to mixed states while retaining a cap. | Direct audit: no full-rank density family or SLD equation for extension feasibility exists. | NO-LINK — changing the source of a Gram does not create one. G3 if such a model is built. |
| B31 | L1→L1 | T | Projector change is off-diagonal between a subspace and complement. | F2: identify the left/right wall matrix with the off-diagonal commutator block. | Direct audit: the wall 0–1 matrix need not arise from $P W(1-P)+(1-P)WP$; only its definition-level Frobenius identity survives. | NO-LINK — projector orthogonality and trace identities are unavailable. G2 for a derived block model. |
| B32 | L1→L2 | T | Every two-band quantum geometric tensor saturates the curvature bound. | F1: near-extremal 16-mark rulers must have hidden rank-one structure. | Direct audit: there is no two-band family or saturation equality attached to cyclic directed differences. | NO-LINK — “extremal” has different meanings. G1 after a rank-one algebraic model is specified. |
| B33 | L1→L7 | V | A discrete spin texture returns an integer Chern number. | F1: certify nonexistence by an integer topological computation. | Direct audit: a Chern integer detects mapping degree, not repeated residues; R1 validates controls but supplies no topological target invariant. | NO-LINK — no map from $\mathbb Z_v$ rulers to a closed-surface texture. G1 for any explicit map. |
| B43 | L6→L1 | T | Tracelessness forces coefficient $c=2$ and identifies a cubic connection. | F3: force a universal capacity exponent by normalization. | Direct audit: capacity has no trace-one positive matrix $G$, traceless tangent slice, or volume potential here. | NO-LINK — no coefficient analogous to $c$ is present. No justified next test. |
| B45 | L1→L6 | T | Complete band curvatures sum to zero although subbundles curve. | F1/F2: cancel positive collision counts using an exact opposite-sign sum rule. | Direct audit: $W$ and collision counts are unsigned cardinalities; no bands or opposite amplitudes are defined. R3 shows wall information survives equal difference data. | NO-LINK — no cancellation identity for obstructions. G2 for a signed wall decomposition. |
| B46 | L1→L3 | T | A projected tangent step has an exact second-order idempotency defect. | F3: pairwise projected reduction retains all extension obstructions through this defect. | R2 refutes pair sufficiency: isomorphic pair graphs have capacities 3 and 2 and different triple-obstruction counts; no projector defect formula applies. | REFUTED as a pair-only reduction — no associative/projector model was found for the full hypergraph. G3 requires retaining higher edges. |
| B54 | L1→L2 | V | Licence, metric-degeneracy and spectral walls are nested in a model. | F3: order pair, triple and higher capacity failures as the same nested walls. | R2: pair shadows can agree while triple obstructions differ; there is no determinant nesting that orders the resulting independent sets. | NO-LINK — a source-specific ordering, not a capacity theorem. G3 for any claimed nesting. |
| B55 | L1→L3 | T | A metric wall can occur away from eigenvalue coalescence. | F2: wall loss need not be determined by difference spectral degeneracies. | R3 is consistent with separation (equal difference spectra, different walls), but proves no bound and uses no part of the metric formula. | NO-LINK — illustrative separation only, not a transfer. G2 for a quantitative metric candidate. |
| B56 | L1→L3 | T | Codimension counting separates generic metric curves from exceptional points. | F1: rule out cyclic rulers by codimension before finite search. | Direct audit: the six moduli are finite arithmetic worlds, not transverse two-real-parameter families. | NO-LINK — genericity hypotheses have no analogue. No justified next test. |
| B57 | L1→L1 | T | Oblique projector motion can be invisible to a degenerate metric. | F3: exploit pair-invisible higher extension differences. | R2 exactly exhibits pair-invisible capacity differences, but no metric kernel or projector path is constructed and the full higher hypergraph was already known. | NO-LINK — restates the existing fence without a bound. G3 for a new higher-order invariant. |
| B60 | L1→L1 | T | Saturation corresponds to complex-parallel projected tangents, with converse caveats. | F1: derive a new algebraic family from saturated near-extremal rulers. | Direct audit: no saturation equation or complex line is associated with a ruler; the card's own counterexample blocks a simple converse. | NO-LINK — no seed family results. G1 after a precise Veronese/rank-one model is proposed. |
| B65 | L2→L1 | T | Resolvent sensitivity and contour-projector persistence are distinct diagnostics. | F2: the two scalar books $E^\pm$ determine normalized outside-wall loss. | R4 gives equal $E^-=688,E^+=2224$ but normalized losses $4/5$ and $3/5$. | REFUTED — scalar sensitivity summaries cannot replace sum support. G2 needs the richer resolvent itself, not its two moments. |
| B66 | L3→L1 | T | Orientation is a double-cover datum lost by a squared Gram invariant. | F1: reflection-hidden orientation yields an exclusion. | Direct audit: reflection is a validity-preserving ruler symmetry; no unsigned Gram quotient with a missing sign obstruction is present. | NO-LINK — the double cover does not add a modular constraint. G1 if an orientation-sensitive certificate is defined. |
| B67 | L1→L5 | T | Mechanical horizontal transport has rotation-valued holonomy. | F1: use noncommuting transport holonomies to find exclusions missed by units/cuts. | Direct audit: no horizontal lift or rotation connection is specified; the mentioned affine/stabilizer transports are already exhausted. | NO-LINK — no new finite-field transport is delivered. G1 after a genuinely different holonomy is constructed. |
| B70 | L1→L2 | T | Linear versus square-root gaps distinguish crossing types and kernels. | F3: classify capacity asymptotics by a 1 versus 1/2 gap exponent. | Direct audit: extension capacity has no Jordan collision or transverse detuning parameter; fitting small exact capacities would not prove an asymptotic exponent. | NO-LINK — no perturbation family exists. G3 for an analytically parameterized capacity model. |
| B71 | L1→L5 | V | Two-band metric magnitude loses curvature orientation/holonomy. | F2: reconstruct the wall from the difference/magnitude book alone. | R3 refutes this for all 31 homometric pairs: identical difference records but different sum-labelled wall maps. | REFUTED — orientation is not the only missing record; $A+A$ is additional data. No difference-only next test. |
| B72 | L2→L1 | T | Projector-response singular values are reciprocal in/out spectral gaps. | F2: use the reciprocal positive-difference gap spectrum as wall compliance. | R3 fixes the entire proposed input on each homometric pair while the output wall map changes; 28 pairs even change normalized loss. | REFUTED — no linear $d\Sigma\mapsto d\Pi$ whose output is $W$ or $\mathcal K$ exists under this identification. G2 requires an explicit different operator. |
| B73 | L2→L1 | T | Antisymmetric cancellation derives exceptional-point exponents from named parts. | F3: derive capacity from the cheap named tuple $(|U|,|E_2|,\text{arity histogram},c_2)$. | R2's $P,Q$ have exactly the same displayed tuple $(11,36,[36,5,0],19)$ but exact capacities 3 and 2. | REFUTED for those named parts — no exponent formula can split the controls. G3 for a richer, proved complete invariant. |
| B78 | L2→L1 | T | Riesz–Dunford contours define block data without eigenvectors. | F3: retain the full conflict cluster through degeneracies by a contour. | Direct audit: no resolvent or holomorphic function of the extension hypergraph is defined; directly retaining arities 2–4 is already the packet's method. | NO-LINK — “retain the cluster” adds no independent certificate. G3 after an operator is explicit. |
| B79 | L5→L1 | T | A discriminant's phase winding survives eigenvector collisions. | F1: obtain a basis-free finite-field exclusion from discriminant winding. | Direct audit: no nonvanishing discriminant on a loop or corresponding zero count is derived for modular sum collisions. | NO-LINK — the integer invariant has no target interpretation. G1 for a concrete polynomial and modulus. |
| B81 | L2→L1 | T | A flat ambient transport has curved eigenline bundles with zero total curvature. | F1/F2: use pairwise opposite terms to cancel ruler/wall obstructions. | Direct audit: obstruction edges are present or absent and carry no antisymmetric amplitudes; the proposed total is not a curvature. | NO-LINK — no cancellation theorem transfers. G2 only for a genuinely signed model. |
| B85 | L1→L1 | T | The real part of a bilinear rank-one form has determinant minus a square. | F1: force a parity/sign contradiction in cyclic candidates. | Direct audit: there is no complex bilinear $uu^T$ attached to differences; sesquilinear positivity cannot be exchanged for this identity. | NO-LINK — no determinant sign is induced. G1 after an exact bilinear construction. |
| B86 | L1→L3 | T | A reciprocal pairing becomes singular precisely on a Gram divisor. | F2: characterize outside-wall loss by divergence of such a pairing. | Direct audit: singleton legality and $x+y\in A+A$ define no eigenvalues $g_i$ or reciprocal matrix $B=\operatorname{diag}(t/g)$. | NO-LINK — the divisor has not been identified with the outside wall. G2 if a finite Gram model is supplied. |
| B90 | L1→L7 | T | Semidefinite/indefinite metric zeros give arc-length exponents 1 and 1/2. | F2: derive a named window law $p(D)$ from a metric-zero exponent. | Direct audit: padding is an integer count, not arc length through a soft eigenvalue; no zero order determines $p(D)$. | NO-LINK — existing large-$p$ laws come from outside geometry, not this exponent. G2 for any explicitly derived window law. |
| B91 | L1→L2 | T | The positivity licence fails before the metric determinant degenerates. | F3: get an earlier capacity obstruction from a positivity test. | Direct audit: capacity has no equivalent QGT positivity criterion; R2 shows pairwise feasibility can precede genuine higher failure without giving a bound. | NO-LINK — a test ordering analogy only. G3 for a new positivity certificate. |
| B105 | L1→L5 | T | Repeated projected products have an exact discarded-parts associator. | F3: pair-reduced products compute exact extension capacity, with higher defects recoverable automatically. | R2: pair reduction loses the different triple obstructions in $X,Y$ and capacities differ; no ambient associative product with the required $P$ was found. | REFUTED for pair-only exact computation — the full higher-edge list is still indispensable. G3 for an actual algebra, not just the word “projection”. |
| B109 | L1→L0 | T | Uniform rank-$k$ projector motion has Fisher speed $4g/k$. | F3: use the rank factor to derive seed-size dependence of capacity. | Direct audit: a Sidon seed is not the uniform state $P/k$, and fixed-seed capacity growth is not Fisher distinguishability. | NO-LINK — no $1/|A|$ law follows. G3 after a probabilistic capacity model is defined. |
| B110 | L1→L2 | T | A first-order silent direction can alter the next response through the operator. | F3: retain enough operator data to recover higher capacities hidden by pair silence. | R2 validates the general warning, but the packet already retains all minimal arities through four; the card supplies neither that operator nor an estimate. | NO-LINK — no addition to the existing higher-hypergraph method. G3 for a genuinely new retained record. |
| B112 | L1→L3 | T | SLD existence is an entrywise Sylvester solvability condition on kernel blocks. | F3: certify capacity by solving a finite linear system. | Direct audit: simultaneous sum-collision avoidance is a nonlinear hypergraph independent-set condition, not the displayed Sylvester equation. | NO-LINK — no support/kernel block correspondence is supplied. G3 after linearization (which must still split R2). |
| B113 | L2→L1 | T | An external spectral gap controls a whole cluster despite inner degeneracies. | F2: infer a stable wall response from an outer positive-difference gap. | R3 holds the complete difference-gap spectrum fixed on each pair yet changes the wall; there is no protected cluster projector whose output is the wall. | REFUTED — outer gap stability cannot be promoted to sum-wall stability. G2 requires a protected object richer than the gap list. |
| B114 | L1→L1 | T | The first nonzero projector derivative is tangent; invisible motion can be high order. | F3: higher-order extension obstructions are jets of a pair-silent path. | R2 supplies discrete higher obstructions, but no $C^{m+1}$ path, first nonzero derivative, or Taylor remainder exists for them. | NO-LINK — higher arity is not higher differentiation. G3 for an independent analytic model. |
| B116 | L4→L1 | T | Permutation Hamming count is a graph-projector chordal distance. | F1: use principal angles/cycle data of affine permutations as a new exclusion. | Direct audit: the embedding preserves distances for permutations, but its continuous angle length gives no modular congruence criterion; affine-stabilizer exclusions were already exhausted. | NO-LINK — no new arithmetic filter. G1 only for an exact angle-to-residue lemma. |
| B117 | L1→L4 | T | The angle/count upper bound is sharp exactly for fixed points and swaps. | F1: exploit involution saturation for a cyclic-ruler exclusion. | Direct audit: no relative permutation $U^\dagger V$ with $(U^\dagger V)^2=I$ is forced by Sidonicity; involution moves sit in the tested affine class. | NO-LINK — equality structure alone gives no target-domain exclusion. G1 after identifying the permutations. |
| B118 | L1→L1 | D | Spin coherent states form saturated Veronese families in arbitrary dimension. | F1: discretize a finite Veronese family and shared-phase round it to a 16-mark ruler. | Direct audit: the continuous representation supplies no finite-field modulus or rounding map; a D-grade idea cannot be promoted without computation. Bose/Ruzsa/Singer templates must first be ruled out as duplicates. | NO-LINK at present — **smallest test:** define one finite Veronese candidate, compare it algebraically with existing templates, then G1. |
| B119 | L1→L7 | T | Metric derivatives are both optical dipoles and Christoffel data. | F2/F3: turn a change in wall/capacity response into a geodesic bound. | Direct audit: no nondegenerate metric, parameter chart, or geodesic equation exists for discrete padding/extension. | NO-LINK — two names for one derivative do not create an additive estimate. No justified next test. |
| B120 | L0→L1 | V | Independent data splits choose vector versus cluster resolution. | F3: choose pair versus higher census by an empirical stability threshold. | R2 shows exact higher capacity differences, but the source's 0.10 relative-gap cutoff and split-half stability have no meaning for exact integer feasibility. | NO-LINK — no numerical threshold transfers. G3 must use exact higher obstructions, not fitted stability. |
| B123 | L1→L1 | T | Oblique idempotents can exceed the orthogonal projector overlap cap. | F3: relax capacity constraints to a signed/overlap form and recover a bound. | Direct audit: dropping self-adjointness changes this card's theorem, but there is no idempotent relaxation of Sidon independent sets or inequality to recover. | NO-LINK — no certified lift from relaxed variables back to marks. G3 if such a relaxation is proved. |
| B124 | L1→L3 | T | An oblique metric wall can occur with the spectral gap uniformly open. | F2: wall loss is independent of spectral closeness in a quantitative sense. | R3 again shows difference data and wall data can differ, but supplies neither a metric bound nor a gap-to-loss relation. | NO-LINK — qualitative coexistence only. G2 for a claimed quantitative independence bound. |
| B127 | L1→L7 | T | Regularized inverse response is at most $1/\eta$, with kernel equality. | F2: identify padding with $\eta$ and cap normalized wall loss by $1/\eta$. | Direct audit: the already-proved bound $W/(lr)\le |A+A|/\max(l,r)$ does not contain the required resolvent. R4 verifies only the true linear-$p$ law, not a regularized-resolvent identity. | NO-LINK — a regulator analogy adds nothing beyond existing wall algebra. G2: any proposed $\eta$ must match all finite ratios before asymptotics. |
| B129 | L1→L7 | T | Marker Gram determinant and off-diagonal overlap give which-path duality. | F2: combine sum and difference readings in a fixed complementarity budget. | Direct audit: no normalized marker states or identifyable $D,V$ for rulers exist; R4 must not be misread as a test of this different $D,V$ definition. | NO-LINK — no Gram budget for wall loss is established. G2 only after exact definitions are proposed. |
| B130 | L1→L7 | T | Below the gap, positive-weight response forms and the metric share a null space. | F3: use a positive weighted sum to certify exactly the capacity-null directions. | Direct audit: pair and higher obstructions have no subgap frequency condition or positive metric contributions; independent-set size is not a null-space dimension. | NO-LINK — the positivity/null-space equivalence has no target object. G3 after a valid PSD construction. |
| B131 | L0→L1 | T | Two response readings plus an oscillator budget bracket a metric. | F2: bracket other wall losses from two paddings. | For $p\ge2D$, $W_p=mp+B_A$ is already exact, so two readings merely recover the known slope/intercept. R4 checks $W_{42},W_{43}$; no normalized-loss or $h(N)$ improvement follows. | NO-LINK — interpolation is not the card's moment/Hölder bound and is already proved. G2 only for a genuinely new bracket. |
| B132 | L0→L1 | T | Probe outer products either span a target or admit an invisible perturbation. | F3: certify capacity from pair probes, or expose an unseen higher perturbation. | R2 realizes the second branch: isomorphic pair probes cannot see the capacity split. No span certificate for $C_\varepsilon N^\varepsilon$ or new target functional follows. | NO-LINK — exactly the known pair-data fence, no new bound. G3 for an explicit span membership proof. |
| B133 | L1→L4 | T | Restricted-projector mixed channels equal singular values of an off-diagonal block. | F2: bound $W/(|L||R|)$ or $\max_s k_s$ by a mixed-channel threshold count. | Direct audit plus R3: $W=\|B\|_F^2$ is exact for the wall 0–1 block, but no orthogonal projector gives $C_A-C_A^2=BB^\dagger$ or its eigenvalue threshold. | NO-LINK — singular values of an arbitrary wall matrix do not inherit the area-law identity. G2 for a derived projector/threshold. |
| B134 | L2→L1 | T | A gapped Gram limit picks the top line at rate $2\eta/\delta$. | F2: extract an asymptotic capacity direction from increasing-padding wall Gram matrices. | R4: every fixed seed has linear raw $W_p$ and normalized loss tending to zero, so the limit carries no capacity distinction; no simple top eigenvalue/gap is supplied. | NO-LINK — convergence of a response is not convergence of the capacity hypergraph. G2 for a normalized Gram with proved nonzero gap. |
| B136 | L2→L1 | T | Biorthogonal band curvatures are spectral and sum to zero in pairs. | F1/F2: cancel equal-and-opposite collision terms across bands. | Direct audit: there are no bands, left/right eigenvectors, or signed collision amplitudes in the target definitions. | NO-LINK — the sum rule has no arithmetic image. No justified next test. |
| B140 | L2→L1 | T | A contour-isolated projector is Lipschitz even when eigenvectors blow up. | F2: deduce wall stability solely from a positive difference-spectrum margin. | R3: all difference margins are fixed within every homometric pair while the wall map changes; no contour projector identifies the lost sum data. | REFUTED for that sole margin input — a Lipschitz cluster does not imply wall invariance. G2 needs the full operator/contour. |
| B155 | L3→L1 | T | The shape-distance Gram spectrum is $\{\cos^2\vartheta,1\}$. | F1: obtain an exact cyclic-ruler exclusion from a two-eigenvalue gap. | Direct audit: rulers have no shape-sphere coordinate $\vartheta$ or distance-map Gram $M$; no spectral identification is offered. | NO-LINK — the exact spectrum belongs to three-body geometry only. G1 if a ruler analogue is constructed. |
| B171 | L1→L2 | T | A frame-nonnormal transport is self-adjoint in its intrinsic kinetic metric. | F3: compute exact capacity spectrally from the unlabelled pair-conflict operator by changing its metric. | R2's pair graphs are isomorphic, hence every graph- or metric-covariant pair-only spectrum can be matched, while capacities are 3 and 2. | REFUTED for pair-only exactness — the required operator must include higher hyperedges. G3 for a higher operator and actual eigenvalue bound. |
| B180 | L1→L0 | T | Shape-space Fisher information is eight times kinetic energy. | F3: obtain a universal capacity constant from an information/energy identity. | Direct audit: there is no trace-one shape Gram state or Bures metric attached to a window; the constant eight has no combinatorial role. | NO-LINK — no capacity quantity is identified. No justified next test. |
| B185 | L1→L0 | T | Two connection books are Born sums of squared differences and sums. | F2: the two scalar Born books determine normalized cross-wall loss. | R4 checks the card's actual $W_{ab}=1/k$ convention: both rulers have $(E^-,E^+)=(688,2224)$, but $W/(lr)=4/5$ versus $3/5$. | REFUTED — second moments do not encode the support $A+A$ used by the wall. G2 requires support/resolvent data, not just books. |
| B188 | L1→L7 | T | Odd-loop balance gives contextual projector configurations and a pentagon optimum $\sqrt5$. | F1: derive a new odd-cycle parity exclusion for cyclic rulers. | Direct audit: Sidon constraints do not become neighbouring rank-one projector orthogonality. R1's valid odd-modulus 319 control rules out any generic “odd cycle” nonexistence claim. | NO-LINK — KCBS/contextuality bounds no identified conflict graph capacity. G1 only for an exact projector realization. |
| B190 | L1→L1 | T | Each edge satisfies $P^2+V^2+L^2=1$ for the two books and Gram deficit. | F2: the triality triple $(P,V,L)$ determines normalized outside-wall loss. | R4 gives both rulers $P=0$, $V=48/91$, $L^2=5977/8281$, but normalized losses $4/5$ and $3/5$. | REFUTED — the fixed scalar budget loses precisely the sum-support information needed by $W$. No scalar-triple next test. |
| B194 | L3→L1 | T | Two holonomies frustrate a subspace field only without a common invariant subspace. | F1: construct two ruler transports and exclude moduli without a common invariant. | Direct audit: the required unitary holonomies and invariant subspace are not defined; known affine transport/stabilizer domains cannot be claimed as new. | NO-LINK — the obstruction criterion is conditional on missing operators. G1 after explicit transports and an invariance-to-Sidon lemma. |
| B202 | L1→L7 | T | Transposition preserves both books but reverses what a resolvent sees. | F2: add direction/resolvent data to recover wall loss lost by scalar books. | R4 confirms the books can be equal while walls differ, but no target resolvent is constructed; this is a diagnostic limitation rather than a wall bound. | NO-LINK — a call for richer data, not a transfer. G2 for a concrete directed resolvent statistic. |
| B206 | L1→L4 | T | Mean, fidelity and Slater overlaps differ; pairwise data miss a third-order Bargmann phase. | F3: repair pair-only capacity by a third-order invariant. | R2 already provides the exact discrete analogue: pair graphs agree but triple obstructions and capacities differ. Minimal arities through four are already fully retained in the programme. | NO-LINK — no new invariant or asymptotic estimate beyond that known construction. G3: a proposed projector-order statistic must first beat full exact hyperedges. |

## Verified transfers

**None.** In particular, the exact identities $W_p=\|B_p\|_F^2$ and the
pre-existing linear large-padding law were not promoted to “APPLIES”: they are
definition-level or already-proved packet mathematics and do not answer an open
front. Likewise R2 and R3 validate the warnings in several Atlas cards, but the
Atlas theorems themselves do no work in those independent counterexamples.

## What the failures establish, and what they do not

1. A wall instrument based only on positive-difference gaps cannot be faithful:
   R3 is a complete finite-family certificate of 31 failures. This does not
   exclude an instrument using a genuinely different operator and full sum data.
2. The scalar two books and the B190 triality cannot determine normalized wall
   loss: R4 is an exact two-ruler counterexample. This does not refute the Born
   or triality identities; it refutes substituting them for $A+A$ support.
3. Pair-only spectral, associativity, or “retained cluster” methods cannot give
   exact capacity: R2 supplies explicit capacity splits. This was already a
   programme fence, so it is recorded as calibration rather than novelty.
4. No L1 card produced a next computation likely to decide a six-modulus target.
   B118 is the only card with even a clearly stated optional construction lead,
   and its smallest test is first to define a finite Veronese object and check
   that it is not a disguised Bose/Ruzsa/Singer template. Until then there is no
   replayable target search to run.
5. For Front 2, the most economical test of any future spectral claim is R3+R4,
   not another large random sample. For Front 3 it is R2. These gates are
   necessary falsification tests only; passing them would not establish any
   uniform asymptotic bound.

## Artifact index

* `extract_atlas.py` — metadata/full-body extraction; requires BeautifulSoup.
* `l1_cards.json` — all 68 full records and the enumeration used for this table.
* `calibration_l4_cards.json` — full-body extraction used to read B17/B18/B77/B141.
* `replay_tests.py` — standalone exact-integer mathematical replay (stdlib only).
* `test_results.json` — full results, including every one of the 31 wall pairs,
  all control witnesses and R4's killed coordinates.
* `replay.log` — successful terminal output of the replay.
* `verify_coverage.py` and `coverage.log` — independent 68-row/route/grade audit.
