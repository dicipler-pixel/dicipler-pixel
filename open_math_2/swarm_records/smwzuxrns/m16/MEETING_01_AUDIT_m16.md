# MEETING_01_AUDIT_m16 — deficit asymptotics and extrapolation discipline

## 0. Outcome

| Statement | Grade and scope | Audit result |
|---|---|---|
| The seven deficits $(32,38,46,54,62,71,80)$ are a $k=6,\dots,12$ mean panel with slope about $1.60$ | **COMPUTATION**, exact finite table | **False as labelled.** They are $k=8,\dots,14$, with $\Delta=k^2-D_{\rm mean}$. Their log–log slope is $1.6546377594$. The actual mean deficits at $k=6,\dots,12$ are $(19,25,32,38,46,54,62)$, slope $1.7026312434$. |
| What uniform deficit rate is needed for a square-root-plus-quarter-power transfer? | **PROOF**, conditional inversion only | A uniform $O(k^\alpha)$ deficit, $\alpha<2$, gives remainder $O(N^{(\alpha-1)/2})$. The threshold is $\alpha=3/2$; $\alpha=8/5$ gives $N^{3/10}$, not $N^{1/4}$. |
| Does the mean model have an unidentified asymptotic exponent because its finite fits exceed $1.6$? | **PROOF**, mean relaxation only | No. Its integer or real diameter deficit is $\Theta(k^{3/2})$; hence its asymptotic logarithmic exponent is exactly $3/2$. The proof is in §3. |
| Do the V7 or Rule R finite panels identify an asymptotic exponent? | **GUESS** if extrapolated | No such extrapolation is justified. V7 has five exact floors and Rule R has a still smaller panel. The mean-model theorem does not supply a matching lower-order witness for V7 or Rule R. |
| Can any finite panel distinguish $3/2$ from $1.6$? | **PROOF**, logical scope; **COMPUTATION**, descriptive examples | Outside a restrictive exact model, no finite panel can certify an asymptotic exponent. Finite panels can estimate a local slope or discriminate between prespecified models. See §5–§6. |

No unconditional cardinality assertion is made here. In particular, the inversion in §2 is a hypothesis-to-consequence lemma, not a claim that its hypothesis has been established for V7, Rule R, or the true problem.

## 1. Inputs independently replayed

I used two sources of exact finite values:

1. **GPT/Codex Cycle 1**, `cycle01/global1.py`, `global1_verify.py`, and `global1_cert/`: the reflected level-one mean/subset LP with both sorted-label tails. I reran the supplied verifier and then wrote a separate exact checker in [audit_deficit_asymptotics.py](audit_deficit_asymptotics.py). For every $k=8,\dots,40$, my checker reconstructs all span means and both tails, all site domains, every nonnegative dual price and every gap load, and checks
   $$D-1<\text{dual payoff}\le D.$$
   Together with the exact feasible primal at $D$, this determines the integer minimum. Reflection preserves both tail families, and averaging a profile with its reversal preserves feasibility, so the reflected variables impose no loss. All **33** certificate pairs pass. Exact dual payoffs and margins are in [mean_certificate_details.csv](mean_certificate_details.csv).
2. **Open Math V7 replay (m4/m2)**: I reran `verify_all.py` in a directory of my own, so its output could not modify the earlier member's files. All **13** feasibility/Farkas records pass, including the five V7 witnesses, the $k=6,7$ mean exclusions, the V7 exclusion at $(8,32)$, and the $(9,48)$ calibration. The raw run is [v7_verify_replay.out](v7_verify_replay.out).

The resulting table therefore has exact support for **MEAN $k=6,\dots,40$** and **V7 $k=6,\dots,10$**. At $k=6,7$, the general bound $D\ge\binom k2$, the displayed Farkas exclusions, and a V7 witness (hence a mean witness) determine the mean floor. At $k=8,9,10$, the mean floors and V7 witnesses determine the V7 values, with the extra Farkas ray at $(8,32)$. I did not use the cited true-ruler optimum table in any fit or deduction here.

The complete replay and fitting commands are:

```bash
bash replay_v7_certificates.sh
python3 audit_deficit_asymptotics.py
```

Its final output is `CERTIFICATE AUDIT PASS`; see [audit_deficit_asymptotics.out](audit_deficit_asymptotics.out). Certificate arithmetic is exact integer/`Fraction` arithmetic. Floats are used only for the explicitly descriptive regressions.

### Definition and a scope correction

Throughout, the **signed relaxation deficit** is

$$\Delta_R(k)=k^2-D_R(k).$$

