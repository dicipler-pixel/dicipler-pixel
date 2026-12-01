# MEETING S9 — hostile reviewer (m2)

## Executive verdict

**NO-GO (PROOF) for the frozen pointwise envelope and for the sharp labelled-edge/distance-assignment relaxation, under the explicit majority-pair condition below; no certified adaptive improvement.** The obstruction is stronger than merely $\sum_\delta\max C\ge1$: the full label envelope dominates the better fixed-kernel autocorrelation bound with the diagonal counted in its favour. S8's incident budget is formally redundant with the per-separation Sidon constraints. The union budget uses global Sidon uniqueness plus interval geometry, not a new label/separation coupling.

**OPEN:** a new position–label–separation inequality, or a different lower-bound factorization, is not ruled out. This review does not claim that every mark-dependent smoothing scheme must fail. No rational optimisation was run, as required by the stop/go order.

## 1. Independent exact fixed-kernel replay — PROOF/COMPUTATION

**Named cross-review status:** m2 has replayed m1's current `S9_rational_verifier.py` and `S9_certificate.json`; the independently generated replay is byte-identical to m1's JSON (SHA-256 `2789688baf70c85e2d82959675aa44d77f3c86ddede486080aec7b930b11a1d6`). The separate exact repair reconstruction also agrees. All 48 finite rows, the paper-W1 scalar infeasibility/repair, and all 10 constructed post-hoc adversary formulas were independently recomputed. Details are in `S9_crossreview_deriver.md`.

I replayed the unmodified Hou–Zhao eight-kernel verifier. Its SHA-256 is the stated `957a5afadd849ac4f97c2b71252abb5c796c2db3c91a608ab35097e3c49292a8`; the exact $a,b$, all 129 covering inequalities, and the least positive slack all agree with v3 (`houzhao_8kernel_replay.out`).

For the scalar baseline I froze $m=32,L=4$ and the published decimal `ORIGINAL_HALF` entries $h_i$ from the accompanying $R=1$ search, **exactly**, with
$$p_i=h_i/(2\sum_jh_j)\quad(0\le i<16),\qquad p_{31-i}=p_i.$$
The discrete kernel is $K_{ih+t}=p_i/h$, and $w_j=1$ for $j\ge128$. I rounded a boundary candidate, then applied the common exact repair $\eta=30330051/200000000000000000000$. All 129 covering inequalities hold and $q=128$ has equality. The exact parameters are
$$a=\frac{346348946032997247}{195312500000000000},$$
$$b=\frac{2524083297759132448967327690357446787601}{5000000000000000000000000000000000000000},$$
$$\gamma^2=ab=\frac{874213589878367485598965373916205864865356408485826734447}{976562500000000000000000000000000000000000000000000000000}.$$
Thus the coefficient is exactly $\gamma=\sqrt{ab}$. The integer-square-root replay proves
$$\frac{236536825361751}{250000000000000}\le\gamma<\frac{189229460289401}{200000000000000},$$
a width $10^{-15}$ bracket. This reproduces the numerical $0.9461473014\ldots$ scalar row while certifying the frozen rounded data; there is no global scalar-optimality claim. The exact test gives $ab>a_8b_8$ and $ab>8/9$, so this baseline neither beats the exact eight-pair certificate nor claims to cross the $2\sqrt2/3$ comparison.

Positive control: the valid repaired boundary passes. Intentional false certificate: multiplying every boundary weight by $999/1000$ is rejected, with minimum covering value exactly $999/1000$.

## 2. Exact four-channel expansion — PROOF

Let $a<b$ be ordered marks, $(s,t)=(\ell(b),\ell(a))$, and
$$C_{st}(d)=\sum_xK_s(x)K_t(x+d),\qquad c_s=C_{ss}(0).$$
For $u(n)=\sum_aK_{\ell(a)}(n-a)$, expansion at every lattice site gives
$$E=\|u\|_2^2=k_Gc_G+k_Lc_L+2\sum_{\delta\ge1}\sum_{s,t}n_{st}(\delta)C_{st}(\delta).$$
The two mixed channels are $n_{GL}$ and $n_{LG}$; both are retained. One right-$G$/left-$L$ pair contributes $2C_{GL}(\delta)$. Writing $2(C_{GL}+C_{LG})$ for that one pair quadruples rather than doubles its ordered expansion. For the actual equal-support symmetric Hou–Zhao kernels, reflection additionally gives $C_{GL}(d)=C_{LG}(d)=C_{GL}(-d)$, so the mixed sum can be written $2(n_{GL}+n_{LG})C_{GL}$, but the factor remains 2. The $\delta=0$ diagonal has only $C_{GG}(0)$ and $C_{LL}(0)$, never $C_{GL}(0)$.

