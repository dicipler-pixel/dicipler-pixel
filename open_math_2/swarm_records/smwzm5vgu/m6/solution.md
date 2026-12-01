# One-charge coupling: exact cover, monotonicity, and bounded-density collapse

**Status.** PROOF for the $P_t,E_t$ charging family defined below; exact rational/integer COMPUTATION for the stated controls. This does not assert anything about a different inequality that adds new joint-order or additive slack resources. No literature-priority claim is made.

## 1. Two exact slack identities

Let $a_1<\cdots<a_k$ be a Sidon ruler, $D=a_k-a_1$, $T(n)=n(n+1)/2$, and
$M_t=kt-T(t)$. For $2U\le k$, let $L_t$ be the set of lengths whose index gap is at most $t$. Then $|L_t|=M_t$ and
$$P_t=\sum_{\ell\in L_t}\ell-T(M_t),\qquad E_t=T(t)D-\sum_{\ell\in L_t}\ell,\qquad Q_t=P_t+E_t=T(t)D-T(M_t).$$

For every $t$, with all sums below restricted by the displayed conditions,
$$\boxed{P_t=\sum_{h\le M_t,\ h\notin L_t}(M_t+1-h)+
\sum_{\ell\in L_t,\ \ell>M_t}(\ell-M_t-1).}\tag{1}$$
Indeed, the holes $H=[1,M_t]\setminus L_t$ satisfy
$$T(M_t)=\sum_{\ell\in L_t,\ \ell\le M_t}\ell+\sum_{h\in H}h,$$
so $P_t=\sum_{\ell\in L_t,\ell>M_t}\ell-\sum_{h\in H}h$, which is (1). Both kinds of summand are nonnegative. This is an identity, not another relaxation.

Also, putting
$$L_m=(a_m-a_1)+(a_k-a_{k+1-m})$$
gives the endpoint telescoping identity
$$E_u=\sum_{m=2}^u(u-m+1)L_m.\tag{2}$$

## 2. The precise fractional cover and finite inequality

Choose $w_t\ge0$, $1\le t\le U$. At frontier $2\le m\le U$, a prefix edge $(i,m)$ has gap $g=m-i$. It is eligible at scale $t$ exactly when $t<g$, i.e. $1\le i\le m-t-1$. Its lengths and those of its mirror are
$$d^L_{m,i}=a_m-a_i,\qquad d^R_{m,i}=a_{k+1-i}-a_{k+1-m},$$
so $d^L_{m,i}+d^R_{m,i}\le L_m$. Define
$$G_m=\sum_{u=1}^Uw_u(u-m+1)_+=\sum_{u=m}^Uw_u(u-m+1).$$
Assign a coefficient $z_{m,t,i}\ge0$ to the mirrored pair indexed by $(m,t,i)$, with $z=0$ outside the eligible range. The repeated-charge cover LP has
$$0\le z_{m,t,i}\le1,\qquad \sum_{t,i}w_tz_{m,t,i}\le G_m\quad(2\le m\le U).\tag{3}$$
The **one-charge fractional cover** adds, for each prefix edge $(i,m)$, equivalently each $(m,g)$,
$$\boxed{\sum_{t=1}^{g-1}z_{m,t,m-g}\le1.}\tag{4}$$
The mirrored edge receives the same coefficients. Prefix edges with different $(m,i)$ are different ordered pairs; the two endpoint regions are disjoint because $m\le U\le k/2$. Sidonicity therefore makes all charged lengths distinct within each fixed scale. This is the fractional relaxation of choosing every eligible physical distance at most once across all blocks.

For feasible $z$, define the reward
$$R(z)=2\sum_{m,t,i}w_t(M_t+1)z_{m,t,i}.$$
At fixed $t$, (1) gives
$$\sum_{m,i}z_{m,t,i}\bigl(2(M_t+1)-d^L_{m,i}-d^R_{m,i}\bigr)\le P_t.\tag{5}$$
Terms with $d>M_t$ are nonpositive, so including them only weakens the left side; terms with $d\le M_t$ are distinct hole payments in (1). Multiplying by $w_t$ and summing is valid even when the same physical length occurs at another scale: that is another scale's $P_t$ resource.

