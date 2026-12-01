# Cross-scale one-charge coupling: exact cover and a no-improvement proof

**Outcome (PROOF).** Under the natural disjoint-block/fractional-cover meaning of “credit each physical distance at most once,” the one-charge rule is a *restriction* of the audit’s repeated-charge LP. It cannot improve any diameter certificate at fixed weights, even after optimizing the weights. Consequently its limiting interval coefficient cannot be below
\[
C_*=\frac{\sqrt{2+\sqrt3}}2.
\]
In particular, this rule cannot reach 0.945. For the audit’s bounded-density scale profiles the conclusion is stronger: the coupled reward loses an entire asymptotic order and the optimal infimum is the classical coefficient 1.

The exact optimum over finitely atomic scale measures is **UNKNOWN** here; it is not needed for the negative answer. No claim is made about other charging rules or other Sidon inequalities.

## 1. Exact location-labelled finite cover

Let \(a_1<\cdots<a_k\) be an integer Sidon ruler of diameter \(D\), let \(2U\le k\), and delete any zero weights so that \(w_1,\ldots,w_U>0\). As in the audit,
\[
T(n)=n(n+1)/2,\qquad M_t=kt-T(t),\qquad Q_t=T(t)D-T(M_t).
\]
For \(1\le i<m\le U\), write \(g_{mi}=m-i\) and
\[
d_{mi}=a_m-a_i,\qquad d^R_{mi}=a_{k-i+1}-a_{k-m+1}.
\]
Scale \(t\) is eligible for this pair exactly when \(t<g_{mi}\); then \(d_{mi}\) and \(d^R_{mi}\) are omitted at scale \(t\). Put
\[
L_m=(a_m-a_1)+(a_k-a_{k-m+1}),\qquad
G_m=\sum_{u=m}^U w_u(u-m+1).
\]
The endpoint identity \(E_u=\sum_{m=2}^u(u-m+1)L_m\) gives
\(\sum_u w_uE_u=\sum_mG_mL_m\).

For every eligible triple \((m,t,i)\), introduce \(z_{mti}\ge0\). The **one-charge fractional cover** is
\[
\sum_{t<g_{mi}}z_{mti}\le1\quad\text{for every }(m,i),
\]
and
\[
\sum_{\substack{t,i\\t<g_{mi}}}w_tz_{mti}\le G_m
\quad\text{for every }m.
\]
The first constraint implies \(z_{mti}\le1\). Its integral feasible points assign a physical edge to at most one scale; the displayed polytope is the standard fractional-cover relaxation. If one instead uses the smaller convex hull of integral assignments, every conclusion below is unchanged. Sidonicity makes the numeric-distance and location-labelled versions equivalent within a scale. The left and reflected edges are disjoint because \(2U\le k\).

Define \(R_1(w)=2R_1^{\rm side}(w)\), where
\[
R_1^{\rm side}(w)=
\max_z\sum_{\substack{m,t,i\\t<g_{mi}}}w_t(M_t+1)z_{mti}.
\]
The exact finite inequality is
\[
\boxed{\qquad \sum_{t=1}^Uw_tQ_t\ge R_1(w).\qquad}
\]
This is a complete, computable LP certificate, not a relaxation based on averaging edge lengths.

### Charging proof (PROOF)

Let \(L_t\) be the set of distances of index gap at most \(t\), and \(P_t=\sum_{\ell\in L_t}\ell-T(M_t)\). If \(\Omega\) is any set of distinct omitted distances, the missing-slot/excess-slot bijection gives
\[
P_t\ge\sum_{d\in\Omega}(M_t+1-d)_+.
\]
(The usual statement has \(\Omega=[1,M_t]\setminus L_t\); taking a subset and dropping positive-part terms only weakens it.) At fixed \(t\), all selected left and right distances are distinct by Sidonicity, all are omitted, and their coefficients \(w_tz_{mti}\) are at most \(w_t\). Therefore
\[
\sum_{m,i}w_tz_{mti}\big[(M_t+1-d_{mi})+(M_t+1-d^R_{mi})\big]
\le w_tP_t.
\]
Terms with \(d>M_t\) cause no problem: their contributions on the left are negative and are removed by the positive part.

