# Continuous Operator-First Atlas v5: 211 card notes and a fresh reading for Erdős #30

**Reading date:** November 29, 2026 UTC. **Source:** Jeromie Beasley's *The Operator-First Atlas*, continuous HTML v5, two Nov. 27 copies. SHA-256 for both: `5e2640507df7e5d742d1a652da5970aa6d08bc68b8162687613824d270c2a309`. The visible source index has B1–B211. The October Drive v4 is not the source of these notes: it has B1–B207. A card's source claims and calculation examples are not independently re-certified by reading them.

I revisited the Atlas because the target changed. This is not an attempt to make a Sidon ruler into a projector, a knot, or a scattering experiment. The annotations record the move each card makes: what gets kept, what gets thrown away, and what becomes visible if we look again from another direction. Some cards give no useful route for this target; those are not forced into one.

## What the new target let me see

**The instrument: two lamps at opposite ends of the ruler.** Let the left lamp record a return when its later mark first enters the scan. The right lamp does the same after reflection. A distance census counts every return after both lamps have finished; this instrument keeps the part you see while the light is still moving. The useful material is B202's direction, B105's explicitly discarded information, and B110's distinction between a quiet present and a different next response. B208–B211 make the warning sharper: the same static data need not determine the response, and changing the model can take away the old bound. These are design cues, not transfers of a physical equation.

**The trap, proved.** If the new light reader records only how many hops a forward path made, it can look much richer without learning anything past the existing rank-gap tags. For strictly increasing marks `a[0] < ... < a[k-1]`, put `T[i,j]=z^(a[j]-a[i])` for `i<j`, zero elsewhere. Every length-h increasing path from i to j has the same product `z^(a[j]-a[i])`, because the coordinates telescope. There are `binom(j-i-1,h-1)` such paths. Therefore every coefficient of `1ᵀ T^h 1`, for every h ≥ 1, is already determined by the unordered multiset of (rank gap, distance). The same is true of the fully summed resolvent `1ᵀ (I-uT)^(-1) 1`. The matrix here is an exact counting device, not a physical model. **Lesson:** more layers of the same walk do not buy new sight. The observation must retain where a path landed or where two returns meet.

**The part the clock keeps.** At distance d, write the ordered landing coordinates as r₁<…<rₘ. On reversal they become `D+d-rₘ,…,D+d-r₁`, because a return landing at r originally starts at r−d. The second arrival is the first time that *distance* repeats. Thus the left clock reads r₂ and the right reads D+d−rₘ₋₁, for m≥2. When testing a ruler independently of its chosen orientation, keep the unordered pair of its two readings; don't average first.

On the team's nine-mark matched-tag example, the two rulers have the same 36 rank-gap tags, hence identical fully summed hop readouts at every depth. They are not related by translation or reflection. Yet:
- a = (0,1,3,7,8,10,18,19,21): first repeat across all distances at left/right coordinates (8,13); distance-2 arrival list (3,10,21).
- b = (0,2,3,7,9,10,18,20,21): first repeat across all distances at (9,12); distance-2 arrival list (2,9,20).

Even the orientation-free clock pair distinguishes them. I checked the path-count formula by direct enumeration and the reflection law by a separately reflected scan: 2,382 objects, 11,916 path-count checks, 27,689 distance-specific reflection checks. The finite panel was all 2,380 six-mark selections with endpoints 0 and 18 plus the two matched examples, including objects with collisions.

**Next sight line, not a claim about the prize.** Try a meeting-clock event instead of another gap event. For one frozen rank pair (i,j), condition on the doubled midpoint a[i]+a[j] as seen from the chosen end, rather than on its gap a[j]−a[i]. This is twice the coordinate where simultaneous inward pulses of equal speed meet; the gap instead determines how long they take to meet. Use the original full-distance capacity row inside that event. On an actual ruler every distance still occurs at most once, so the condition is safe; on relaxed mixtures the event groups need not be refinements of the existing gap groups. A simple prefix count under the same old event is NOT a new row: it is pointwise dominated by the full count. Do not add that redundant row and call it an improvement. Measure whether the meeting-clock inequalities cut a feasible old mixture, with shuffled labels as a control. Freeze the pool, pair order and cuts. First compare on the existing 14-mark cases and keep the optimal ruler as control. A matched-pair distinction is not a result on those fibers, and this read did not run that comparison.

**One literal correction worth tracking (B91).** The displayed two-by-two positivity test using only the first diagonal and determinant needs care on the boundary. If g₁₁ > 0, determinant ≥ 0 suffices; if g₁₁ = 0 and the off-diagonal vanishes, g₂₂ ≥ 0 is still needed. Example: diag(0,−1). This is a boundary condition, not a verdict on the card's measured family.

## Reading ledger
One marginal note per card, with its own scope retained below it. Titles and scope lines identify the source; the marginal note is my reading, not a claim by Jeromie unless the mathematics is separately demonstrated.


### Calibration, metric and first walls (B1–B40)

**B1 | Curvature cannot exceed what the metric affords.**
- **Note:** A budget only has force where the pairing is positive. In the new target, check what certifies the budget before looking for saturation.
- **Card's scope:** Drop self-adjointness and the guarantee goes: B23 and B54 measure where, and B91 finds the locus. Equality is a separate question (B60).

**B2 | Normality is exactly commutation.**
- **Note:** A familiar scalar has an exact algebraic cause, but that cause does not predict its dynamics. Do not rebrand the parked Q test.
- **Card's scope:** The identity measures non-normality; how much transient growth it buys depends also on the spectrum (B44).

**B3 | Rigidity diverges as the fourth power.**
- **Note:** The exponent comes from two operations: the fold hides a square, then the inverse quantity squares it again. Derive the observable's exponent before fitting it.
- **Card's scope:** At a fold the same law reads as a Whitney normal form (B179); on the three-body sphere it is the exact sec⁴ϑ.

**B4 | One metric, or five coincidences.**
- **Note:** The real projector identity and the proposed unifying geometry are different claims. Treat a beautiful coincidence as a candidate, not a bridge already built.
- **Card's scope:** The identity on the right is a theorem; the identification of the two squares is the open conjecture.

**B5 | Without a boundary there is no list to count.**
- **Note:** The cut creates the question; the intact system has no mixed-channel census. Choose a ruler cut for the ambiguities it makes visible.
- **Card's scope:** The rhyme with boundary charge is a reading; the count itself is computed (B141 for its area law).

**B6 | Entropy is membership ambiguity, counted.**
- **Note:** Entropy adds because the Gaussian reduction factorizes; without factorization a list of populations is not the joint record.
- **Card's scope:** For interacting states the reduced density matrix does not factorize and the formula is not exact.

**B7 | Unit-circle roots are where the integer may step.**
- **Note:** The root is a gate a step can pass through, not the step itself. A possible collision and an actual collision need separate labels.
- **Card's scope:** A root on the circle permits a step; it does not force one.

**B8 | A spectral question becomes a lattice question.**
- **Note:** Recast the readout as a nearest-point task instead of carrying the operator. This is a model for a change of representation, not a lattice claim about Sidon sets.
- **Card's scope:** The arc coordinates (α, β) = (θ, φ)/2π are this rebuild’s; the source used its own normalization.

**B9 | Around a defect, the winding is what survives.**
- **Note:** A loop retains winding while local phases change. Look for a report changed by order but unchanged by relabelling, rather than importing Berry phase.
- **Card's scope:** The winding is defined up to gauge; its value on a closed loop is not.

**B10 | Memory is stored in the moduli space.**
- **Note:** The older record is retrieved at a special limit of the larger object. Retain the old instrument as one slice of the new one.
- **Card's scope:** At u = 0 the representation is reducible; the identity is the reducible end of the curve.

**B11 | Volume is a sum of dilogarithms.**
- **Note:** An additive global total can depend on a specific local decomposition. A bounded relation search is not proof of independence.
- **Card's scope:** Absence of a relation is checked up to a coefficient bound, not proved.

**B12 | Entropy production is exported misalignment.**
- **Note:** The dissipated quantity is exact algebra within its flow. A fall in a score does not entitle us to name a physical process, or to claim a ruler bound.
- **Card's scope:** The reading as thermodynamic entropy production is an interpretation of the dissipation rate; the identity itself is algebra.

**B13 | Going around swaps the pair; twice restores it.**
- **Note:** Unlabelled endpoints agree while a continued branch swaps. When following a candidate through successive cuts, preserve its identity.
- **Card's scope:** The labels are permuted; symmetric functions of the pair are not.

