# MEETING_IDEAS_m4 — what our own data still holds

**Decision.** Promote two executable measurements: a **joint prime-signature cover**, which found smaller alternative exact prime covers at $k=7,8,9$, and a **lossless support-core / guard atlas**, which shows that large-support linear rows are balancing adverse suppliers rather than carrying redundant solver coordinates. Do **not** promote another one- or two-distance linear-price sweep or the old-certificate relay: their predeclared kill conditions fired. Nothing here is an $h(N)$, optimality, priority, or prize claim.

The embedded replay's 131 files were hash-checked on extraction, and its independent `verify_all.py` passed **8/8 jobs in 3.36 s**. All generated artifacts cited below are in this directory.

## Shortlist

| Rank | Named object | Evidence and exact scope | Status |
|---|---|---|---|
| **1** | Joint prime-signature cover / coverage-ordered prime ladder | **COMPUTATION:** exact modular factor checks and exhaustive subset covers on the archived-filter lists at $k=7,8,9$; direct original-code replay at $k=9$ | Positive finite result; $k=10$ remains **OPEN** |
| **2** | Lossless support cores with guard/demand/spread roles | **COMPUTATION:** exact integer replay and coordinate ablation of the accepted 358-row pooled trace | Positive mechanism measurement; no new certificate or scaling claim |
| — | Two-sided monotone core, veto atlas, relay, and two-distance families | **COMPUTATION / small PROOF:** finite formulas and zero-deletion sweeps | Measured boundaries, **not promoted** |

## 1. Joint prime-signature cover — retain every failure, not only the first

### Object

For a missing-distance list $M$ in the archived $(k,L)$ census, put $S_M=\{1,\dots,L\}\setminus M$ and
$$R_M(z)=z^L\left[k+\sum_{d\in S_M}(z^d+z^{-d})\right].$$
For a prime $p$, let $v_p(M)=1$ iff every self-reciprocal irreducible factor of $R_M\bmod p$ has even multiplicity. A genuine ruler's reciprocal factorization makes this a necessary condition. Define the **full prime signature** and failure set
$$V(M)=(v_p(M))_{p\in\mathcal P},\qquad F(M)=\{p\in\mathcal P:v_p(M)=0\},\qquad \mathcal P=\{2,3,5,7,11,13,17,19,23\}.$$
A **prime cover** is $C\subseteq\mathcal P$ meeting every $F(M)$. The old table retains only $\min F(M)$ in numerical-prime order; the new object retains all of $F(M)$ and enumerates all $2^9$ candidate covers. A **coverage-ordered ladder** simply evaluates a chosen cover in its chosen order.

### Source move

Exact Transfer Tests **§7.3**: “Keeping the separate coefficient inequalities detects it immediately; compressing them into every price in this family does not.” Here the separate labels are prime outcomes. First-kill bookkeeping compresses away precisely the later-prime alternatives needed to find a smaller cover.

### First test, calibration, and result

Predeclarations: [k=9 and cover](PARITY_PREDECLARATION.md), [cross-size recurrence](PARITY_SERIES_PREDECLARATION.md). Code: `parity_census.py`, `parity_series.py`.

The unchanged archived positivity filter was regenerated and all archived totals and first-kill counts had to match before interpretation:

| $k,L$ | Lists / positive survivors | Recorded first-kill support | Exhaustive minimum cover |
|---|---:|---|---|
| $7,24$ | 1,771 / 41 | $\{2,3,7\}$, size 3 | **Size 2**, seven alternatives, including $\{2,11\}$ |
| $8,33$ | 201,376 / 565 | $\{2,3,5,7\}$, size 4 | **Size 3**, seven alternatives, including $\{2,7,11\}$ |
| $9,43$ | 26,978,328 / 4,588 | $\{2,3,5,7,11,23\}$, size 6 | **Size 5**, twenty alternatives |

At $k=9$, one explicit minimum cover is $\{2,3,5,13,23\}$. A separate verifier invoked the team's original `SCOUT_FP_PARITY.py` functions afresh. It directly replayed this cover on all 4,588 lists, yielding first-kill counts
$$4081,\ 415,\ 63,\ 26,\ 3$$
at $2,3,5,13,23$, respectively. It also recomputed an uncovered witness for **each of the 126 four-prime subsets**, proving minimum size five for the recorded list set. Receipt: [out/parity_cover_verification.json](out/parity_cover_verification.json). The deep-signature census has 261 distinct pass/fail vectors; [out/parity_census.json](out/parity_census.json) stores every list and vector, and [out/parity_series.json](out/parity_series.json) stores the smaller-case table.

This result exposed a concrete bookkeeping loss: prime 13 can replace two stages in the recorded $k=9$ order, although the exceptional list with $M=(21,27,28,31,34,39,40)$ still passes every tested prime except 23. The verifier corrected an initial provisional 28/1 interpretation to the directly recomputed **26/3** split; the cover and minimum did not change.

