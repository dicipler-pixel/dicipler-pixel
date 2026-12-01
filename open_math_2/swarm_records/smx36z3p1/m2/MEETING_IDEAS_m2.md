# MEETING IDEAS — m2: the 207 bridges as a move library

**Deliverable: three testable proposals. No $h(N)$, priority, asymptotic-improvement, or prize claim is made.** “Delete” below means delete only from the supplied, previously conditioned finite pool. A genuine Sidon ruler is never a deletion target.

## Reading ledger and the move filter

I read the Moment Ladder, the complete 207-card Atlas TOC plus the relevant full cards, the Exact Transfer report and its embedded replay code/data, and the One Tree rebuild notes/programs. The report's 131-file replay was extracted and hash-checked; all eight exact jobs passed. The two most useful design lines are:

- **Moment Ladder, “What it says”:** “A light probe can go silent while the tensor stays finite, because the tensor adds the same transitions with positive weights and cannot cancel.” Here the useful move is not to sign an old linear price (m1 has closed that), but to retain a *new valid nonlinear response*.
- **One Tree, `REBUILD.md` and the Poincaré Diamond README:** the lineage keeps independently scripted controls and “Every test has a kill condition.” Its flat-reader loop closure also warns that loop closure alone can be bookkeeping rather than a new obstruction.

I excluded two tempting dead routes: the fully summed ruler resolvent telescopes (the previous continuous-Atlas note proves this), and midpoint-only rows were already tested and emptied just one of six live fibers. B94 was used as a filter, not as another scalar instrument: a new Lipschitz summary is not a wall certificate; the integer count constraints must do the work.

Notation. On an event bucket, write $R_d=N_d-1$, where $N_d(A)$ counts pairs at distance $d$. Every genuine Sidon ruler has $N_d\in\{0,1\}$ and $R_d\in\{-1,0\}$. If a row $Q(A)\le0$ on every genuine ruler, then $Q(A)\ge0$ on a complete live bucket forces $Q(A)=0$ on every feasible genuine point mass there; positive-score atoms are excluded. This is the original cone **augmented by new valid nonlinear rows**, not signed linear duality.

---

## 1. B148 — **square-miss price cone** (COMPUTATION, finite positive result)

### Object and source move

For each existing event/key bucket and $1\le d\le75$, define the event-conditioned feature

$$S_d(A)=N_d(A)^2-1=2R_d(A)+R_d(A)^2,$$

and allow joint nonnegative integer prices $\sum_d\mu_dS_d$, $\mu_d\ge0$. On a Sidon ruler $S_d\in\{-1,0\}$, so the row is sound. For every integer $N_d\ge0$, $R_d^2\ge0$; hence this is a genuine strengthening of the linear score $2R_d$, not a renaming.

**Atlas B148:** “Under a tensor product the misses multiply,” with “the parts that are not missed multiply too.” The ruler analogue multiplies two distance-occupancy records; no tensor restriction or rank claim is imported.

### First test and kill condition (written before the run)

Start with the exact 15,116-atom residue left by the report's 358 linear-price steps. Saturate bucketwise nonnegative prices. Accept only an integer-checked row nonnegative on the whole current bucket with at least one positive atom. **KILL:** zero additional deletions kills this family for the finite pooled purpose. Any positive score on the 15-mark diameter-151 Sidon control invalidates the implementation.

The fuller pair form $N_dN_e-1$ was also preregistered: on Sidon it is nonpositive and

$$N_dN_e-1=R_d+R_e+R_dR_e.$$

Single rows alone found nothing; that was not treated as the joint-price kill condition.

### What actually ran

An LP only proposed vertices. Active zero-score constraints were solved over $\mathbb Q$, and Python integers independently checked every accepted row. The first 14 checkpointed rows excluded **3,936 additional atoms**, leaving **11,180**. A separate standard-library verifier reconstructed all differences, buckets, scores, and deletions: **PASS** in 0.71 s; positive control maximum $S_d=0$. The longer scan timed out while rationalizing a 40-price vertex; **11,180 is a partial checkpoint, not a fixed point**.

Artifacts: `PREREGISTERED_TESTS.md` (T1), `square_miss_closure_result.json`, `verify_square_miss_checkpoint.py`, `square_miss_checkpoint_receipt.json`, and the single 57-atom witness `b148_single_witness.json`.

### Fence audit and overlap