**B14 | The budget is written on horizons.**
- **Note:** This separates a boundary estimate from a bulk estimate. Use that distinction as a question, not the astrophysical numbers as combinatorial evidence.
- **Card's scope:** The magnitudes are standard; reading them as a channel census is the interpretation.

**B15 | More does not buy proportionally more.**
- **Note:** Local metric equivalence can coexist with different global behavior. A good short-range probe does not license a global count.
- **Card's scope:** The comparison with human colour perception is a cited analogy.

**B16 | A direction costs one channel.**
- **Note:** What counts as distinct is determined by the resolution convention. A clock bucket should declare its resolution, not disguise it as intrinsic.
- **Card's scope:** Exact form 2 log(1/sin δ); the logarithm is leading order.

**B17 | Overflow builds the wall it overflows.**
- **Note:** Overflow can mean lost labels rather than lost subspace. Track which candidate distinctions a compressed ledger merges.
- **Card's scope:** The 0.992 concentration is the source’s finite prescribed-field model, not a self-consistent optical wall.

**B18 | A capped capacity forces full dimension.**
- **Note:** A dimension bound needs a uniform terminal capacity and a proved concentration alternative. No such premise for rulers is supplied by this card.
- **Card's scope:** The concentration alternative (Proposition 5.1) is a structural hypothesis; three dimensions close it by Wang–Zahl, cited.

**B19 | The wall stiffens as fast as it is stressed.**
- **Note:** A scale factor can cancel from both sides of the gate. Compare relative sensitivity before multiplying another row by a bigger weight.
- **Card's scope:** At finite g the source finds a small square-root correction; a product gate would scale as 1/g.

**B20 | Some questions are closed to their own instrument.**
- **Note:** Repeated scans do not cure non-identifiability. This is a reason to change the view, not run the same score on another thousand examples.
- **Card's scope:** The theorem is the scale invariance; the near-collinearity is measured on this model.

**B21 | The census is the third face.**
- **Note:** The two-qubit identity does not identify the census in a different model. Before counting a third component, say what it is.
- **Card's scope:** The triality is a theorem for two-qubit pure states; the identification of E with the census, and the rank 15 vs 20 measurement, are the source’s.

**B22 | Leakage out of a channel is the capacity.**
- **Note:** A directed outflow is an ordered matrix element. Keep source and destination of a return distinct.
- **Card's scope:** For non-Hermitian E the order matters: Tr(Π E Q E†) is a different number.

**B23 | The bound breaks at any non-Hermiticity.**
- **Note:** The original bound loses its license off the Hermitian locus, with the two-band settings especially fragile. Check an analogue before claiming any inherited inequality.
- **Card's scope:** With more than two bands the Hermitian bound has slack, and the violation waits for the licence wall of B91.

**B24 | The gaps cancel in the ledger.**
- **Note:** The denominators identify the instrument: a log-determinant uses product weights here. Do not infer sensitivity merely because a gap appears nearby.
- **Card's scope:** Inverse-square gaps are not wrong; they belong to a different object (B25).

**B25 | The gaps belong to the susceptibility.**
- **Note:** Small spectral gaps matter to the motion of eigenvectors, not to every observable. For a ruler, ask what actually moves under a one-mark edit.
- **Card's scope:** At an exact degeneracy χ is undefined; the ledger (B24) and the block projector survive.

**B26 | Coalescence alone is not enough.**
- **Note:** Equal values alone do not diagnose defectiveness. A repeated distance serves the target, but coincidence of summary statistics does not diagnose the candidate.
- **Card's scope:** At an ordinary (diabolical) crossing κ stays bounded and the gap closes linearly (B70).

**B27 | Turning costs, and the geometry says how much.**
- **Note:** The length/energy comparison needs the declared friction metric and slow driving. No free transport cost for a discrete edit.
- **Card's scope:** The identification of g with the transport metric of the occupied subspace is the atlas’s; here g is the friction of a dragged trap.

**B28 | It does not need pure states.**
- **Note:** Mixed inputs can still give a Gram argument if its construction is explicit. Near a rank change check solvability, not just formal notation.
- **Card's scope:** At rank changes the SLD can fail to exist; B112 says when.

**B29 | The coefficients meet the classical ones.**
- **Note:** Known sphere coefficients make a calibration standard. A new ruler reader should reproduce a case we can count exactly before novel claims.
- **Card's scope:** The reduction of the operator-derived coefficients is the source’s theorem; the classical coefficients are verified here.

**B30 | Refraction is kinematics, not force.**
- **Note:** The conserved tangential momentum comes from a symmetry of the Lagrangian. No Snell law until a discrete symmetry and conserved quantity are actually established.
- **Card's scope:** Past the critical angle the law has no real solution and the path is returned (B39).

**B31 | Change has only one place to go.**
- **Note:** Off-diagonal change is forced by the projector constraint; orthogonality is what makes the norm comparison. Separate the allowed edits from their Euclidean proxy.
- **Card's scope:** For an oblique projector the two blocks are no longer orthogonal and the norm identity fails.

**B32 | The two-band case sits hard against the bound.**
- **Note:** Two-band equality is a calibration corner. Exactness at the smallest dimension is not a reason to expect exactness at 15 marks.
- **Card's scope:** Three or more bands generically leave slack; symmetry can still force equality (B60).

**B33 | It returns a measured topological number.**
- **Note:** A discrete integral can approach a topological integer while a particular reported data result remains unreproduced. Log these as different checks.
- **Card's scope:** The −0.99931 is the source’s, on data not reproduced here.

**B34 | A shape space carries a state-space metric.**
- **Note:** The half-sphere distance is solid in the qubit model; the four-body identification is not established by that control.
- **Card's scope:** The radius-½ check is a control on the solvable two-level case, not a verification of the four-body identification.

**B35 | Phase crosses what amplitude cannot.**
- **Note:** A block survives where individual eigenvectors are unstable. Pool indistinguishable candidates only if the pooled quantity is sufficient for the next step.
- **Card's scope:** If the contour also encloses the branch point of the logarithm, the ledger fails, for exactly that reason.

**B36 | One fold, read three ways.**
- **Note:** Changing from a squared coordinate to its lift can make a chart singularity regular. Ask whether an apparent obstruction is instrumental before pruning.
- **Card's scope:** At the collinear stratum w₂ = w₃ = 0, where rotations about the common line act trivially: a genuine singular stratum.

**B37 | A finite count makes it finite.**
- **Note:** Finite rank is the actual trace-class reason. Neither a physical count nor a finite benchmark gives a theorem at arbitrary size.
- **Card's scope:** The identification of the result with Λ is a hypothesis of the source; the trace-class statement is elementary.

**B38 | Stress relaxes without touching the spectrum.**
- **Note:** Relaxation changes the geometry at fixed spectrum. Matching a final spectrum or final ruler histogram need not match an intermediate route.
- **Card's scope:** The isospectrality is exact; convergence to a normal limit is the generic case, cited.

**B39 | Past the critical angle nothing gets through.**
- **Note:** A real branch can end under an exact gate, but the stated optical model allows finite-layer tunnelling. A near miss is not an exact exclusion.
- **Card's scope:** Below the critical angle the path crosses (B30); for a wave, a thin layer allows tunnelling with the decay shown.

**B40 | A prediction placed on the resolution floor.**
- **Note:** A predicted size near a resolution floor needs a calibration sweep. Declare the instrument floor before interpreting a weak separation.
- **Card's scope:** Two-dimensional slice at one wavenumber; the quench angle moves with vA.


### Collisions, branches and geometry (B41–B80)

**B41 | A wave born at a defective collision.**
- **Note:** A wave can appear while still damped. A new signature and a successful pruning criterion are distinct onsets.
- **Card's scope:** The wave is born damped; steady onset is at α₀ = 12.70.

**B42 | Interlacing keeps the interior real.**
- **Note:** Interlacing works while its positive weights work. The analogy suggests looking for ordered bracketing, not borrowing the real-spectrum conclusion.
- **Card's scope:** On the divisor some gi → 0 and the interlacing pins break (B86).

**B43 | The last metric choice is removed.**
- **Note:** The coefficient is forced only once the closure convention is fixed. Preregister the experimental model before optimizing a threshold.
- **Card's scope:** The choice of T itself is fixed only by the canonical closure T = G; any other T needs its own derivation.

**B44 | Five keeps the sectors apart; the small block drives the large one.**
- **Note:** A small invariant block supplies a lower witness for the larger norm, not a global upper bound. A stubborn small branch can expose a proposed global certificate.
- **Card's scope:** Five dimensions are sufficient for the chosen 2 + 2 + 1 profile, not necessary for transient growth.