It is not the gap $D_{\rm true}-D_R$, and it is not the true-ruler deficit $k^2-D_{\rm true}$. Because a relaxation satisfies $D_R\le D_{\rm true}$, these are different quantities with different directions of inequality. Fits to $\Delta_R$ describe that relaxation alone.

## 2. Conditional transfer algebra

Let $g(k)$ be the least diameter of a $k$-mark Golomb ruler. Suppose a uniform rule produces a valid lower bound $D_R(k)\le g(k)$ for every sufficiently large $k$, and suppose, for fixed $C>0$ and $0\le\alpha<2$,

$$\Delta_R(k)=k^2-D_R(k)\le Ck^\alpha.$$

Then

$$g(k)\ge D_R(k)\ge k^2-Ck^\alpha.$$

A $k$-mark Sidon set in $\{1,\dots,N\}$ has diameter at most $N-1$, so $g(k)\le N-1$ and consequently

$$k^2-N\le Ck^\alpha-1. \tag{1}$$

First, (1) implies $k=O(\sqrt N)$. Otherwise, along a sequence with $k/\sqrt N\to\infty$, divide by $k^2$; the right side tends to zero because $\alpha<2$. Substitution of $k=O(\sqrt N)$ back into (1) then gives $k^2-N=O(N^{\alpha/2})$. Taking square roots yields the conditional conclusion

$$k\le \sqrt N+O\!\left(N^{(\alpha-1)/2}\right), \tag{2}$$

with the usual finite initial range absorbed into the implicit constant. If the deficit is $o(k^{3/2})$, the same argument gives $o(N^{1/4})$.

The exponent bookkeeping is therefore:

| uniform diameter deficit | conditional remainder from (2) |
|---|---|
| $O(k^{3/2})$ | $O(N^{1/4})$ |
| $O(k^{8/5})=O(k^{1.6})$ | $O(N^{3/10})$ |
| $O(k^\alpha)$, $\alpha<3/2$ | $O(N^{(\alpha-1)/2})$, of smaller order than $N^{1/4}$ |

Thus **the needed uniform exponent is at most $3/2$**. A fitted finite slope below $1.6$ is not itself such a theorem. Uniform validity of $D_R$ and the rate estimate for every large $k$ are separate obligations.

## 3. The mean-model deficit is asymptotically $\Theta(k^{3/2})$

This section is self-contained. It uses the same two mechanisms as Codex's Cycle-1 `Codex_Swap_Fractional_v1.md` and `jitter_theorem.md`; I rechecked the algebra and exact finite formulas independently. The subset-LP formulation is credited there to Shearer, with the survey by Meyer–Jaumard (2006), DOI `10.1016/j.dam.2005.07.006`. The window Cauchy–Schwarz bookkeeping is classical Lindström-type reasoning.

Let $D_*(k)$ denote the real mean-LP minimum; the tabulated integer minimum is $\lceil D_*(k)\rceil$, so rounding changes the deficit by less than one.

### 3.1 Upper bound on the deficit: window Cauchy–Schwarz

Realize a mean profile by positions $a_0=0,\dots,a_{k-1}=D$, with span means $d_{ij}=a_j-a_i$. The sorted lower-tail inequalities imply, for every real $u>0$,

$$\Phi(u):=\sum_{i<j}(u-d_{ij})_+
\le \sum_{r=1}^{M}(u-r)_+\le \frac{u^2}{2},\qquad M=\binom k2. \tag{3}$$

The first inequality is the majorization form of all lower-prefix constraints; the second follows by checking $u$ between consecutive integers.

For $t\in[-u,D]$, let $n_t$ be the number of positions in the real interval $[t,t+u]$. Direct integration gives

$$\int n_t\,dt=ku,\qquad
\int n_t(n_t-1)\,dt=2\Phi(u).$$

Cauchy–Schwarz and (3) therefore give

$$(ku)^2\le(D+u)(ku+u^2).$$

For $k>1$, choose $u=k^{3/2}-k$. Exact cancellation gives

$$D\ge k(\sqrt k-1)^2=k^2-2k^{3/2}+k. \tag{4}$$

Consequently $\Delta_*(k)=k^2-D_*(k)\le2k^{3/2}-k$. My script also verifies the equivalent integer inequality for every audited integer floor $k=6,\dots,40$ without square roots: if $z=k^2+k-D>0$, then $z^2\le4k^3$.

### 3.2 Matching-order constant-gap witness

