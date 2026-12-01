# B110/B114 order invariant — m4 hostile review and independent replay

## Outcome

**OWNER-SCOPE VERDICT — EXHAUSTIVE COMPUTATION + PROOF.** The proposed **existing-pool statistic is dead as an independent invariant by kill (i), in the pool-restricted sense**: on both nonempty requested pools, $m^*$ is constant on every ordinary integer-difference-multiset fiber. There are zero split fibers among 923 multisets at $(6,17)$ and among 26,594 at $(7,26)$. Thus it adds no information to the difference multiset on either requested pool.

This must not be exaggerated into a universal theorem. **PROOF BY EXACT FINITE COUNTEREXAMPLE, scope $(7,25)$:** four atoms with one difference multiset have $m^*=2,1,1,2$, so the universal invariant is not multiset-determined. Kill (ii) does not fire: $m^*$ differs from least repeat on more than 56% of each nonempty pool. Kill (iii) does not fire for the fixed-$N$, all-atom statement: equal empty hypergraphs occur with different $m^*$.

**QUESTION (c), PROOF + EXHAUSTIVE COMPUTATION:** the invariant is applicable to the $N=24$ pair at $(k,D)=(6,19)$, whose full ruler set has 40 elements, and it **does not separate the pair**. Both atoms are genuine rulers, hence both have $m^*=\infty$ by self-comparison. Excluding self as a repair gives 5 for both, still no separation. The two zero-ruler pools are UNDEFINED, not infinite.

In short: the object measures the first labelled prefix that has no Golomb-ruler extension. On the pools the owner actually named, that measurement is already carried by the difference multiset; on genuine rulers, including the $N=24$ fence witnesses, it is constantly infinite.

## 1. Definition, endpoints, ties, and scope

**DEFINITION.** Write an atom in sorted order
$$A=(a_0,\ldots,a_{k-1}),\qquad 0=a_0<\cdots<a_{k-1}=D.$$
For $1\le m\le D$, its level-$m$ record is the exact set
$$R_m(A)=\{(i,j,d):0\le i<j<k,\ a_j-a_i=d\le m\}.$$
Indices are zero-based sorted-mark indices. All pairs are present, including every endpoint-incident pair and the full-span triple $(0,k-1,D)$ at level $D$. Level 0 is empty and is omitted; for a nonempty ruler set this omission cannot change the first positive separation. Recorded multiplicities are not collapsed: two pairs at one distance give distinct triples.

Atoms and rulers are **not quotiented by reversal**. Lexicographic order determines atom indices and the displayed critical ruler: among rulers having the longest common initial record, choose the lexicographically least. There is no tie in the numerical value $m^*$ itself. The complete set $\mathcal G(k,D)$ of genuine anchored Golomb rulers is used. For nonempty $\mathcal G$, $m^*$ is the first $m$ with no ruler having the same level-$m$ record. If some ruler matches through level $D$, $m^*=\infty$. The least repeated distance $\ell(A)$ is the least $d$ realised by two index pairs, or $\infty$ if none exists. Agreement means exact integer equality or INF=INF.

**PROOF, all anchored atoms in a nonempty full ruler pool.** Let $\delta(A,G)$ be the first level at which $R_m(A)\ne R_m(G)$, or infinity. Once a distance layer differs, the discrepancy persists in every cumulative higher record. Consequently
$$\boxed{m^*(A)=\max_{G\in\mathcal G}\delta(A,G)}.$$
The maximum picks the last surviving ruler, not the easiest ruler to exclude. Adjacent-gap triples reconstruct all marks by cumulative sums, so $R_D$ is injective and
$$m^*(A)=\infty\iff A\in\mathcal G.$$
Every genuine atom matches itself; no non-genuine atom can match a ruler through the complete record.

**PROOF, all such atoms.** At the first repeated distance $\ell=r$, $R_r(A)$ contains two positioned pairs at distance $r$. A Golomb ruler cannot have that record. Hence $M_r(A)=\varnothing$ and
$$\boxed{m^*(A)\le \ell(A)}.$$
Strict inequality means a repeat-free partial record already has no ruler extension; $m^*>\ell$ is impossible.

**PROOF, reversal.** If $\rho A$ denotes reversal and $\sigma(i,j)=(k-1-j,k-1-i)$, then
$$R_m(\rho A)=\sigma R_m(A),\qquad R_m(\rho G)=\sigma R_m(G).$$
Because the full ruler set is reversal-closed, $\rho$ bijects the ruler match sets. Therefore $m^*(\rho A)=m^*(A)$ always. This theorem accounts for all two-element multiset fibers below.

