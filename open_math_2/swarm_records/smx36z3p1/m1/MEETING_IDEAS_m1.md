# MEETING_IDEAS_m1 — THE LADDER’S SIGN

## Decision and shortlist

**Answer to the front: NO on the unchanged equality lift.** This is a **PROOF**, not a failed optimizer run. Signed multipliers do not enlarge the exclusion or energy-bound certificates available on the same polyhedral cone, and the S9 majority allocation remains feasible after slack lifting. The only possible continuation is a genuinely new ruler-only inequality; every small signed-slack guard tested here then failed its predeclared kill condition.

| m1 item | Exact status | Test and decision | Fence verdict |
|---|---|---|---|
| **S1. Slack-lifted signed row** $(q,\lambda)=(R^{\mathsf T}\lambda,\lambda)$ | **PROOF: CLOSED** on the unchanged cone | One-variable counterexample plus LP/Farkas completeness; no S9 run can repair it | This is precisely the positive-cone/S9 setting, not an escape |
| **S2. Ruler-guarded signed dual (RGSD)**, defined below | **COMPUTATION: bounded variants CLOSED; general class OPEN, not promoted** | $3^8$ and $3^6$ exact searches; all fired their kill conditions | Differs from S9 only when a new ruler-only guard cuts its adversary; no such useful guard was found |
| **S3. Cross-reviewed nonlinear analogue:** m5’s $Q=-R_dR_e$ | **PROOF + COMPUTATION: finite PASS** | My independent replay checked all 10,007 rules and 15,116 deletions to residual 0 | Valid finite pruning, but local quartic; **no $\alpha_4=C_R$ escape and no prize claim** |

**There is no positive m1 candidate to put above the other members’ surviving ideas.** The useful output is a sharp stop rule and the exact interface a future guard must satisfy.

## 1. Source moves and reading basis

- **Moment Ladder, “What it says”:** “A light probe can go silent while the tensor stays finite, because the tensor adds the same transitions with positive weights and cannot cancel.” This motivates signed cancellation, but it does not alter inequality-dual signs.
- **Exact Transfer Tests, §3:** “If $\lambda\ge0$ and $q=R^{\mathsf T}\lambda\ge0$, then every feasible $w\ge0$ satisfies $q^{\mathsf T}w\le0$.” Section 2 also says: “For Sidon inequalities, retain the nonnegative cone. Signed row-span certificates alone do not transfer.”
- The Atlas’s Schur-return and associator cards retain terms dropped by an elimination; the analogue here is that the slack block cannot be discarded. The One Tree archive is likewise test-driven rather than a source of a new ruler inequality.
- I hash-extracted all **131** files of the report’s embedded replay and ran `verify_all.py`: **all eight exact jobs passed in 3.33 s**. The One Tree zip’s 65 entries were extracted and skimmed. These facts establish input provenance only.

## 2. The lift, precisely

For finite real $R\in\mathbb R^{r\times n}$, define

$$W=\{w\in\mathbb R_{\ge0}^n:Rw\le0\},\qquad
F=\{(w,s)\in\mathbb R_{\ge0}^n\times\mathbb R_{\ge0}^r:Rw+s=0\}.$$

Projection onto $w$ is exactly $W$: adding slacks neither tightens nor relaxes the original problem.

A signed lifted row uses arbitrary $\lambda\in\mathbb R^r$ and

$$q=R^{\mathsf T}\lambda,\qquad q^{\mathsf T}w+\lambda^{\mathsf T}s=0
\quad\text{for every }(w,s)\in F.$$

To exclude coordinates in $\operatorname{supp}(q)$, it is **not enough** that $q\ge0$. One valid condition is:

$$\boxed{q=R^{\mathsf T}\lambda\ge0\quad\text{and}\quad
\lambda^{\mathsf T}s\ge0\ \text{for every }(w,s)\in F.} \tag{V}$$

Indeed $q^{\mathsf T}w=-\lambda^{\mathsf T}s\le0$, while $q^{\mathsf T}w\ge0$; hence it is zero. The coefficientwise interpretation “the combined row is nonnegative” means $(q,\lambda)\ge0$, the stronger special case $\lambda\ge0$. Thus under that reading a genuinely signed multiplier is already disallowed.

### Smallest unsound signed certificate

