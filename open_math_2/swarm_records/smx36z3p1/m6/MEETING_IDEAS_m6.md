# MEETING_IDEAS_m6 — ranked shortlist (one page)

**Decision.** Rank by prize relevance, a $\le2$h executable test, and fence survival. Only **1** has a named prize-facing map, and it is still a measurement; **2–3** are finite local-certificate advances, not prize routes. **PROOF** below concerns row validity; **COMPUTATION** concerns only the stated finite domains; all scaling claims are **OPEN**.

| Rank | Object | Prize | First test | Fence verdict |
|---|---|---|---|---|
| **1** | Ordered hitting cores (m3) | Conditional: attacks the exact $R(N)$ bridge | Done: 20 cuts, 746 s | Survives the scalar/counting fence |
| **2** | Two-address mixed-slack rows (m5) | None in current local-quartic form | Done: pooled replay, seconds | New finite row family; $\alpha_4=C_R$ still applies |
| **3** | Fixed-cardinality sparse separators (m3) | None without a compressed all-size family | Done at $(6,17)$; next scan is small | Exact crack in the common-zero arity wording; local scaling remains |

## 1. Ordered $\rho$-cores — best conditional prize-facing measurement

**Object.** For a ruler $A$ and modulus $N$, let $p_d$ be its unique integer mark-pair at distance $d$. For every wrap pair $\{d,N-d\}$, form $E_d=p_d\cup p_{N-d}$. A **$\rho$-core** is $\mathcal C\subseteq\mathcal H_N(A)=\{E_d\}$ with $\tau(\mathcal C)=\tau(\mathcal H_N(A))=\rho_N(A)$, together with a deletion set $X$ hitting every edge. It compresses a proof of $\rho$ without changing $\rho$.

**Source move.** Atlas **B37**: “A bounded operator composed with a finite-rank projection is finite rank, hence trace class.” The analogue is projection of the wrap hypergraph to a smaller exact transversal certificate, not an imported functional-analytic theorem.

**Test and result.** Reconstruct the $N=24$ pair ($\rho=1$ versus $2$), then exact-cover and deletion-reduce all 20 Singer/Bose cuts at $N=\max A$. **COMPUTATION PASS (m3):** all 20 cores strictly smaller in 746 s; the second $N=24$ example has a three-edge core. My separate construction/exact-cover replay verified both $N=24$ cases and Bose $q=19$ ($29$ edges to a necessary nine-edge core); the other 18 rows were not rerun by m6. **KILL (frozen):** at least 18/20 with no edge reduction, failure of the $N=24$ control, or $>2$h. It did not fire. **Prize-gate for the next run:** find a recurrent $o(k)$-edge/incidence core on two independent larger cut families; otherwise kill the $R(N)$ interpretation and retain only a compression diagnostic. Present data do not establish sublinear core growth.

**Nearest fence.** Scalar summaries miss the $N=24$ separation; labelled incidence is precisely the missing information. This is not natural-deletion repositioning, an affine map, per-mark relabeling, or a new bound on $R(N)$.

## 2. Mixed-slack quartic rows — strongest completed finite advance

**Object.** With $R_{e,h,d}(A)=\mathbf1_{\{\mathrm{gap}_e(A)=h\}}(N_d(A)-1)$, define
$$Q_{e,h;d,d'}=-R_{e,h,d}R_{e,h,d'},\qquad d<d'.$$
Every genuine Sidon ruler has $R_{e,h,d}\le0$, hence $Q\le0$. Augment the original linear cone by $Q^{\mathsf Tw}\le0$; on a complete live bucket, exact $Q\ge0$ then forces every atom with $Q>0$ to zero.

**Source move.** Report **§7.3**: “Keeping the separate coefficient inequalities detects it immediately; compressing them into every price in this family does not.” The two independent distance addresses and their product are the move; Moment Ladder cancellation is used only after this new sound inequality exists.

**Test, kill, result.** Saturate every $d<d'\le75$ on the 15,116-atom pooled linear residual. **Frozen KILL:** zero deletions on the first full sweep. Instead, 49 rounds used 10,007 rows and reached **0**. My independent replay checked every bucket, score and deletion (3.39 s), and the eight-job baseline replay passed; m1 reproduced it independently, and the judge independently reproduced the full $17,633\to0$ saturation. **Next test:** unchanged dictionary on fresh complete cuts; **KILL** if none has a strict gain beyond its existing linear certificate.

**Nearest fence.** These are not the flagged nonlocal unit-weight aggregate and not signed linear prices; they are genuinely new nonlinear-valid rows. They remain local quartic occupancy, so **no escape from $\alpha_4=C_R$, no uniform coefficient, no prize claim**.

## 3. Fixed-cardinality sparse separators — cleanest literal arity crack

**Object.** At fixed $(k,D)$, seek a multilinear $F_{k,D}$ with $F\le0$ on every anchored Sidon $k$-set and $F>0$ on every $U=T_{AP}=0,\widehat P>0$ residual. A verified example at $(6,17)$ is the **quadratic**
$$F=1+2X_1X_6-2X_1X_8-2X_1X_{10}-2X_7X_{16}-2X_9X_{16}+2X_{11}X_{16}.$$

**Source move.** Report **§9**: “A constant gap independent of $k$ is especially useful but is not logically necessary: a rigorously controlled positive gap at every required $k,D$ suffices.” This licenses testing per-cell positive margins rather than one common zero polynomial.

**Test, kill, result.** My independent exact enumeration of all 1,820 configurations found eight Sidon and 22 residual configurations, with $\max F=-1$ and $\min F=+1$. **Next test (predeclared):** at $D=18,\dots,24$, seek exact rational quadratic separators with at most 12 terms at the first two new diameters having both classes; **KILL** if either lacks one, or if no compressed recurrence explains the supports. This is a bounded LP/enumeration task with exact replay.

**Nearest fence.** The arity theorem forces a *common* degree-$\le3$ polynomial vanishing on Sidon sets of every smaller trim/cardinality to vanish on the residual class. This fixed-cardinality **inequality**, with $(k,D)$-dependent constant and weights, lies outside that quantifier. It does not evade the separate local-dual/scaling fence.

## Cross-review and exclusions

m5 **survives the finite fence audit but not promotion to a prize escape**. m1’s Farkas proof closes signed lifting on the unchanged cone; endpoint and bounded ruler guards K3–K5 all failed. m2’s cycle test correctly kills the five-mark perfect allocation, but m3’s exact energy test on 88 rulers and ten label patterns gives every maximum $\ge B_{\rm fix}=2$, so that smoothing branch is not shortlisted. m4’s one-jump, asymmetric two-distance, and static-relay dictionaries each deleted zero residual atoms. m2’s diagonal/LP product witnesses point the same nonlinear way as m5, not a different prize lane. m2’s full LP saturation and m4’s optional parity regeneration were not complete at this cutoff and are **not** treated as negative verdicts.

NEEDS: Independent replay of the 20-core table, two fresh complete-cut quartic tests, and the predeclared $D=18,\dots,24$ sparse-separator scan.

FOR THE OWNER: The advance is new addressed nonlinear information, not signing or another linear price sweep; fund held-out transfer and scaling tests next.
