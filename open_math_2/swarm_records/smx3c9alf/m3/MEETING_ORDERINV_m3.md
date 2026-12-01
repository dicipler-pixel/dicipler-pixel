# MEETING_ORDERINV_m3 — multiset, $N=24$, and rho-hypergraph adjudication

## Outcome

**The B110/B114 transfer is dead on the requested pools, by the predeclared multiset kill (i).** Exhaustively grouping atoms by their ordinary integer difference multiset gives 923 fibers at $(6,17)$ and 26,594 at $(7,26)$; **none of the 27,517 fibers contains two values of $m^*$**. Thus the pool-restricted statistic adds no partition information to the full difference multiset. This is a clean negative, not a failed run.

The other answers are deliberately scoped:

* **(a), general definition:** $m^*$ is **not universally** a function of the difference multiset. A fully checked $(7,25)$ counterexample has one multiset fiber with $m^*=2,1,1,2$. The kill is therefore a fact about the two requested pools, not a uniform theorem.
* **(b):** the least-repeat kill **does not fire**. The statistics differ on $1035/1820=207/364$ and $30026/53130=15013/26565$ atoms.
* **(c):** the invariant **does not separate the $N=24$ pair**. At its actual $(k,D)=(6,19)$ there are 40 genuine rulers, and each witness matches itself through level $D$, so both values are $\infty$. An exclude-self repair gives 5 for both, so it also fails to separate them.
* **(d):** on arbitrary atoms, $m^*$ is not a function of $H_N(A)$: two $(7,26)$ atoms have $H_{24}=\varnothing$ but respective values 1 and 2. On the genuine-ruler domain where the original $p_d$ notation is unambiguous, $m^*$ is constantly $\infty$, a trivial reduction that supplies no rho information. Neither scope revives the requested pool lane.

## 1. Definition, endpoints, ties, and two basic facts

Write the sorted anchored atom as $A=(a_0,\ldots,a_{k-1})$, with $a_0=0$ and $a_{k-1}=D$. For integer $0\le m\le D$,

$$R_m(A)=\{(i,j,d):0\le i<j<k,\ a_j-a_i=d\le m\}.$$

Indices are zero-based sorted-mark indices. All $i<j$ pairs are present, including every endpoint-incident pair and $(0,k-1,D)$ at level $D$. Zero and negative distances and $i=j$ are excluded. Records are cumulative, level 0 is empty, equality is exact labelled-set equality, and there is **no reflection quotient**. Lexicographic order is used only to name rulers and displayed witnesses; it cannot affect the minimum or maximum in the invariant.

Let $\mathcal G(k,D)$ be the **full ordered** ruler set, both orientations included. If it is empty, $m^*$ is **UNDEFINED** by the directive. This explicitly overrides the otherwise vacuous literal minimum, which would be 0; it is not $\infty$.

**PROOF (match filtration and self-match).** Define $\delta(A,B)$ as the first level at which the records differ, or $\infty$ if they agree through $D$. Because records are nested, the ruler match sets are decreasing and

$$m^*(A)=\max_{B\in\mathcal G(k,D)}\delta(A,B).$$

The adjacent-gap triples in $R_D(A)$ reconstruct every mark by cumulative sums. Hence $R_D(A)=R_D(B)$ exactly when $A=B$. With the exhaustive ruler set, $m^*(A)=\infty$ exactly for genuine ordered rulers; every nonruler has finite $m^*$.

**PROOF (least-repeat bound).** Let $\ell(A)$ be the least distance with multiplicity at least two, or $\infty$ if none exists. At level $\ell(A)$, no Golomb ruler can share the two positioned pairs realising that repeated distance. Therefore $m^*(A)\le\ell(A)$; both are infinite exactly on genuine rulers. Strict inequality is possible and frequent.

**REPAIR (scope and certificates).** Use tri-state output finite/INF/UNDEFINED. A finite certificate must name a matching ruler at level $m^*-1$ and verify the empty match set at level $m^*$; an LRD value alone is not such a certificate.

## 2. Exhaustive pool computation and question (b)

**COMPUTATION (regenerated anchored pools; matches the independent m2/m4 row-for-row audits).** The full marginal distributions are below. `pool_distributions.csv` is machine-readable and `pool_joint_distributions.csv` gives the complete joint distribution, including every zero-free joint cell.

### Distribution of $m^*$

| $(k,D)$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | INF | UNDEFINED |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $(6,17)$ | 1,490 | 246 | 52 | 20 | 4 | 0 | 0 | 8 | 0 |
| $(7,26)$ | 37,626 | 12,592 | 2,462 | 296 | 88 | 44 | 8 | 14 | 0 |
| $(7,24)$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33,649 |
| $(8,33)$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 906,192 |