Useful identities are $C_{st}(d)=C_{ts}(-d)$, $\sum_{d\in\mathbb Z}C_{st}(d)=1$, and
$$\sum_{d>0}C_{ss}(d)=(1-c_s)/2.$$
There are no truncated endpoint terms in this upper energy identity: the convolution support is kept in full. Boundary terms enter the lower covering estimate below.

The verifier checks the identity directly as a sum over $n$, for all four two-mark label assignments and on all 24 staged ruler/radius rows for each crowding assignment, its exact opposite, and a separately declared signed-imbalance assignment. It rejects the intentional transposed-channel false formula.

## 3. Envelope obstruction and adversary — PROOF

With $T=\sum_{\delta>0}\max_{s,t}C_{st}(\delta)$ and $c_*=\min(c_G,c_L)$,
$$E\le U_{\rm env}=k_Gc_G+k_Lc_L+2T,$$
$$\sum_{\delta>0}\max_{s,t}C_{st}(\delta)\ge(1-c_*)/2,$$
and therefore
$$U_{\rm env}\ge k_Gc_G+k_Lc_L+1-c_*\ge1+(k-1)c_*.$$
The right side is exactly the ordinary fixed-$K_{c_*}$ autocorrelation upper bound. Swapping $G,L$ or using imbalance labels does not change this inequality.

The extremal loose pair-channel allocation is explicit: at each $\delta$ choose one $(s,t)\in\arg\max C_{st}(\delta)$, put its $n_{st}=1$, and put the other three to zero. It attains the envelope; the dual prices $y_\delta=2\max C_{st}(\delta)$ certify the same optimum.

**Sharp labelled-edge adversary (POST-HOC analytic refinement after the first finite ledger replay; no kernel/radius tuning).** Fix every actual mark pair together with its ordered labels and all four channel totals; relax only its assignment of a distinct positive distance. Let $t$ be a majority label, $S_t=\{\delta>0:C_{tt}(\delta)>0\}$, and $P_t=k_t(k_t-1)/2$. If $|S_t|\le P_t$, assign that many actual $tt$ pairs bijectively to $S_t$. Assign every remaining mark pair injectively to unused distances in $\{1,\ldots,N-1\}$; this is possible because the total number of pairs is at most $N-1$ for a Sidon ruler. This allocation respects all pair labels and totals and satisfies
$$\mathcal E_{\rm adv}\ge k_Gc_G+k_Lc_L+1-c_t\ge1+(k-1)c_*.$$
The second difference is exactly $(k_t-1)(c_t-c_*)+k_u(c_u-c_*)\ge0$, where $u$ is the other label. For common support $[0,H-1]$, $|S_t|\le H-1$. If $k=\Theta(\sqrt N)$ and $H=o(N)$, the majority class has $P_t=\Theta(N)$ while $H=o(N)$, so the hypothesis holds eventually. Thus exact channel totals still cannot create a certified gain; one must exploit actual position/separation geometry.

M1 independently posted the equivalent but more explicit placement (also post-hoc): with majority size $r$, if $\binom r2\ge H-1$ and $\mathrm{rad}\le H-1$, put $n_{ss}(\delta)=1$ for every $1\le\delta<H$ and dump all remaining pairs injectively into $\delta\ge H$. The latter have zero correlation, the former contain every short S8 distance once, and the exact energy is $1+(r-1)c_s+(k-r)c_t$. This is a relaxation allocation, not a claimed realizable ruler. My verifier does not merely assert this algebra: it explicitly constructs and scores the labelled-edge reassignment, with all quotas and distance injectivity intact, in all 72 staged label/radius variants where its weaker $|S_t|\le P_t$ hypothesis applies.

**Correction to the pre-flagged mass sentence:** $\sum_\delta\max C_{st}(\delta)\ge1$ requires all signed $\delta$, zero included. On nonzero signed separations use $\ge1-c_s$; on $\delta>0$ use $\ge(1-c_s)/2$. The claimed $\ge1$ on positive separations alone is refuted exactly by two delta kernels, whose positive-separation correlations are all zero.

## 4. Lower/upper pair, including every endpoint term — PROOF