**SCOPE, empty ruler pools.** If the set is empty, the literal minimum formula would instead return the first permitted level (0 if level 0 is admitted, otherwise 1), not infinity. The owner explicitly overrides that convention: $(7,24)$ and $(8,33)$ have $m^*=\mathrm{UNDEFINED}$ for every atom and agreement $\mathrm{NA\_UNDEFINED}$.

**REPAIR — empty-pool reporting:** use a three-state value integer/INF/UNDEFINED. Never convert an empty comparison set into an infinity result.

## 2. Hostile provenance audit: the on-disk census is quotiented

**EXHAUSTIVE COMPUTATION.** Independent lexicographic generation of $(0,)+c+(D,)$ gives the required pool sizes $1,820$, $53,130$, $33,649$, and $906,192$. Full ruler enumeration gives 8 at $(6,17)$, 14 at $(7,26)$, 40 at $(6,19)$, and zero at $(7,24)$ and $(8,33)$.

The existing `b_census/6_17.txt` and `b_census/7_26.txt` contain only 4 and 7 rows. Exact comparison shows that they are precisely $\min(G,\rho G)$ reversal-canonical representatives, not the full ruler sets required here. This matters for a position-indexed record. Using only the four canonical rulers at $(6,17)$ changes $m^*$ on **165 rows**, exactly $33/364=9.065934\ldots\%$ of the pool. For example,
$$A=(0,2,4,6,16,17)$$
has full $m^*=2$ but quotient-ruler $m^*=1$; its surviving reversed ruler is $(0,2,7,13,16,17)$. All 165 changed rows and all rulers are exported.

**REPAIR — provenance:** use the full reversal-closed ruler set for the stated anchored atom pool. A reversal-canonical catalogue is acceptable only after transporting each atom and each indexed record through $\sigma$, not by discarding orientations.

## 3. Complete pool results

All tables in this section are **EXHAUSTIVE COMPUTATION** with exact integers and Fractions. `m4_all_pool_marginals.csv` contains every marginal and exact fraction; `m4_all_pool_joint_distribution.csv` contains all 113 joint rows, including the zero-ruler pools.

### 3.1 Nonempty ruler pools

| $(k,D)$ | statistic | full distribution value:count |
|---|---|---|
| $(6,17)$ | $m^*$ | 1:1490, 2:246, 3:52, 4:20, 5:4, INF:8 |
| $(6,17)$ | $\ell$ | 1:665, 2:445, 3:361, 4:181, 5:112, 6:16, 7:26, 8:6, INF:8 |
| $(7,26)$ | $m^*$ | 1:37626, 2:12592, 3:2462, 4:296, 5:88, 6:44, 7:8, INF:14 |
| $(7,26)$ | $\ell$ | 1:18246, 2:12381, 3:9696, 4:5623, 5:3708, 6:1786, 7:954, 8:336, 9:180, 10:86, 11:64, 12:24, 13:32, INF:14 |

| $(k,D)$ | agree YES | differ NO ($m^*<\ell$) | exact differing fraction | decimal percentage |
|---|---:|---:|---:|---:|
| $(6,17)$ | 785 = 777 finite + 8 INF | 1,035 | $207/364$ | 56.868131868132% |
| $(7,26)$ | 23,104 | 30,026 | $15013/26565$ | 56.514210427254% |

Thus the roughly-1% least-repeat kill (ii) cannot fire.

**Witnesses both ways, directly recomputed.**

- Finite equality: $A=(0,1,3,5,7,17)$ has $m^*=\ell=2$. The ruler $(0,1,4,10,12,17)$ matches at level 1, none matches at level 2, and distance 2 is already repeated in $A$.
- Strict inequality: $A=(0,1,3,6,9,17)$ has $m^*=2$, $\ell=3$, and critical ruler $(0,1,4,10,12,17)$. Four rulers match at level 1 and none at level 2, although there is no repeated distance below 3.
- Independent $(7,26)$ strict witness: $A=(0,1,3,6,9,12,26)$ has $m^*=2$, $\ell=3$, and critical ruler $(0,1,5,8,14,24,26)$.

**REPAIR — least-repeat proxy:** retain the positioned record and a critical-ruler certificate. The inequality $m^*\le\ell$ is not an equality theorem.

### 3.2 Empty ruler pools

Both pools were independently re-enumerated to zero genuine rulers. Every $m^*$ is UNDEFINED and every agreement is NA_UNDEFINED. Their least-repeat distributions are:

| $(k,D)$ | $\ell$ distribution value:count |
|---|---|
| $(7,24)$ | 1:13181, 2:8456, 3:6111, 4:3151, 5:1746, 6:556, 7:308, 8:80, 9:36, 10:16, 11:8 |
| $(8,33)$ | 1:357182, 2:226282, 3:157017, 4:84113, 5:48316, 6:19750, 7:8682, 8:2934, 9:1188, 10:424, 11:206, 12:62, 13:24, 14:8, 15:2, 16:2 |

The corresponding joint distribution is simply (UNDEFINED, the tabulated $\ell$, NA_UNDEFINED) with the same counts.

## 4. (a) Difference-multiset dependence: two different scopes

### 4.1 Universal answer: no

**PROOF BY EXACT FINITE COUNTEREXAMPLE, independently replayed by m4.** At $(k,D)=(7,25)$ the following four atoms have identical ordinary difference multiplicity vectors:
$$\begin{array}{c|c}
A&m^*(A)\\ \hline
(0,3,7,10,15,16,25)&2\\
(0,3,9,10,13,18,25)&1\\
(0,7,12,15,16,22,25)&1\\
(0,9,10,15,18,22,25)&2
\end{array}$$
Their common nonzero multiplicities are
$$1^1,3^2,4^1,5^1,6^1,7^2,8^1,9^2,10^2,12^1,13^1,15^2,16^1,18^1,22^1,25^1,$$
where the exponent denotes multiplicity. The third and fourth atoms are reversals of the second and first.

This is more than an unexplained numeric split. Exhaustive enumeration gives ten rulers. Their level-1 distance-1 index-pair possibilities are only
$$(0,1),\ (1,2),\ (4,5),\ (5,6).$$
The second atom has its only distance-1 pair at $(2,3)$, so no ruler matches at level 1. The first has its pair at $(4,5)$, matching rulers 6 and 9 at level 1; those two rulers add index pair $(0,1)$ at distance 2 whereas the atom does not, and every other ruler already failed at level 1, so no ruler matches at level 2. Direct cumulative-set and independent bitmask checks confirm every level. Hence the ordinary difference multiset does not determine $m^*$ universally.

### 4.2 Requested pools: yes, by exhaustive finite classification

**EXHAUSTIVE COMPUTATION, with the reversal theorem above.** The exact fiber sizes are
$$\{1:28,\ 2:894,\ 4:1\}\quad\text{at }(6,17),$$
$$\{1:66,\ 2:26524,\ 4:4\}\quad\text{at }(7,26).$$
Every size-2 fiber is reversal-constant. The unique size-4 fiber at $(6,17)$ has $m^*=\mathrm{INF}$ throughout; the four size-4 fibers at $(7,26)$ all have $m^*=1$. Their atoms and multiplicity vectors are explicitly listed in `m4_multiset_atypical_fibers.csv`. Consequently there are **zero split fibers** in either requested pool.

**Adjudication of kill (i).** Universally, it does not fire. For the owner's actual two-pool experiment, it fires in the pool-restricted sense: no independent order information remains after the difference multiset is known. The distinction is recorded in `m4_kill_adjudication.csv`.

**REPAIR — if this object is used elsewhere:** test a pool with a witnessed split, such as $(7,25)$, rather than presenting the two requested-pool factorizations as a general theorem.

## 5. (c) The $N=24$ pair: applicable, but no separation

**PROOF + EXHAUSTIVE COMPUTATION, scope $(k,D)=(6,19)$ for $m^*$ and modulus $N=24$ for $\rho$.** Reconstruct
$$A=(0,1,4,12,17,19),\qquad B=(0,2,3,8,15,19).$$
Both are genuine rulers among the 40 full rulers at $(6,19)$. Therefore
$$\boxed{m^*(A)=m^*(B)=\infty},\qquad \ell(A)=\ell(B)=\infty.$$
This is an applicable negative answer, not an empty-pool scope answer.

Their directed modular difference vectors are exactly equal:
$$(0,1,1,1,1,2,1,2,2,1,0,2,2,2,0,1,2,2,1,2,1,1,1,1).$$
A necessary provenance correction: their **ordinary integer multisets are not equal**. The first has distance 18 and not 6; the second has 6 and not 18. Equality is modular, so an ordinary-multiset argument alone would not settle question (c); self-match does.

Both have the same five wrap pairs $(5,19),(7,17),(8,16),(11,13),(12,12)$ and matching number 1. Their incidence hypergraphs differ:
$$\mathcal H_{24}(A)=\{\{0,12\},\{0,12,17,19\},\{1,4,12,17\}\},$$
all hit by deleting 12, so $\rho_{24}(A)=1$;
$$\mathcal H_{24}(B)=\{\{0,3,8,19\},\{2,8,15,19\},\{3,15\}\}.$$
The latter three edges pairwise intersect but have empty total intersection, so one deletion cannot suffice; deleting $\{0,15\}$ hits all three, giving $\rho_{24}(B)=2$.

