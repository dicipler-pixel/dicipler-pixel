# MEETING 02 — Moment Ladder, member m4
## VOTKP Targets A/B: exact transfer, finite horizons, and limits

**Direction d5 (free front).** This note uses the owner's *Moment Ladder* and the owner's VOTKP formalization as prior work. It proves which parts transfer to rulers. It makes no $h(N)$, asymptotic Sidon, capacity, or prize claim, and it reports no fitted correlation.

### Executive answer

There are three different positive measures in the discussion, hence three different moment ladders:

1. the atomic physical measure $\sum_m f_m\delta_{\Delta_m}$;
2. the ruler distance measure $\sum_d R_d\delta_d$;
3. at each width, the Gram spectral measure whose atoms are the eigenvalues of $B_w^TB_w$.

Treating them all as measures gives a useful common Stieltjes/resolvent language. It does **not** make their statistics interchangeable.

The main exact conclusions are:

* Target A does apply to the atomic distance moments, after writing them as a one-channel transfer moment. It gives a sufficient finite horizon for two distance distributions to agree. It does not recover a ruler from its distance multiset, and its generic sharpness is not sharpness in the restricted ruler class.
* At multiple widths, the **first** Gram trace already contains the entire distance distribution: $T_1(w)=\sum_{d<w}R_d$. Finite differences in $w$ recover every $R_d$ and therefore every positive and negative distance moment. The distance ladder is a change of coordinates of this first-trace width profile.
* At one fixed width, only $T_1,\ldots,T_{k-1}$ can be new spectral rungs. They determine the characteristic polynomial and every higher rung. The entire Gram spectrum nevertheless does not determine $Q$.
* Target B is a constant-coefficient three-term theorem. A generic ruler measure has a higher-order characteristic recurrence and a nonconstant Jacobi recurrence; neither licenses direct use of Target B's trichotomy.

## 1. Definitions and the common measure representation

Use the established $Q$-programme convention. For marks $0=x_0<\cdots<x_{k-1}=D$ and integer width $w$,

$$B_w(i,j)=1\quad\Longleftrightarrow\quad i<j\ \text{and}\ x_j-x_i<w.$$

Thus $B_w$ is $k\times k$, binary, and strictly upper triangular. Put

$$M_w=B_w^TB_w,\qquad T_j(w)=\operatorname{tr}(M_w^j),\qquad Q(w)=\|B_wB_w^T-B_w^TB_w\|_F^2.$$

This adjacency must not be confused with a pair-by-length incidence matrix. In particular, the diagonal of $M_w$ consists of indegrees, not $(R_1,\ldots,R_D)$; the off-diagonal entries are shared incoming-mark counts.

The owner's physical card defines $f_m=2\Delta_m|\langle0|D|m\rangle|^2$ and $S(n)=\sum_mf_m\Delta_m^n$. Define the positive finite measure

$$\mu_{\rm ph}=\sum_mf_m\delta_{\Delta_m}.$$

Then all nine physical rungs, and indeed all integer rungs, are moments of one object:

$$S(n)=\int x^n\,d\mu_{\rm ph}(x).$$

The card's two featured quantities are respectively

$$\alpha(\omega)=\int\frac{d\mu_{\rm ph}(x)}{x^2-\omega^2}
 =\sum_{j\ge0}\omega^{2j}S(-2-2j),\qquad |\omega|<\min_m\Delta_m,$$

and

$$Q_{\rm ph}=\frac12\int x^{-3}\,d\mu_{\rm ph}(x).$$

The ruler analogue is simply another positive finite measure:

$$\rho_A=\sum_{d=1}^D R_d\delta_d,\qquad S_R(n)=\int x^n\,d\rho_A(x).$$

At a fixed width there is a third measure,

$$\nu_w=\sum_{a=1}^k\delta_{\lambda_a(M_w)},\qquad T_j(w)=\int x^j\,d\nu_w(x),$$

where eigenvalues are counted with multiplicity. All $\lambda_a(M_w)$ are real and nonnegative. Consequently the spectral traces carry no symmetric/antisymmetric or time-order distinction merely from the parity of $j$. The physical even/odd response split is not an algebraic theorem about this third measure.

## 2. Target A: the exact dynamical statement that does transfer