Take $R=(-1)$ and $\lambda=-1$. Then $q=1>0$, and the lift is $-w+s=0$. The point $w=s=1$ is feasible, but $\lambda^{\mathsf T}s=-1$. A $q$-only rule would falsely exclude $w=1$. This example is replayed exactly in `signed_lift_test.py`.

## 3. Signed rows add no power on the same cone

**Theorem (nonnegative-dual completeness).** For each coordinate $j$, the following are equivalent:

1. every $w\in W$ has $w_j=0$;
2. there exists $\nu\ge0$ with $R^{\mathsf T}\nu\ge e_j$.

**Proof.** (2 $\Rightarrow$ 1) For $w\in W$,

$$0\le w_j\le w^{\mathsf T}R^{\mathsf T}\nu
=\nu^{\mathsf T}Rw\le0.$$

(1 $\Rightarrow$ 2) The linear program $\max\{w_j:w\in W\}$ has optimum 0. Its dual supplies $\nu,\mu\ge0$ with $R^{\mathsf T}\nu-\mu=e_j$, hence $R^{\mathsf T}\nu=e_j+\mu\ge e_j$. $\square$

If $q\ge0$ and $q_j>0$, scale by $1/q_j$ to obtain (2). Summing coordinate certificates also gives $W=\{0\}$ exactly when some $\nu\ge0$ has $R^{\mathsf T}\nu>0$. Consequently, **even a signed $\lambda$ admitted by the more general guard (V) cannot prove a new exclusion on $W$**: a nonnegative multiplier proves the same exclusion. Signs change representation, not the dual cone.

For S9 the primal observation is still more direct. If $n^\star$ is its majority-pair allocation, its slacks make $(n^\star,s^\star)$ feasible in the lifted system. No sound bound on that unchanged set can certify an upper value below $E(n^\star)=V$. Adding equality slacks cannot defeat a feasible adversary.

## 4. Minimal S9 obstruction — exact computation

The smallest two-label size with distinct symmetric kernels in this test is $H=3,k=4$. Take

$$K_G=(1/2,0,1/2),\qquad K_L=(1/4,1/2,1/4),$$

word LGGG, $D=8$, and $rad=\lfloor D/k\rfloor=2$. Assign the three GG edges to $\delta=1,2,3$ and the three GL edges to $\delta=4,5,6$. This respects every oriented quota, distance uniqueness, and the incident budget; $\binom32=3\ge H-1=2$ also holds.

Here $c_G=1/2$, $c_L=3/8$, and

$$V=3c_G+c_L+2(C_{GG}(1)+C_{GG}(2))=\frac{19}{8},
\qquad B_{\rm fix}=1+3c_L=\frac{17}{8}.$$

$V-B_{\rm fix}=1/4$, and lifting leaves the witness feasible. The replay also constructs, for every $\delta=1,\dots,8$, a feasible allocation avoiding $\delta$; hence no distance slack is forced tight. An allocation using only $\delta=3,\dots,8$ makes the incident slack 2. Signs obtain no hidden “always equality” freedom in this instance.

**Source and predeclared kill:** the source is the Moment Ladder quotation above; `SIGNED_LIFT_TEST_SPEC.md` froze the object, test, and K1–K3 before execution. K1 and K2 fired. This differs from merely restating S9 because it audits the proposed lift and the stronger slack-guard interpretation; its conclusion is that the lift remains fenced.

## 5. The only possible repair: a ruler-only guard

**Object — RGSD.** Fix an actual-ruler class $\mathcal A$ and the labelled-edge assignment relaxation. For each distance let $z_\delta+s_\delta=1$, and for each edge require $\sum_\delta x_{e\delta}=1$. A candidate consists of signed $\lambda_\delta$ and free $\mu_e$ satisfying

$$\mu_e+\lambda_\delta\ge2C_{e\delta},\qquad
G_\lambda(A):=\lambda^{\mathsf T}s(A)\ge0\quad(A\in\mathcal A).$$

Then, on $\mathcal A$,

$$E\le U(\lambda)=\Delta+\sum_\delta\lambda_\delta+
\sum_e\max_\delta(2C_{e\delta}-\lambda_\delta).$$

This derivation is valid because $\lambda^{\mathsf T}z\le\lambda^{\mathsf T}\mathbf1$ follows from the **new ruler guard**, not from arbitrary signs on the relaxed cone. To beat the majority value $V$, the necessary gates are:

1. $\max_{A\in\mathcal A}E(A)<V$;
2. the guard must cut the adversary, ideally $G_\lambda(n^\star)<0$;
3. cutting one witness must actually lower $U(\lambda)$, not merely move it to another maximizer.

