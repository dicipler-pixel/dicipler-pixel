# Cross-scale one-charge coupling: adversarial certificate

## Status and scope

**Result (PROOF, for the precise cover LP below).** Enforcing one charge per physical distance across scales restricts the audit's allocation polytope but leaves the certified left-hand side $\sum_t w_tQ_t$ unchanged. Consequently it cannot improve the repeated-charge certificate, even after arbitrary reweighting. In particular, in the audit's continuum family its $N^{1/4}$ coefficient is at least

$$C_*=\frac{\sqrt{2+\sqrt3}}2=0.965925826289\ldots,$$

so it cannot reach $0.945$. This is a negative theorem about this one-charge restriction, not about a new joint packing inequality or a different charging family.

The exact finite cover and proof are in Section 1. Section 2 gives the continuum consequence and evaluates all fixed bounded power profiles. Section 3 proves that mean assignment cannot be separated by any of these certificates and gives an exact strict-converse example. Section 4 separates formal binary-moment saturation from location-labelled charge saturation.

**Not claimed.** This report does not compute the global optimum over fixed atomic scale profiles; the negative bound $C_1\ge C_*$ makes that unnecessary for the requested exclusion. It also does not rule out replacing the audit's coarse frontier budget by a new coordinate-dependent joint inequality. If the budget $\sum\lambda\le G_m$ is enlarged to $\sum\lambda d_e\le G_mL_m$, the old and new feasible sets need no longer be nested; that is a different LP. No literature-priority claim is made.

## Kill conditions fixed before testing

1. **Domination:** a valid one-charge allocation outside the repeated-charge polytope, or $R_1(w)>R_{\rm rep}(w)$ at the same weights, would kill the proposed barrier. No such allocation exists by definition below; exact checks for $6\le k\le40$ agree.
2. **Dense-profile degeneration:** the conclusion $F_1=0$ would fail if bounded-density weights were not $O(1)$, if a frontier had more than $O(U)$ distinct physical edges, or if the $O(kU^3)$ reward bound failed. The finite closed form below independently checks the bound.
3. **Mean separation:** a samplewise-distinct random assignment whose additive mean vector violates the cover inequality would kill the no-separation theorem. The proof uses only samplewise distinctness and mean additivity. Computations instead found only the strict converse.
4. **Mirror:** if binary autocorrelation determined every scale's $P_t,E_t$, the location-information objection would fail. All 31 homometric packet pairs refute that determination. If the explicit $k=6,D=15$ binary support failed the projected equality or had a real ruler lift, the formal/lift distinction would fail; exhaustive finite checks found neither failure.

## 1. Exact one-charge fractional cover and finite inequality

Let $a_1<\cdots<a_k$ be a Sidon ruler, $D=a_k-a_1$, $T(n)=n(n+1)/2$, and

$$M_t=kt-T(t),\qquad Q_t=T(t)D-T(M_t)=P_t+E_t.$$

Fix $U\le k/2$ and rational weights $w_t\ge0$, $1\le t\le U$. A left edge $e^L_{m,i}=(i,m)$ has index gap $g=m-i$ and length $d^L_{m,i}=a_m-a_i$. Its reflected right edge is

$$e^R_{m,i}=(k-m+1,k-i+1),\qquad d^R_{m,i}=a_{k-i+1}-a_{k-m+1}.$$

For $2\le m\le U$, the eligible scales are $1\le t<m-i$. Let $z^m_{t,i}\ge0$ be the fraction of the scale-$t$ block assigned to this left edge; use the same fraction on its reflected right edge. The **one-charge cover LP** is

$$0\le z^m_{t,i}\le1,$$

$$\sum_{t:\,t<m-i}z^m_{t,i}\le1\qquad(m,i),$$

$$\sum_{t,i}w_tz^m_{t,i}\le G_m:=\sum_{u=m}^{U}w_u(u-m+1)\qquad(m).$$

The second constraint is the precise fractional one-charge rule. At integral $z$, a physical edge, equivalently its unique Sidon distance and its responsible index gap, is charged in at most one scale. The third is exactly the audit's frontier budget, since $d^L_{m,i}+d^R_{m,i}\le L_m$, where

$$L_m=(a_m-a_1)+(a_k-a_{k-m+1}).$$

Define the maximized one-charge reward

$$R_1(w)=2\max_z\sum_{m,t,i}w_t(M_t+1)z^m_{t,i}.$$