Write \(B=\sum_{m,t,i}w_tz_{mti}(d_{mi}+d^R_{mi})\). Since \(d_{mi}\le a_m-a_1\) and \(d^R_{mi}\le a_k-a_{k-m+1}\), the frontier capacity gives
\[
B\le\sum_mG_mL_m=\sum_uw_uE_u.
\]
Adding the two displayed estimates proves
\(2\sum w_t(M_t+1)z_{mti}\le\sum_tw_t(P_t+E_t)=\sum_tw_tQ_t\). Taking the maximum proves the boxed inequality.

## 2. Why one charge cannot improve the family

The audit’s repeated-charge LP has exactly the same variables and endpoint constraints, except that the cross-scale constraint is replaced by independent constraints
\[
0\le z_{mti}\le1.
\]
Indeed, setting \(n_{mt}=\sum_iw_tz_{mti}\) recovers the audit’s inequalities
\[
0\le n_{mt}\le w_t(m-t-1)_+,\qquad \sum_tn_{mt}\le G_m.
\]
Thus, with \(R_{\rm rep}\) denoting the repeated-charge optimum,
\[
\mathcal Z_1(w)\subseteq\mathcal Z_{\rm rep}(w),
\qquad R_1(w)\le R_{\rm rep}(w)
\quad\text{for every }w\ge0.
\]
Since \(Q_t=T(t)D-T(M_t)\), the two diameter lower bounds satisfy
\[
\frac{R_1(w)+\sum_tw_tT(M_t)}{\sum_tw_tT(t)}
\le
\frac{R_{\rm rep}(w)+\sum_tw_tT(M_t)}{\sum_tw_tT(t)}.
\]
Taking suprema over all weights and scale supports preserves the inequality. Location labels cannot evade this argument: they define the additional constraints but do not enlarge the left-hand budget.

For a scale distribution with moments \(S_j\) and limiting rewards \(F_1,F_{\rm rep}\), normalized by \(R=2kU^4F+o(kU^4)\), the audit’s continuum derivation gives
\[
C_1^2=\frac{S_1(S_3-4F_1)}{S_2^2},
\qquad F_1\le F_{\rm rep}.
\]
Consequently, whenever these limits exist,
\[
C_1^2\ge C_{\rm rep}^2\ge C_*^2=\frac{2+\sqrt3}{4}.
\]
So the formula generalizes only with the **new, smaller reward** \(F_1\), not with the audit’s original \(F\). This proves both negative answers: no coefficient below \(C_*\), and no approach to 0.945 within this exact one-charge family.

## 3. Bounded-density profiles: exact degeneration

**Scope.** Use the audit’s discretization \(w_t=U\nu(((t-1)/U,t/U])\), where \(\nu\) has a bounded density on a compact support, and \(U=\ell\sqrt k\). Then \(W=\sup_tw_t<\infty\) independently of \(U\).

For each edge \((m,i)\), the one-charge constraint and the trivial bound \(M_t+1\le kU+1\) give
\[
\sum_{t<g_{mi}}w_t(M_t+1)z_{mti}\le W(kU+1).
\]
There are \(U(U-1)/2\) left edges, hence
\[
R_1(w)\le 2\sum_{m=2}^U\sum_{i=1}^{m-1}W(kU+1)
=W(kU+1)U(U-1)=O(kU^3).
\]
The endpoint constraint was not even needed. In particular \(F_1=0\), whereas the repeated-charge reward has order \(kU^4\). After optimizing the common dilation exactly as in the audit,
\[
\boxed{\quad C_{1,\rm dense}(\nu)=\frac{\sqrt{S_1S_3}}{S_2}.\quad}
\]
Cauchy–Schwarz gives \(S_2^2\le S_1S_3\), so every non-atomic bounded-density profile has coefficient strictly greater than 1, and their infimum is exactly 1 (also attained by a degenerate one-atom profile).