**Kill conditions.** Regeneration is discarded on any calibration mismatch. The smaller/alternative-cover idea dies at $k=9$ if size is at least six and the recorded support is the unique minimum; recurrence dies if both $k=7$ and $k=8$ have only their recorded unique minimum. None fired. Runtime for the complete checkpointed $k=9$ census was 2,277 s; direct cover/minimality verification was 287 s.

**Scope caution.** Modular factorization and cover enumeration are integer-exact. The candidate collection is exactly the list set produced by the deterministic archived floating-point positivity filter, calibrated to all published counts; no stronger real-analytic positivity claim is added.

### Nearest fence and follow-up

The nearest fences are “scalar/counting instruments cannot determine $\rho$” and the dominated integer moment rungs. This is neither a scalar $\rho$ invariant nor a moment bound: it is a listwise polynomial-factor certificate and a finite set-cover procedure. It also does not compete with m5's pooled mixed-slack closure.

The saved $k=10$ JSON does **not** contain the 11,033 positivity-surviving identities, so no joint cover claim can be extracted from the 4.43-billion-list summary. **First $k=10$ test:** persist those identities and all nine signatures, then exhaust prime subsets; kill the smaller-cover hope if no cover smaller than the recorded six exists. Recovering the identities by the old full enumeration exceeds the two-hour allowance, so this follow-up was not run or predicted.

## 2. Lossless support cores and the guard atlas — why large prices are large

### Objects and source move

At accepted pooled step $t$, let $B_t$ be its live bucket, $s_d(A)=N_d(A)-1$, and $K_t$ its killed set. For price $\lambda$, a **lossless support core** is $J\subseteq\operatorname{supp}\lambda$ such that $\lambda|_J$ remains nonnegative on every atom of $B_t$ and has **exactly** $K_t$ as its positive set.

For coordinate $d$, ablate only $d$, freezing all other weights. It is a
- **guard** if the ablated row becomes negative on some $A\in B_t$;
- **demand coordinate** if an old target in $K_t$ stops being positive;
- **spread control** if an atom of $B_t\setminus K_t$ becomes positive.

Roles may overlap and each has an explicit atom witness. The Moment Ladder's key sentence is: “a light probe can go silent while the tensor stays finite, because the tensor adds the same transitions with positive weights and cannot cancel.” Here $\lambda_d\ge0$ but $s_d$ is signed; the atlas locates the balancing actually occurring inside a valid row, without introducing m1's closed signed-price lift.

### First test, kill conditions, and exact result

Predeclarations: [cores](CORE_PREDECLARATION.md), [guards](GUARD_PREDECLARATION.md) with the necessary [three-role correction](GUARD_CORRECTION.md). Code: `core_test.py`, `guard_audit.py`.

First, sequential replay reproduced all **2,517 deletions and all 15,116 residual IDs** of the 358-step pooled certificate. The trace contains 311 singleton rows causing 494 deletions and 47 multi-distance rows causing 2,023. Reverse pruning found **no removable coordinate in any of those 47 rows** under the frozen-weight, exact-$K_t$ definition. Only 21/2,023 multi-row deletions came from support size at most two.

The exhaustive one-coordinate ablation then classified **473 coordinates**:

| Roles | Coordinates |
|---|---:|
| guard + demand + spread | 287 |
| guard + demand | 22 |
| guard only | 19 |
| guard + spread | 141 |
| demand + spread | 3 |
| spread only | 1 |

Thus **469/473 coordinates are guards**, and **all 47 multi-distance rows have at least one guard**. Receipts: [out/cores.json](out/cores.json) and the witness-level [out/guards.json](out/guards.json).

**Kill conditions.** The “high support is essential” interpretation would die if at least 95% of the 2,023 deletions were reproduced by cores of size at most two; only about 1.04% met that description. The supplier-guard interpretation would die with zero guards; 469 occurred. These are exact statements about this fixed trace and frozen-weight ablations, **not** a minimum-weight LP theorem or a claim that every alternative certificate needs large support.

**Next fresh-data test:** repeat the same replay/ablation on linear certificates from fresh measured $15/16$-mark fibers; kill the proposed recurrent mechanism if no fresh multi-row certificate has a guard. The present pooled result is already a completed first test, not a prediction.

### Nearest fence

The nearest fence is m1's same-cone signed-lift collapse: no signed $\lambda$ is introduced, and no dual-power gain is asserted. The result also does not reopen m5's emptied pooled residual. It is a mechanism measurement explaining why simple addressed linear dictionaries were too small and why mixed absent/repeated information warrants attention. It supplies no escape from local-dual bounds, $\alpha_4=C_R$, or any asymptotic fence.

## Measured boundaries — documented so they are not repeated

The shared source move for A–B is Exact Transfer Tests **§8**, which locates the failure of radial prices and points instead to “addressed, nonmonotone combinations of distance counts.” The tests below delimit how much of that statement is borne by one-sided and two-distance templates.

### A. Two-sided monotone obstruction core