Repeated charging uses the same LP **without** the constraints $\sum_tz^m_{t,i}\le1$. Aggregation $n_{m,t}=\sum_iw_tz^m_{t,i}$ gives exactly the audit's repeated-charge polytope, with reward $R_{\rm rep}(w)$.

### Finite theorem

For every Sidon ruler and every feasible $z$,

$$\boxed{\ \sum_{t=1}^{U}w_tQ_t\ \ge\ 2\sum_{m,t,i}w_t(M_t+1)z^m_{t,i}\ }$$

and hence $\sum_tw_tQ_t\ge R_1(w)$. Equivalently, with $A=\sum_tw_tT(t)$ and $B_0=\sum_tw_tT(M_t)$,

$$\boxed{\ D\ge D_1(w):=\frac{B_0+R_1(w)}A\ }\qquad(A>0).$$

### Proof

For one scale $t$, all selected left and right index pairs are distinct because $2U\le k$. Their sample lengths are distinct by Sidonicity, and their index gaps exceed $t$. The finite packing identity from the audit therefore gives, for any omitted selected set $R_t$,

$$P_t\ge\sum_{e\in R_t}(M_t+1-d_e)_+.$$

Fractional $0\le z\le1$ and multiplication by $w_t$ preserve this inequality. Summing over $t$ yields

$$\sum_tw_tP_t\ge\sum_{m,t,i}w_tz^m_{t,i}
\big[(M_t+1-d^L_{m,i})_++(M_t+1-d^R_{m,i})_+\big].$$

The cut identity gives $\sum_tw_tE_t=\sum_mG_mL_m$. The frontier constraint and $d^L+d^R\le L_m$ then imply

$$\sum_tw_tE_t\ge\sum_{m,t,i}w_tz^m_{t,i}(d^L_{m,i}+d^R_{m,i}).$$

Add the last two displays and use $(x)_++d=\max(x,d)\ge x$ with $x=M_t+1-d$, separately on both sides. This proves the boxed inequality. Its diameter form is immediate from $Q_t=T(t)D-T(M_t)$. $\square$

### Domination corollary

Every one-charge feasible $z$ is repeated-charge feasible, so

$$R_1(w)\le R_{\rm rep}(w),\qquad D_1(w)\le D_{\rm rep}(w)$$

for every $k,U,w$. Smaller diameter lower bounds are weaker. Optimizing over $w$ preserves this ordering. Writing $F_1$ for the one-charge continuum reward in the same normalization as the audit's $F$, we have $F_1\le F$ and formally

$$C_1^2=\frac{S_1(S_3-4F_1)}{S_2^2}
 \ge \frac{S_1(S_3-4F)}{S_2^2}\ge C_*^2.$$

Thus the audit's $C^2=S_1(S_3-4F)/S_2^2$ formula **does not** survive with the same $F$; it survives only after replacing $F$ by the smaller cover reward $F_1$.

## 2. Exact bounded-density limit

Let $\nu$ have a fixed bounded density on $[0,1]$, and use the audit's binning $w_t=U\nu(((t-1)/U,t/U])=O(1)$. At frontier $m$ there are only $m-2$ physical left edges with an eligible scale. The one-charge constraint gives

$$\sum_{t,i}z^m_{t,i}\le m-2.$$

Since $M_t+1=O(kU)$, the total two-sided reward is $O(kU^3)$ after summing over $m\le U$. Therefore

$$F_1=\lim_{U\to\infty}\frac{R_1}{2kU^4}=0.$$

For $U=\lfloor\ell\sqrt k\rfloor$, the audit expansion consequently reduces to

$$D\ge k^2-\frac{\ell S_3+S_1/\ell}{S_2}k^{3/2}-O(k).$$

Optimizing $\ell$ gives $\ell=\sqrt{S_1/S_3}$ and the $N^{1/4}$ coefficient

$$C_1=\frac{\sqrt{S_1S_3}}{S_2}\ge1,$$

where Cauchy--Schwarz gives $S_2^2\le S_1S_3$, strict for a non-atomic density.

Use the audit's **tail** convention $H(s)=\nu([s,1])=(1-s)^p$. For $p\ge1$, its bounded density is $p(1-s)^{p-1}$ on $0<s<1$, with

$$S_1=\frac1{p+1},\quad S_2=\frac2{(p+1)(p+2)},\quad
S_3=\frac6{(p+1)(p+2)(p+3)},$$

so exactly

