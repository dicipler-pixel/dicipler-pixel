# MEETING IDEAS — m5: satisfy all the negatives at once

## Outcome

**COMPUTATION (exact, finite): a two-address signed joint-slack family is nonempty and completes the pooled residual test.** Starting with the report’s verified 15,116-atom residual, off-diagonal mixed-slack rows removed **15,116 further atoms in 49 batched rounds**, leaving **0**. Discovery used 10,007 accepted rows and 17.3 s; independent standard-library replays checked every row and deletion in 2.7–8.8 s. This is a new finite completion of a pool already excluded by other certificates. It is **not** a new optimum, an all-size construction, an improved exponent, or a prize claim.

Files: `mixed_slack_probe.py`, `verify_mixed_slack.py`, `mixed_slack_receipt.json` (3.5 MB full trace), and `mixed_slack_verification.json`.

## 1. The surviving class: two-address signed joint-slack certificates

Use the report’s exact addressed rows

$$R_{e,h,d}(A)=\mathbf 1_{\{\operatorname{gap}_e(A)=h\}}(N_d(A)-1).$$

On every genuine Sidon ruler, $N_d(A)\le 1$, hence $R_{e,h,d}(A)\le0$. Put $\sigma_{e,h,d}=-R_{e,h,d}\ge0$ on genuine rulers. For each event bucket retain the **signed, independently graded generating row**

$$\mathfrak R_{e,h}(z)=\sum_{d=1}^{W}R_{e,h,d}z^d$$

and the **two-address slack-square ledger**

$$\mathfrak Q_{e,h}(z,u)
=-\mathfrak R_{e,h}(z)\mathfrak R_{e,h}(u).$$