- **Arity:** $N_d$ is quadratic in mark occupancies, so $N_d^2$ is quartic. This uses the load-bearing arity allowed by the degree-$\le3$ no-go.
- **Nearest fence — local $\alpha_4=C_R$:** it applies to the local asymptotic route. This is credited only as finite pruning; no escape or uniform coefficient is claimed.
- **Canonical nonlocal aggregate:** this is addressed $(e,h,d)$ data with separately fitted nonnegative prices, not the flagged global unit-weight aggregate. No support compression is claimed.
- **Eye 3 / scalar fence:** there is no new charge and no scalar determination of $\rho$; the new content is a new valid inequality cone.
- **Monotone-price defeat:** coefficients are addressed and nonmonotone, and the row shape is nonlinear.
- **Overlap with m5:** m5's $-R_dR_e$ mixed-slack family is stronger on this pool and reaches zero. My algebra is different ($N^2-1=2R+R^2$) and serves as a comparison, not a priority claim or the recommended front-runner.

**Next bounded test:** finish the interrupted scan with sparse exact vertices. **Kill:** no further exact deletion after all sparse vertices up to support 18 have been checked; large unresolved vertices stay OPEN, never “infeasible.”

---

## 2. B110/B114 — **higher-contact occupancy response** (COMPUTATION, finite positive result)

### Object and source move

For integer order $r\ge2$, define

$$Q_d^{(r)}(A)=N_d(A)^r-1=(N_d-1)(N_d^{r-1}+\cdots+N_d+1).$$

Every Sidon ruler has $Q_d^{(r)}\in\{-1,0\}$. For integer $N_d\ge0$, $Q_d^{(r+1)}\ge Q_d^{(r)}$ pointwise. Therefore an accepted order-$r$ price vector can be reused at order $r+1$ with no new optimization: validity is retained and only extra deletions count as a gain.

**Atlas B110:** “A silent direction can change the next response” and “Silence is a statement at one order.” **B114:** “The first surviving derivative is still tangent.” The analogue is the higher-contact response at the admissible boundary $N_d=0,1$; no projector or physical derivative is asserted.

### First test and kill condition (written before the run)

Freeze the 14 square-miss price vectors and their schedule. Replay them unchanged for $r=3,4,5,6$. **KILL:** if all four orders give exactly the square total of 3,936 deletions, higher contact is dead for these fixed vectors. A positive Sidon-control score kills the implementation.

### Result

| order $r$ | exact rows | additional exclusions | residue |
|---:|---:|---:|---:|
| 2 | 14 | 3,936 | 11,180 |
| 3 | 14 | **4,275** | **10,841** |
| 4 | 14 | 4,275 | 10,841 |
| 5 | 14 | 4,275 | 10,841 |
| 6 | 14 | 4,275 | 10,841 |

Thus cubic response adds **339** exclusions; orders 4–6 add zero beyond cubic. The independent standard-library replay also checks nested survivor sets and controls. Artifact: `higher_contact_result.json`, generated by `higher_contact_test.py` from T4 of `PREREGISTERED_TESTS.md`.

### Fence audit

- **Nearest fences:** the arity theorem stops at degree three and $\alpha_4=C_R$ is quartic-specific. Cubic response is degree six in underlying occupancy, so neither result directly covers it. That is **not** a claimed escape: no nonlocal support reduction or uniform coefficient bridge is supplied. Its asymptotic status is OPEN; only the finite replay is established.
- **Moment rungs:** this is not $S(k)=\sum f_m\Delta_m^k$ or another gap-moment ruler bound. The variable being raised to a power is the *occupancy count* $N_d$, and $-1$ preserves the genuine-ruler sign. The fenced $1.565\sqrt D$ calculation is untouched.
- **Graded tensor family:** there is no scalar $q^d$ profile or tensor restriction; every row remains separately coefficient-addressed.
- **m5 overlap:** its mixed-slack certificate remains the stronger finite result. The narrow surviving question is whether higher contact can shorten or transfer certificates, not whether it can beat the completed finite pool.

**Next bounded test:** re-optimize cubic joint prices on the 10,841-atom cubic checkpoint, with a two-hour cap and exact replay. **Kill:** no exact additional deletion, or no reduction in accepted-row count against the square checkpoint at equal deletion total.

---

## 3. B105 — **Sparse Associator Return Completion (SARC)** (OPEN; soundness PROOF, outcome untested)

### Object and source move

Take a band row $r=\sum_{d\in B}R_d$ that was accepted in a separate fiber. On the pooled bucket, measure the discarded return explicitly as the negative part $\min_{A}(r(A))<0$. Repair it without restoring the fiber label:

$$\mathcal T_\mu(r)=r+\sum_{1\le d<e\le75}\mu_{de}Q_{de},\qquad Q_{de}=-R_dR_e,$$

where $\mu_{de}\ge0$ are integers and at most eight are nonzero. Both $r$ and $Q_{de}$ are nonpositive on every genuine Sidon ruler, hence so is $\mathcal T_\mu(r)$. The repaired row must be nonnegative on the entire pooled bucket and positive on at least one atom.

**Atlas B105:** “Discarded products return as an associator,” with the exact defect “$P[xQ(yz)-Q(xy)z]$.” **Exact Transfer §5.4:** “The return term and any outside supplier must remain. Dropping them changes the problem and can manufacture a false gap.” Here the discarded object is measured as a cross-fiber score defect, not called a Schur complement without a model.