$$\boxed{\ C_1(p)^2=\frac{3(p+2)}{2(p+3)},\qquad
\ell_{\rm opt}(p)=\sqrt{\frac{(p+2)(p+3)}6}.\ }$$

Examples and the comparison with repeated charging are

| tail profile | repeated-charge $C^2$ | one-charge $C_1^2$ |
|---|---:|---:|
| $p=1$ (uniform) | $15/16$ | $9/8$ |
| $p=\sqrt3$ (repeated optimizer) | $(2+\sqrt3)/4$ | $(3+\sqrt3)/4$ |

In particular the repeated-charge optimizer $p=\sqrt3$ does not improve even the classical coefficient $1$ after cross-scale one-charge is imposed. Fixed atomic profiles are nondegenerate and are not covered by this density formula.

### Independent finite uniform-pool formula

For $w_t=1$, $M_t$ strictly increases with $t<k$. At fixed $(m,i)$, an edge should use its largest eligible scale $t=m-i-1$; splitting among scales is only a convex combination of rewards. Frontier capacity is integral and each edge has unit cost, so

$$R_1(k,U)=2\sum_{m=2}^{U}
\sum_{i=1}^{\min(T(U-m+1),\,m-2)}\big(M_{m-i-1}+1\big).$$

Exact computations give

| $(k,U)$ | $R_{\rm rep}$ | $R_1$ | $\lceil D_{\rm rep}\rceil$ | $\lceil D_1\rceil$ |
|---|---:|---:|---:|---:|
| $(256,24)$ | 1,864,720 | 732,960 | 57,909 | 57,473 |
| $(4096,99)$ | 8,317,777,440 | 1,052,824,876 | 16,274,370 | 16,230,776 |
| $(10000,154)$ | 118,306,244,056 | 10,131,400,172 | 98,075,287 | 97,900,986 |

This is a check of the finite reward formula, not an $h(N)$ coefficient computation.

## 3. Mean-assignment fence: no separation, with strict converse

### Universal no-separation theorem

Consider the collaborator's relaxation: in every sample, all index pairs receive distinct integer labels in $[1,D]$, the endpoint label is $D$, and the means $\mu_{ij}=\mathbb E X_{ij}$ satisfy $\mu_{ij}+\mu_{jl}=\mu_{il}$. Then **every mean-feasible vector satisfies every repeated-charge and one-charge certificate above**.

The proof needs no samplewise additivity. Each scale's included index set has fixed size $M_t$, so its sample packing loss has expectation $P_t(\mu)$. Selected omitted index sets are also fixed. Taking expectations in the samplewise packing inequality gives exactly the weighted packing charge in $\mu$. On the other hand, additivity of the means is enough for the endpoint telescoping identity

$$E_u(\mu)=\sum_{m=2}^{u}(u-m+1)L_m(\mu),$$

and $\mu_e^L+\mu_e^R\le L_m(\mu)$ follows from the ordered mean positions. Adding the expected packing charge and this mean-endpoint identity proves the same finite inequality as Section 1.

Consequently, for every $k,U,w$,

$$\mu\text{ mean-feasible with diameter }D\quad\Longrightarrow\quad
D\ge D_{\rm rep}(w)\ge D_1(w).$$

A requested separation witness with $D_{\rm mean}<D_1$ is therefore **impossible**, not merely unobserved in small $k$. Mean additivity alone does not make the cover LP stronger than the full mean relaxation; samplewise joint consistency is the missing constraint.

### Exact strict converse on the additive-mean slice

Take $k=20$, constant adjacent means $15$, and hence $\mu_{ij}=15(j-i)$ and $D=285$. For $U=5$, the uniform repeated-charge certificate has

$$A=35,\qquad B_0=8518,\qquad R_{\rm rep}=306,\qquad
D_{\rm rep}=\frac{8824}{35}.$$

Its slack at $D=285$ is $35(285)-8518-306=1151$; the one-charge slack is at least as large. The scale losses are all nonnegative:

$$(P_t,E_t)_{t=1}^5=((95,0),(122,30),(105,120),(65,300),(20,600)).$$

Nevertheless this mean vector is outside the distinct-assignment convex hull: its 98 smallest mean entries sum to $4845<T(98)=4851$. In each sample, every fixed set of 98 distinct labels has sum at least $T(98)$, so expectation preserves that necessary condition. On this constant-gap slice, exact majorization gives minimum feasible $g=16$, hence $D=304$.

