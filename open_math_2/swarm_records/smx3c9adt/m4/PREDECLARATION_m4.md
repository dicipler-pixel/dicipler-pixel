# Hostile review predeclaration (before larger-family measurements)

## Scope and kill

This run tests only the finite ordered rho-core certificate, never an h(N) bound. The R(N) reading is killed, as instructed, if minimum-core edge or incidence counts grow linearly in k on both independently generated families: concretely, e(k)/k or i(k)/k has a positive lower bound over the measured larger-q range on each family, or no common recurrence survives independently. A kill is the expected outcome. A win would require a recurrent o(k) core with a fitted law and residual, and would still be only a compression diagnostic.

A useful general lower bound will be checked before optimizations: any C with tau(C)=rho has at least rho edges (choose one vertex from each edge), and every edge has at least two marks, so e(C) >= rho and i(C) >= 2 rho. Thus linear rho/k is enough to invoke the kill even if an individual core minimization times out.

## Calibration and construction

Use newly written finite-field polynomial arithmetic with explicit top-down reduction. Singer: GF(q^3), v=q^2+q+1, exponents modulo v whose value has zero theta^2 coefficient. Bose-Chowla: GF(q^2), exponents whose theta coefficient is 1. Declare rotations/reflections/dilations and translations explicitly. Each used lift must pass both directed modular-Sidon and integer-Golomb checks. Compare all 20 staged cuts exactly; unless all match, larger results are marked NOT COMPARABLE and the convention difference is reported.

## Hypergraph and exact methods

Rebuild each unordered distance-pair dictionary and each wrap union independently. Remove only strict supersets, a tau-preserving normalization; retain raw counts too. Compute full tau with an exact integer solver, and verify every displayed hitting witness directly. Rho of a core is independently recomputed, not inherited from a label.

Prior deletion-reduced cores are called IRREDUNDANT, not minimum. For a genuinely minimum edge/incidence core, use binary edge-selection variables and lazy valid cuts: for every hitting set X with |X|<rho found for a candidate core, require sum_{edges disjoint from X} y_e >= 1. Any core of tau rho satisfies all cuts. Iterate exact CP-SAT/MILP optimization and exact separation until the selected subfamily has tau rho. The final solver objective bound plus the feasible core gives the required lower certificate. If this does not finish, report only bounds and an irredundant core, not a minimum.

## Controls

Deliberate false certificate: for A=(0,2,3,8,15,19), N=24, claim rho=1 with X=(0). A real verifier must find a missed edge and exhaustively reject all one-mark hitters. Also replay A=(0,1,4,12,17,19), N=24, rho=1 and confirm the two rulers have the same absolute-difference multiset.

Every conclusion will be labelled PROOF, COMPUTATION, GUESS, or OPEN with its finite scope. No result counts as independently confirmed until a named second worker replays it with separate code. Any failed idea gets a REPAIR line. Final report will end with NEEDS: and FOR THE OWNER: lines.