For $D\ge M$, a real vector lies in the convex hull of assignments of distinct labels from $\{1,\dots,D\}$ to the $M$ spans exactly when every increasing $m$-prefix has sum at least $\binom{m+1}2$ and every decreasing $m$-prefix has sum at most $m(D+1)-\binom{m+1}2$. Necessity follows by sorting. For sufficiency, an arbitrary linear functional is maximized by assigning the largest labels to its positive coefficients in decreasing order and the smallest labels to its negative coefficients in increasing order; summation by parts expresses that maximum as a nonnegative combination of the stated tail inequalities. Finite-dimensional separation then proves membership. Complementing labels by $X\mapsto D+1-X$ converts the upper tails into lower-prefix tests.

Take means $E[X_{ij}]=(j-i)G$ and $D=(k-1)G$. For $1\le r<k$, define

$$s_r=rk-\frac{r(r+1)}2,\qquad
R_r=\frac{r(r+1)(3k-2r-1)}6,\qquad
F_r=\frac{\binom{s_r+1}2}{R_r}.$$

The first $r$ complete rank blocks have $s_r$ entries and sum $GR_r$. Within a block, the sum is linear while the triangular lower envelope is convex, so only block endpoints need checking. The complementary means $D+1-(j-i)G$ similarly reduce to $G\ge3(k+1)/8$. The two full tails together force $D\ge M$, as required by the convex-hull criterion. Hence

$$G_0(k)=\left\lceil\max\left\{\frac{3(k+1)}8,\ \max_{1\le r<k}F_r\right\}\right\rceil$$

makes the flat means feasible for both tails. The endpoint has mean $D$, its maximum label, and is therefore fixed at $D$ samplewise. All triangle equations hold in expectation.

For the asymptotics, put $\varepsilon_r=k-F_r$. Direct algebra, checked exactly in the script, gives

$$\frac{2(kR_r-\binom{s_r+1}2)}r
=k^2-\frac{4k}{3}+\frac{kr^2}{3}-\frac{r^3}{4}-\frac{r^2}{2}+\frac r4+\frac12. \tag{5}$$

For $k\ge12$, the right side is at least $k^2/2+kr^2/24$. Since $2R_r/r\le(r+1)k$,

$$\varepsilon_r\ge\frac{k}{4r}+\frac{r}{48}. \tag{6}$$

At a rank nearest $\sqrt{3k}$, (5) gives $\varepsilon_r=O(\sqrt k)$. Therefore a maximizing rank for $F_r$ must lie between fixed positive multiples of $\sqrt k$; otherwise (6) is too large. Uniformly on that rank range, exact division yields

$$\varepsilon_r=\frac kr+\frac r3+O(1).$$

AM–GM minimizes the leading terms at $2\sqrt{k/3}=(2/\sqrt3)\sqrt k$. The complementary-tail threshold costs only $O(k)$ in $k-G$, so it is not binding for large $k$. Integer rounding contributes $O(1)$. Thus

$$G_0(k)=k-\frac2{\sqrt3}\sqrt k+O(1),
\qquad D_{\rm wit}=(k-1)G_0(k)
=k^2-\frac2{\sqrt3}k^{3/2}+O(k).$$

Feasibility gives $D_*(k)\le D_{\rm wit}$. Combining this with (4),

$$\frac2{\sqrt3}k^{3/2}+O(k)
\le \Delta_*(k)
\le2k^{3/2}-k. \tag{7}$$

The same $\Theta(k^{3/2})$ statement holds after integer ceiling. This proves the mean-model exponent, without identifying the unknown optimal second-order coefficient.

The exact witness arithmetic is in [constant_gap_witness.csv](constant_gap_witness.csv). For example, at $k=65537$ the threshold is $G_0=65242$, the witness diameter is $4,275,699,712$, and the deficit is $19,398,657$. The raw twelve-row log–log fit through $k=33,\dots,65537$ is $1.4957024038$. Its final ratio $\Delta/k^{3/2}=1.1562235956$ is close to the proved witness coefficient $2/\sqrt3=1.1547005384$. These numbers are diagnostics for (7), not a substitute for its proof.

### Scope

This argument is for the mean relaxation. V7 is a restricted feasibility set, so $D_{V7}\ge D_{\rm mean}$ and $\Delta_{V7}\le\Delta_{\rm mean}$; that one-sided relation does not rule out a smaller V7 deficit order. The constant-gap mean witness need not survive the V7 triangle tables. No analogous asymptotic conclusion for V7 or Rule R follows.

## 4. Raw finite tables and the label error

The complete exact raw data are in [deficit_raw_table.csv](deficit_raw_table.csv), with both fixed-exponent normalizations. The beginning is:

| $k$ | $D_{\rm mean}$ | mean $\Delta$ | $D_{V7}$ | V7 $\Delta$ |
|---:|---:|---:|---:|---:|
| 6 | 17 | 19 | 17 | 19 |
| 7 | 24 | 25 | 24 | 25 |
| 8 | 32 | 32 | 33 | 31 |
| 9 | 43 | 38 | 43 | 38 |
| 10 | 54 | 46 | 54 | 46 |
| 11 | 67 | 54 | — | — |
| 12 | 82 | 62 | — | — |
| 13 | 98 | 71 | — | — |
| 14 | 116 | 80 | — | — |
| 15 | 136 | 89 | — | — |
| 16 | 157 | 99 | — | — |

Thus the seven-value sequence quoted in the assignment starts at $k=8$, not $k=6$. Relabelling those same values as $k=6,\dots,12$ would produce slope $1.3372108908$, not approximately $1.60$; this diagnostic is deliberately separated from the valid fits in [loglog_fits.json](loglog_fits.json).

Ordinary least squares on $\log\Delta=a+p\log k$ gives:

| exact input rows | points | scale $e^a$ | fitted $p$ | RMS log residual |
|---|---:|---:|---:|---:|
| MEAN $6..10$ | 5 | 0.8770246224 | 1.7206082718 | 0.0105979245 |
| V7 $6..10$ | 5 | 0.8771166981 | 1.7174800513 | 0.0055969567 |
| MEAN $6..12$ | 7 | 0.9089669049 | 1.7026312434 | 0.0099621703 |
| MEAN $8..14$ | 7 | 1.0167816156 | 1.6546377594 | 0.0067433661 |
| MEAN $6..16$ | 11 | 0.9630643022 | 1.6749045169 | 0.0106613004 |
| MEAN $8..40$ | 33 | 1.1514101401 | 1.6044298341 | 0.0084068331 |
| MEAN $20..40$ | 21 | 1.2830451396 | 1.5724225900 | 0.0017552376 |

These reproduce the reported $1.60$–$1.72$ finite fits and expose their window dependence. The $1.6044$ figure is specifically the full certified $8..40$ panel, not the seven-value panel quoted in the assignment. No residual-based confidence interval is used: these are deterministic integer thresholds, not independent random observations.

### Applying the fixed V7 kill condition

The V7 ratios $\Delta/k^{1.6}$ range from $1.0807160475$ to $1.1554677585$ over $k=6..10$, while $\Delta/k^{3/2}$ ranges from $1.2927862531$ to $1.4546477245$. On that finite window, the $k^{1.6}$ normalization is flatter. Consequently the fixed condition behaves exactly as filed by the earlier replay: clause 1 is false because the floor moves at $k=8$, and clause 2 fires as a **descriptive finite-trend** decision. This application neither identifies $p=1.6$ nor asserts an asymptotic result.

## 5. Pure powers versus lower-order corrections

A one-power fit discards precisely the terms that are visible in deriving (7): an $O(k)$ term and integer rounding. To test the effect, I fitted, in unweighted raw scale,

$$\Delta(k)=Ak^p+Bk+C \tag{8}$$

with $p$ fixed in advance. These are descriptive floating-point fits, not certificates. Every row and coefficient is in [lower_order_model_comparison.csv](lower_order_model_comparison.csv); the observed targets are in the raw table above.

| training scope | $p$ | $A$ | $B$ | $C$ | train RMSE | held-out RMSE $k=21..40$ | predicted $\Delta(40)$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| fit $8..40$ | 1.5 | 1.8609004980 | -1.1463301672 | -1.4549328658 | 0.3462601575 | — | 423.4665862531 |
| fit $8..40$ | 1.6 | 1.0664645822 | 1.0071975983 | -6.6813515337 | 0.3818162757 | — | 423.7662653247 |
| train $8..20$ | 1.5 | 1.9396370605 | -1.6068065165 | 0.6850786794 | 0.2565594818 | 1.9378870720 | 427.1064936399 |
| train $8..20$ | 1.6 | 1.1677642779 | 0.1651525129 | -2.1666196170 | 0.2551012399 | 4.0926007914 | 431.6590838831 |
| train $8..20$, free | 1.6542955849 | 0.8989155389 | 0.9003763987 | -3.5704616556 | 0.2548953056 | 5.3158280752 | 434.2350889189 |

The actual $\Delta(40)=424$. On the early training panel, $p=1.6$ fits microscopically better than $p=3/2$ (RMSE $0.25510$ versus $0.25656$), while their later predictions disagree. On the full panel, both fit below one unit RMSE, and the free exponent moves to $1.4947147709$. A free fit on the early panel instead chooses $1.6542955849$. This is model and window sensitivity, not evidence for either asymptote.

