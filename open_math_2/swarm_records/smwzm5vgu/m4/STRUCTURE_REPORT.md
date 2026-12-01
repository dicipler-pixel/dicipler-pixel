# Structure of the one-charge incidence graphs

**Member m4, direction d3. Exact-arithmetic report.**

## Outcome

The unfiltered pooled-charge geometry has two exact, useful structures:

* its scale–pair incidence graph is a **chain bipartite graph** (equivalently, is $2K_2$-free);
* its one-charge conflict graph is a **disjoint union of cliques**, one clique for each located physical pair. Thus cross-scale de-duplication is a partition constraint, and its clique inequalities give the exact fractional stable-set constraints.

After the actual positive-payment condition $d\le M_t$ is imposed, each physical pair still has a consecutive interval of active scales. The filtered incidence graph is therefore **scale-convex (point–interval) bipartite**, and its conflict graph remains a disjoint union of cliques. It need **not** remain a chain graph: explicit $2K_2$ witnesses occur in the pooled frontier, including on the diameter-205 transport control.

This proves that location/length filtering changes the incidence structure. It does **not**, by itself, refute simultaneous saturation or prove a stronger diameter coefficient. The homometric canonical-form tests below are finite diagnostics, not asymptotic obstructions.

A separate counting consequence is general: for bounded-density scale weights, one-charge de-duplication limits the coupled reward to $O(kU^3)$, rather than the repeated-charge order $kU^4$. Fixed atomic scale profiles are not covered by that bound.

## 1. Exact geometric classification (PROOF)

Let $2U\le k$. On either end, a candidate located pair is
$$e=(\varepsilon,i,m),\qquad \varepsilon\in\{L,R\},\quad 1\le i<m\le U,\quad g=m-i\ge2.$$
It is eligible at an integer scale $t$ exactly when $1\le t<g$. These are precisely the candidate pairs in the audit's pooled endpoint charging (the two index halves are disjoint).

### 1.1 Scale–pair incidence is chain

Order scales increasingly and pairs by their gap. The neighborhoods are
$$N(e)=\{1,\ldots,g-1\},\qquad N(t)=\{e:g_e\ge t+1\}.$$
Both families are nested. Consequently no two edges can form an induced $2K_2$; the graph is a chain bipartite graph. There are $U-2$ scale vertices and $2T(U-2)$ pair vertices, so the total vertex count is $U(U-2)$. A scale $t$ has degree $(U-t-1)(U-t)$.

### 1.2 One-charge conflicts are disjoint cliques

Introduce a charge vertex $(t,e)$ for every eligible pair. Join two charge vertices when they represent the same $e$ at different scales. Sidonicity makes distances of distinct physical pairs distinct, so reflection creates no additional cross-pair identification.

For every $g=2,\ldots,U-1$, there are $2(U-g)$ located pairs of gap $g$. Each contributes a clique $K_{g-1}$, and there are no edges between cliques. Hence
$$H_U\cong \bigsqcup_{g=2}^{U-1}2(U-g)K_{g-1},
\qquad |V(H_U)|=2\binom U3.$$
In particular $H_U$ is $P_3$-free and perfect. If $z_{t,e}\in\{0,1\}$ records a charged scale, the one-charge rule is exactly
$$\sum_t z_{t,e}\le1\qquad\text{for every }e.$$
These are a partition matroid's constraints; their nonnegative relaxation is its exact fractional polytope. Selecting an actually charged subset merely takes an induced subgraph, so the cluster-graph property persists.

## 2. Length filtering: interval, not necessarily nested (PROOF)

For an actual ruler let $d_e$ be the length of pair $e$. Its scale-$t$ payment is positive exactly when $d_e\le M_t$, where $M_t=kt-T(t)$. Since
$$M_{t+1}-M_t=k-t-1>0\qquad(t<U\le k/2),$$
there is a threshold $\tau(d)$, namely the first scale with $d\le M_{\tau(d)}$, such that the positive-charge scales of $e$ are
$$\{t:1\le t<g_e,\ d_e\le M_t\}=[\tau(d_e),g_e-1],$$
intersected with the available scale range and possibly empty.

Thus every pair vertex has a consecutive neighborhood on the ordered scale part: the graph is scale-convex/point–interval bipartite. Distance filtering can change both endpoints of that interval and can destroy nesting, but it cannot create a conflict between distinct pairs.