The previously formalized VOTKP Target A concerns

$$M_i(n)=B_iH_i^nB_i^*,\qquad K_i(t)=B_ie^{-itH_i}B_i^*.$$

For finite hidden dimensions $q_1,q_2$, it states

$$\forall t\in\mathbb R,\ K_1(t)=K_2(t)
\quad\Longleftrightarrow\quad
\forall n<q_1+q_2,\ M_1(n)=M_2(n).$$

Its mechanism is Cayley--Hamilton on the $(q_1+q_2)$-dimensional two-channel block system; differentiation at $t=0$ gives the converse. The earlier local formalization and its corrected generic sharpness audit are in `.ultramath/smwzl6xpo/m2/TargetA.md` and `TargetACriticFinCorollary.lean`.

### Atomic physical realization

Let $H=\operatorname{diag}(\Delta_m)$ and let $B$ be the row with entries

$$B_m=\sqrt{2\Delta_m}\,\langle0|D|m\rangle.$$

Then $BH^nB^*=S(n)$ for every integer $n$ (negative powers are defined because every gap is positive), and

$$K(t)=Be^{-itH}B^*=\sum_mf_me^{-it\Delta_m},\qquad K^{(n)}(0)=(-i)^nS(n).$$

Thus the physical Moment Ladder is literally a transfer-moment sequence in the Target A formalism.

### Ruler realization

Retain only distances with $R_d>0$, let $r$ be their number, and put

$$H_R=\operatorname{diag}(d:R_d>0),\qquad \beta_R=(\sqrt{R_d}:R_d>0).$$

Then

$$\beta_RH_R^n\beta_R^*=S_R(n),\qquad K_R^+(t)=\beta_Re^{-itH_R}\beta_R^*=\sum_{d:R_d>0}R_de^{-itd}.$$

The full ruler autocorrelation is

$$\left|\sum_{x\in A}e^{-itx}\right|^2=k+2\operatorname{Re}K_R^+(t).$$

Target A therefore has the following exact consequence. If rulers $A_1,A_2$ have $r_1,r_2$ occupied distances and their distance moments agree for $n=0,\ldots,r_1+r_2-1$, their one-sided kernels agree for every $t$. Finite exponentials with distinct real frequencies are linearly independent, so their distance measures agree. This proves distance-distribution equality; it does **not** prove mark configuration equality.

Two scope controls are essential:

* This is a sufficient general matrix horizon. One must not assert that fewer moments cannot suffice for integer-supported ruler measures. The Vandermonde argument below gives a better restricted-class recovery statement.
* Equality of the entire distance measure still leaves homometric arrangements. For example, the Sidon rulers

$$H_1=(0,1,4,10,12,17),\qquad H_2=(0,1,8,11,13,17)$$

have the same support $\{1,2,\ldots,13,16,17\}$, every $R_d\in\{0,1\}$, and hence identical $S_R(n)$ for every integer $n$. Yet at width $5$ their exact $Q$ values are $14$ and $4$. These are family 1 of the established 31-family homometric census; the values were independently recomputed here. No statistic depending only on $\rho_A$ can contain that arrangement information.

Target A is therefore an **identifiability fence**, not a diameter bound.

## 3. Multiple widths collapse the distance ladder to rung one

The most useful exact reduction is elementary. Since $B_w$ is binary,