At every frontier,
$$\sum_{t,i}w_tz_{m,t,i}(d^L_{m,i}+d^R_{m,i})\le G_mL_m.$$
Summing and using $\sum_uw_uE_u=\sum_mG_mL_m$ from (2), then adding (5), proves the exact finite inequality
$$\boxed{\sum_{t=1}^Uw_tQ_t\ \ge\ R(z)\quad\text{for every one-charge feasible }z.}\tag{6}$$
Consequently, for every fixed weights and every $R_1\le\max_{(3),(4)}R(z)$,
$$\boxed{D\ge\frac{\sum_tw_tT(M_t)+R_1}{\sum_tw_tT(t)}.}\tag{7}$$
This supplies the requested disjoint-block/fractional-cover semantics with location labels retained.

### Monotonicity fence (all weight profiles)

Constraints (3) are exactly the repeated-charge cover constraints; (4) only intersects that feasible set with additional halfspaces. Hence, pointwise in $k,U,w$,
$$Z_1(w)\subseteq Z_{\rm rep}(w),\qquad R_1(w)=\max_{Z_1(w)}R\le \max_{Z_{\rm rep}(w)}R=R_{\rm rep}(w).\tag{8}$$
The denominator and baseline in (7) are identical. Every one-charge diameter certificate of this form is therefore no stronger than the repeated-charge certificate with the same weights. Optimizing over weights cannot reverse (8). Since the repeated-charge family's sharp continuum cardinality coefficient is
$$C_{\rm rep}^{\star}=\frac{\sqrt{2+\sqrt3}}2=0.965925826289\ldots,$$
the exact one-charge restriction satisfies
$$\boxed{C_1^{\star}\ge C_{\rm rep}^{\star}>0.945.}\tag{9}$$
It cannot reach $0.945$, much less beat it. Location labels do not evade this inclusion. To obtain an improvement one must prove a new joint packing/endpoint inequality with resources beyond the $P_t,E_u$ budgets in (6), not merely choose a disjoint cover.

## 3. Bounded-density scale distributions lose the $kU^4F$ term

Assume additionally that $0\le w_t\le W$ with $W$ independent of $U$. At a frontier $m$ there are only $m-2$ distinct prefix edges eligible at any scale (their gaps are $2,\ldots,m-1$). Summing (4) over them gives
$$\sum_{t,i}z_{m,t,i}\le m-2.$$
Since $M_t$ increases with $t$,
$$R_1\le 2W(M_U+1)\sum_{m=2}^U(m-2)
=2W(kU-T(U)+1)T(U-2)=O(WkU^3).\tag{10}$$
For $U\sim\ell\sqrt k$, this is $o(kU^4)$. In the audit's convention (the doubled lower bound is $4kU^4F+o(kU^4)$), the one-charge reward has
$$\boxed{F_1=0}\tag{11}$$
for every bounded-density continuum profile. The kill condition for this calculation would be a bounded-weight feasible family violating (10); none is possible by the displayed counting proof.

The remaining $Q_t$ expansion is unchanged. With $S_j=\int s^j\,d\nu(s)$ and $U\sim\ell\sqrt k$, (7) and (11) yield
$$D\ge k^2-\left(\frac{\ell S_3}{S_2}+\frac{S_1}{\ell S_2}\right)k^{3/2}-O(k).$$
Optimizing the common dilation $\ell$ and inverting $D\le N-1$ in the usual way gives the limiting coefficient **of this charging certificate**
$$C_1(\nu)^2=\frac{S_1S_3}{S_2^2},\qquad C_1(\nu)=\frac{\sqrt{S_1S_3}}{S_2}.\tag{12}$$
Cauchy–Schwarz gives $S_2^2\le S_1S_3$, with equality only for a point mass (away from zero). Thus
$$\boxed{C_1(\nu)\ge1,}\tag{13}$$
with equality exactly in the degenerate single-scale/Lindström case. Every genuinely nondegenerate bounded-density profile is worse than coefficient $1$ for this one-charge rule. The retained error scale is $k^{3/2}$; this route supplies no sub-$k^{3/2}$ diameter deficit.

