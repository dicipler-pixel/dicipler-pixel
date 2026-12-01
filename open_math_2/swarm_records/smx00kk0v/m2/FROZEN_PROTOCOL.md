# Frozen cross-k protocol (before residual-support scores)

Inputs are m4's five integer PSM certificates. Front-1's recovered Rule-R support closure and stripped certificates are used only as a declared auxiliary microscope, not as the intrinsic PSM support. At k=7,8,9 stripping changes no coefficient; hence the full-domain failures already obtained are also coefficient-identical source vectors at the three largest cells.

## Fixed maps

For source diameter S and target T, map every ordinary distance and both coordinates of every pair price by one of:

1. `diameter_nearest_half_up`: d -> floor((2*d*T+S)/(2*S)).
2. `left_offset`: d -> d.
3. `right_offset`: d -> d+T-S.
4. `unit_diameter_offset`: d -> 1+floor((2*(d-1)*(T-1)+S-1)/(2*(S-1))) (nearest, half up).

Mapped prices are summed if necessary (all four maps are injective for S<T). No coefficient is fitted on a target cell. PSM scores are invariant under physical ruler reflection without transforming prices. The complement map d->D-d is explicitly NOT called reflection and is not used to repair a certificate.

## Fixed normalizations and mixtures

Unscaled integer maps determine all score signs. `total-weight-one` divides every transported source vector by its positive total integer weight and cannot change a sign.

For each target k=6..9, also test a uniform mixture of every available earlier source, after transporting it by the same fixed map and dividing by its total weight. To remain integral, multiply source j by the product of the other source total weights. Direct latest-source transfer and all-history uniform transfer are both fixed without target data.

## Domain and kill rule

Evaluate exact integers on every retained atom in Front-1's `closure_atoms_k_D_scope0.txt`. A score <=0 on any exact retained target atom kills that transport. Record a failing atom, not just an LP status. Empty target support is reported as vacuous, not as transfer success. Also retain the completed full-domain direct adjacent scan as the stronger PSM certificate test. No family passing only auxiliary support will be called a full PSM certificate.

Pre-run normalization edge case: Front-1's k=6 stripped vector is identically zero on an empty support. A zero vector has no unit-total normalization and is omitted from all-history mixtures; the remaining nonzero stripped vectors have equal weight. This convention was fixed before any mixture target score was evaluated.