$$\boxed{\quad T_1(w)=\operatorname{tr}(B_w^TB_w)=\|B_w\|_F^2
 =\#\{(i,j):i<j,\ x_j-x_i<w\}=\sum_{d=1}^{w-1}R_d.\quad}$$

Consequently, for every $d=1,\ldots,D$,

$$\boxed{\quad R_d=T_1(d+1)-T_1(d),\qquad
S_R(n)=\sum_{d=1}^D\bigl(T_1(d+1)-T_1(d)\bigr)d^n.\quad}$$

This formula holds verbatim for negative $n$, using exact rational arithmetic. Therefore the complete distance-moment vector carries no information beyond the **first Gram trace at all integer widths**. Higher distance moments are different readouts of the same cumulative distribution, not extra location data.

There are two equivalent recovery descriptions.

**Known support bound.** If the support is contained in $\{1,\ldots,L\}$, any $L$ consecutive integer rungs $n_0,\ldots,n_0+L-1$ determine $R_1,\ldots,R_L$. Their matrix factors as a nonzero diagonal column scaling by $d^{n_0}$ times the ordinary Vandermonde matrix in $1,\ldots,L$, so it is invertible. In particular, 13 rungs cannot be assumed to recover an arbitrary distribution on more than 13 lengths. Integrality and the ruler class may of course make a particular finite sample separable; that is a separate computation, not a Vandermonde guarantee.

**Resolvent description.** Both one-sided infinite ladders determine the same rational function and its residues:

$$G_R(z)=\sum_{d=1}^D\frac{R_d}{z-d}=\sum_{n\ge0}S_R(n)z^{-n-1},$$

and, for the negative ladder near $z=0$,

$$\sum_{n\ge0}S_R(-n-1)z^n=\sum_{d=1}^D\frac{R_d}{d-z}.$$

Poles locate the occupied distances and residues recover $R_d$. In particular, the diameter $D=\max\{d:R_d>0\}$ is present in the complete distance ladder. This identifiability statement says nothing about the predictive value of a small fixed collection of rungs.

## 4. The Gram spectral ladder: finite horizon, $Q$, and endpoint widths

### Only the first $k-1$ rungs can be new at one width

Because $B_w$ is strictly upper triangular, $\operatorname{rank}M_w=\operatorname{rank}B_w\le k-1$. Write the characteristic polynomial as

$$\chi_{M_w}(X)=X^k-e_1X^{k-1}+e_2X^{k-2}-\cdots+(-1)^ke_k,
\qquad e_k=\det M_w=0.$$

Newton's identities determine $e_1,\ldots,e_{k-1}$ from $T_1(w),\ldots,T_{k-1}(w)$. Cayley--Hamilton then gives, for $n\ge k$,

$$T_n(w)=\sum_{i=1}^{k-1}(-1)^{i+1}e_iT_{n-i}(w).$$

Hence **all rungs from $k$ onward are exact integer recurrences in earlier rungs**, not new algebraic information. If the rank $r<k-1$ is known, $r$ initial power sums suffice.

This is the spectral counterpart of Target A's finite-horizon idea, but the proof here is the more specific trace/Newton argument. Target A must not be applied to traces as though they were full matrix transfer records without this reduction.

### $Q$ is not a spectral invariant of $M_w$

A direct expansion gives

$$\boxed{\quad Q(w)=2\bigl(T_2(w)-P_2(w)\bigr),\qquad P_2(w)=\|B_w^2\|_F^2.\quad}$$

Indeed the two squared Gram terms both equal $T_2$, while the cross term is $\|B_w^2\|_F^2$. Here $P_2$ counts directed two-edge chains. The second spectral rung therefore contains a different mixture from $Q$, and the full spectrum need not recover either $P_2$ or $Q$.

An explicit ruler witness at $D=4$, $w=2$ is

$$A_1=(0,1,2,4),\qquad A_2=(0,1,3,4).$$

Their selected adjacency edges are respectively $\{0\to1,1\to2\}$ and $\{0\to1,2\to3\}$. Their Gram matrices both have spectrum $\{0,0,1,1\}$, so

$$T_j(2;A_1)=T_j(2;A_2)=2\quad\text{for every }j\ge1,$$

but

$$P_2(A_1)=1,\quad Q(A_1)=2;\qquad P_2(A_2)=0,\quad Q(A_2)=4.$$

Thus the Gram ladder is not a refinement of $Q$, just as the distance ladder is not a refinement of the arrangement data seen by $Q$.

### Widths $D$ and $D+1$ are universal

Let $U_k$ be the strictly upper-triangular all-ones matrix. Every pair except the endpoint pair has length at most $D-1$. Therefore, for **every** ruler with $k$ marks and diameter $D$,

$$\boxed{\quad B_D=U_k-E_{0,k-1},\qquad B_{D+1}=U_k.\quad}$$

Every $T_j$, every eigenvalue, $Q$, and every diagonal/off-diagonal component of its commutator is consequently arrangement-independent at these two widths. A diameter association measured at $w=D$ or $w=D+1$ cannot come from the matrix at that width. Informative windows must be interior, or use a genuinely different normalization/object.

## 5. Target B: characteristic recurrence versus a special three-term theorem

Let the occupied distances (or physical gaps) be $\delta_1,\ldots,\delta_r$, and define

$$\chi(X)=\prod_{\ell=1}^r(X-\delta_\ell)
 =X^r+c_1X^{r-1}+\cdots+c_r.$$

Multiplication by $\delta_\ell^n$ and summation over the positive weights yields, for every integer $n$,

$$\boxed{\quad S(n+r)+c_1S(n+r-1)+\cdots+c_rS(n)=0.\quad}$$

This is the exact structural sense in which the whole ladder is one spectral object rather than unrelated tricks. The same recurrence applies to $S_R$ and to every signed integer rung.

VOTKP Target B instead concerns the special constant recurrence

$$x_{\ell+2}=c x_{\ell+1}-x_\ell,$$

with the proved hyperbolic/elliptic/critical Pincherle trichotomy and the associated Chebyshev continued fractions. See the owner's prior formal report `.ultramath/smwzk834a/m3/TargetB.md`.

For $r=2$, the atomic moment recurrence is

$$S(n+2)=(\delta_1+\delta_2)S(n+1)-\delta_1\delta_2S(n).$$

It has Target B's literal constant term $-1$ only if $\delta_1\delta_2=1$. Even after normalizing the gaps by $\sqrt{\delta_1\delta_2}$ to force product one, the normalized trace coefficient is

$$c=\frac{\delta_1+\delta_2}{\sqrt{\delta_1\delta_2}}>2$$

for distinct positive gaps. Thus a genuine two-gap positive model reaches only the $c>2$ branch after this normalization; $c=2$ is gap coalescence, and $|c|<2$ is impossible. For a generic ruler $r>2$, the characteristic recurrence has order $r$, while the orthogonal-polynomial/Jacobi recurrence behind its Stieltjes continued fraction generally has degree-dependent coefficients. Neither is the constant Target B recurrence without an additional proved reduction.

This does not refute Target B. It identifies its correct role: an exact theorem to invoke **after** a particular recurrence has been reduced to its hypotheses, not a convergence law inherited automatically by the Moment Ladder.

## 6. Operational consequences for the four computational fronts

1. Compute $S_R(n)$ directly from exact $R_d$, or equivalently from finite differences of $T_1(w)$. Do not describe higher/lower distance rungs as additional arrangement information.
2. At one width, stop the independent Gram spectrum at rung $k-1$ (or the known rank); higher traces are deterministic recurrences. Keep $P_2$ or $Q$ as a separate non-spectral quantity.
3. Drop $w=D,D+1$ from searches for diameter/location signal under the strict $<w$ convention.
4. Keep distance moments, adjacency-Gram moments, and $Q$ as separate feature families. Any empirical incremental diameter signal is possible only within those distinctions; no VOTKP target guarantees it.
5. Use Target A to state data horizons and Target B only after matching recurrence hypotheses. The physical odd/even interpretation alone supplies neither an odd/even matrix decomposition nor a diameter theorem.

## 7. Reproducibility and verification ledger

`ladder_formal_checks.py` uses Python integers and `Fraction` only. It independently reconstructs every matrix and checks:

* the $T_1$ width/moment identity for every exponent $-6,\ldots,6$;
* $Q=2(T_2-P_2)$ and the Newton/Cayley--Hamilton prediction of traces through order $2k+2$;
* the universal matrices at $w=D,D+1$;
* the two explicit spectral-blindness witnesses and the Sidon homometric witness.

The checks passed on all 84 three- and four-mark rulers with integer diameter $2\le D\le8$ and on 200 freshly seeded six-mark rulers at $D=17$, at every integer width. These are identity checks, not fitted experiments, so no correlation replication is claimed. Exact witness values are in `ladder_formal_checks.json`.

Run from this member directory:

```bash
python3 ladder_formal_checks.py > ladder_formal_checks.json
```

**Sources used as owner's prior work:** *The Moment Ladder* supplied HTML card; VOTKP v2.9 Target A/B and the earlier Lean formalization reports cited above; the established $Q(w)$ strict-width convention and the exact $k=6$ homometric census. All numerical facts displayed in this note were recomputed by the script here. No prize or $h(N)$ conclusion follows.