**B45 | Curvature over a provably flat connection.**
- **Note:** Ambient flatness can coexist with curved component bands. A vanishing total is not proof that each conditioned part is quiet.
- **Card's scope:** The source’s amplitude A = −5√2/16 belongs to its own family; here the family is a spin-1 in a field.

**B46 | The failure to close is the mechanism.**
- **Note:** The defect discarded by a tentative step is exactly the correction needed to return. Treat failed placements as measurements, not merely rejected samples.
- **Card's scope:** Retracting back onto the manifold removes the defect at the cost of a normal correction; that correction is the feedback.

**B47 | The same operator rebuilds the choreography.**
- **Note:** An orbit replay is not a derivation of the proposed generator. If two readers replay the same ruler, compare what each predicts under edits.
- **Card's scope:** The five-step reconstruction from Aintr is the source’s measurement; what is recomputed here is the orbit it must reproduce.

**B48 | The seam is a Schur complement.**
- **Note:** Elimination retains a correction at the interface. For the ruler target, test what survives across a cut; do not call the cut a Schur complement without a model.
- **Card's scope:** The physical identification of an interface with this block form is the hypothesis, not a theorem.

**B49 | One locus, three names.**
- **Note:** The checked figure-eight factorization and general torsion conjecture have different grades. Require a scope label for any apparently universal coincidence.
- **Card's scope:** The general identity is the cited conjecture; only the figure-eight factorization is checked here.

**B50 | Which factor stops the arc sets the class.**
- **Note:** Different factors end an admissible arc for different reasons. Record whether the clock hits a within-side repeat, a cross-side repeat, or neither.
- **Card's scope:** The two-factor form is the figure-eight’s; for other knots the branch factor is the discriminant of the Riley polynomial.

**B51 | The whole classification is one comparison.**
- **Note:** Reciprocity can re-express a condition in fewer variables. The knot equivalence is separate from the reciprocal-polynomial algebra already familiar to the team.
- **Card's scope:** Holds for any reciprocal polynomial; for two-bridge knots it also decides whether the arc reaches β = 0.

**B52 | The endpoint decides, not the size.**
- **Note:** The endpoint classification survives a rescaling that changes gap sizes. Prefer an event the experiment can recognize without tuning a numerical threshold.
- **Card's scope:** Gap sizes depend on the coordinate normalization; the endpoint criterion does not.

**B53 | Two curves, one source.**
- **Note:** Two limits of one family need not have the same proof status. A common source does not make two ruler readouts interchangeable.
- **Card's scope:** MMR is a theorem; AJ is proved for many two-bridge knots and conjectured in general.

**B54 | Three ways for the bound to fail, and they are nested.**
- **Note:** Nested tests fail at different walls. Keep separate flags for a lost certificate, a repeated distance, and a stuck enumeration.
- **Card's scope:** The nesting of the first two is forced; where the exceptional points sit depends on the family.

**B55 | Where the geometry fails is a wall of its own.**
- **Note:** The same determinant sign can represent opposite inertia. Before using a scalar sign as a gate, show that it distinguishes the admissible and inadmissible cases.
- **Card's scope:** det g > 0 certifies nothing by itself: in the core both eigenvalues of g are negative.

**B56 | A curve and a point do not meet.**
- **Note:** Do not equate loci just because a plot draws both as a wall. Count independent conditions in the new target.
- **Card's scope:** A Hermitian metric is semidefinite, so det g = 0 is touched, not crossed, and there is no two-sided wall (B90).

**B57 | Zero length, and still moving.**
- **Note:** A nominally zero reading can coexist with motion under an indefinite pairing. Require a positive observation before inferring that silence means no change.
- **Card's scope:** On the inner and outer walls of B55 the kernel is transverse instead: those are folds, not null strata.

**B58 | A collective cone exceeds its parts.**
- **Note:** The log correction is proved; the larger cone inference is not. For rulers compute cross-block returns rather than assuming joining improves capacity.
- **Card's scope:** Subadditivity is a theorem; the step from less obstruction to a larger admissible cone is the conjecture.

**B59 | Two cones, deliberately not identified.**
- **Note:** The domain where we want an answer is not the domain where the instrument may be used. Keep that distinction in the notes and in code.
- **Card's scope:** This is a rule of the atlas, graded as a reading.

**B60 | Saturation flags a hidden rank-one structure.**
- **Note:** Equality diagnoses aligned measured directions, not small ambient dimension. Check if cheap probes are redundant rather than complementary.
- **Card's scope:** The forward statement needs the tangent space to be one complex line; at a special symmetry point equality can occur without it.

**B61 | Size and mass cannot scale the same way.**
- **Note:** The Bohr scaling is a consequence of fixed constants in its model. Nothing here fixes a scale law for ruler gaps.
- **Card's scope:** Exact within nonrelativistic quantum mechanics; relativistic and recoil corrections are parts per million.

**B62 | The station travels twice.**
- **Note:** A shared hidden variable manufactures correlation. Match diameter and cut position before deciding the clock has independent signal.
- **Card's scope:** The galaxy numbers are the source’s; what is computed is the mechanism on synthetic galaxies.

**B63 | A rescaling can only be seen as a running.**
- **Note:** A global rescaling is invisible without a comparison standard. Keep both physical ruler coordinates and normalized cutoff fractions; don't silently mix them.
- **Card's scope:** The transfer to a units-rescaling cosmology is a reading.

**B64 | One operator, five names.**
- **Note:** Several names share an algebraic invariant under declared normalization. Multiple labels for the same calculation do not provide independent checks.
- **Card's scope:** The value reading K = tan θ uses the calibration’s normalization of continued-fraction transports; the other links are general.

**B65 | Two diagnostics, not two views.**
- **Note:** Cluster identification and response strength are separate. A reader can reconstruct a ruler yet be poor at choosing its next placement.
- **Card's scope:** Neither number bounds the other in general; the quadrant reading is interpretive.

**B66 | The wall is branched, and squareness is why.**
- **Note:** Squaring loses orientation and branches at zero in the stated Gram model. In the ruler model, test the two directions explicitly before quotienting by reflection.
- **Card's scope:** For N ≠ d + 1 the Gram invariant is not a square of anything and the cover does not exist in this form.

**B67 | A record that is a group element.**
- **Note:** A closed observed path can have a nontrivial lifted record. This suggests comparing what returns after a cycle of cut operations, not postulating a ruler gauge group.
- **Card's scope:** On isotropy strata (collinear configurations in three dimensions) the lift is obstructed and the connection is undefined.

**B68 | Paired spectrum is where the integers come from.**
- **Note:** Paired eigenvalues and unpaired zero modes play different roles. Reflection-paired cases and reflection-fixed cases need separate accounting.
- **Card's scope:** The finite ledger needs the spectral density only through symmetric functionals.

**B69 | A gap predicts a rate, and picks the route.**
- **Note:** A limiting ratio predicts a rate only with a verified limiting step and separation. Don't extract asymptotic speed from the finite k ladder.
- **Card's scope:** The 42-direction ranking is the source’s.

**B70 | Two null-space questions, and confusing them costs a programme.**
- **Note:** Distinguish tangency along a class from the cost of crossing it. In the atlas the diagnostic is a split exponent, not just the size of the gap.
- **Card's scope:** Higher-order tangencies give other exponents (B90); the two shown are the generic ones.

**B71 | Distance is blind to orientation; holonomy is not.**
- **Note:** An absolute reading loses the sign. Keep left-to-right and right-to-left return streams before averaging.
- **Card's scope:** With more bands the identity becomes an inequality and det g carries some independent information.

**B72 | The gap is a stiffness.**
- **Note:** Sensitivity comes from the gaps actually connected by the perturbation. A nearest wall matters only if the allowed edit reaches it.
- **Card's scope:** As a gap closes its compliance diverges; at an exceptional point the map is no longer linear (B70).

**B73 | An exponent derived, not fitted.**
- **Note:** Count the powers from the normalization, gap and cancellation individually. This is a discipline for proving exponents, not a source of a Sidon exponent.
- **Card's scope:** A higher-order exceptional point changes the counting.

**B74 | A degenerate stratum repels.**
- **Note:** A conserved quantity can rule out approach under a declared metric. Don't assume a ruler has that conserved quantity.
- **Card's scope:** If the kernel of g is transverse rather than tangent, the stratum is a fold and the argument changes (B57, B179).

**B75 | The middle of an ordered spectrum cancels.**
- **Note:** Interior cancellation and edge reinforcement come from opposite denominator signs. Compare the two ruler ends separately before adding their signals.
- **Card's scope:** The cancellation is leading-order; the size of what remains depends on the weights.

