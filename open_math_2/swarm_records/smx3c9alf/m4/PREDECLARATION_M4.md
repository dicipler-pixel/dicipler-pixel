# Order invariant — m4 hostile audit predeclaration

Written before running any order statistic.

## Fixed interpretation

Atoms are sorted tuples `0=a_0<...<a_(k-1)=D`, with every interior `(k-2)`-subset included; reversal is **not** quotiented. For integer `1<=m<=D`, `R_m(A)` is the exact set of triples `(i,j,a_j-a_i)` over all `0<=i<j<k` whose distance is at most `m`. Endpoint pairs are included, including `(0,k-1,D)` at level `D`. Level 0 is empty and omitted.

`G(k,D)` is the full set of Golomb atoms, reversals included. For nonempty `G`, `mstar(A)` is the least `m` for which no ruler has the same `R_m`; it is `INF` if a ruler matches through level `D` (equivalently, for a genuine atom, by self-comparison). Empty-ruler pools are `UNDEFINED`, not `INF`. The least repeated distance `ell(A)` is the least `d` carried by two different index pairs, or `INF` for a ruler. Agreement means integer equality or `INF=INF`; it is `NA_UNDEFINED` on an empty-ruler pool. Lexicographic tuple order determines row order and displayed witnesses only; the numerical invariant has no tie.

For a non-ruler, `mstar(A)<=ell(A)` must hold: at level `ell`, A has two pairs at one distance and no ruler can have the same record. Strict inequality means a repeat-free partial record has no ruler extension. `mstar>ell` is impossible and any such row is a checker failure.

## Declared kill and audit targets

The invariant is dead if (i) it is a function of the difference multiset, or (ii) it equals least-repeat on both nonempty-ruler pools with fewer than about 1% atoms differing, or (iii) it is a function of the rho-core hypergraph. This lane adjudicates (ii) numerically and audits evidence for (i)/(iii); it does not prejudge them.

Hostile checks: independently enumerate all atoms and rulers; compare against existing files without inheriting their reversal quotient; calculate the full `(6,17)` table with direct set records and compare a bit-coded replay; enumerate `(7,26)` rulers independently; test whether using reversal-quotiented rulers changes `mstar`; verify endpoint and sorted-index conventions on hand-checkable atoms; report empty-ruler pools as UNDEFINED.

A deliberately false certificate will assert `mstar=1` and `ell=1` for a selected atom whose computed values differ. A validator must reject it by recomputing the full record and must also accept the corrected certificate. No `h(N)` claim will be made.

Acceptance requires comparison with a named second swarm worker using independently written code; disagreement remains UNRESOLVED rather than being averaged away.