Thus the cover certificate can accept additive means that full mean assignment rejects. The inclusion is strict in the harmless direction, not the proposed strengthening direction.

At the packet scales the same no-separation direction is visible numerically: the feasible constant-gap mean diameters are $60,690$ at $k=256$ and $16,474,185$ at $k=4096$, both above the corresponding pooled diameter lower bounds.

## 4. Obstruction mirror: formal saturation is not joint saturation

First, binary autocorrelation does not retain the scale charges. In the hard homometric controls

$$A=(0,2,7,18,22,31),\qquad B=(0,2,15,20,24,31),$$

the full positive-distance spectra agree, but

$$(P_t,E_t)_{t=1}^3(A)=((16,0),(37,11),(66,42)),$$

$$(P_t,E_t)_{t=1}^3(B)=((16,0),(39,9),(64,44)).$$

In fact, exact enumeration shows that **all 31** packet homometric pairs have different $(P_t,E_t)$ vectors. Their $Q_t=P_t+E_t$ vectors agree, as they must from $Q_t=T(t)D-T(M_t)$. Thus location labels do evade binary saturation at the level of the constituent packing/endpoint equalities.

There is also a **support-only** formal mirror, but it has no additional force. If moment feasibility means exactly $r(0)=k$ and $r(\pm d)\in\{0,1\}$ with $M=k(k-1)/2$ off-diagonal support values, then for any integer $D\ge M$ choose any $M$ support distances in $[1,D]$ with maximum $D$. Such a binary $r$ exists. It can formally match the projected $D$-only certificate to integer rounding. If “moment-feasible” additionally requires positive-definiteness or other moment constraints, those are extra hypotheses: this support-only construction does not claim to satisfy them.

For example, at $k=6,U=3$, the unweighted one-charge values are $R_1=12$, $A=10$, $B_0=138$, and $D_1=15$. The binary support $r(d)=1$ for every $1\le|d|\le15$, $r(0)=6$, makes the formal projected slack zero. Yet exhaustive enumeration of all $\binom{14}{4}$ interior-mark choices finds no Sidon ruler of six marks and diameter $15$. There is no additive location-labelled lift.

So the precise conclusion is:

- binary support can mimic **projected arithmetic equality**, without proving a joint charge equality;
- binary moments cannot even determine the location-labelled charges, as the 31 controls show;
- this does not open a route around the coefficient barrier. The independent domination proof, not simultaneous binary saturation, is what excludes $C<C_*$ and $0.945$.

Whether some additional location-labelled instance simultaneously saturates every constituent charge is unnecessary for that exclusion and is not asserted here.

## 5. Verification files and outcomes

All computations use exact integers, rational numbers, or symbolic radicals.

- `replay.py`: reproduces thresholds $57,909$ and $16,274,370$, the exact $C_*$ identity, the 31-pair census, hard extension controls $c_2(A)=0$, $c_2(B)=1$ with $\{-6,34\}$, and the 16-mark diameter-205 transport control. **PASS.**
- `one_charge.py`: proves/uses the closed finite uniform reward, checks $R_1\le R_{\rm rep}$ for every $6\le k\le40$ and allowed $U$, verifies the table above, and checks the power-profile formulas. **PASS.**
- `mean_compare.py`: verifies the $k=20$ counterexample, the $k=256,4096$ mean comparisons, and exhaustive constant-gap no-separation comparisons for $6\le k\le30$ and all $U$. **PASS.** The stronger all-$k$ conclusion is the proof in Section 3, not a scan.
- `mirror_controls.py`: verifies all 31 loss-vector distinctions, the formal $k=6$ binary saturator, and the exhaustive absence of a diameter-15 additive lift. **PASS.**

## Final classification

- **COMPLETE / PROOF:** the finite one-charge cover inequality; pointwise domination by the audit LP; exclusion of $C<C_*$ and $0.945$ for this family; no mean-assignment separation in the proposed direction.
- **COMPLETE / PROOF + EXACT COMPUTATION:** $F_1=0$ and the displayed coefficients for fixed bounded power densities; the finite uniform-pool comparisons.
- **COMPLETE / FINITE COMPUTATION + scoped proof:** the support-only binary formal-saturation versus location-lift distinction; no full positive-definite moment witness is claimed.
- **UNKNOWN / outside this certificate:** global optimization of fixed atomic one-charge profiles; any genuinely new coordinate-dependent joint LP; any exponent better than $k^{3/2}$. No such improvement is claimed.