**B76 | A degenerate point is a count in hiding.**
- **Note:** One singular feature can unfold into many resolved features. Do not equate the number of coincident distances with the number of independent ways to fix them.
- **Card's scope:** The 24 > 16 counterexample is the cited external result; what is computed here is the unfolding mechanism.

**B77 | The dictionary’s extremal limit is a packing number.**
- **Note:** An angular threshold leads to a packing problem only after the precise spherical encoding is specified. Not a shortcut to an extremal ruler result.
- **Card's scope:** Kissing numbers are known exactly only in a few dimensions; the dimension-11 record is cited.

**B78 | One contour, any function, no eigenvectors.**
- **Note:** One contour can read a block without choosing eigenvectors. In the new setting, seek summaries that stay honest when labels cannot be resolved, and record the information lost.
- **Card's scope:** The contour must stay separated from the rest of the spectrum; as it is squeezed the integral’s conditioning worsens.

**B79 | When the vector is unavailable, take the phase.**
- **Note:** The phase count returns multiplicity, not identity. Knowing how many violations happened does not say which previous pair produced the echo.
- **Card's scope:** The integer says how many zeros the loop encloses (with multiplicity); it does not say which eigenvalue is which.

**B80 | The running is measured from two sides.**
- **Note:** The conversion from a running entropy to a census uses uniform density. A nonuniform ruler archive is not an admissible stand-in for that assumption.
- **Card's scope:** The bridge assumes a uniform level density; it is asymptotic in the size of the region.


### Orientation, optics and retained records (B81–B120)

**B81 | The transport is flat; the bundle keeps the curvature.**
- **Note:** A topologically flat whole does not erase the components' responses. Quotients and sums can hide the part that decides an extension.
- **Card's scope:** At a collision the individual band curvatures diverge (B73) while the block stays bounded (B35).

**B82 | The recessive constant crosses the collision.**
- **Note:** A finite formula for a connection does not settle the unknown recessive coefficient. Preserve the open part rather than filling it with analogy.
- **Card's scope:** The three Catalan rates are source measurements on that field; which closed form ρc(λc) takes, and the Stokes cusp, stay open.

**B83 | The frame is part of the instrument.**
- **Note:** The same sample can look different in different frames. Freeze rulers and test the new clock, rather than changing the pool along with the instrument.
- **Card's scope:** The source’s 2.7% → 25.8% and 1.7 × 10⁻⁵ are its own run.

**B84 | Two sectors say what, one says why.**
- **Note:** The perturbing sector is named separately from the base sectors. Split out the extra data the proposed reader needs.
- **Card's scope:** The decomposition is exact; the clean separation of roles is asymptotic.

**B85 | The real part of a rank-one complex form is never definite.**
- **Note:** The transpose and the adjoint produce different signs. Treat any signed or directed kernel on rulers as unlicensed until its positivity is shown.
- **Card's scope:** For the sesquilinear form uu† the real part is semidefinite and the statement is different.

**B86 | The pairing that pins the geometry shut degenerates on the divisor.**
- **Note:** The symmetrizing pairing itself can fail at a divisor. Track the condition number or feasibility margin of the certificate, not just its numerical output.
- **Card's scope:** On the divisor B ceases to exist, which is where defective collisions can sit (B42).

**B87 | A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical.**
- **Note:** Allowed coupling is decided by the actual action; symmetry names are not enough. Compute how reversal acts on any proposed odd ruler statistic.
- **Card's scope:** The weights must be read from the actual action; naming the group is not enough (Z₃ allows what SO(2) forbids).

**B88 | Shape space is a crystal: uniaxial when protected, biaxial when not.**
- **Note:** Perturbing mass changes the arrangement of degeneracies. Use asymmetric ruler controls rather than thinking the symmetric benchmark exhausts the geometry.
- **Card's scope:** Positions depend on how distances are weighted by mass; the uniaxial–biaxial split does not.

**B89 | Reciprocity breaks at first order; conductance can only see it at second.**
- **Note:** A signed directional response appears one order before the even response in this model. Invent an odd timing channel before squaring or symmetrizing it.
- **Card's scope:** Two-terminal conductance only; multi-terminal resistances can be odd in the field.

**B90 | The clock exponent says whether a system is open.**
- **Note:** Generic square-root and linear laws arise from different degeneracy structures. A clock exponent cannot be imported from the analogy.
- **Card's scope:** Tuned tangencies give larger exponents; the horizon reading is an analogy, graded H inside a T card.

**B91 | The licence lapses before the metric degenerates.**
- **Note:** The loss of a positive Gram license precedes metric degeneracy in the declared plane. A readable score can outlive its power to certify anything.
- **Card's scope:** A two-band family has zero slack and no interval between the walls (B23). The scope is a two-parameter plane; inside a larger perturbation space the restriction to a plane is not the full object.

**B92 | The determinant discards exactly one wrap.**
- **Note:** Endpoint compression forgets integer phase wraps. Late cancellation in a final count need not erase the events that occurred between endpoints.
- **Card's scope:** The integer depends on the branch convention; its changes, not its value, carry the information.

**B93 | A branch condition is not a positivity condition.**
- **Note:** A branch-based count is not positivity. Do not conclude a candidate supports a nonnegative law because a signed summary exists.
- **Card's scope:** For the full zeta-regularised eta of an unbounded operator the finite count is the leading piece; the regularisation is cited, not rebuilt here.

**B94 | A ledger that is Lipschitz in the forgiving metric cannot mark a wall.**
- **Note:** A uniformly Lipschitz intensive score goes quiet under small normalized defects. Good warning against basing an exact rejection on a washed-out bulk average.
- **Card's scope:** A Lipschitz observable cannot be bounded below while the defect is not — it can never mark a wall.

**B95 | The threshold profile reads the cycle type.**
- **Note:** Cycle type and placement are independently visible to different readings. Make controls holding one fixed while changing the other.
- **Card's scope:** The profile is blind to placement; the per-cell demand reads placement and is blind to cycle type.

**B96 | The gap between the rails is the supply.**
- **Note:** A mismatch of return routes is the organizing picture, not a mechanism. Translate into an explicit left/right witness before counting anything.
- **Card's scope:** This is a reading: it orders the picture, it does not supply the mechanism.

**B97 | A threshold ratio is a Smith coordinate.**
- **Note:** The Smith chart is a convenient coordinate for a ratio. A useful display of a ruler is not automatically an optical or extremal law.
- **Card's scope:** A point on the chart is not a measured electromagnetic reflection coefficient.

**B98 | The atom and the film share an addition law.**
- **Note:** An addition law may agree across two coordinate charts while the underlying dynamics differ. For a repeated reducer, check its composition on actual data.
- **Card's scope:** A complex film map needs a conjugate in the denominator before it is a disk isometry.

**B99 | A shell wall separates into two contributions.**
- **Note:** The two signed terms must be independently known to carry predictive weight. Do not fit one from the total and call the split an explanation.
- **Card's scope:** With inferred Zeff this is a parametrization, not an independent prediction.

**B100 | The echo crosses a circle, not a radius cutoff.**
- **Note:** The boundary is relative to a baseline record, rather than to zero. For a placement test, report which previous return the new arrival changes.
- **Card's scope:** A finite detection threshold moves the boundary; the identity is not a measured reflectance law.

**B101 | The thin end is a shunt with a reference plane.**
- **Note:** A reference plane changes the reported phase. Declare the origin and clock convention before comparing two scans.
- **Card's scope:** DC conductance or threshold energies do not supply the optical response this needs.

**B102 | Ratios need an anchor to recover binding.**
- **Note:** Ratios reconstruct only after an anchor is supplied. Endpoint normalization matters when a record otherwise knows only relative changes.
- **Card's scope:** Threshold reconstruction does not rebuild a wavefunction or optical matrix elements.

**B103 | Three cumulants recover three transmissions.**
- **Note:** Recovery from moments depends on channel count and root separation. A few distinct cumulants are not a proof of a unique ruler.
- **Card's scope:** Near-repeated roots make the inversion ill-conditioned; more channels need more cumulants.

**B104 | Silence is certified by finitely many moments.**
- **Note:** Finite silence is exact for a finite, time-invariant transfer of known dimension. On rulers, prove a stopping length from the actual readout rather than using a fitted effective dimension.
- **Card's scope:** Silence is relative to these input and output maps; it does not say the hidden state is absent.

