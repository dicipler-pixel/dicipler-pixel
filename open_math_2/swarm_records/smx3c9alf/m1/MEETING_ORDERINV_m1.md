# Order invariant, member m1: structural confusion filtration

**Lane.** Exact ruler-side structure on $(k,D)=(6,17)$: a general match-set formula, the least-repeated-distance bound, the $8\times8$ ruler separation matrix, ruler confusion partitions, and auditable positive and deliberately false certificates. This is not another full-pool distribution lane.

**Verification status: PASS, including named second-worker replay.** The pool-wide relation counts below were independently obtained by **m2** (board finding f1) and **m4** (findings f2/f7) with their own code. Named worker **m3** independently regenerated the ruler-side artifacts using distance-to-position-set dictionaries, without importing m1 code (board d2/f12): all 64 matrix entries, all 18 confusion partitions, and all 42 match-set rows match, with zero mismatches. m3 also rejected the planted level-4 certificate and confirmed the corrected level-5 survivor set is empty. The separate standalone `check_certificates.py` replays every m1 artifact without importing the producer as an additional internal check. See `REPLAY_STATUS.md`.

## 1. Exact definition and conventions

**DEFINITION.** Write an anchored atom in its unique sorted form
$$A=(a_0,\ldots,a_{k-1}),\qquad 0=a_0<a_1<\cdots<a_{k-1}=D.$$
For integer $0\le m\le D$, define
$$R_m(A)=\{(i,j,d):0\le i<j<k,\ a_j-a_i=d\le m\}.$$
The pairs are ordered by sorted-mark indices, $d\ge1$, endpoint pairs are included, and there is no modulus or wrap distance. The full-span triple $(0,k-1,D)$ occurs at level $D$. Repetition of a distance on different index pairs is retained because the triples differ. Level 0 is empty; excluding it, as in m2's convention, leaves every positive first-separation value unchanged.

**DEFINITION (ties and symmetries).** Atoms and rulers are **not** quotiented by reflection. A reflected atom is compared using its own sorted indices and is not identified with the original atom. Lexicographic sorted-tuple order determines ruler IDs and all displayed witness choices; when a largest-gap or largest-$m^*$ witness is tied, the lexicographically least atom is shown. There is no numerical tie in $m^*$ itself. Least repeated distance is the least distance value having multiplicity at least two, regardless of how many pairs attain it; witness tables list every pair at that value.

**DEFINITION (scope).** Let $\mathcal G(k,D)$ be the exhaustive set of anchored genuine Golomb rulers, with both orientations present. If $\mathcal G\ne\varnothing$, let $M_m(A)=\{B\in\mathcal G:R_m(B)=R_m(A)\}$ and define $m^*(A)=\min\{m:M_m(A)=\varnothing\}$, with $m^*=\infty$ if no level separates. If $\mathcal G=\varnothing$, $m^*$ is **UNDEFINED**, as required by the owner. In particular, $(7,24)$ and $(8,33)$ are outside the finite/infinite invariant's domain, not pools of infinite-$m^*$ atoms.

**PROOF | empty-ruler scope.** Without that explicit scope clause, the literal formula would give $M_m=\varnothing$ for every $m$ and hence $\min\{0,\ldots,D\}=0$, not infinity. The tri-state output integer/INF/UNDEFINED is therefore necessary rather than cosmetic.

## 2. The match-set filtration and exact bound

**PROOF | arbitrary anchored atoms and a nonempty ruler set.** Define
$$\delta(A,B)=\min\{m:R_m(A)\ne R_m(B)\},$$
and $\delta(A,B)=\infty$ if the records agree through $D$. Writing $T_m(A)=\{(i,j,d)\in R_m(A):d=m\}$, the records obey $R_m(A)=R_{m-1}(A)\cup T_m(A)$, so a first difference persists at every higher level. Consequently
$$M_m(A)=\{B\in\mathcal G:\delta(A,B)>m\},$$
and the match sets are nested decreasing. If every $\delta(A,B)$ is finite, then at $m<\max_B\delta(A,B)$ some ruler still matches, whereas at $m=\max_B\delta(A,B)$ none does. Thus
$$\boxed{m^*(A)=\max_{B\in\mathcal G}\delta(A,B)}.$$
If some $\delta(A,B)=\infty$, both sides are infinite. The maximum is essential: taking a minimum would measure the easiest ruler to exclude, not the last ruler to survive.

**PROOF | stabilization and infinity.** The adjacent-gap triples $(i,i+1,a_{i+1}-a_i)$ belong to $R_D(A)$, and cumulative sums from $a_0=0$ reconstruct every mark. Hence $R_D(A)=R_D(B)$ iff $A=B$, and records are constant for $m>D$. Because $\mathcal G$ is exhaustive, $m^*(A)=\infty$ iff $A$ itself is a genuine ordered ruler. A nonruler cannot be infinite merely because it resembles a ruler at low orders.

