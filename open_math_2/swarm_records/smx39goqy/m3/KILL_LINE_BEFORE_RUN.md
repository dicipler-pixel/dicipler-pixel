# Kill line fixed for the definitive primary run

The ladder reading fails if on two independent pools (i) every $T$ in $\{1,2,3,6,34,35\}$ deletes no atom all-ones does not, and (ii) the optimal price vector's per-step $T_n$ are not constant. If it fails, say so and give the residuals.

## Interpretation fixed before that run

- The primary row family is $F_{1/3}$: every index pair $e$ and every $h$, with integer distances $3d\le D$.
- The separate auxiliary quadratic universe is the published valid-rung universe: all $e,h$, $1\le d<d'\le D$, with $Q\ge0$ on every $F_{1/3}$-residual atom and $Q>0$ somewhere. It imports rows outside $F_{1/3}$ and is pool-residual-conditional as a filter, although every $Q$ is universally $\le0$ on genuine Sidon rulers.
- The fitted price is the **atom dual** $w_A$, in ascending `residual_id`/`atom_id` order. The selected optimal vertex is produced by exact `Fraction` simplex with largest-positive-reduced-cost entering, smallest-index ties, and minimum-ratio/basis-index leaving ties. Dual nonuniqueness means any fit is explicitly selection-specific.
- A zero $p_n$ with $p_{n-1}+p_{n+1}\ne0$ is `NO_T`, not an omitted measurement.
- Constructive clause (i) is supplied by m4 and independently replayed by m2/m5; this direction computes clause (ii), exact LP optima and exact duals.

No $h(N)$ conclusion is licensed by either clause. Reproducing A003022 is calibration, not progress.