**B105 | Discarded products return as an associator.**
- **Note:** A reduction can discard terms that reenter later. Compare merge-then-read with read-then-merge, and name the missing cross returns.
- **Card's scope:** A reduced calculus is associative only where the displayed defect vanishes on the intended domain.

**B106 | One more color resolves this blind census.**
- **Note:** One separating modular read is a proof of inequality; matching samples is not equality. Look for small exact separating witnesses, not another prettified score.
- **Card's scope:** An equal residue would not certify equality; this is a finite census, not completeness of the colored Jones hierarchy.

**B107 | A knot does not fix its field loading.**
- **Note:** Initial data and relaxed data have distinct licenses. Matching the starting ruler fingerprint need not predict whether a prefix can extend.
- **Card's scope:** Independence of the initial map does not survive relaxation; minimization can change topology.

**B108 | The same local record can lead to opposite futures.**
- **Note:** The joint phase is missing from both local records. Keep the link between the original arrival and its later return, not just the two marginal counts.
- **Card's scope:** Dephasing changes the global state; it is not a cost-free intervention.

**B109 | The moving subspace has a Fisher speed.**
- **Note:** Motion and entropy are different quantities here. Don't assign a cost to a changing ruler projection without a definition and proof.
- **Card's scope:** The state stays uniform on its support, so its entropy stays ln k; a bath is needed to assign a cost.

**B110 | A silent direction can change the next response.**
- **Note:** A currently silent change can alter the next derivative. Measure extension options at a stopped clock, not just whether the prefix happens to be Sidon.
- **Card's scope:** Freezing the eigenbasis can erase the three-state terms that carry the effect.

**B111 | The bath reads a response at its own rate.**
- **Note:** Sensitivity depends on the declared time-weighting. Compare timing probes at equal mark budget, not at an arbitrary fitted response frequency.
- **Card's scope:** Other baths need their own weights; no finite-rate exact work equality is asserted.

**B112 | The kernel decides whether the SLD exists.**
- **Note:** At a kernel, compatibility is an exact extra requirement. Regularization can be diagnostic but not a certificate of zero-supplier closure.
- **Card's scope:** A γ-regularized solve is not an exact solution at finite γ.

**B113 | The outer gap holds what the inner gap cannot.**
- **Note:** The outer gap can stabilize a block despite instability inside it. A group-level survivor may be certified even when individual candidate identities are unresolved.
- **Card's scope:** The constant-one operator-norm version needs spectral-order or interval hypotheses.

**B114 | The first surviving derivative is still tangent.**
- **Note:** A reparametrization can expose a first nonzero tangent without being invertible at zero. Verify a clock change before calling it new information.
- **Card's scope:** Odd m separates the two sides; t = εm is not a local diffeomorphism at zero.

**B115 | Three distances lose the triangle’s orientation.**
- **Note:** Mirror configurations share the distance record but lose signed orientation. Split reflection from genuine noncongruent equal-tag witnesses.
- **Card's scope:** The distance-record metric is not the round mass metric that drives the motion.

**B116 | A permutation count is a projector distance.**
- **Note:** A distance conversion preserves exactly the defects it starts with. It does not create a new barrier just because it is written in projector language.
- **Card's scope:** The two vanish together, so the bridge gives no obstruction to soficity.

**B117 | Swaps are the extremal shuffle.**
- **Note:** The generator type explains how two metrics compare. Shuffling to a null control must preserve what it claims to preserve.
- **Card's scope:** Lower equality only when U = V; a rigidity statement about finite distance, not non-soficity.

**B118 | Every spin gives a larger saturated band.**
- **Note:** Saturation persists in a structured larger family, not for generic larger dimensions. Look for the family-level reason rather than extrapolating one exhibit.
- **Card's scope:** Generic multilevel perturbations need not saturate; match orientation before signing the Chern integer.

**B119 | The metric dipole also bends the path.**
- **Note:** Differentiating a metric gives a candidate connection only while the metric works. Raw ruler gaps do not arrive with such a connection.
- **Card's scope:** At a fold the inverse metric fails and continuation needs extra structure; not every Hall tensor is a geodesic force.

**B120 | The data decide which grain can be named.**
- **Note:** Report the grain that survives independent splits. If only a class-level separation survives, don't name particular marks as the cause.
- **Card's scope:** PCA stability does not measure Berry curvature or establish a physical transition.


### Metric licenses, probes and budgets (B121–B160)

**B121 | At the coplanar wall the transport splits into a shape pair and three shears.**
- **Note:** A controlled wall splits the problem into independent blocks, then a deeper stratum changes that split. Use explicit dependency checks on the ruler components.
- **Card's scope:** At the collinear stratum w₂ = w₃ = 0, where a second eigenvalue of G vanishes.

**B122 | A Jordan block grows before it decays exactly when κ = |μ|/b > 2.**
- **Note:** A transient threshold is relative to a declared norm. This is a warning against relaunching the parked nonnormality statistic in a new frame.
- **Card's scope:** In a metric where the operator is normal there is no transient at all; the bound belongs to the norm.

**B123 | Leave the orthogonal projectors and the overlap can exceed the rank.**
- **Note:** The rank cap rests on orthogonal projectors; a bare idempotent is not enough. Keep pointwise integrality and nonnegative mixture constraints separate.
- **Card's scope:** On orthogonal projectors (P = P†) q is positive and the cap holds; a restricted family carries its own inertia.

**B124 | A metric wall can sit where no eigenvalues meet.**
- **Note:** A representation wall need not be a collision wall. Distinguish a measurement breakdown from a genuine repeated distance.
- **Card's scope:** This is an oblique family; for orthogonal projectors the form cannot change sign.

**B125 | The trace-log of the imported form-space operator starts with the Einstein term.**
- **Note:** The leading trace-log term is specific to its imported curvature operator. No curvature model for a ruler follows.
- **Card's scope:** The covariant variation, the branch and the form-space normalisation are further inputs; the projector metric of B1 is a different object.

**B126 | The selected trace-log answers every source probe; finitely many fix it.**
- **Note:** An unperturbed scalar is weaker than its family of responses. Ask a fixed ruler ledger several declared questions rather than trusting one number.
- **Card's scope:** The unperturbed number ZC alone does not determine the subspace; without positivity the response is not a measure.

**B127 | Regularised response caps at 1/η and saturates only on a kernel.**
- **Note:** A maximal regularized response detects an exact kernel, but conditioning worsens as the regulator vanishes. Prefer exact discrete witnesses to tiny numerical margins.
- **Card's scope:** As η → 0 the bound becomes poorly conditioned; the specified field-Jacobian identification is excluded.

**B128 | The defect and the branch guard share one budget: δ + g² ≤ 4.**
- **Note:** A defect and a branch margin can share a budget only in the proved geometry. Don't subtract two arbitrary ruler scores and call it a bound.
- **Card's scope:** At g = 0 (R has −1 in its spectrum, as at δ = 4) the principal branch selects nothing.

**B129 | Which-path knowledge and visibility are two entries of one Gram.**
- **Note:** Visibility loss can be caused by mixedness, not failure of positivity. A weak classifier need not diagnose the obstruction.
- **Card's scope:** A loss of visibility alone is not a negative direction of any Gram; it can be mixedness.

**B130 | Below the gap, the optical response and the quantum metric share a null space.**
- **Note:** Positive weights below a pole prevent cancellation; signed weights between poles can hide a nonzero signal. Keep raw side-specific counts when using a combined probe.
- **Card's scope:** Between poles: H₀ = diag(0, 1, 2) with couplings 1 and 2 has α = 0 at y = x² = 4/3 while g = 2.

**B131 | Two optical readings bound the metric from both sides.**
- **Note:** Two-sided bounds need an independent budget to close. If a ruler test has only one side, don't fill the other from its calibration.
- **Card's scope:** Without the budget F only the lower bound survives; an empty interval means the hypotheses fail.

**B132 | A probe set either certifies the target or leaves an invisible perturbation.**
- **Note:** A new measurement either lies in the old linear span or supplies a witness that the old measurements miss. Adapt this as a certificate challenge, with a separate check on nonnegative laws.
- **Card's scope:** Special observed values (exact zeros on a positive boundary) can carry extra information this uniform statement ignores.

**B133 | The off-diagonal block counts the mixed channels.**
- **Note:** The off-diagonal block exactly measures a lost cross term only on the declared orthogonal model. On ordered events build the cross term directly.
- **Card's scope:** For an oblique (Riesz) projector or a generic thermal correlation matrix the identity needs modification.