**PROOF | least repeated distance.** Let $\ell(A)$ be the least repeated distance, or infinity if none exists. If $\ell=r$ is finite, two distinct index pairs realise $r$ in $R_r(A)$. Any $B$ with $R_r(B)=R_r(A)$ would contain those same two positioned pairs at distance $r$, contradicting the Golomb property. Therefore $M_r(A)=\varnothing$ and
$$\boxed{m^*(A)\le\ell(A)}.$$
If $\ell=\infty$, $A$ is a genuine ruler and both quantities are infinite. Thus exhaustive pools have exactly three relation types: finite equality, finite strict inequality $m^*<\ell$, and INF/INF on genuine rulers. A strict case means that positioned records cease to have any Golomb completion before the first repeated distance; equality means that some ruler survives through level $\ell-1$.

**REPAIR | least-repeat proxy.** Do not replace the record computation by $\ell$ or infer equality from the bound alone. Retain the last surviving ruler at level $m^*-1$ and the empty match set at level $m^*$ as a finite certificate. On empty-ruler pools emit UNDEFINED rather than coercing either quantity.

## 3. Ruler-side computation at $(6,17)$

**COMPUTATION | exact pool regeneration, corroborated by m2 and m4.** Lexicographic enumeration of $(0,)+c+(17,)$ over four-element combinations $c\subset\{1,\ldots,16\}$ gives exactly $1,820$ atoms and eight Golomb rulers. Reflection closes this eight-element set. IDs and orientations are:

| ID | marks | reflection |
|---|---|---|
| R00 | $(0,1,4,10,12,17)$ | R07 |
| R01 | $(0,1,4,10,15,17)$ | R04 |
| R02 | $(0,1,8,11,13,17)$ | R06 |
| R03 | $(0,1,8,12,14,17)$ | R05 |
| R04 | $(0,2,7,13,16,17)$ | R01 |
| R05 | $(0,3,5,9,16,17)$ | R03 |
| R06 | $(0,4,6,9,16,17)$ | R02 |
| R07 | $(0,5,7,13,16,17)$ | R00 |

**COMPUTATION | ruler confusion, independently replayed by m3 (d2/f12).** The symmetric matrix $\delta(R_i,R_j)$ is below; diagonal INF means identical ordered rulers, not finite $m^*$ of a ruler.

|  | R00 | R01 | R02 | R03 | R04 | R05 | R06 | R07 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R00 | INF | 2 | 3 | 3 | 1 | 1 | 1 | 1 |
| R01 | 2 | INF | 2 | 2 | 1 | 1 | 1 | 1 |
| R02 | 3 | 2 | INF | 3 | 1 | 1 | 1 | 1 |
| R03 | 3 | 2 | 3 | INF | 1 | 1 | 1 | 1 |
| R04 | 1 | 1 | 1 | 1 | INF | 2 | 2 | 2 |
| R05 | 1 | 1 | 1 | 1 | 2 | INF | 3 | 3 |
| R06 | 1 | 1 | 1 | 1 | 2 | 3 | INF | 3 |
| R07 | 1 | 1 | 1 | 1 | 2 | 3 | 3 | INF |

**COMPUTATION | ruler confusion partitions, independently replayed by m3.** The numbers of ruler-record equivalence classes at levels $0,1,2,3,\ldots,17$ are
$$1,2,4,8,8,\ldots,8.$$
The nontrivial partitions are
$$\mathcal C_0:\ \mathrm{R00+R01+R02+R03+R04+R05+R06+R07},$$
$$\mathcal C_1:\ \{\mathrm{R00,R01,R02,R03}\}\mid\{\mathrm{R04,R05,R06,R07}\},$$
$$\mathcal C_2:\ \{\mathrm{R00,R02,R03}\}\mid\{\mathrm{R01}\}\mid\{\mathrm{R04}\}\mid\{\mathrm{R05,R06,R07}\},$$
and all classes are singletons from level 3 onward. Hence the universal ruler-only resolution level is exactly 3. It is **not** the maximum finite atom separation level, which is 5: distinguishing rulers from each other and separating an arbitrary atom from every ruler are different tasks.

**REPAIR | ruler-only statistic.** If level 3 is proposed as a universal atom bound, use the per-atom maximum over $\delta(A,B)$ instead. The atom $(0,1,4,9,11,17)$ below still matches R00 at level 4.

## 4. Relation to least repeated distance and witnesses

