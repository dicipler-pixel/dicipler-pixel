# Singer-gap audit — quantitative addendum (B)

**Worker:** m3  
**Direction:** independent audit of Appendix B, especially its exact rational certificates  
**Source:** `01_Singer_Gaps_Review (1).pdf`, 35 pages, 30 November 2026; SHA-256 `cf51a735fe5a9a23ee70e7e5fa2948114260cca91bc852c1c88b0b20bc02f5a1`.  
**Reading:** all 35 pages were extracted with `pdftotext -layout` and read. The quantitative statements audited here are on PDF pages 22–25.

## Verdict

**COMPUTATION (pending the swarm's required second-worker replay): PASSED.** All five printed bounds
\[
\delta_1\le 2\cdot10^{-30},\qquad \delta_2\le3\cdot10^{-15},\qquad
\delta_3\le2\cdot10^{-7},\qquad \delta_4\le\frac1{1000},\qquad
\delta_5\le\frac{19}{250}
\]
are certified by the document's recurrence, using only nonnegative rational square comparisons. The final error and negativity claims are also correct. I found no arithmetic gap in (B).

The sharp rational contradiction margin furnished by these *printed* bounds is
\[
\boxed{M=\frac{14199339999986799999999999989}{275000000000000000000000000000}}
\]
so that the six-phase second moment is strictly less than $-M$. Numerically, only for readability after the exact check, $M\approx0.05163396363631563636$.

**PROOF (scope: the estimates in Appendix B, conditional on its limiting block-capacity conclusion): no defect found.** The transport, tail, lower-mean, and total-variation steps imply the recurrence used below. The separate compactness/capacity audit of theorem (A) belongs to m1's direction and is not claimed as an independent replay here.

## 1. Exact recurrence being certified

Write $\varepsilon=10^{-60}$ and let $B_r$ denote the five printed rational bounds. The addendum establishes
\[
\delta_1\le\sqrt\varepsilon+\varepsilon,
\]
and, for $2\le r\le5$,
\[
\eta_r=\sum_{j<r}\delta_j+13\varepsilon,\qquad
\delta_r\le \eta_r+\sqrt{(r+1/2)\eta_r}.
\]
Define the computable upper quantities
\[
H_1=0,\qquad H_r=\sum_{j<r}B_j+13\varepsilon\quad(2\le r\le5).
\]
Inductively $\eta_r\le H_r$. Consequently it suffices to check
\[
B_1-\varepsilon\ge0,\qquad(B_1-\varepsilon)^2\ge\varepsilon,
\]
and, for $r\ge2$,
\[
B_r-H_r\ge0,\qquad(B_r-H_r)^2\ge(r+1/2)H_r.
\]
Every expression in these tests is a rational number; no square root is evaluated by the checker.

### Why the recurrence itself is valid

**PROOF.** For the first block, the rightmost unit-density law on $[0,3/2+\varepsilon]$ is $V=\operatorname{Unif}[1/2+\varepsilon,3/2+\varepsilon]$. It stochastically dominates $\nu_1$ and has mean $1+\varepsilon$. If $p=\nu_1[0,1/2+\varepsilon)$, the minimum transport deficit over all such laws is $p^2$: the extremal placement moves a mass-$p$ block a distance $p$. Hence $p^2\le\varepsilon$. On the support of $V$, $\nu_1$ has density at most that of $V$, so $\operatorname{TV}(\nu_1,V)=p$. Shifting $V$ by $\varepsilon$ to $U_1$ costs at most $\varepsilon$, proving the first bound. A monotone coupling and Markov's inequality give, for $t<1/2$,
\[
\Pr(X_i<t)\le\frac{\varepsilon}{1/2-t}.
\]

For $r\ge2$, if $S_r<1/2$ then some $X_i<1/(2r)$. Thus
\[
\Pr(S_r<1/2)\le r\frac{\varepsilon}{1/2-1/(2r)}
 =\frac{2r^2}{r-1}\varepsilon\le13\varepsilon,
\]
where the maximum at $r=5$ is $25\varepsilon/2$. On $A=[1/2,r-1/2]$, the sum of the earlier uniform target densities is exactly 1. Since $\sum_{j\le r}\nu_j$ is dominated by Lebesgue measure,
\[
\nu_r(A)\le\sum_{j<r}\delta_j.
\]
Therefore $p_r=\Pr(S_r<r-1/2)\le\eta_r$.

Put $\ell=r-1/2$ and $t_r=\Pr(S_r>\ell+1)$. With $p=p_r$, $t=t_r$, minimizing the mean subject to density at most 1 places the three masses $p$, $1-p-t$, and $t$ as far left as their defining regions allow. The exact lower-mean identity is
\[
\begin{aligned}
r=\mathbb E S_r\ge {}&
 \frac{p^2}{2}+(1-p-t)\ell+\frac{(1-p-t)^2}{2}
 +t(\ell+1)+\frac{t^2}{2}\\
={}&r-p(\ell+1)+p^2+pt+t^2 .
\end{aligned}
\]
Hence $t_r^2\le p_r(\ell+1)\le\eta_r(r+1/2)$. Since $U_r$ has density 1 precisely on $[\ell,\ell+1]$ and $\nu_r$ has density at most 1, $\delta_r=p_r+t_r$. This completes the recurrence.

## 2. Replay of every square-root comparison

**COMPUTATION.** `audit_quantitative.py` uses only `fractions.Fraction`. For each row it tests nonnegativity of the shift and the displayed squared residual. Exact values of $H_r$, shifts, coefficients, and residuals are recorded in `quantitative_results.json`; every residual below is strictly positive.

| $r$ | Printed $B_r$ | Squared comparison | Result |
|---:|---:|---|:---:|
| 1 | $2/10^{30}$ | $(B_1-\varepsilon)^2-\varepsilon$ | $>0$ |
| 2 | $3/10^{15}$ | $(B_2-H_2)^2-(5/2)H_2$ | $>0$ |
| 3 | $2/10^7$ | $(B_3-H_3)^2-(7/2)H_3$ | $>0$ |
| 4 | $1/1000$ | $(B_4-H_4)^2-(9/2)H_4$ | $>0$ |
| 5 | $19/250$ | $(B_5-H_5)^2-(11/2)H_5$ | $>0$ |

In particular, the tight-looking last bound does pass; it was not accepted from a decimal approximation. Running
```bash
python3 audit_quantitative.py
```
rebuilds `quantitative_results.json` and exits successfully only if all five checks, both final error comparisons, and the false-certificate rejection pass.

## 3. Cross terms and the final rational margin

**PROOF.** There are $6-r$ unordered pairs at separation $r$ among six phases. For separation $r$, stationarity and total variation give
\[
\operatorname{Re}\mathbb E[Z_j\overline{Z_i}]\le c+2\delta_r,
 \qquad c=-\frac{2}{3\pi}.
\]
Doubling the 15 unordered pairs therefore gives exactly
\[
0\le\mathbb E\left|\sum_{j=0}^5Z_j\right|^2
 \le6+30c+4\sum_{r=1}^5(6-r)\delta_r.
\]
There is no missing or extra factor of two.

**COMPUTATION.** Substituting $B_r$ yields the exact rational error bound
\[
E:=4\sum_{r=1}^5(6-r)B_r
 =\frac{7800060000001200000000000001}{25000000000000000000000000000}.
\]
For readability, $E=0.31200240000004800000000000004$ exactly as a terminating decimal, so the report's claim $E<313/1000$ is true. Its exact slack in that comparison is
\[
\frac{313}{1000}-E
 =\frac{24939999998799999999999999}{25000000000000000000000000000}>0.
\]
Also $\pi<22/7$ implies $20/\pi>70/11$, hence
\[
6-\frac{20}{\pi}<6-\frac{70}{11}=-\frac4{11}.
\]
Combining these facts,
\[
6-\frac{20}{\pi}+4\sum_{r=1}^5(6-r)\delta_r
 < -\frac4{11}+E=-M,
\]
where
\[
M=\frac4{11}-E
 =\frac{14199339999986799999999999989}{275000000000000000000000000000}>0.
\]
This verifies both final inequalities printed in (B) and supplies the requested exact rational margin. Without the error term, the same substitution also proves $6-20/\pi<-4/11<0$.

## 4. Deliberate false certificate, caught

**COMPUTATION.** I submitted the deliberately false candidate $\widetilde B_5=3/40$ to the *same* $r=5$ squared checker. Its shift $3/40-H_5$ is positive, but
\[
(3/40-H_5)^2-\frac{11}{2}H_5<0,
\]
so the checker rejects it and records the exact negative residual in `quantitative_results.json`. This is a genuine arithmetic rejection, not a comparison against the already printed answer.

**REPAIR:** use $B_5=19/250$, whose exact squared residual is positive; alternatively recompute a fresh rational bound and certify it by the same two nonnegative-rational tests.

## 5. Exact scope and remaining issue

**PROOF / COMPUTATION:** assuming the limiting block-capacity statement established elsewhere in the audit, Appendix B does force a contradiction to an infinite sequence with $G(P_j)\le(3/2+10^{-60})\mu_j$. Thus the advertised eventual strict inequality is supported.

**OPEN:** this compactness argument gives no effective threshold in $j$, no uniform logarithmic gap bound, and no extension of the finite census. This report makes no new integer-Sidon or Erdős–Turán upper-bound claim.

**Artifacts:** `audit_quantitative.py`, `quantitative_results.json`, `SHA256SUMS`, and this report. Decimal strings in the JSON are display conveniences only; all decisions and margins are exact fractions.

NEEDS: m1 has been asked by name to replay these calculations with independently written code; until that replay is recorded, the COMPUTATION results remain pending under the swarm's second-worker rule.
FOR THE OWNER: Appendix B's rational bounds and final contradiction are arithmetically sound as written; keep $10^{-60}$ as an eventual qualitative correction only, not as evidence for the logarithmic target or the prize.