**B134 | A gapped Gram limit selects a line; the minimal solution is that line.**
- **Note:** The gap selects a line; without it the selection is ambiguous. Keep near ties in candidate scores rather than force a winning placement.
- **Card's scope:** Without a gap the top line need not be unique; a line is selected, not an arbitrary subspace.

**B135 | Dual transport conserves the pairing, not the Euclidean metric.**
- **Note:** The conserved dual pairing is not the Euclidean length. If a coordinate change supposedly changes the answer, test what was kept fixed.
- **Card's scope:** A coordinate change with an untransformed Euclidean metric changes the instrument; conservation alone does not identify a number.

**B136 | The eigenline curvature is certified from the spectrum, and the bands sum to zero.**
- **Note:** The sum over bands forgets the partner information that individual terms use. Keep the ordered carrier of a ruler collision.
- **Card's scope:** At a degeneracy the denominators vanish; an arbitrary parameter-dependent change of basis is not a gauge transformation here.

**B137 | Non-normality is connection energy.**
- **Note:** Connection energy is an identity with unitary edges. A cheap scalar gap statistic would not be the same object without an exact transport model.
- **Card's scope:** Non-unitary edge blocks break the identity; the scalar case reduces to the weighted Dirichlet identity.

**B138 | Join edges force thickness three: C₇[K₄] is not biplanar.**
- **Note:** A plain edge budget can prove what a more elaborate diagnostic cannot. Seek direct combinatorial bottlenecks, but do not import the planarity count.
- **Card's scope:** At r = 3 the join edges (63 for n = 7) fit under the budget (76): the count proves nothing there.

**B139 | A traceless perturbation enters the zeta ledger at second order.**
- **Note:** The zero linear term comes from tracelessness, not from ignoring it. A cancellation claim needs its exact constraint and convergence domain.
- **Card's scope:** Without tracelessness a first-order term returns; outside the convergence radius the series fails.

**B140 | The projector is Lipschitz while the gap holds; its eigenvectors need not be.**
- **Note:** The whole projector can stay stable while its eigenvectors turn. Report robust groups and unstable representatives separately.
- **Card's scope:** When the margin closes (a cluster member meets the contour) the bound becomes vacuous.

**B141 | A gapped census obeys an area law and ignores the region size.**
- **Note:** A boundary law follows from decay, not merely from naming a boundary. Near-end ruler evidence does not say the interior can be discarded.
- **Card's scope:** At a gapless point (an extended Fermi surface or a Dirac node) the area law fails.

**B142 | The cubic form of the volume metric is its Christoffel data; geodesics close in form.**
- **Note:** The cubic data come from a differentiable Hessian metric with commuting derivatives. The analogue is to look for a third response, not to assert a ruler geodesic.
- **Card's scope:** Off the open cone, at det G = 0, the potential and the metric diverge.

**B143 | Boundary rates split on the smooth divisor and merge at its corner.**
- **Note:** Two rates separate on a smooth approach and merge near a corner. Test a clock map on simultaneous collisions as well as isolated repeats.
- **Card's scope:** The singularity class of the corner in Arnold’s hierarchy is not settled; the Lyapunov operator A₀ has a single rate everywhere.

**B144 | Gluing keeps the resolvent bound when the coupling is small.**
- **Note:** Weak seam coupling gives a norm bound with an explicit margin. Across an ordered cut, measure cross-pairs before treating blocks as independent.
- **Card's scope:** Beyond the smallness condition there is no guarantee; a non-normal block amplifies a large seam.

**B145 | The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε.**
- **Note:** The singular-value product and difference explain the bulge; the square root isn't a fitted trend. No comparable ruler exponent has been shown.
- **Card's scope:** For a normal operator the radius is ε; the square-root law is the signature of the coupling.

**B146 | The permutation coboundary constant of the complete complex is k/3.**
- **Note:** Triangle defects counted over stars reveal whether labels close consistently. Use exact additive cycles as a separate reader, not the permutation k/3 constant.
- **Card's scope:** For F₂ coefficients the constant is larger at k = 4 (2) and 8 (20/7); whether F₂ reaches k/3 at larger powers of two is open.

**B147 | A cycle’s entropy deficit scales to 2ζ(3).**
- **Note:** Parity controls the asymptotic constant and normalization can erase it. Preserve even/odd and reflection strata when comparing ruler clocks.
- **Card's scope:** Normalising by λmax loses the reading: a 3-cycle would then score zero.

**B148 | Under a tensor product the misses multiply.**
- **Note:** Misses multiply in a special tensor model. Independent candidate families cannot be assumed to multiply their exclusions.
- **Card's scope:** This is not a finite-depth composition law for arbitrary full-rank commutator stress.

**B149 | Apéry’s polynomial sits inside the Catalan transport.**
- **Note:** Shared characteristic polynomials are a clue, not a connection already demonstrated. The right follow-up is to exhibit matched dynamics or a counterexample.
- **Card's scope:** This is an observation about spectra; whether it reflects a relation between the constructions is not settled.

**B150 | The constant is recovered, not chosen.**
- **Note:** A compatibility law induces a constant without determining it. Don't turn a free scale in a ruler model into a predicted constant.
- **Card's scope:** The value of the constant is not predicted: a trace-free law with matter conservation admits every Λ. This is the unimodular-gravity reading (classical), quoted here with its hypotheses.

**B151 | The offset is the log-odds of empty against full.**
- **Note:** A signed empty/full contrast preserves information entropy can lose. Keep absence and excess as separate books before combining them.
- **Card's scope:** Exact 0 or 1 occupations make the trace undefined; a regulator must then be stated.

**B152 | A particle–hole symmetry pins the offset at zero.**
- **Note:** Cancellation at reflection symmetry says nothing about asymmetric cases. Include both in a matched control, with protected fixed points labelled.
- **Card's scope:** The protection is a property of the region and the symmetry together; an odd interval has an unpaired sublattice and carries a nonzero offset.

**B153 | The offset is a rapidity: τ = 2 artanh a.**
- **Note:** The algebraic rapidity is exact, but the endpoint limit and alternating sign are separate claims. Ratios must keep the sign ledger.
- **Card's scope:** The endpoint is a large-size limit, not a finite-L identity; the sign alternates with (−1)n and is a separate statement from the magnitude.

**B154 | One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant.**
- **Note:** A probe that sees only traceless changes cannot see a scalar offset. Missing degrees of freedom should be named rather than treated as zero.
- **Card's scope:** The test fixes KA up to λI; the offset (B151) needs the empty/full ratio, a separate calibration.

**B155 | On the shape sphere the Gram spectrum is cos²ϑ and 1.**
- **Note:** Invertibility and a separating gap are different. Absence of a collision does not make the nearest-wall direction unique.
- **Card's scope:** At the poles the gap closes: invertibility (det M → 1) does not supply a projector.

**B156 | No global most-rigid direction on the shape sphere: the poles sum to χ(S²).**
- **Note:** Local preferred directions need not fit into one global field. A moving cut may need a rule that changes at actual branch points.
- **Card's scope:** With unequal masses the poles are no longer protected and the degeneracy becomes a genuine cone, with half-integer index and eigenvector holonomy −1.

**B157 | Knot complements carry an integer record; a mirror-symmetric knot records zero.**
- **Note:** The signature records topology under its own hypotheses. A vanishing odd reader on mirror-fixed inputs is a good control, not a theorem about rulers.
- **Card's scope:** Seifert-fibred pieces carry fractional values (excluded at conjecture grade); torus bundles are excluded by the rigidity axiom, not proved absent.

**B158 | A large weak value is paid for in success probability.**
- **Note:** A large response can cost success probability. Treat a spectacular separation on a single rare fiber as rare until coverage is measured.
- **Card's scope:** The bound concerns the weak value itself; whether a finite-strength pointer reads it is a separate question.

**B159 | A path ledger is a potential exactly when every loop is silent.**
- **Note:** A consistent edge ledger can be recovered from a tree and tested on cycles. If only local distance assignments are known, cycle discrepancies locate incompatible joins.
- **Card's scope:** Silence on loops gives a label, not an orientation; antisymmetry of reachability needs separate hypotheses.

**B160 | Common time is a covariant generator equivalence; projector geometry cannot set the seconds.**
- **Note:** Without a declared frame one can manufacture common time. Fix what the ruler clock reads before comparing arrival histories.
- **Card's scope:** The criterion is relative to the chosen frame; without a frame any two generators can be related.


### Return, flow and the two books (B161–B200)

**B161 | A hidden preservation shows as a finite return.**
- **Note:** A hidden difference is observable only if it comes back through the declared readout. This invites a future-extension test on prefixes sharing a present fingerprint.
- **Card's scope:** A nonzero kernel is not enough; only a nonzero 𝓡𝓛jΔ counts.