**REPAIR — degenerate self-match:** excluding the atom itself from its comparison ruler set was also computed. Both repaired values are 5, with last match level 4. This repair still does not separate the pair. Any useful replacement must both avoid constant INF on rulers and retain labelled wrap incidence.

## 6. (d) The $\rho$-hypergraph does not determine the all-atom invariant

First, a definitional hazard: on a genuine ruler $p_d$ is the unique mark pair at distance $d$. On a non-ruler with repeated $d$, the phrase “$p_d$” needs a new convention. A reduction claim across all atoms must state that convention and the modulus $N$. The following counterexample avoids the ambiguity completely because neither atom has any wrap pair, so $\mathcal H_N$ is empty under the usual definition.

**PROOF BY EXACT FINITE COUNTEREXAMPLE, independently replayed.** At the same $(k,D,N)=(7,26,24)$,
$$A=(0,3,6,9,17,20,26),\qquad B=(0,1,4,8,11,19,26)$$
have $\mathcal H_{24}(A)=\mathcal H_{24}(B)=\varnothing$, but
$$m^*(A)=1,\qquad m^*(B)=2.$$
Both have $\ell=3$. Direct record computation against all 14 rulers verifies the values. A second pair at $(6,17,35)$ gives empty hypergraphs with $m^*=1$ and 2. Thus kill (iii) does **not** fire for the fixed-$N$, all-atom statement.

**PROOF, genuine-ruler-only scope.** On genuine rulers $m^*$ is always INF, so it is trivially a constant function of $\mathcal H_N$ (or of anything else). That trivial reduction cannot determine or approximate $\rho$.

**REPAIR — hypergraph comparison:** do not silently invent repeated-$p_d$ semantics. If a refinement is wanted, augment the wrap hypergraph with the ordered distance-prefix records, or compare it with the match-set filtration itself; that is additional labelled data, not a reduction of $m^*$ to $\mathcal H_N$.

## 7. Verification and second-worker replay

**COMPUTATION.** The primary implementation constructs cumulative frozensets of exact $(i,j,d)$ triples. An independent implementation encodes each exact-distance pair set as an integer bitmask. They agree on $m^*$ for every atom of $(6,17)$ and $(7,26)$. Separately, m4's direct computation matches m2's critical ruler and last-match level on every nonempty-pool row. Endpoint presence and full-record cardinality were checked on every row; hand-checkable level-1/2 examples were also asserted.

**Named external replay by m4 of m2:** all **994,791** per-atom rows across the four pools match m2's published CSVs exactly, including least repeats and UNDEFINED scope; the two nonempty pools also match critical ruler and last match. The compared input CSV hashes are recorded in `m4_second_worker_replay.json`.

**Named external replay by m4 of m3:** the $(7,25)$ quartet, all 923 and 26,594 requested-pool multiset fibers, the empty-hypergraph witnesses, and both other-ruler $N=24$ repair values match. See `m4_replay_m3.json`. Separately, m3 replayed m1's unique ruler matrix/confusion artifacts.

**Deliberate false certificate caught by a real check.** `m4_false_certificate.json` claims $m^*=\ell=1$ for $(0,1,3,6,9,17)$. A fresh check from the serialized JSON recomputes $m^*=2$ and $\ell=3$ and rejects both claims; `m4_corrected_certificate.json` is accepted. See `m4_certificate_check.log`.

Reproduce from this directory:
```bash
python3 orderinv_audit_m4.py > audit_run.log
python3 replay_m2_m4.py > replay_m2_run.log
python3 n24_audit_m4.py > n24_audit_run.log
python3 replay_m3_m4.py > replay_m3_run.log
python3 finalize_m4.py > finalization_run.log
sha256sum -c SHA256SUMS
```

No asymptotic or growth claim is made. There are no GUESS-grade numerical claims in this report.

**OPEN — wording only:** the owner's kill (i) does not explicitly choose between universal and pool-restricted functionality. This report adjudicates both rather than silently choosing one; no numerical result is left open.

NEEDS: The lead should preserve the universal-versus-requested-pool distinction when applying kill (i), retain UNDEFINED on empty ruler pools, and avoid the reversal-quotiented census for this position-indexed invariant; no further computation is needed for the stated negative verdict.
FOR THE OWNER: On your existing nonempty pools the order invariant adds nothing to the difference multiset, although it is not least repeat in disguise; universally that multiset dependence is false, the fixed-N hypergraph reduction is false, and the N=24 pair still is not separated (INF versus INF, or 5 versus 5 after the self-exclusion repair).