### Bounded multi-return first test and kill condition

The packaged traces yield 607 distinct separate dyadic reverse rows; 447 have an actual pooled defect on the linear residue. For every one, solve the bounded integer program with $z_{de}\in\{0,1\}$, $\sum z_{de}\le8$, $0\le\mu_{de}\le96z_{de}$, complete-bucket nonnegativity, and positive total score; after feasibility, minimize correction support and then total correction weight. Allow 12 solver seconds per row and a global 90-minute deadline. Accept only after an independent integer replay.

**KILL:** if all 447 searches complete and none produces a repaired deleting row, SARC is dead at support $\le8$ and bound 96. Time limits are unresolved, not kills. Any genuine-control violation invalidates the run.

### Negative pilot already run

Before opening the multi-return search, all **2,850 single returns** on all 447 defect rows were checked exactly. **None repaired a row with a deletion.** Thus the single-return version is killed; SARC's rationale for trying up to eight returns is that a one-term correction is already proved insufficient, while m5 shows that unseeded mixed-slack rows can be effective. This does not make multi-return success likely by assertion; it is the next specific computation.

Artifacts: T3 in `PREREGISTERED_TESTS.md`, `associator_return_test.py`, `associator_return_result.json`.

### Fence audit and overlap

- **Pooling fence:** this directly targets the separate/pooled collapse, rather than claiming the old separate row remains valid after merging.
- **No fiber relabeling:** the final $\mathcal T_\mu(r)$ is one global event/key row. Discovery provenance does not appear as a fiber indicator.
- **Arity/local fence:** every $Q_{de}$ is local quartic occupancy. SARC can potentially transfer or shorten finite certificates; it does not evade $\alpha_4=C_R$.
- **Canonical aggregate:** corrections are sparse, row-specific returns, not the flagged global weighting.
- **m5 overlap:** m5 finds unseeded $Q_{de}$ deletion rows. SARC asks the different question of which *old separate rows* can be retained after adding return terms, and reports correction support as the certificate cost.
- **m1 overlap:** no signed price is placed on the unchanged linear cone; both the seed and every correction are independently ruler-valid.

**OPEN grade:** validity is proved; existence of a sparse repaired transfer row is unresolved.

---

## Negative bridge controls (not promoted to the shortlist)

1. **B159 cycle closure (COMPUTATION; rejected).** The five-mark one-label S9 allocation assigning every difference $1,\dots,10$ once satisfies the old per-distance uniqueness bookkeeping but has no position realization: all 84 endpoint-normalized five-subsets of $[0,10]$ were checked (`cycle_closure_result.json`). However m3's and m6's exact energy enumeration found every fully ruler-realizable two-label pattern still above $B_{fix}$. Therefore “just add vertex consistency” is **not shortlisted**; a future cycle proposal must show an actual energy improvement, not merely kill an artificial allocation.
2. **B16/B18 capped channels (COMPUTATION; killed in exact-form).** On m5's accepted trace, all 10,007 full directions $(\mathrm{event},h,d_1,d_2)$ are distinct: **0% reuse and no round with zero new channels** (`channel_capacity_census.json`). A reused, threshold-flat dictionary of this exact form is killed. This does not exclude a dictionary under a different coordinate map.
3. **B105 single return (COMPUTATION; killed).** Killed exactly as described above, not confused with the multi-return OPEN case.
4. **B202 directed response (PROOF of redundancy; excluded).** No fully summed resolvent is proposed: it telescopes. No moment-rung improvement is inferred from occupancy response.

## Required cross-review: m5 mixed-slack ledger

I independently replayed m5's accepted trace, not just its summary (`crossreview_m5.py`, `crossreview_m5_receipt.json`). **PASS:** 49 rounds, **10,007 exact rules**, **15,116 $\to0$**, all 17,633 supplied atoms non-Sidon, both Sidon controls with maximum $Q=0$; receipt SHA matches `20264334…`.

**Fence verdict:** it survives as a *finite computation*. Each $Q=-R_dR_e$ is event-addressed local quartic, not the flagged nonlocal unit-weight aggregate and not a positive linear re-encoding. It does **not** survive as an asymptotic/prize route: m6's $\alpha_4=C_R$ limitation applies, there is no all-size generating rule, and the supplied pool was already known by its global optimum to contain no genuine ruler. This is the distinction my three proposals also preserve.

NEEDS: Held-out complete fibers at other diameters, exact sparse multi-return searches, and transfer tests that separate reusable rules from finite-pool-only success.

FOR THE OWNER: Multiplying occupancy misses and raising their response order gives exact finite cuts where linear prices stalled, but the next real test is whether sparse return terms can carry those rules across fibers and sizes.