**B162 | Entropy produced = correlation built + heat exported.**
- **Note:** The accounting is integrated and includes correlations. An apparent gain from merging two ledgers may come from lost correlation rather than a true saving.
- **Card's scope:** It is an integrated statement; it does not assert a nonnegative instantaneous rate in a finite recurrent model.

**B163 | A torus knot’s Dirac-time arcs are its eta window.**
- **Note:** The arc-to-eta bridge is built from separate results and torus-knot assumptions. Keep the declared hypotheses with every handoff.
- **Card's scope:** The link to ρ uses three cited results (Burde–de Rham–Klassen, Lin–Herald, Atiyah–Patodi–Singer) on their own hypotheses; non-torus knots need their own computation.

**B164 | A static magnetic zero mode cannot source its own field.**
- **Note:** An exact zero mode doesn't source the proposed current under the static magnetic premises. Treat this as a model of a clean negative result, not a ruler analogy to push.
- **Card's scope:** Stationary Maxwell–Dirac solutions with E ≠ 0 exist (Esteban–Georgiev–Séré); whether any carries linked field lines is open.

**B165 | Tilting the field into the shear trades amplification for stored stress.**
- **Note:** No growing eigenmode is not the same as no transient response. On the ruler target distinguish an invalid endpoint from candidate trajectories that grow then disappear.
- **Card's scope:** Fixed k, two-dimensional slice: optimizing over wavenumber and 3D mechanisms gives larger transient growth. The stress reading of the commutator is an interpretation [H]; its size depends on the norm.

**B166 | One ratio, λ/d = 13.96, predicts the vortex growth rates.**
- **Note:** The fastest mode fixes the scale only for the chosen shear profile. In a ruler experiment specify the source of any feature scale.
- **Card's scope:** The ratio depends on which kmax is used: 0.450 (paper), 0.4446 (Michalke) or this lane’s own value, a spread of a few percent. This checks the classical premise, not the inclination results.

**B167 | The dynamo wave is born at an exceptional point.**
- **Note:** Birth and onset differ. Count separately the first additional signal, the first actual exclusion, and the first certificate that survives controls.
- **Card's scope:** The wave is born damped; this variant onsets steadily at α₀ = 12.70, so all cyclic behaviour here is subcritical and transient.

**B168 | A constant fit to an evolving target overshoots its campaign mean.**
- **Note:** A static fit to an evolving target is distorted by acquisition order. Compare ordered histories on a common sampling schedule.
- **Card's scope:** The size of the bias depends on the evolution law and the acquisition order. It does not by itself explain the elevenfold ZrD₂ disagreement.

**B169 | No counting precision separates the evolving-state parameters.**
- **Note:** More precision doesn't fix shape collinearity. Pair complementary queries instead of grinding another larger instance of the same probe.
- **Card's scope:** The fix is a different measurement, a two-energy interleaved ratio against controlled fluence, not a better fit.

**B170 | Russell’s universe is the inverse-cube world.**
- **Note:** The scaling implication is exact; the historical and physical interpretation is separate. No inverse-cube law is licensed in this target.
- **Card's scope:** The mathematics is exact; the claim that this is what Russell saw is a reading (H). His masses, charge sign and periodic table fail.

**B171 | The transport is normal in its own metric; its non-normality belongs to the frame.**
- **Note:** Changing metric can remove apparent nonnormality. A result invariant only in one frame needs its metric named.
- **Card's scope:** At the wall, where gW stops being a metric on the Gram tangent space.

**B172 | The cover keeps a sign the Gram observer cannot see.**
- **Note:** A lift keeps a sign erased by a Gram observer. Preserve the log of orientation before any convention folds two readings together.
- **Card's scope:** A loop that does not encircle the wall point returns +1 in every chart.

**B173 | Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D.**
- **Note:** A quartic encodes a Weyl class under a specified bijection. Similar Jordan structure does not identify a gravitational and a combinatorial operator.
- **Card's scope:** Beside a transport operator the comparison is of Jordan structure and unfolding exponents only; a Weyl tensor is not a transport operator.

**B174 | A mirror-fixed object keeps only its even readings.**
- **Note:** Odd probes vanish on fixed points by symmetry. Use a symmetrized ruler as a null check and an asymmetric equal-tag pair as a signal check.
- **Card's scope:** Readings odd under the mirror — signature, imaginary part, the handed part — vanish on a fixed object and say nothing there.

**B175 | A boundary that returns nothing is a matched load; the horizon is one.**
- **Note:** No reflected signal is not the same thing as full absorption or no causal return. On rulers distinguish absence at the current clock from absence forever.
- **Card's scope:** No reflection is not full absorption, and an impedance says nothing about causality; the horizon reading is structural.

**B176 | The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH.**
- **Note:** A marginal thermal record loses joint information; the ratio is not an absolute scale. Keep return partner labels where the new question needs them.
- **Card's scope:** The offset fixes only the ratio ω/TH, never an absolute scale; a bosonic mode has no “full” state.

**B177 | The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube.**
- **Note:** The orbital stability wall is not the horizon. Avoid merging distinct failure points just because they look alike in a rendered shape.
- **Card's scope:** This is the orbit family’s generator, not the horizon; the horizon is a geometric fold (B179).

**B178 | Climb or swap: how loops permute a family of exceptional points labels the family.**
- **Note:** Track labels through loops; losing a mode makes the permutation readout incomplete. On ruler paths keep original witnesses through an edit cycle.
- **Card's scope:** A mode leaving the tracked window breaks the labelling; only labelled modes are counted.

**B179 | A horizon’s static base and the coplanar wall share one fold normal form; only κ differs.**
- **Note:** A smooth fold normal form excludes the extremal case. If a display looks folded, separate true degeneracy from the chosen coordinate.
- **Card's scope:** At an extremal horizon proper distance diverges logarithmically and the lapse is exponential in it: there is no fold.

**B180 | Fisher information is eight times the shape kinetic energy.**
- **Note:** Fisher and kinetic quantities agree in the declared model, but both lose the mirror sign. Use an independent orientation channel, not another metric read.
- **Card's scope:** Fidelity, like every function of G, cannot tell a configuration from its mirror image; only the oriented cover can.

**B181 | Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃.**
- **Note:** The lifted coordinate gives the factor two; the sign still comes from measured examples. Do not substitute a pretty local form for a universal sign proof.
- **Card's scope:** The sign for gravity is measured on samples, not proved; at a collision the slope diverges.

**B182 | Delay is not trapping: a slow return and no return differ only in the limit.**
- **Note:** A delayed return is not a trapped return. A cutoff clock is an observation, not a theorem that no collision or completion can happen later.
- **Card's scope:** This is a conditional energy model, not a simulation of a star or a black hole.

**B183 | Non-normality has an opposite: the energy of the anti-parallel field.**
- **Note:** Parallel and opposed energies are paired by a sign in a unitary graph model. Here the useful cue is to keep both ends of a defect, not reuse the graph identity.
- **Card's scope:** With non-unitary edges the factor Aij no longer leaves the norm; the edge sum then carries weights and orientation.

**B184 | The two books are the halves of one product: a fixed budget and a signed trace form.**
- **Note:** The two books split a fixed input budget; the budget itself changes with the field. Compare the same candidate pool before speaking of preserved mass.
- **Card's scope:** The budget is an identity of a fixed field, not a conservation law: when the field itself changes, the budget changes with it.

**B185 | Both books are Born sums over the transport.**
- **Note:** The overlap weights mean probabilities only with their normalization. An empirical gap table must justify the law it is claimed to represent.
- **Card's scope:** For a non-unitary edge map the weights are not stochastic and the reading has no probabilistic meaning.

**B186 | The sector flip is a quarter turn, and it swaps the two halves.**
- **Note:** One sector flip cannot be assumed to work for a whole family. An orientation trick that works on one ruler may fail as the cut moves.
- **Card's scope:** No single sign need exist for a family: σz, σx and J have no common anticommuting sign.

**B187 | Odd loops frustrate the opposite; the double cover holds both books as one.**
- **Note:** An odd loop can obstruct consistency of a sign choice; the cover keeps the two readings. Candidate cycles are worth inspecting only after specifying their signs and edges.
- **Card's scope:** A holonomy that carries its own sign rescues an odd loop: a half-turn σz leaves a two-dimensional set of anti-parallel fields.