### Explicit frontier $2K_2$ (COMPUTATION, independently checked by brute force)

On
$$A=(0,1,4,17,49,68,73,75,96,102),\qquad k=10,\quad U=5,$$
take the left pairs $(a_1,a_3)=(0,4)$ and $(a_1,a_4)=(0,17)$, of gaps 2 and 3. Since $M_1=9$ and $M_2=17$:

* the length-4, gap-2 pair is active at scale 1 only;
* the length-17, gap-3 pair is active at scale 2 only;
* scale 1 excludes the latter because $17>M_1$;
* scale 2 excludes the former because its gap is only 2.

These two pairs and scales induce $2K_2$. Both pairs lie in the permitted left frontier. This kills the conjecture that length-filtered frontier graphs are always chain.

The diameter-205 control also has a frontier $2K_2$, at scales 1 and 2: its right-end pairs $(194,205)$ and $(180,205)$ have gap/length pairs $(2,11)$ and $(3,25)$, while $M_1=15$ and $M_2=29$.

## 3. Structural dense-reward bound (PROOF)

Use the audit variables $z_{m,t,i}\ge0$, with one-charge constraints $\sum_t z_{m,t,i}\le1$ for each located left pair and the same choice on its reflection. Put $W=\max_t w_t$. At frontier $m$ there are only $(m-2)_+$ pair classes with at least one eligible scale. Therefore, without even using the endpoint-capacity constraints,
$$\begin{aligned}
R_1&=2\sum_{m,t,i}w_t(M_t+1)z_{m,t,i}\\
&\le 2W(kU+1)\sum_{m=2}^U(m-2)_+
=2W(kU+1)T(U-2)=O(kU^3W).
\end{aligned}$$

For the audit discretization $w_t=U\nu(((t-1)/U,t/U])$ of a fixed bounded density, $W=O(1)$, so $R_1=O(kU^3)$. The coupled term consequently has lower order than the repeated-charge $\Theta(kU^4)$ reward whenever the latter is nonzero. With a fixed finite atom set, $W$ may instead be $\Theta(U)$, and this degeneration argument does not apply.

This is a structural reward bound only. The general domination of the one-charge diameter certificate by the repeated-charge certificate is proved independently in d4's `one_charge.md`; no new optimum is claimed here.

## 4. Exact computations and packet controls

### 4.1 Baseline replay (COMPUTATION; COMPLETE for its stated assertions)

`audit_replay.py` reproduced:

| $k$ | $U$ | integer ceiling of the finite diameter bound |
|---:|---:|---:|
|256|24|57,909|
|4096|99|16,274,370|
|10000|154|98,075,287|

It also checked the synthetic rulers and the diameter-205 ruler from the audit, and verified symbolically
$$C^2=\frac{2+\sqrt3}{4},\qquad C=\frac{\sqrt{2+\sqrt3}}2=0.965925826289068287\ldots,$$
with equality of the continuum variance inequalities at $p=\sqrt3$. Output: `audit_replay.out`.

### 4.2 Census and extension controls (COMPUTATION; COMPLETE bounded census)

`structure_probe.py` independently used unordered sums including doubles for extension validity. It exhaustively enumerated six-mark rulers with endpoints $0,D$, $15\le D\le40$, normalized by reflection, obtaining exactly 66,457 rulers, 66,426 spectra and 31 homometric pairs, all of multiplicity two.

It reproduced all rows of the mandatory capacity table:

|padding $p$|equal $c_1$|equal $c_1$, different $c_2$|of those, $(1,5)$ probe silent|
|---:|---:|---:|---:|
|5|18|8|7|
|10|21|14|13|
|15|23|16|15|
|20|20|16|13|
|25|22|20|17|

For the hard pair $A=\{0,2,7,18,22,31\}$ and $B=\{0,2,15,20,24,31\}$ in $[-10,41]$, it obtained $c_1(A)=c_1(B)=9$, $c_2(A)=0$, and $c_2(B)=1$, uniquely witnessed by $\{-6,34\}$. The 16-mark transport ruler is Sidon with diameter 205 and passed every packing/endpoint identity for $t=1,\ldots,8$.

### 4.3 Canonical-form incidence diagnostics (COMPUTATION)