Assume common support $[0,H-1]$, symmetric kernels, $H=mh$, a common $Q$ satisfying both covering inequalities, and $N\ge2LH$. Then
$$\frac{k^2}{N+bH-1}\le E\le k_Gc_G+k_Lc_L+2T,$$
where the common boundary vector $w$ gives
$$b=1+2\Big(\frac1m\sum_{j=0}^{Lm-1}w_j^2-L\Big).$$
Indeed the support is in $J=\{0,\ldots,N+H-2\}$, the two disjoint endpoint regions have size $LH$, and
$$\|Q\|_2^2=N+H-1+2h\sum_{j=0}^{Lm-1}(w_j^2-1)=N+bH-1.$$
Summing both covering inequalities over $A$ and applying Cauchy–Schwarz gives the lower bound. Separate $Q_G,Q_L$ do **not** automatically work: $\sum_aQ_{\ell(a)}*K_{\ell(a)}$ is mark-dependent and need not factor as $\langle Q,u\rangle$ for one $Q$. Dropping this issue would invalidate the lower/upper comparison. Parameter ranges are $k_G,k_L\ge0$, $k_G+k_L=k$, and $b>0$ for the usual smoothing-scale choice.

## 5. Do the S8 budgets constrain anything beyond Sidon? — PROOF/COMPUTATION

For $z_\delta=\sum_{s,t}n_{st}(\delta)$, incidence is simply $\sum_{\delta=1}^{r}z_\delta\le r$, already implied termwise by $z_\delta\le1$. It is redundant in the proposed relaxation and has dual multiplier zero as an additional cut. Exact recomputation nevertheless finds `short_pairs == rad` on **all 24/24** staged rows: every distance $1,\ldots,r$ occurs. Hence it binds numerically on these rulers while adding no feasible-set content beyond Sidon.

For ordered disjoint neighborhoods $U,V$, all cross separations are distinct by the same global Sidon property and lie in $I=[\min V-\max U,\max V-\min U]$. Thus $|U||V|\le|I|\le4r+1$. The collection/union form likewise uses uniqueness of a mark pair and global distance uniqueness. It is a useful geometric audit, not a new coupling between labels and separations in the complete edge model.

My independent replay had 1,180 ordered-disjoint cases. In 334, $|U||V|=|I|$ (26 with both $|U|,|V|>1$); none has $|U||V|=4r+1$. These are finite equalities, not evidence of an asymptotic gain.

## 6. Finite diagnostics and scope — COMPUTATION, not an inequality

Using the fixed unequal rational test kernels $K_G=(1/2,1/3,1/6)$ and $K_L=(2/5,3/5)$, direct and expanded energies agree everywhere. The ordinary crowding assignment is worse than the better actual fixed-kernel energy on these test rows; the opposite is lower on 2/24 rows and the declared signed assignment on 0/24. These particular differences are only finite diagnostics selected for identity testing, not searches and not evidence for or against an all-$N$ coefficient theorem. Full exact rows are in `s9_staged_audit.csv`.

## 7. Diameter consequence — PROOF about scaling only

From $k\le\sqrt D+\gamma D^{1/4}+O(1)$, inversion gives only
$$D\ge k^2-2\gamma k^{3/2}+O(k).$$
Changing a constant $\gamma$ does not establish $D\ge k^2-O(k^{3/2-\eta})$ with $\eta>0$; that would require a smaller error exponent, not a width/envelope gain.

## Artifacts and failures

- `exact_baseline.py`, `baseline_numeric_boundary.json`, `exact_baseline.out`: exact scalar certificate and false control.
- `s9_review_verify.py`, `s8_inputs.json`, `s9_staged_audit.csv`, `s9_review_verify.out`: independent ledger and expansion replay.
- `sidon_certificate_8kernel.py`, `houzhao_8kernel_replay.out`: source-frozen full-certificate replay.
- `S9_no-go_or_certificate.md`: formal obstruction, adversary, and lower/upper pair.
- `S9_development_failures.md`: rejected approaches and exact reasons.

All claimed arithmetic uses `fractions.Fraction` or integers. The discovery-only numeric boundary file is not itself accepted until the exact repair passes. No post-hoc kernel or radius tuning was performed.

NEEDS: m1 must independently replay both verifiers and cross-review this report, especially the distinction between an envelope no-go and an unrestricted adaptive no-go.

FOR THE OWNER: the present two-kernel proposal has no certified gain and should stop at the stated envelope obstruction unless a genuinely new label–separation coupling is supplied.