**COMPUTATION | all $1,820$ ordered atoms at $(6,17)$; independently corroborated by m2 f1 and m4 f2/f7.** Exactly $1,035$ atoms have $m^*<\ell$, $777$ have finite $m^*=\ell$, and eight genuine rulers have $m^*=\ell=\infty$. Thus all $1,820$ are accounted for, the number agreeing is $785$, and the differing fraction is exactly
$$\frac{1035}{1820}=\frac{207}{364}\approx56.868131868\%.$$
The largest strict gap $\ell-m^*$ is 7 and the maximum finite $m^*$ is 5. There are no infinite nonrulers, finite genuine rulers, or cases with $m^*>\ell$.

**COMPUTATION | witnesses both ways.** The following are lexicographic choices under the stated tie rules; `example_match_sets_6_17.csv` gives every ruler match set through the listed decisive levels.

| witness | atom | $\ell$ | $m^*$ | exact match-set fact |
|---|---|---:|---:|---|
| first strict | $(0,1,3,6,9,17)$ | 3 | 2 | R00,R01,R02,R03 match at level 1; none at level 2 |
| first finite equality | $(0,1,2,3,4,17)$ | 1 | 1 | all eight match at level 0; none at level 1 |
| largest finite $m^*$ | $(0,1,4,9,11,17)$ | 8 | 5 | deltas against R00--R07 are $(5,2,3,3,1,1,1,1)$; R00 matches at 4, none at 5 |
| first ruler | $(0,1,4,10,12,17)$ | INF | INF | R00, and only R00, matches through level 17 |
| lex-first maximal gap | $(0,2,8,9,12,17)$ | 8 | 1 | all eight match at level 0; none at level 1 |

**COMPUTATION | exact record distinction in the maximal finite witness.** For $A=(0,1,4,9,11,17)$ and R00 $=(0,1,4,10,12,17)$, records agree through level 4. At distance 5, $A$ contributes $(2,3,5)$ while R00 contributes $(4,5,5)$. Every other ruler has already differed by its listed delta, so no ruler matches $A$ at level 5. Its least repeat is 8, realised by index pairs $(1,3)$ and $(3,5)$.

**PROOF + COMPUTATION | predeclared kill (ii), scope of this report.** Kill (ii) requires near-coincidence with least repeated distance on both nonempty pools, with fewer than about 1% differing. It cannot fire: $(6,17)$ already differs on $207/364$ of atoms. This proves the statistics are not interchangeable on this pool, but it does **not** decide kill (i), kill (iii), the $N=24$ question, or whether another hypergraph reduction exists.

**REPAIR | interpretation after kill (ii) fails.** Keep the position-aware match-set witness in any further use of $m^*$; do not advertise it as an escape from the multiset or rho-hypergraph fence until the separate proof/reduction lanes eliminate those possibilities.

## 5. Deliberately false certificate and real rejection

**COMPUTATION | negative control, independently rejected by m3 (d2/f12).** `structural_certificates_6_17.json` deliberately claims that $A=(0,1,4,9,11,17)$ is separated at level 4. `check_certificates.py` independently enumerates the level-4 records and rejects the claim because R00 survives. The rejection is recorded verbatim in `certificate_check.log`; accepting a false certificate would make the checker fail. The true value 5 supplied in the JSON is audit metadata, not evidence used by the rejection test.

**REPAIR | certificate validation.** Every finite certificate must test both sides: nonempty match set at $m^*-1$ and empty match set at $m^*$. A value without those two direct record comparisons is not accepted.

## 6. Reproduction and artifact map

**COMPUTATION | local execution.** Run from `.ultramath/smx3c9alf/m1/`:
```bash
python3 confusion_filtration.py > producer_run.log
python3 check_certificates.py
sha256sum -c SHA256SUMS
```
All calculations use exact Python integers and set/tuple equality. `rulers_6_17.csv` fixes provenance and orientation; `ruler_first_difference_6_17.csv` contains all 64 comparisons; `ruler_confusion_classes_6_17.csv` contains all 18 partitions; `structural_examples_6_17.csv`, `example_match_sets_6_17.csv`, and `example_repeated_distance_pairs_6_17.csv` carry the witness tables; the JSON files contain machine-readable summaries and certificates. There are no h(N) claims.

**OPEN | outside this lane.** The $N=24$ reconstruction, the difference-multiset dependence question (a), and the rho-hypergraph reduction question (d) are not decided by m1's proof or computation; the m3/m4 reports own those verdicts. Empty-pool UNDEFINED status must not be presented as a successful application to the $N=24$ pair.

NEEDS: Final integration with the m2/m3/m4 verdicts; no numerical or named-worker replay remains outstanding for m1.
FOR THE OWNER: The exact formula is $m^*(A)=\max_B\delta(A,B)$ and $m^*\le\ell$; on $(6,17)$ the statistics differ on 1,035/1,820 atoms, so the numerical LRD kill does not fire, while any stronger verdict belongs to the multiset/hypergraph lanes.