Graph6 encodings were independently canonically labelled with `nauty-labelg`; colored payment-incidence graphs preserve the scale/pair bipartition. Complete scopes and results are:

|graph and scope|pairs split by canonical form|rulers with filtered $2K_2$|
|---|---:|---:|
|all-pair diagonal payment graph, 31 six-mark pairs, $U=3$|11/31|5/62|
|pooled-frontier-only graph, same rulers, $U=3$|14/31|0/62|

The hard A/B pair is tied and both its positive-payment graphs are empty. Thus this invariant is silent on precisely that important control. Also, at $U=3$ the pooled frontier has only scale $t=1$; the 14/31 result measures positive-charge **support**, not nontrivial cross-scale de-duplication. Non-isomorphism alone is not evidence of a better diameter bound.

The raw rows and canonical hashes are in `structure_outputs/homometric_rows.json`, `frontier_rows.json`, and the graph6 text files.

### 4.4 Larger frontier-chain search (COMPUTATION; COMPLETE only for named controls)

`chain_scan.py` tested the three unit multipliers and every cut of the eight exact Ruzsa controls from the audit (468 rulers), plus the diameter-205 transport ruler. Every input was checked Sidon. It sought a non-nesting pair of active-scale intervals, which is equivalent to a $2K_2$ here.

|marks|Ruzsa rulers|with frontier $2K_2$|
|---:|---:|---:|
|6|18|0|
|10|30|22|
|12|36|26|
|16|48|48|
|18|54|54|
|22|66|66|
|30|90|90|
|42|126|126|

Thus 432/468 Ruzsa controls were non-chain, and the diameter-205 ruler supplied one more, for **433/469** in the full scan. The first explicit witness was checked again by the independent brute-force four-edge test in `structure_probe.py`. This is not an exhaustive search over rulers of those sizes.

### 4.5 Graph catalog outcome (COMPUTATION)

The loaded `graph-catalogs-query` skill was run on McKay's complete `graph8.g6` census. At $U=4$, the geometric conflict graph is $2K_2+4K_1$, with nauty canonical form `G??G?C`. Among exactly two 8-vertex/two-edge graphs in the catalog, only #9 has degree sequence $1^4,0^4$; hence the match is **`graph8.g6 #9`**, catalog encoding `G??CA?`. Source: Brendan McKay, Combinatorial Data, index dated 2026-11-21, CC BY 4.0. Larger conflict graphs exceed the all-simple-graph catalog's order-11 scope; a no-match there would have no significance.

## 5. Kill conditions and unresolved questions

The tests declared these kill conditions in advance:

1. Discard the cluster/chain classification if any located-pair conflict crosses pair classes, the component formula fails, or the unfiltered incidence contains $2K_2$. No such failure occurred; the component and degree formulas were checked exactly for $U=3,\ldots,10$, in addition to the proofs.
2. Discard a claimed filtered-chain property on the first explicit frontier $2K_2$. The 10-mark and diameter-205 witnesses kill that stronger property; the interval/convex property survives by proof.
3. Stop extending the baseline if any audit threshold, census count, hard-control extension count or transport ledger failed. All passed.
4. Reject dense degeneration if any allocation consistent with $\sum_t z_{t,e}\le1$ and $W=O(1)$ evaded the displayed $O(kU^3)$ counting bound. The bound proves that no such allocation exists.

**Not decided by this direction:** simultaneous binary-moment saturation, the exact finitely atomic continuum optimum, separation from the mean-assignment LP, or any novelty claim. Graph non-isomorphism on homometric controls is not a substitute for any of those tests.

## Files

* `audit_replay.py`, `audit_replay.out`
* `structure_probe.py`, `structure_probe.out`
* `chain_scan.py`, `chain_scan.out`
* `structure_outputs/summary.json`, `frontier_summary.json`, `chain_scan.json`
* `structure_outputs/homometric_rows.json`, `frontier_rows.json`, `capacity_table.json`
* `structure_outputs/geometric_graphs.txt`, `conflict_graph6.txt`, `payment_incidence_graph6.txt`

All scripts ran successfully with Python exact integer/rational arithmetic; only SymPy's exact symbolic algebra and the installed nauty executable were added. `python3 -m py_compile` also passed for all three scripts.