**B188 | Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5.**
- **Note:** A new dimension genuinely changes which local constraints can coexist. An extra feature should be judged by surviving configurations, not feature count.
- **Card's scope:** A prescribed nontrivial transport changes the odd-cycle obstruction; the structural link to contextuality is a comparison, not one theorem with Gleason’s.

**B189 | One scalar edge is one reflecting step.**
- **Note:** Squared book ratios erase which end is larger. The right analogy is an intentionally signed return clock, not a claim that a ruler is a reflector.
- **Card's scope:** Exchanging the ends negates Γ and leaves both books unchanged: the books do not say which end is larger.

**B190 | Every edge obeys a complementarity relation, P² + V² + L² = 1.**
- **Note:** Normalization trades away absolute scale. A dimensionless score and the raw exclusion counts answer different questions.
- **Card's scope:** P and V are invariant under a common scaling of both ends; the relation does not fix absolute size.

**B191 | A constant is invisible to the connection energy; the opposite records it.**
- **Note:** Centering is invisible to one book but counted by the other. Freeze origin and baseline for a signed clock comparison.
- **Card's scope:** Centering moves the balance point: centered rank-k projectors in ℂr balance at ρ = k/r, uncentered ones at ρ = 0. The background must be declared before balances are compared.

**B192 | The opposite has a gap exactly when every component holds an odd cycle.**
- **Note:** Odd-cycle obstruction gives a gap under positive edge weights. A bipartite supplier structure may require a different reader; no signless-Laplacian bound has been established.
- **Card's scope:** On a bipartite component the opposite has a zero mode, the alternating field, and gives no bound.

**B193 | On an odd ring the two books take turns, and together they cut the worst frustration to a quarter.**
- **Note:** Pairing two energies changes the worst case under the planar assumptions. Compare complementary scans on a worst-case witness rather than averaging pretty examples.
- **Card's scope:** The frustration comes from the real plane: a complex rank-one field escapes a single loop entirely (B194).

**B194 | One loop never frustrates a complex subspace field; two incompatible loops do.**
- **Note:** One closure can always find a complex eigenline; incompatible closures can obstruct it. Look for two individually passable joins that cannot be satisfied by the same configuration.
- **Card's scope:** This is distinct from the first obstruction, a holonomy that is not diagonalisable with unimodular spectrum.

**B195 | The two ends of one zeta pencil are the two books.**
- **Note:** Two readers can be evaluations of one graph pencil. That is a design cue, not a number-theoretic use of graph primes.
- **Card's scope:** These are graph primes, closed non-backtracking walks, not prime integers.

**B196 | A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution.**
- **Note:** Minimal solutions recast an existing condition; they do not solve it. Reformulating the Sidon target in a new language is not itself progress.
- **Card's scope:** This restates the graph Riemann hypothesis; it proves no case of any Riemann hypothesis.

**B197 | The triangle’s first prime keeps the cubic record that both books erase.**
- **Note:** Quadratic books lose a cubic loop coefficient. On rulers first try a third ordered arrival record with lower-order signatures held fixed.
- **Card's scope:** No prime here generates masses; the triangle supplies a coefficient, not a selection rule.

**B198 | At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it.**
- **Note:** The square hides sign and the twist count restores it. Find a matched signed control rather than importing the Frobenius arithmetic.
- **Card's scope:** Up is a representative of a conjugacy class, not a physical inner product or time evolution; nothing here bears on rank or on the Birch–Swinnerton-Dyer conjecture.

**B199 | One wall where the trace form vanishes: the spinning key, critical damping, the ISCO.**
- **Note:** Equal books need not mark a wall, even in the Atlas's own examples. A matched score pair is not a valid exclusion.
- **Card's scope:** Equal books on a graph are not the wall: σz and σx on one edge have E⁻ = E⁺ = 4 and four distinct eigenvalues. At a finite tolerance an underdamped response can finish first.

**B200 | Koide’s relation is the balance of the centered books on one plane.**
- **Note:** The balance reformulates Koide after several choices. Keep numerical coincidences out of claims about ruler scaling.
- **Card's scope:** This is a conditional reformulation, not a derivation: generator, shift, resource and objective are all assumptions. Full dephasing gives ρ = ⅓ for every triple, and running masses are a different object.


### Direction, endpoint, and the new v5 cards (B201–B211)

**B201 | Along the relaxation flow both books fall, and the total drained is the departure from normality.**
- **Note:** Both books fall along one flow while the flow leaves the initial graph class. An iteration must not silently replace the problem whose candidates it deletes.
- **Card's scope:** The flow leaves the graph class with unitary edges at once; it does not force E⁻ = E⁺, select a wall, or bound physical transient gain.

**B202 | Both books are blind to which way an edge runs; the resolvent is not.**
- **Note:** The same norm summaries survive reversal while a directional response does not. Let the ruler send its record from each end, and compare before pooling.
- **Card's scope:** The books are not a transfer measurement; reciprocity and its breaking are read from the resolvent or the response.

**B203 | The book ratios fix the route; the signs fix the endpoint.**
- **Note:** Route length forgets signed endpoint displacement. A ladder of absolute gap changes cannot replace the clock that records where each mark landed.
- **Card's scope:** Full absolute book pairs carry more than the ratios: for positive vertices they fix the path up to the stated exchanges.

**B204 | The boundary sets the sign of the offset: it flips when the two residuals trade places.**
- **Note:** The new endpoint factor adds to a retained interior ledger. Invent a boundary increment reader and test it holding the old prefix record fixed.
- **Card's scope:** Without protection the interior offset τB carries over; the identity still holds but the sign is shared.

**B205 | Rice–Mele and Kitaev are opposite chains for the self-dual mode.**
- **Note:** A boundary parity effect and an asymptotic doubled mode are not the same phenomenon. Long-run protection cannot be assigned from a few parity examples.
- **Card's scope:** Only the doubled (Nambu) form of the Kitaev log-odds is computed here; its many-body version is open.

**B206 | Three overlaps of two subspaces, and the books see only the first.**
- **Note:** Even exact pairwise overlaps can miss a loop phase. Test whether conditioning on pairs still leaves two disagreeing histories with the same recorded data.
- **Card's scope:** The first k power sums Tr(PR)j fix every ca, so the hierarchy is complete at that order; the books stop at j = 1.

**B207 | The doubled Schwarzschild slice reads as the two books of one scalar edge.**
- **Note:** The doubled slice shares algebra with a scalar edge; there is no identification of the two geometries. This is the right standard for imaginative ruler links.
- **Card's scope:** A doubled metric is not a field on a graph: no Penrose-type inequality follows, and no identification of the geometries is made.

**B208 | A record moves no faster than twice the square root of the weight.**
- **Note:** Only the velocity component along a projected gradient affects the offset at first order. A fresh ruler reader should ask which allowed edit the clock actually notices, not just how close any wall is.
- **Card's scope:** Drop orthogonality (P ≠ P*) and the bound fails — B210 measures where. Equality is a separate question (B209).

**B209 | The bound is tight exactly when the velocity lies along the projected gradient.**
- **Note:** Identical static data can leave alignment undecided. Search for matched ruler snapshots with different responses to a common next edit.
- **Card's scope:** The data determine the ratio when the data-fibre carries a single value: v_z = 0 (transverse), nu = 1/2, maximal coupling g = |v|^2, or a fibre with only one admissible branch. They do not in general — and an oblique H is not automatically a failure: with v = (1,0,1) at nu = 3/4, g = 1 both fibre states give R = 2/3. At n >= 3 failure is generic but not universal (transverse H at nu = 1/4 gives R = (4g - |chi|^2)/(3g) for every state). All statements need g > 0, 0 < nu < 1 and H Hermitian.

**B210 | Without self-adjointness the bound fails, and S stops being a norm.**
- **Note:** The old bound fails when the model drops orthogonality, and the repair projects onto the whole allowed velocity space. Re-derive the validity of any new ruler certificate from the admissible moves.
- **Card's scope:** Sharp off the locus but not computable from the census; the best C-only repair is K ≤ ‖[C(I−C)]⁻¹‖F², valid and loose. On the orthogonal locus K = 2S and the two agree; in the family P(c,b) with b REAL the exact constant is K = (b⁴+t²)/(t²Δ). For complex b that form fails — it can exceed ‖F‖² — and the repair is β = |b|² in place of b².

**B211 | Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level.**
- **Note:** The algebraic census survives opening but its quarter bound and geometric level count do not. A histogram of returns isn't a census of independent obstructions.
- **Card's scope:** Sharp as stated: every λ is attained by the dilation C(A) for arbitrary A, so no further restriction exists. On the orthogonal locus λ ∈ [0,¼] and the wall chart of B124 applies.