For the power profiles with \(p\ge1\) (so the density is bounded) \(d\nu(s)=p(1-s)^{p-1}ds\), \(0<s<1\), the moments are
\[
S_1=\frac1{p+1},\quad S_2=\frac2{(p+1)(p+2)},\quad
S_3=\frac6{(p+1)(p+2)(p+3)}.
\]
Thus the exact coefficient is
\[
\boxed{\quad C_{1,p}^2=\frac{3(p+2)}{2(p+3)}.\quad}
\]
Examples, all after the optimal dilation, are
\[
\begin{array}{c|c|c}
\text{profile}&\text{repeated-charge }C^2&\text{one-charge }C^2\\
\hline
p=1\ \text{(uniform)}&15/16&9/8\\
p=\sqrt3\ \text{(old optimizer)}&(2+\sqrt3)/4&(3+\sqrt3)/4
\end{array}
\]
The last row gives \(C_{1,\sqrt3}=\sqrt{3+\sqrt3}/2\). To prove the stated infimum using bounded densities, take the uniform density on \([1-\varepsilon,1]\). Its moments are \(S_1=1-\varepsilon/2\), \(S_2=1-\varepsilon+\varepsilon^2/3\), and \(S_3=1-3\varepsilon/2+\varepsilon^2-\varepsilon^3/4\), so \(C_{1,\rm dense}^2\to1\) as \(\varepsilon\to0\).

This atomic-versus-density distinction matters. With a fixed finite atom set, atom weights have order \(U\), so the \(O(kU^3)\) bound does not apply. Splitting an atom into \(\Theta(U)\) occupied scale bins does not commute with the one-charge limit. Accordingly, no exact finitely atomic optimum is claimed here; the universal domination in Section 2 applies to both regimes.

## 4. Strict finite loss: exact computation

Take \(U=5\), \(k=16\), and \(w_t=1\). At frontier \(m=4\), repeated charging uses the gap-2 edge at \(t=1\) and the gap-3 edge at both \(t=1,2\). Its one-side reward is \(k+k+(2k-2)=4k-2\). One charge instead assigns the gap-3 edge only to \(t=2\), giving \(k+(2k-2)=3k-2\); this is fractionally optimal because its capacity is then nonbinding. The other frontiers have the same optimal choices in both LPs. Therefore
\[
R_{\rm rep}=2[(4k-2)+k+(3k-5)]=16k-14=242,
\]
\[
R_1=2[(3k-2)+k+(3k-5)]=14k-14=210.
\]
On the 16-mark diameter-205 transport ruler, the common left-hand slack is 2087, so both finite certificates are valid and the first is strictly stronger.

## 5. Replay status and kill conditions

**COMPUTATION (exact integer/rational/symbolic arithmetic).** `one_charge_replay.py` was run successfully. It reproduced:

- diameter thresholds 57,909 at \((k,U)=(256,24)\) and 16,274,370 at \((4096,99)\);
- the 31 reflection-canonical homometric six-mark pairs;
- hard controls \(A=\{0,2,7,18,22,31\}\), \(B=\{0,2,15,20,24,31\}\): both have nine legal one-point extensions, \(c_2(A)=0\), \(c_2(B)=1\), uniquely witnessed by \(\{-6,34\}\);
- the 314 transport control: 16 Sidon marks, diameter 205, pooled checks for \(U=3,\ldots,8\);
- the exact profile identities above and \(R_{\rm rep}=242>210=R_1\).

The declared kill conditions were: stop using the continuum baseline if any replay threshold or control failed; reject the claimed strict finite loss if \(R_1\ge R_{\rm rep}\) in the worked example; and reject dense degeneration if an allocation of order \(kU^4\) survived the per-edge sum constraint. The first two computations passed, and the third possibility is excluded directly by the displayed \(O(kU^3)\) bound.

**Scope of the negative result.** A claimed improvement must change the left-hand inequality, add a genuinely new joint packing/additivity constraint, or use a different meaning of “one charge” that is not the disjoint-block fractional cover above. The present proof says nothing about the binary moment obstruction mirror or the mean-assignment LP beyond this domination; those tests belong to separate directions.