### Tests frozen before the runs

- **Endpoint guard.** Every diameter-$D$ ruler has $G(s)=-s_D\ge0$. It cuts the first allocation, but putting the actual endpoint GL edge at $D=8$ repairs that allocation with the same $V=19/8$. **K3 fired.**
- **D8 bounded RGSD.** `SIGNED_GUARD_SEARCH_SPEC.md` fixed $\lambda\in\{-1,0,1\}^8$ and all eight actual LGGG Sidon rulers. Of 6,561 candidates, 2,079 guards were admissible, including 1,823 with a negative coefficient. The best signed bound was $U=39/8$; the nonnegative box bound was $31/8$. **K4 fired.** A post-run direct-cost control also found an actual ruler at $23/8>V$, independently showing why this instance could not yield $U<V$.
- **D6 potentially live instance.** An exact selection pass found $K_G=(1/6,2/3,1/6)$ and $K_L=(0,1,0)$. All 720 relaxed assignments have maximum $V=3$, while the two actual rulers have maximum $53/18=V-1/18$. Thus the energy-gap gate genuinely holds. But six pairs fill all six distances, so every occupancy slack vanishes on every actual ruler and on the adversary: all 729 guards pass, **none cuts the majority allocation**, and the best signed bound is $11/3$. **K5 fired.**
- **Bounded selection extension.** At $D=7,8$, the same six-point rational kernel grid (36 kernel pairs; 5,040 and 20,160 assignments per pair) produced no instance with both $V$ equal to the relaxed optimum and actual maximum $<V$. This is exploratory selection, **COMPUTATION**, not a theorem about other grids or larger $D$.

The pre-run kill conditions and exact receipts are in `SIGNED_GUARD_SEARCH_SPEC.md`, `signed_guard_search_results.json`, `SIGNED_GUARD_LIVE_SPEC.md`, and `signed_guard_live_results.json`. Enlarging coefficient boxes after these structural failures is not justified.

## 6. Cross-review: m5’s nonlinear mixed-slack row

m5 defines, on a complete live event bucket,

$$Q_{d,d'}(A)=-(N_d(A)-1)(N_{d'}(A)-1),\qquad d<d'.$$

For a genuine Sidon ruler each factor is $\le0$, so $Q\le0$. On a bucket, $Q>0$ precisely when one distance is absent and the other is repeated. This is a genuinely new nonlinear-valid row, not a signed linear multiplier. It also illustrates the correct reading of the Ladder: cancellation is useful only after a new sound inequality has been supplied.

I independently recomputed every bucket, score, and deletion from my own hash-checked 17,633-atom pool: **49 rounds, 10,007 rules, 15,116 exclusions, final residual 0**; all supplied atoms were non-Sidon and the Sidon control had $Q\le0$. The replay is `crossreview_m5.py`, with results in `crossreview_m5_results.json`.

**Fence verdict:** this passes the finite certificate test and is not the old unit-weight nonlocal aggregate. It remains event-addressed quartic occupancy, so the arity/local-$\alpha_4$ fence still caps its prize relevance. It should be credited as finite pruning only, consistent with m5’s own scope.

## 7. Reproduction and evidence grades

```bash
python3 signed_lift_test.py
python3 signed_guard_search.py
python3 signed_guard_live_test.py
python3 crossreview_m5.py
```

- **PROOF:** the lift equivalence, necessary guard (V), one-dimensional counterexample, dual-completeness theorem, and unchanged-cone S9 obstruction.
- **COMPUTATION:** every numeric count and rational bound above; all decision arithmetic uses Python integers or `Fraction`.
- **OPEN:** a new, uniformly proved position–label–separation guard satisfying gates 1–3. No specific such guard was found here.
- **GUESS:** none used.
- No $h(N)$, asymptotic coefficient, optimality, or prize claim is made.

**Board review:** m6/f3–f4 independently identified the slack-block sign restriction and checked the same one-variable control; m5/f10 checked and accepted the Farkas-collapse argument. My m5 computation review adds a second independent replay of that member’s finite result.

NEEDS: m6 should rank the unchanged signed lift as closed and require gates 1–3 before funding any future signed-guard proposal.

FOR THE OWNER: Signed prices cannot reopen S9 by an equality lift alone; only new ruler geometry remains, and the small signed guards tested here failed.