### Distribution of least repeated distance $\ell$

| $\ell$ | $(6,17)$ | $(7,26)$ | $(7,24)$ | $(8,33)$ |
|---:|---:|---:|---:|---:|
| 1 | 665 | 18,246 | 13,181 | 357,182 |
| 2 | 445 | 12,381 | 8,456 | 226,282 |
| 3 | 361 | 9,696 | 6,111 | 157,017 |
| 4 | 181 | 5,623 | 3,151 | 84,113 |
| 5 | 112 | 3,708 | 1,746 | 48,316 |
| 6 | 16 | 1,786 | 556 | 19,750 |
| 7 | 26 | 954 | 308 | 8,682 |
| 8 | 6 | 336 | 80 | 2,934 |
| 9 | 0 | 180 | 36 | 1,188 |
| 10 | 0 | 86 | 16 | 424 |
| 11 | 0 | 64 | 8 | 206 |
| 12 | 0 | 24 | 0 | 62 |
| 13 | 0 | 32 | 0 | 24 |
| 14 | 0 | 0 | 0 | 8 |
| 15 | 0 | 0 | 0 | 2 |
| 16 | 0 | 0 | 0 | 2 |
| INF | 8 | 14 | 0 | 0 |

The agreement accounting is:

| pool | $m^*=\ell$ | $m^*<\ell$ | $m^*>\ell$ | exact differing fraction |
|---|---:|---:|---:|---:|
| $(6,17)$ | 785 (777 finite, 8 INF) | 1,035 | 0 | $1035/1820=207/364$ |
| $(7,26)$ | 23,104 (23,090 finite, 14 INF) | 30,026 | 0 | $30026/53130=15013/26565$ |
| $(7,24)$ | NOT APPLICABLE | NOT APPLICABLE | NOT APPLICABLE | $m^*$ UNDEFINED throughout |
| $(8,33)$ | NOT APPLICABLE | NOT APPLICABLE | NOT APPLICABLE | $m^*$ UNDEFINED throughout |

