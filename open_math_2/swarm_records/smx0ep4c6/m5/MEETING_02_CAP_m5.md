# MEETING_02_CAP_m5 — the quantitative bridge from multi-supplier rows to the capacity target

## Outcome

**The required improvement is a change of exponent regime, not another constant or certificate-margin improvement.** If a uniform row family certifies a diameter lower bound $D_{\mathcal F}(k)$, the all-$\varepsilon$ target requires
$$k^2-D_{\mathcal F}(k)=k^{1+o(1)}.$$
Equivalently, for every $\delta>0$ it must certify $\Delta_{\mathcal F}(k)=O_\delta(k^{1+\delta})$. A bound $O(k^{3/2})$, even with a better constant, corresponds only to the $N^{1/4}$ scale. Finite margins have no stated role in this equivalence.

For a genuine full-window multi-supplier capacity inequality of the form
$$tr+\binom r2\le B(A,N),\qquad t\ge1,$$
a budget $B(A,N)=O_\varepsilon(N^{2\varepsilon})$ uniformly over seeds suffices for capacity $O_\varepsilon(N^\varepsilon)$. The old linear row $r\le B$ would need the stronger budget $O_\varepsilon(N^\varepsilon)$. This is the precise benefit of a quadratic supplier count. It does not remove the all-$\varepsilon$ quantifier, and a right-window inequality alone is not a full-window capacity theorem.

The new right-window row proposed by m2 was independently proved and checked exactly. At $w=\lfloor k^{3/2}\rfloor$ on the 12 applicable RULERS_01 seeds, the totals are
$$\text{exact capacity }2,\qquad \text{old $H$ bound }28,\qquad
\text{tip-quadratic bound }16,\qquad \text{best joint-$C$ bound }12.$$
The best joint bound strictly improves the old bound on 8 of 12 seeds. This is finite slack reduction, not an asymptotic exponent result.

No $h(N)$, prize, priority, or asymptotic optimality claim is made.

## 1. Exact scale bookkeeping (PROOF)

Let $G(k)$ be the least diameter of a $k$-mark Sidon ruler, and suppose a valid uniform family $\mathcal F$ certifies $G(k)\ge D_{\mathcal F}(k)$ for every sufficiently large $k$. Put
$$\Delta_{\mathcal F}(k)=k^2-D_{\mathcal F}(k).$$
If $\Delta_{\mathcal F}(k)\le C_\delta k^{1+\delta}$, then every $k$-mark ruler in $W_N=\{0,\ldots,N-1\}$ satisfies
$$k^2\le N-1+C_\delta k^{1+\delta}.$$
Inverting this inequality, using the classical $h(N)=O(\sqrt N)$ to control the secondary term, gives
$$h(N)\le\sqrt N+O_\delta(N^{\delta/2}).$$
Thus $\delta=2\varepsilon$ gives the $O_\varepsilon(N^\varepsilon)$ form. The published $N^{1/4}$ scale corresponds to $\delta=1/2$, namely an $O(k^{3/2})$ diameter deficit. Giving $\delta$ every positive value is exactly $\Delta_{\mathcal F}(k)=k^{1+o(1)}$.

Consequently, a testable row-family conjecture is:

> **ROW-DEFICIT.** For every $\delta>0$ there are $C_\delta,k_\delta$ such that, for every $k\ge k_\delta$, the uniform rows exclude every $k$-mark configuration of diameter below $k^2-C_\delta k^{1+\delta}$ (with the family's proved smaller-$D$ coverage or monotonicity).

“Exclude” may mean an infeasible pseudodistribution relaxation, provided its rows are valid on every true ruler. A certificate at one excluded $D$, without smaller-$D$ coverage, is not the whole statement. This distinction matters for PSM, whose feasibility monotonicity is not assumed.

There is also a direct capacity version. The extension candidates of a seed $A$ and their forbidden subsets of size at most four form a hypergraph $\mathcal H_A$, and
$$\operatorname{cap}(A,W_N)=\alpha(\mathcal H_A).$$
If a row family supplies an upper relaxation $\widehat\alpha_{\mathcal F}\ge\alpha$, the required statement is:

> **ROW-CAP($\varepsilon$).** There are $C_\varepsilon,N_\varepsilon$ such that for every $N\ge N_\varepsilon$ and **every** $A\in R_{\lfloor\sqrt N\rfloor}(N)$,
> $$\widehat\alpha_{\mathcal F}(A,W_N)\le C_\varepsilon N^\varepsilon.$$

Pointwise validity on Sidon atoms is a prerequisite, not evidence for ROW-CAP. Likewise, minimizing a global pseudoruler diameter and bounding a seed-conditional extension independence number are related but distinct computational tasks.

## 2. What the quadratic supplier count buys (PROOF + exact test)

Let $A$ be Sidon, $D=\max A$, and let $B\subset(D,D+w]$ be any right extension of size $r$ for which $A\cup B$ is Sidon. Choose $C\subseteq A$ containing $D$, and put $t=|C|$, $g=D-\min C$. Charge the distances
$$\{x-a:x\in B,\ a\in C\}\ \cup\ \{y-x:x,y\in B,\ x<y\}.$$
Their number is $tr+\binom r2$. They are positive and distinct, avoid all distances inside $A$, and lie in $[1,w+g]$. Therefore, with $H^+(A,z)$ denoting missing positive distances in the inclusive range $1\le d\le z$,
$$\boxed{tr+\binom r2\le H^+(A,w+g).}\tag{Q}$$
For $C=\{D\}$ this becomes
$$r+\binom r2=\frac{r(r+1)}2\le H^+(A,w),$$
which is never weaker than the old $r\le H^+(A,w)$ and is strictly stronger for every integer budget at least two. The script computes the largest integer $r$ satisfying (Q); no floating square root enters a decision.

The asymptotic budget comparison is immediate. If a **full-window** analogue of (Q) has $B(A,N)\le C_\varepsilon N^{2\varepsilon}$ uniformly, then $tr+\binom r2\le C_\varepsilon N^{2\varepsilon}$ and $t\ge1$ imply $r=O_\varepsilon(N^\varepsilon)$. A linear bound $r\le B$ instead requires $B=O_\varepsilon(N^\varepsilon)$. More suppliers therefore relax the required hole-budget exponent by a factor of two, but the desired statement still has to hold for every $\varepsilon>0$.

This also gives a scale warning. At the presently measured $H=o(k^{3/2})=o(N^{3/4})$, even a hypothetical full-window quadratic conversion would give only $r=o(N^{3/8})$; linear charging would give only $o(N^{3/4})$. Neither is the all-$\varepsilon$ target. The budget's scale, not merely the number of suppliers, must improve. Moreover, (Q) concerns only additions to the right of $\max A$; left and interior additions require a covering or composition argument before the Lean-certified full-capacity equivalence can be invoked.

### RULERS_01 measurements

At the natural width $w=\lfloor k^{3/2}\rfloor$ (integer `isqrt(k**3)`), exact right capacity and the three upper bounds are:

| seed | $k$ | $w$ | exact cap | old $H^+$ | tip quadratic | best over all $C$ |
|---|---:|---:|---:|---:|---:|---:|
| golomb k5 | 5 | 11 | 0 | 1 | 1 | 1 |
| golomb k6 | 6 | 14 | 1 | 1 | 1 | 1 |
| golomb k7 | 7 | 18 | 0 | 3 | 2 | 1 |
| golomb k8 | 8 | 22 | 0 | 2 | 1 | 1 |
| golomb k9 | 9 | 27 | 0 | 2 | 1 | 1 |
| golomb k10 | 10 | 31 | 0 | 0 | 0 | 0 |
| golomb k11 | 11 | 36 | 0 | 4 | 2 | 1 |
| Singer q7 | 8 | 22 | 1 | 1 | 1 | 1 |
| Bose q7 | 7 | 18 | 0 | 2 | 1 | 1 |
| Ruzsa p7 | 6 | 14 | 0 | 4 | 2 | 1 |
| Bose q11 | 11 | 36 | 0 | 3 | 2 | 1 |
| Ruzsa p11 | 10 | 31 | 0 | 5 | 2 | 2 |
| **total** | | | **2** | **28** | **16** | **12** |

For each seed, all $2^{k-1}$ choices of $C$ containing $D$ were checked. The direct charged-distance list for a maximum extension was verified to be distinct, new, and in the required range. Exact capacities were enumerated again at $w=k$ and $w=2k$: 36 windows total. An independent oracle using unordered sums with doubles included reproduced every capacity, maximum extension, and inequality. The best joint bound strictly improves the old bound on 8 natural-width seeds. Total old-bound slack $28-2=26$ falls to $12-2=10$; this arithmetic describes this panel only.

## 3. Check against the certified $k=5,\ldots,11$ cells

The exact relaxation thresholds already verified in the ledger are:

| family | exact certified $D_{\mathcal F}(k)$ in this range | outside that range |
|---|---|---|
| PSM ordinary + pair-slot | $D=11,17,25,34,44$ at $k=5,\ldots,9$ | no exact $k=10,11$ threshold asserted |
| Rule R | $D=17,25,34,44,55$ at $k=6,\ldots,10$ | $k=11$ not closed by Rule R |
| M4 composition | $D=34,44,55,72$ at $k=8,\ldots,11$ | earlier $k$ not needed for this audit |

These use the existing exact certificates and upper Sidon witnesses. This direction reread their summaries; it did **not** rerun the large exhaustive certificate scans.

For the true optima $G(k)$ represented by those overlapping thresholds, the required scale diagnostic is:

| $k$ | $G(k)$ | $\Delta=k^2-G(k)$ | $\Delta/k$ | $(\Delta/k^{3/2})^2=\Delta^2/k^3$ |
|---:|---:|---:|---:|---:|
| 5 | 11 | 14 | 14/5 | 196/125 |
| 6 | 17 | 19 | 19/6 | 361/216 |
| 7 | 25 | 24 | 24/7 | 576/343 |
| 8 | 34 | 30 | 15/4 | 225/128 |
| 9 | 44 | 37 | 37/9 | 1369/729 |
| 10 | 55 | 45 | 9/2 | 81/40 |
| 11 | 72 | 49 | 49/11 | 2401/1331 |

ROW-DEFICIT would force $\Delta^2/k^3=k^{-1+o(1)}\to0$. These seven values do not certify or refute that limit; no fit or trend claim is justified. In particular, decreasing PSM margins through $k=9$, increasing M4 margins, and the Rule-R upward break are not measurements of $\Delta_{\mathcal F}$ and cannot settle ROW-DEFICIT.

### Exact capacity consequences at the same cells

At $N=G(k)$, no $k$-mark ruler fits in $W_N$, while the optimal $(k-1)$-mark predecessor does. Hence $h(N)=k-1$. For $s_N=\lfloor\sqrt N\rfloor$, the certified capacity identity gives
$$\max_{A\in R_{s_N}(N)}\operatorname{cap}(A,W_N)=k-1-s_N.$$
The predictions and exact RULERS-derived tests are:

| $k$ | $N=G(k)$ | $s_N$ | $h(N)$ | max cap | predecessor subsets checked |
|---:|---:|---:|---:|---:|---:|
| 5 | 11 | 3 | 4 | 1 | 4 |
| 6 | 17 | 4 | 5 | 1 | 5 |
| 7 | 25 | 5 | 6 | 1 | 6 |
| 8 | 34 | 5 | 7 | 2 | 21 |
| 9 | 44 | 6 | 8 | 2 | 28 |
| 10 | 55 | 7 | 9 | 2 | 36 |
| 11 | 72 | 8 | 10 | 2 | 45 |

For every one of the **145** predecessor subsets, the omitted marks witness the stated capacity and a complete DFS excluded one additional mark. The independent sum oracle reproduced all 145 results. The maximum over **all** seeds comes from the capacity identity; the 145-seed computation is its requested RULERS test, not an enumeration of every seed in those windows.

## 4. Atomic validity checks and limits

Before using the existing families in the comparison, every M4 row type was checked pointwise on the 12 RULERS_01 Sidon atoms with $5\le k\le11$: 493 ordinary rows, 353,552 conditioned rows in both orientations, 12,906 pair rows, and both quartic rows on all 12 atoms. Ordinary, conditioned, and pair features were nonpositive; $C_{\rm tail}$ and interior $\widehat P$ were zero. No new mixture row is proposed here.

The decisive missing object is therefore not another small-cell margin. It is one of the following:

1. a seed-uniform proof of ROW-CAP($\varepsilon$) for every $\varepsilon>0$; or
2. a uniform diameter family satisfying ROW-DEFICIT, including coverage of all smaller diameters; or
3. a full-window composition of inequalities such as (Q), with the stated $O_\varepsilon(N^{2\varepsilon})$ budget for every $\varepsilon>0$.

A fixed collection of windows or joint length slots at one algebraic scale can improve slack or constants without meeting any of these three requirements.

## Reproduction and artifacts

Run from `.ultramath/smx0ep4c6/m5/`:

```bash
python3 bridge_audit.py > bridge_audit.out
python3 independent_oracle.py > independent_oracle.out
sha256sum -c SHA256SUMS
```

- `bridge_audit.py`: exact row, capacity, quadratic-supplier, source-summary, and scale-table computations.
- `bridge_audit.json`: all 36 window records, maximizing extensions and optimizing $C$ data, all 145 capacity checks, and exact Fraction strings.
- `bridge_audit.out`: final `ALL_EXACT_BRIDGE_AUDITS_PASS` and summary totals.
- `independent_oracle.py/.out`: independent unordered-sum oracle; final `ALL_INDEPENDENT_SUM_ORACLE_CHECKS_PASS`.
- `SHA256SUMS`: hashes of the scripts, raw JSON, and outputs.

Inputs read but not modified: `results/meeting01/RULERS_01.txt`, `.ultramath/smwzuxrns/m4/verification_summary.json`, `.ultramath/smwzzz6qe/m3/composition_results.csv`, and the verified capacity identity in `.ultramath/smwzekmh7/m6/uniform_step.md`. The quadratic right-window counting row is credited to current m2's board lemma; its proof and every computation here were independently checked before use.
