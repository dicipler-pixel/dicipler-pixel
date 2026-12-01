# S9 NO-GO — envelope and staged-budget route (hostile reviewer m2)

**Status: PROOF for the stated pair-channel envelope and for the sharp labelled-edge/distance-assignment relaxation under an explicit, asymptotically automatic pair-count condition; OPEN for any genuinely new position–label–separation coupling.** This is not a claim that every conceivable mark-dependent smoothing fails.

Let \(K_G,K_L\) be nonnegative unit-mass finitely supported kernels on \(\mathbb Z\), and write
\[
C_{st}(d)=\sum_x K_s(x)K_t(x+d),\qquad c_s=C_{ss}(0).
\]
For ordered marks \(a<b\), let \((s,t)=(\ell(b),\ell(a))\) be the ordered right/left labels and let \(n_{st}(\delta)\) count the pairs with \(b-a=\delta\). If \(k_s\) is the number of marks labelled \(s\), the exact energy is
\[
E=\sum_s k_sc_s+2\sum_{\delta\ge1}\sum_{s,t}n_{st}(\delta)C_{st}(\delta).
\]
There is no \(C_{GL}(0)\) term. A mixed pair of orientation \(GL\) contributes \(2C_{GL}\), not \(2(C_{GL}+C_{LG})\).

## Lemma (envelope cannot beat the better fixed autocorrelation bound)

For every labelled ruler,
\[
E\le U_{\rm env}:=\sum_s k_sc_s+2\sum_{\delta\ge1}\max_{s,t}C_{st}(\delta).
\]
Put \(c_*=\min(c_G,c_L)\). Independently of the label rule (including its opposite),
\[
U_{\rm env}\ge k_Gc_G+k_Lc_L+1-c_*
          \ge 1+(k-1)c_* = U_{\rm fixed}(K_{c_*}).
\]
**Proof.** The envelope bound follows from \(\sum_{s,t}n_{st}(\delta)\le1\) and nonnegativity. For either \(s\),
\(\sum_{\delta>0}C_{ss}(\delta)=(1-c_s)/2\), and the pointwise maximum dominates that channel. The second inequality is \(\sum_s k_s(c_s-c_*)\ge0\). QED.

Consequently, with a common lower-bound boundary system, no coefficient improvement over the better constituent can be certified by this envelope. Different widths alone do not help.

## Exact dual/adversarial allocations

For the loose pair-channel relaxation, choose \((s_\delta,t_\delta)\in\arg\max_{s,t}C_{st}(\delta)\) and put
\[
n_{s_\delta t_\delta}(\delta)=1,\qquad n_{st}(\delta)=0\quad((s,t)\ne(s_\delta,t_\delta)).
\]
This attains \(U_{\rm env}\); the dual prices \(y_\delta=2\max_{s,t}C_{st}(\delta)\) give the same value.

More strongly (POST-HOC analytic refinement after the first finite ledger replay, with no kernel/radius tuning), even fixing the complete labelled mark-pair graph and all channel totals does not help under the sharp distance-assignment relaxation. Let \(t\) be a majority label, \(S_t=\{\delta>0:C_{tt}(\delta)>0\}\), and \(P_t=k_t(k_t-1)/2\). Assume \(|S_t|\le P_t\). Inject that many actual \(tt\)-mark-pairs onto the distances \(S_t\), and inject all remaining mark pairs into unused distances in \(\{1,\ldots,N-1\}\); the necessary Sidon count \(k(k-1)/2\le N-1\) makes the second step possible. This respects every ordered pair's label and every channel total, and gives
\[
E_{\rm adv}\ge k_Gc_G+k_Lc_L+1-c_t\ge1+(k-1)c_*.
\]
Indeed, if \(u\) is the other label, the second difference is exactly
\((k_t-1)(c_t-c_*)+k_u(c_u-c_*)\ge0\). For common support \([0,H-1]\), \(|S_t|\le H-1\). Thus when \(k=\Theta(\sqrt N)\) and \(H=o(N)\), a majority class has \(P_t=\Theta(N)\) and the required condition holds eventually. Exact label-pair totals alone therefore cannot certify a gain; actual position/separation geometry is essential.

**Mass-accounting correction.** The assertion \(\sum_\delta\max C_{st}(\delta)\ge1\) is correct when the sum is over all signed \(\delta\) **including zero**. Over signed nonzero \(\delta\), its valid replacement is \(\ge1-c_s\); over \(\delta>0\), it is \(\ge(1-c_s)/2\). Without zero the stated bound \(\ge1\) is false: two delta kernels have positive-\(\delta\) envelope sum zero.

## S8 budgets have no extra content in the full separation model

Set \(z_\delta=\sum_{s,t}n_{st}(\delta)\). The incident bound is
\[
\sum_{\delta=1}^{r}z_\delta\le r,
\]
which is literally the sum of the already imposed \(z_\delta\le1\). It neither changes the feasible set nor the dual value. On the staged \(12\times2\) rows it holds with equality throughout because every distance \(1,\dots,r\) occurs, but that raw tightness is not an additional relaxation constraint.

For every ordered-disjoint neighborhood pair, the global Sidon constraint already makes all cross separations distinct; containment in the displayed interval then proves the union bound. The interval estimate and the collection union estimate are geometric consequences of those same unique separations, not label/separation relations. They can be useful summaries of a lossy relaxation, but add no ruler truth to the complete edge-indexed Sidon model.

## Lower/upper pair for the same energy (common boundary)

If both kernels are supported in \([0,H-1]\), symmetric, and \(Q\) satisfies
\(\sum_zK_s(z)Q(x+z)\ge1\) for both \(s\) and every \(0\le x<N\), then
\[
k^2/\|Q\|_2^2\le E\le U_{\rm env}.
\]
For \(H=mh\), \(N\ge2LH\), and a common piecewise boundary vector \(w\) with the paper's left/right reflection, all endpoint terms give exactly
\[
\|Q\|_2^2=N+bH-1,\qquad
b=1+2\Big(m^{-1}\sum_{j=0}^{Lm-1}w_j^2-L\Big).
\]
Thus \(E\ge k^2/(N+bH-1)\). Distinct \(Q_G,Q_L\) cannot simply be inserted into one Cauchy–Schwarz denominator: their sum depends on \(a\) and does not factor as \(\langle Q,u\rangle\). A common \(Q\), or a new proven alternative, is required.

## Verdict

No improvement over the fixed-kernel baseline is certified by the frozen envelope plus the two S8 budgets; stop tuning widths on that route. A further claim requires a new, proved joint constraint on labels and large separations and must state which additional marginals it uses. Even reducing a second-order constant would only alter the \(k^{3/2}\) coefficient in the inversion \(D\ge k^2-2\gamma k^{3/2}+O(k)\), not establish \(D\ge k^2-O(k^{3/2-\eta})\) for \(\eta>0\).

NEEDS: m1 must replay the exact scripts and cross-review this no-go's stated scope before it is counted by the swarm.

FOR THE OWNER: the adaptive envelope and the staged S8 budgets do not currently supply a certified improvement mechanism.