For the old extremal tail $H(y)=(1-y)_+^p$, the density is $p(1-s)^{p-1}ds$ on $[0,1]$ and
$$S_j=\frac{j!}{(p+1)\cdots(p+j)},\qquad
C_1^2=\frac{3(p+2)}{2(p+3)}.$$
At the previously optimal $p=\sqrt3$,
$$\boxed{C_1^2=\frac{3+\sqrt3}{4}=\frac{2+\sqrt3}{4}+\frac14,\qquad
C_1=\frac{\sqrt{3+\sqrt3}}2>1.}\tag{14}$$
The continuum formula therefore **does** generalize formally, but with $F_1=0$, not with the old positive $F$.

Scope: (10)–(14) use uniformly bounded $w_t$. Atomic bin weights can grow proportionally to $U$, so their exact optimum is not computed here. The universal, sufficient conclusion (9) still applies to them.

## 4. Obstruction mirror

For bounded-density profiles, no simultaneous-saturation configuration—binary moment-feasible or otherwise—can preserve the old extremal equality while satisfying the one-charge constraints. The old equality requires a nonzero order-$kU^4$ pooled reward, whereas (10) forces order at most $kU^3$. The prefix-cut labels genuinely change the saturation problem: (4) is a joint ordered-edge constraint absent from unweighted binary moments.

This does **not** open a route to $0.945$. The same labels only shrink the old cover LP, leaving the universal fence (9). Thus there are two distinct statements:

* old repeated-charge binary saturation does not transport to bounded-density one-charge covers;
* one-charge coupling with the same $P_t,E_t$ resources still cannot improve the old family's optimum.

A proposed evasion using a new joint-order/additive kernel would have to be proved separately and would no longer be covered by the sharpness statement for family (6).

## 5. Exact verification and kill conditions

* **Kill condition for (1):** one Sidon scale instance failing the holes/overshoots identity. `identity_checks.py` checked 694 exhaustive small-ruler scale instances; none failed. It also verified hard control A has $(c_1,c_2)=(9,0)$ in $[-10,41]$, and B has $(9,1)$ with unique pair $\{-6,34\}$.
* **Kill condition for (6):** a feasible $z$ violating the packing, endpoint, or final finite inequality. `cover_checks.py` used exact rationals on the 314-transport ruler, a 36-mark quadratic control, and hard control A. It also ran the old greedy cover, found six multiply charged prefix edges at $k=16,U=8$, and projected it to a feasible one-charge cover; reward dropped exactly from $1424$ to $2546/3$. This projected cover is a test certificate, not a claim of one-charge LP optimality.
* **Baseline replay:** `replay.py` recovered diameter bounds $57,909$ at $(k,U)=(256,24)$ and $16,274,370$ at $(4096,99)$, $C^2=(2+\sqrt3)/4$, and checked the 16-mark diameter-205 transport through every $U=3,\ldots,8$.
* **Homometric packet:** `packet_controls.py` exhaustively found 66,426 spectra among 66,457 normalized six-mark rulers and exactly 31 ambiguous families, each of size two. The specified extension controls and cyclic-cut checks passed.
* **Symbolic check:** direct exact substitution gave $C_1^2-C_{\rm rep}^2=1/4$ at $p=\sqrt3$.

## Conclusion

**COMPLETE for the formulated $P_t,E_t$ one-charge cover:** it cannot beat $\sqrt{2+\sqrt3}/2$ and cannot reach $0.945$; bounded-density one-charge coupling is in fact fenced at coefficient at least $1$, except for the degenerate single-scale limit. **UNKNOWN/out of scope:** the exact optimum of atomic/unbounded-weight subfamilies, and any genuinely new inequality using additional joint-order resources. Both exclusions are explicit; neither affects the negative answer for family (6).