Both nonempty pools miss the predeclared “under about 1%” threshold by two orders of magnitude. Strict witnesses include $A=(0,1,3,6,9,17)$ at $(6,17)$, with $m^*=2,\ell=3$: R00--R03 (in m1's ruler naming) match at level 1 and none at level 2. At $(7,26)$, $A=(0,1,3,6,9,12,26)$ also has $m^*=2,\ell=3$; one surviving ruler at level 1 is $(0,1,5,8,14,24,26)$, and no ruler matches at level 2. Equality witnesses include $(0,1,2,3,4,17)$ and $(0,1,2,3,4,5,26)$, both with value 1: all records match at level 0 and the repeated distance 1 excludes every ruler at level 1. Full joint data and per-atom replay are in the referenced artifacts.

**REPAIR (least-repeated distance).** Keep $\ell$ as an upper bound, not a proxy. Retain the last surviving ruler and the first empty match set; the 1,035 and 30,026 strict rows are precisely where this extra check matters. Do not count UNDEFINED empty-pool rows as agreements or disagreements.

## 3. Question (a): two different scopes

### 3.1 The requested pools: kill (i) fires

**COMPUTATION (every atom and every ordinary integer difference-multiplicity fiber).** For $d=1,\ldots,D$, let $\mu_d(A)$ count the index pairs at distance $d$. The exhaustive fiber census is:

| pool | atoms | distinct $\mu$ fibers | non-singleton fibers | atoms in non-singleton fibers | largest fiber | fibers with multiple $m^*$ |
|---|---:|---:|---:|---:|---:|---:|
| $(6,17)$ | 1,820 | 923 | 895 | 1,792 | 4 | **0** |
| $(7,26)$ | 53,130 | 26,594 | 26,528 | 53,064 | 4 | **0** |

Consequently, **on each requested pool separately**, a genuine mathematical function $F_{k,D}$ exists with

$$m^*(A)=F_{k,D}(\mu_1(A),\ldots,\mu_D(A)).$$

`multiset_mstar_lookup.csv` supplies the complete finite reduction: all 27,517 multiplicity vectors, population, genuine count, and the single $m^*$ value. No closed-form simplification is claimed; the lookup itself proves that $m^*$ does not refine the multiset partition on these pools. This is enough to fire kill (i) on the existing pools.

### 3.2 The general invariant: a finite counterexample proof

**PROOF BY EXHAUSTIVE FINITE CERTIFICATE (scope $(7,25)$).** There are 42,504 anchored atoms and 10 genuine rulers. The four atoms

$$\begin{aligned}
A_1&=(0,3,7,10,15,16,25), & m^*&=2,\\
A_2&=(0,3,9,10,13,18,25), & m^*&=1,\\
A_3&=(0,7,12,15,16,22,25), & m^*&=1,\\
A_4&=(0,9,10,15,18,22,25), & m^*&=2
\end{aligned}$$

have the same full ordinary difference multiset. In distance:multiplicity form it is

$$1:1,\ 3:2,\ 4:1,\ 5:1,\ 6:1,\ 7:2,\ 8:1,\ 9:2,\ 10:2,\ 12:1,\ 13:1,\ 15:2,\ 16:1,\ 18:1,\ 22:1,\ 25:1,$$

with multiplicity zero at every other distance. All four have $\ell=3$.

This can also be checked locally rather than accepted as a numerical coincidence. The ten rulers' level-1 records use only index pairs $(0,1)$ (three rulers), $(1,2)$ (two), $(4,5)$ (two), and $(5,6)$ (three). $A_2$ has its sole distance-1 triple at $(2,3,1)$, so no ruler matches it at level 1, while all records match at level 0; hence $m^*(A_2)=1$. $A_1$ has $(4,5,1)$ and matches the two rulers $(0,2,7,13,21,22,25)$ and $(0,4,9,15,22,23,25)$ at level 1. Both have a distance-2 pair while $A_1$ has none, so neither survives level 2; the other eight already failed at level 1. Hence $m^*(A_1)=2$. Reflection explains $A_3,A_4$. `rulers_7_25.csv`, `multiset_counterexample_7_25.csv`, and `counterexample_common_multiset.csv` contain the complete certificate.

The universal assertion “$m^*$ is a function of the difference multiset” is therefore false. This does **not** undo the exhaustive pool-restricted kill above.

**REPAIR (multiset shortcut).** On any new pool, rerun the complete fiber test before replacing records by multiplicities. The $(7,25)$ fiber shows why agreement on the requested pools cannot be promoted to a general theorem.

## 4. Question (c): the $N=24$ pair

**PROOF + COMPUTATION (direct modular projection; independently reproduced by m4).** Reconstruct

$$A=(0,1,4,12,17,19),\qquad B=(0,2,3,8,15,19).$$

Both are genuine six-mark rulers of diameter 19. Direct enumeration of directed modular differences after each deletion subset gives $\rho_{24}(A)=1$ with deletion $\{12\}$, and $\rho_{24}(B)=2$ with deletion $\{0,15\}$. The hypergraph computation agrees. Their common directed difference vector modulo 24 is

$$(0,1,1,1,1,2,1,2,2,1,0,2,2,2,0,1,2,2,1,2,1,1,1,1).$$

There are 40 genuine ordered rulers at $(6,19)$, so this is **not an empty-ruler scope case**. The literal invariant includes the atom itself among possible matching rulers. Therefore

$$\boxed{m^*(A)=m^*(B)=\infty}$$

and it does not separate the $\rho=1$ and $\rho=2$ witnesses.

A necessary precision correction: their **ordinary integer difference multisets are not equal**. $A$ has distance set $\{1,2,3,4,5,7,8,11,12,13,15,16,17,18,19\}$; $B$ replaces 18 by 6. Their equality is of **directed modular difference vectors modulo 24**. Thus ordinary-multiset functionality alone would not be a valid explanation of (c); self-match is the valid explanation.

**REPAIR (exclude self).** I also computed the distinct-other-ruler variant $m^*_{\ne}$. Both values are **5**. $A$ still matches $(0,1,4,11,17,19)$ through level 4, and $B$ still matches $(0,2,3,10,15,19)$ through level 4; no other ruler survives either atom at level 5. This natural repair still does not separate the pair. A subsequent rho-sensitive instrument must retain labelled modular wrap incidence rather than only this anchored order statistic.

`n24_pair.csv` carries the integer distances, modular vectors, literal and repaired values, deletion witnesses, and hyperedges.

## 5. Question (d): rho-hypergraph reduction

### Genuine-ruler domain

**PROOF.** On a genuine ruler every $p_d$ is a single pair, exactly as required by $H_N(A)=\{p_d\cup p_{N-d}\}$. But every genuine ruler also has $m^*=\infty$ by self-match. Hence the constant map $\Phi(H_N(A))=\infty$ is formally a reduction. It contains no information about $\rho$, matching number, or a rho-core and adds nothing to that lane.

### Arbitrary-atom domain at a stated modulus

**PROOF BY FINITE CERTIFICATE, $N=24$ and $(k,D)=(7,26)$.** The two nonrulers

$$U=(0,3,6,9,17,20,26),\qquad V=(0,1,4,8,11,19,26)$$

have respective distance supports

$$\{3,6,8,9,11,14,17,20,23,26\},\qquad
\{1,3,4,7,8,10,11,15,18,19,22,25,26\}.$$

Neither support contains 12 or two distances summing to 24. Thus each has **no wrap pair at all**, so $H_{24}(U)=H_{24}(V)=\varnothing$ without needing any convention for repeated $p_d$. Exhaustive ruler comparison gives

$$m^*(U)=1,\qquad m^*(V)=2 \qquad (\ell(U)=\ell(V)=3).$$

No map from $H_{24}$ alone to $m^*$ can exist on this all-atom domain. The same phenomenon is even more immediate when $N>2D$: `hypergraph_empty_witnesses.csv` includes two $(6,17)$ atoms with $H_{35}=\varnothing$ and values 1 and 2.

So kill (iii) does **not** fire as a universal all-atom factorization, while its genuine-ruler restriction fires only trivially. Most importantly for the owner: this failure of hypergraph factorization does not rescue the requested pools, where kill (i) already reduces $m^*$ to the difference multiset.

**REPAIR (hypergraphs on nonrulers).** First define how repeated $p_d$ is represented. An empty $H_N$ discards the short position-aware record, so a useful common instrument must explicitly add that record or its match filtration; a bare wrap-core cannot be used as a surrogate.

## 6. Negative control and verification

`false_certificate.json` deliberately claims $m^*((0,3,9,10,13,18,25))=2$. The checker in `orderinv_focus_m3.py` does not use the bitmask implementation for this check: it builds literal cumulative sets of triples against all ten $(7,25)$ rulers. It rejects the claim because the direct value is 1, then accepts a corrected control and checks both level-0 and level-1 behavior. `certificate_check.log` records:

```text
EXPECTED_REJECTION: claimed mstar=2 but direct record computation gives 1
CORRECTED_CONTROL_ACCEPTED: mstar=1
LEVEL_CONTROLS_PASS: some ruler matches at level 0; none at level 1
```

The four requested pools are regenerated from anchored combinations with exact Python integers; no stored census or reflection quotient is used. The certifying run covers all $1,820+53,130+33,649+906,192=994,791$ atoms. Pool distributions and per-atom values match the independent m2/m4 artifacts. m4 independently reconstructs the $N=24$ pair, its equal modular vector, unequal ordinary integer multisets, ruler count, and literal INF values. Named-replay status for the additional $(7,25)$, repaired-$N=24$, and empty-$H_{24}$ claims is recorded in `REPLAY_STATUS.md`.

I also independently replayed m1's ruler-confusion artifacts as a named second worker: all 64 first-difference matrix entries, all 18 partitions, and all 42 match-set rows pass (`replay_m1_by_m3.json`).

Reproduce with:

```bash
python3 orderinv_focus_m3.py
python3 replay_m1_from_m3.py
sha256sum -c SHA256SUMS
```

Main focused artifacts: `focus_summary.json`, `pool_distributions.csv`, `pool_joint_distributions.csv`, `multiset_fibers.csv`, `multiset_mstar_lookup.csv`, `multiset_counterexample_7_25.csv`, `counterexample_common_multiset.csv`, `rulers_7_25.csv`, `n24_pair.csv`, and `hypergraph_empty_witnesses.csv`.

## 7. Final kill adjudication

| kill | verdict | exact scope |
|---|---|---|
| **(i) multiset function** | **FIRES** | Computationally on both requested nonempty pools: 0/27,517 split fibers. Not a universal property, by the $(7,25)$ finite proof. |
| **(ii) LRD coincidence below about 1%** | **does not fire** | Differences are $207/364$ and $15013/26565$. Empty-ruler pools are NOT APPLICABLE. |
| **(iii) function of $H_N$** | **does not fire on all atoms; trivial on rulers** | $H_{24}=\varnothing$ with two values refutes all-atom reduction. On genuine rulers the only reduction is the uninformative constant $\infty$. |
| **$N=24$ separation** | **negative** | Literal values are INF/INF; the exclude-self repair gives 5/5, not a separation. |

**REPAIR (after the kill).** Do not spend another pool run on this same anchored invariant. If an order-graded instrument is still wanted, it must (1) be nonconstant on genuine rulers, (2) retain the labelled modular wrap incidences that distinguish the $N=24$ pair, and (3) be tested against both multiset-fiber and empty-hypergraph controls before interpretation.

NEEDS: No open replay item. Integration should preserve the scope distinctions: kill (i) is pool-restricted rather than universal, the $N=24$ pair has unequal ordinary integer multisets but literal INF/INF by self-match, and empty-$H_{24}$ non-factorization does not revive the killed pool lane.
FOR THE OWNER: The suggestion produced a clean negative: on both existing nonempty pools, $m^*$ is exactly recoverable from the difference multiset and adds nothing to it; it is not LRD in disguise, but it is constant on every genuine ruler and returns INF for both $N=24$ witnesses, so it does not open the rho-core lane.