For every atom define $S_t=\sum_{d\le t}s_d$ and $T_t=\sum_{d=t}^{75}s_d$. The predeclared sets are
$$H_0=\{A:S_t\le0\ (\forall t)\},\qquad H_1=H_0\cap\{A:T_t\le0\ (\forall t)\}.$$
Summation by parts proves that every $H_1$ atom has nonpositive score under every nonnegative nonincreasing **and** every nonnegative nondecreasing price, hence under their nonnegative sums and the corresponding one-valley decompositions. It says nothing against single-peaked prices.

**Computation:** $|H_0|=2,867$, reproducing the report, while $|H_1|=2,143$. The $H_1$ fiber counts are $170,502,849,622$. Every $H_1$ atom has a repeat inside $1,\dots,75$; its least repeat ranges from 2 to 42 with median 12. This is a structured short-distance obstruction, not an artifact of unpriced long distances. **Kill for the restricted monotone/one-valley completion:** $H_1\ne\emptyset$, fired immediately. Protocol and results: [PREDECLARATION.md](PREDECLARATION.md), [RELAY_PREDECLARATION.md](RELAY_PREDECLARATION.md) (terminology correction), [out/measurements.json](out/measurements.json).

### B. Two-level monotone and two-distance dictionaries

The tested two-level scores reduce exactly to $bS_{75}+(a-b)S_c$ for $(a,b)=(2,1),(1,2)$, $1\le c\le74$. On the 15,116-atom linear residual, **zero deleting rows** were accepted. A second exact sweep tested every singleton and every pair $1\le r<s\le75$ with weights $(1,1),(2,1),(1,2)$; again **zero rows**, so the asymmetric-pair kill fired. Predeclarations: [monotone](PREDECLARATION.md), [pairs](SPIKE_PREDECLARATION.md); receipts: [out/measurements.json](out/measurements.json), [out/spikes.json](out/spikes.json). These are finite dictionary results only, not statements about larger supports or reoptimized prices.

### C. Directed pooling-veto atlas and old-certificate relay

The source move is Exact Transfer Tests **§4.1**: “A certificate valid after conditioning on a central triple need not remain nonnegative when other triples supply the same event.” For each separate dyadic accepted row, evaluate it on every original foreign-fiber supplier in its event/gap bucket. A negative foreign score is a veto witness; an incidence is (row, foreign fiber).

There were **1,258 blocked incidences and 14,618 distinct foreign veto atoms**. The first 100 greedy witnesses covered **784/1,258 = 62.3%** of incidences, so concentration exists. It is highly directed: for source $(66,67,87)$, fiber $(63,70,83)$ supplied 43/48 blocked incidences, whereas no foreign fiber exceeded 34.6% for source $(58,62,72)$.

The concrete relay proposal reused all **3,460** archived separate-fiber dyadic, AP, and local-quantitative rows on the pooled linear residual, accepting only full-bucket nonnegative scores. Although 83/100 first greedy veto atoms remained in that residual and 87 static incidences had lost all their recorded negative witnesses, **zero relay rows deleted anything**. The predeclared relay kill fired: [RELAY_PREDECLARATION.md](RELAY_PREDECLARATION.md), [out/relay.json](out/relay.json). Static veto concentration is therefore a diagnostic, not evidence of an immediate repair.

## Cross-review: m5 mixed-slack rows

Define $Q_{e,h;d,d'}=-R_{e,h,d}R_{e,h,d'}$, where $R_{e,h,d}=\mathbf1_{\{\mathrm{gap}_e=h\}}(N_d-1)$. **PROOF of validity:** every genuine Sidon ruler has $R_{e,h,d}\le0$, hence $Q\le0$. Positive deletion therefore cannot remove a genuine ruler.

My independent standard-library replay read m5's receipt but rebuilt all distance counters and scores from my replay atoms. It checked **49 rounds, 10,007 accepted rules**, the full start-of-round buckets, and every deletion: **15,116 $\to$ 0**, with the Sidon positive control having $\max Q=0$. Receipt: [out/crossreview_m5.json](out/crossreview_m5.json).

**Fence verdict:** m5 survives as a new finite nonlinear row family, not the flagged nonlocal unit-weight aggregate. It does **not** survive promotion to a prize escape: difference counts are quadratic in occupancy and their product is addressed local-quartic information, so $\alpha_4=C_R$ still applies and no uniform family was generated. My promoted measurements neither duplicate nor weaken that result.

## Reproduction map

Run from this directory: `measure_data.py`, `relay_test.py`, `spike_test.py`, `core_test.py`, `guard_audit.py`, `parity_census.py`, `verify_parity_cover.py`, `parity_series.py`, `crossreview_m5.py`; baseline verifier `replay/verify_all.py`. Checkpoint files make the parity run resumable. The original aborted two-role guard run is not used; the explicit correction and complete three-role replay are retained.

NEEDS: Preserve the $k=10$ positive-list identities for its joint cover, independently replay the $k=7,8$ alternative covers, and run the guard audit on fresh linear certificates.

FOR THE OWNER: Use full prime-failure vectors and supplier-guard measurements to choose the next tests, and do not spend another run on small linear price dictionaries or the old-certificate relay.