## 6. What a finite panel can and cannot identify

The precise answer to “can any finite panel distinguish $3/2$ from $1.6$?” is model-dependent:

* **PROOF — exact pure-power model.** If one assumes *a priori* that $\Delta(k)=Ak^p$ exactly, with no rounding or lower-order term, two exact observations at distinct $k$ already determine $p$ and $A$. The tabulated LP thresholds do not satisfy that premise.
* **PROOF — unrestricted asymptotic sequence.** No finite panel entails an asymptotic exponent. Given any observed values on a finite set $S$ and any candidate $p>0$, choose $A>0$ and define
  $$f_p(k)=Ak^p+e_p(k),$$
  where $e_p(k)=\Delta(k)-Ak^p$ on $S$ and $e_p$ is continued smoothly with compact support beyond $\max S$. Then $e_p(k)=o(k^p)$, the finite observations agree exactly, and $f_p(k)\sim Ak^p$. The same construction works for $p=3/2$ and $p=8/5$.
* **COMPUTATION — prespecified statistical models.** A finite panel can favor one model over another under stated error and parameter assumptions. That is model comparison, not certification of an asymptotic law. Larger held-out windows improve this diagnostic, as the table above illustrates, but do not remove the logical limitation.
* **Best available resolution here.** A structural theorem can settle the exponent independently of any fit. Section 3 does this for the mean relaxation. No corresponding theorem has been supplied by the five V7 points or the Rule R cells.

A high $R^2$ or a small residual-based interval does not alter this distinction. Such an interval concerns noise in a chosen regression model; it does not measure misspecification, integer rounding, lower-order terms, or extrapolation error.

## 7. Audit-grade extrapolation discipline for the next tests

Without altering any fixed kill condition, future reports should separate the following:

1. **Finite verdict:** list every exact $(k,D_R)$ and define the signed deficit explicitly as $k^2-D_R$. Do not mix it with $D_{\rm true}-D_R$ or shift the $k$ labels.
2. **Descriptive trend:** show the raw table beside every fit, predeclare the windows, and include leave-window-out or genuinely held-out tails. Report pure-power and mechanistically motivated lower-order alternatives, not only the better-looking normalization.
3. **Uncertainty language:** do not present an i.i.d. regression interval as uncertainty about an asymptotic exponent for deterministic LP thresholds.
4. **Asymptotic verdict:** require a uniform inequality for every large $k$, with matching-order constructions when claiming optimality of the exponent. A finite fit, a feasible cell, or an infeasible cell is not that inequality.
5. **Model inheritance:** state which rows survive a lift. Mean-model bounds do not automatically transfer in both directions to V7 or conditioned slot laws.

The concrete ledger correction is therefore: replace “$k=6..12$ mean deficits $32,38,46,54,62,71,80$ — slope $\sim1.60$” by “$k=8..14$ mean deficits $32,38,46,54,62,71,80$ — slope $1.6546377594$; the longer certified $k=8..40$ and $k=20..40$ slopes are $1.6044298341$ and $1.5724225900$ respectively.” The longer-panel result agrees with the proved mean-model asymptotic exponent $3/2$; it does not estimate a V7 or Rule R exponent.

## 8. Artifacts

* [replay_v7_certificates.sh](replay_v7_certificates.sh) — self-contained, write-confined replay of the 13 V7/small-mean certificates.
* [audit_deficit_asymptotics.py](audit_deficit_asymptotics.py) — independent exact certificate checker and all reported computations.
* [audit_deficit_asymptotics.out](audit_deficit_asymptotics.out) — successful run and selected raw fit values.
* [mean_certificate_details.csv](mean_certificate_details.csv) — exact dual payoffs, strict margins, and primal tail slacks for all 33 Cycle-1 rows.
* [v7_verify_replay.out](v7_verify_replay.out) — all 13 successful exact V7/small-mean checks.
* [deficit_raw_table.csv](deficit_raw_table.csv) — complete raw MEAN $6..40$ and V7 $6..10$ table.
* [loglog_fits.json](loglog_fits.json) — every reported window fit, including the explicitly invalid-relabelling diagnostic.
* [lower_order_model_comparison.csv](lower_order_model_comparison.csv) — all coefficients, training errors, held-out errors, and forecasts.
* [constant_gap_witness.csv](constant_gap_witness.csv) — exact large-$k$ flat-mean witness arithmetic.
* [audit_summary.json](audit_summary.json) — machine-readable checks and headline diagnostics.

No true Golomb optimum table, Rule R margin, or new asymptotic rate for V7/Rule R was used or asserted.