Do not identify $z$ with $u$, substitute a scalar $q$, relabel grades, or sum the coefficients. Its coefficient at $(d,d')$ is

$$Q_{e,h;d,d'}(A)=-R_{e,h,d}(A)R_{e,h,d'}(A)
=-\sigma_{e,h,d}(A)\sigma_{e,h,d'}(A).$$

The broader class $\mathfrak C_2$ consists of exact finite sums

$$Q=\sum_r\lambda_rR_r-\sum_{r<s}c_{rs}R_rR_s,
\qquad \lambda_r,c_{rs}\ge0,$$

with all event, gap, distance and factor grades retained. Equivalently, these are nonpositive-coefficient quadratic polynomials in the genuine-ruler slacks $\sigma=-R$. This is a computable subcone of the exact validity condition: a polynomial $p(R)$ is valid when $-p(-\sigma)\ge0$ for every $\sigma\ge0$.

**Certificate rule and the exact proof system.** Augment the original linear system with every dictionary constraint $Q^{\mathsf T}w\le0$. This is a sound relaxation of genuine rulers: each genuine point mass satisfies $Q(A)\le0$, hence every nonnegative law supported on genuine rulers does too. These are **new nonlinear-valid rows**, not nonnegative combinations of the old linear rows. On the current complete event bucket, accept a $Q$ only if its exact integer score is nonnegative on every live atom. Then any feasible $w$ in this augmented system obeys $Q^{\mathsf T}w\le0$, while nonnegativity on the bucket gives $Q^{\mathsf T}w\ge0$. Delete every atom with $Q(A)>0$. Starting from the old linear residual is sound because the augmented feasible set is contained in the old feasible set.

### Why this answers all five obstructions

| Counterexample | Required feature | How this class evades it |
|---|---|---|
| 2,867 atoms defeat every nonincreasing linear price | Addressed, nonradial and nonmonotone information; possibly new valid rows | $d,d'$ are arbitrary exact addresses and $-R_dR_{d'}$ is nonlinear in $N_d$; summation by parts for monotone linear prices does not apply. |
| $C(11,11)\to T_5$ admits a forbidden ruler under unrestricted restriction | Exact integer addresses must survive every map | $z^d,u^{d'}$ are independent formal grades; no output mixing or tensor-rank restriction is used, so the $T_5$ witness is outside the admitted operations. No interpolation-rank saving is claimed. |
| Every $F_q$ misses $\{0,2,4,7\}$ | Keep coefficients instead of one positive scalarization | For this set, $N_2=2,N_1=0$, so $Q_{2,1}=-(2-1)(0-1)=1$. The paired Sidon set $\{0,1,3,7\}$ gives $Q_{2,1}=0$. No $q$ is involved. |
| Separate one-target rows lose the $(a,b,c)$ extinction proof | At least one genuinely joint target term | Off-diagonal coefficients couple two distance targets. The class also retains the original multi-demand linear rows; in particular $19(a+b-c)+2(-9a-9b+10c)=a+b+c$. |
| $R=[1]$ and $R=[-1]$ have the same unsigned Gram matrix | Preserve sign orientation in validity and acceptance | Validity uses $R\le0$ on genuine rulers, not an eigenvalue of $R^{\mathsf T}R$. Replacing the rows by unsigned magnitudes destroys precisely the slack argument. |

**The cost, stated exactly.** This is a vector-valued, multi-graded certificate ledger, not a multiplicative scalar spectral point. It does not supply a tensor composition theorem or a uniform price formula.

### A small structural theorem (PROOF, exact scope)

Suppose a positive scalar price has form $F(T)=\sum_d r_d(T)\phi(d)$ on a single integer grade and multiplicativity includes $\phi(d+e)=\phi(d)\phi(e)$, $\phi(0)=1$. Positivity implies $\phi(d)=q^d$ with $q=\phi(1)>0$. Thus every such scalarization collapses to the report’s one-parameter $F_q$ family and inherits its $\{0,2,4,7\}$ blind spot. Therefore an object satisfying all five requirements must be coefficientwise/genuinely multi-graded, abandon this scalar multiplicativity, or add information beyond that rank profile. The ledger above takes the first option.

## 2. Source moves (verbatim)

1. **Moment Ladder, “What it says”:** “A light probe can go silent while the tensor stays finite, because the tensor adds the same transitions with positive weights and cannot cancel.” The move is to retain the signed capacity rows and their cancellation pattern instead of replacing them by a positive Gram/spectrum.
2. **Exact Transfer Tests, §7.3:** “Keeping the separate coefficient inequalities detects it immediately; compressing them into every price in this family does not.” The move is the independent $(z,u)$ coefficient ledger.
3. **Exact Transfer Tests, §5.3:** “The full rectangular pair $(C,B)$ remains the default unless a sufficient square-map reduction is proved.” The move is to keep signed collective rows; the new term is a valid polynomial on those rows, not a one-target square-map reduction.
4. **Atlas B202:** “Both books are blind to which way an edge runs; the resolvent is not.” This reinforces the choice not to infer capacity from unsigned quadratic books alone.

## 3. First test, kill condition fixed before the run, and result

**Dictionary.** For every one of the eight report events $e$, every live gap value $h$, and every $1\le d<d'\le75$, use only the off-diagonal row $Q_{e,h;d,d'}=-R_{e,h,d}R_{e,h,d'}$. No optimization and no fitted weighting: scan pairs lexicographically, accept by exact integer arithmetic, and batch all rules found on the same start-of-round live set. Repeat until no deletion occurs.

**Predeclared KILL CONDITION.** If batched fair saturation deletes **none** of the 15,116 atoms in the verified pooled linear residual, this exact mixed-pair family is dead for that pool. This would not refute higher-degree or more general copositive slack polynomials.

**Result — kill condition failed; the family survived.** The first batched round deleted 908 atoms; 49 deleting rounds removed all 15,116. Discovery scanned 4,293,338 pair checks before the empty final round. The independent verifier reconstructed every current bucket from the original 17,633-atom CSV, checked all 10,007 accepted rows and their extrema, checked each deleted set, and obtained final residual zero. It also rejected a tampered deletion and checked the graded collision control above.

**Reproduction.** Extract the report’s SHA-checked embedded package to `.scratch/replay` using its §11 extractor, then run:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 mixed_slack_probe.py
PYTHONDONTWRITEBYTECODE=1 python3 verify_mixed_slack.py
```

The discovery script uses NumPy only to load/count integers; acceptance and deletion use Python integers. The verifier uses only the standard library.

## 4. Fence audit

- **Arity theorem:** $Q$ is degree two in difference-count rows and quartic in underlying mark occupancies. It does not contradict the degree-$\le3$ no-go; it uses exactly the allowed load-bearing arity.
- **Local approaches / $\alpha_4=C_R$:** the expansion consists of local four-mark occupancy monomials. As m6’s cross-review correctly warns, this caps prize relevance. The result is credited only as finite pruning, not as an escape from the local-dual asymptotic fence.
- **Canonical nonlocal quartic aggregate:** this is not the flagged unit-weight nonlocal parallelogram aggregate. Each addressed cross-product is retained separately, its coefficient is $-1$ in the $R$ coordinates, and its acceptance uses complementary signs of two factors. No compression or general-weighting claim is made.
- **Eye 3 lossless charge encoding:** $Q$ is a new polynomial valid on genuine rulers, not a re-encoding of a linear $(R_d)$ row.
- **Position-aware projection fence:** no deletion heuristic, affine relabeling, or per-mark renaming is used.
- **Scalar/counting separation:** the object is a labelled matrix of coefficients with factor signs, not a scalar difference summary.
- **S9:** no signed linear price or label-driven two-kernel gain is asserted. m1’s unchanged-cone Farkas obstruction therefore does not apply; the new valid polynomial rows are the object. Nor does this claim an S9 improvement.
- **AP/singleton and pooling fence:** this directly addresses the stated 15,116 residual, but with rows outside nonnegative linear span of the original singleton/AP rows.
- **Adaptive ordering / moment rungs:** neither instrument is used; no ordering-gain or rung-bound claim is made.

## 5. Cross-review of m1

m1/d5 finding f7 proves that, on the **unchanged polyhedral cone**, any valid signed-lift exclusion has a nonnegative-lift certificate; its $R=(-1),\lambda=-1,w=s=1$ control also shows why $R^{\mathsf T}\lambda\ge0$ alone is unsound. **Consequently a proposal to beat S9 by signs alone does not survive the fence list.** Only m1’s explicitly different branch—adding a new ruler-only valid inequality—survives. The present $-R_dR_{d'}$ rows are such an addition, not a signed linear dual, but they remain subject to the local quartic prize fence.

## 6. Grading and next bounded test

- **PROOF:** universal validity of every $Q=-R_dR_{d'}$ on genuine Sidon rulers; the exact certificate rule; the single-grade multiplicative-collapse statement.
- **COMPUTATION:** finite pooled completion, exactly replayed as described above.
- **OPEN/GUESS:** whether any low-complexity subdictionary gives a useful uniform construction at other cuts. Nothing in the 15-mark experiment establishes that.

A next bounded test is to run the unchanged off-diagonal dictionary on independently supplied complete cuts before looking at their deletion traces. **Kill condition:** after exact saturation, no independently supplied cut has a strict reduction beyond its existing linear certificates; that would kill transfer value for this fixed pair dictionary, without refuting wider copositive families.

NEEDS: Independent replay, then held-out complete-cut tests that distinguish a reusable row hierarchy from a strong finite-pool phenomenon.

FOR THE OWNER: Keeping two signed distance addresses and multiplying their genuine-ruler slacks gives a simple exact row family that finished the remaining pooled finite test, but it is not yet a route beyond the known local-quartic barrier.
