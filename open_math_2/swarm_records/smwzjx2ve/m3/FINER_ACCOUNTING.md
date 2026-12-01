# Finer accounting at the smoothing barrier

## Outcome and scope

**Result (PROOF, with exact computations below).** No coefficient below
$2\sqrt2/3$ was found. Two natural refinements do not supply one:

1. Every unweighted higher moment of the off-diagonal difference multiplicities
   is already determined by the first moment. Moreover, there is a binary
   multiplicity function satisfying all the moment and support constraints for
   which every diagonal off-diagonal estimate is an equality simultaneously.
   This is a no-go statement for the stated **moment relaxation**, not for real
   Sidon sets and not for location-sensitive pair statistics.
2. Adding the exact total masses $\sum_nu_r(n)=k$ to the vector-valued
   Cauchy--Schwarz minimization does give a stronger finite inequality. At the
   $N^{1/4}$ coefficient, however, it is exactly the already-available affine
   normalization of the boundary vectors. Thus it cannot improve the infimum
   over ordinary Hou--Zhao certificates.

The second statement gives a small exact algebraic identity, not a new research
record. On the supplied $n=512$ certificate it leaves $ab>8/9$.

A genuinely stronger argument must prove arithmetic information about the
*difference slack or Cauchy defect* beyond one- and two-point statistics. The
last section quantifies precisely how much would suffice. The integer
$H+T+P=S$ collision ledger is identically zero on a Sidon set, so it does not by
itself provide that information.

## 1. Exact autocorrelation and difference-slack identities (PROOF)

For $A\subset\{0,\dots,N-1\}$ Sidon, $k=|A|$, put

$$
r_A(d)=|\{(x,y)\in A^2:x-y=d\}|,\qquad
\mathcal D^+(A)=\{x-y:x,y\in A,\ x>y\}.
$$

Write $\delta_A(d)=1$ if $d\in\mathcal D^+(A)$ and zero otherwise. Then
$r_A(0)=k$ and $r_A(\pm d)=\delta_A(d)$ for $d>0$, while
$\sum_{d>0}\delta_A(d)=K:=k(k-1)/2$.

Let $C(d)=\sum_sK_sK_{s+d}$ be the autocorrelation of a probability kernel.
It is even and nonnegative, $\sum_dC(d)=1$, and

$$
\begin{aligned}
\|\mathbf1_A*K\|_2^2
&=kC(0)+2\sum_{d>0}\delta_A(d)C(d)\\
&=1+(k-1)C(0)-\mathcal D_K(A),\\
\mathcal D_K(A)&:=2\sum_{d>0}(1-\delta_A(d))C(d)\ge0.
\end{aligned}\tag{1}
$$

Thus the Hou--Zhao off-diagonal bound is the deletion of $\mathcal D_K(A)$.
Averaging (1) over kernels also gives an exact definition of the mixed
slack $\Delta(A)=\sum_r\lambda_r\mathcal D_{K_r}(A)$.

### 1.1 Higher moments collapse (PROOF)

For every integer $s\ge1$,

$$
\sum_{d\ne0}r_A(d)^s=k(k-1),\qquad
\sum_{d\in\mathbb Z}r_A(d)^2=2k^2-k.\tag{2}
$$

Indeed, off zero $r_A(d)$ is either $0$ or $1$, so its $s$-th power equals
itself. The second identity adds $r_A(0)^2=k^2$.

The same collapse occurs for ordered sum multiplicities
$m_s=|\{(x,y)\in A^2:x+y=s\}|$. A Sidon set has $m_s\in\{1,2\}$, with $k$
values equal to $1$ and $K$ values equal to $2$. Consequently

$$
\sum_sm_s^q=k+2^{q-1}k(k-1)\qquad(q\ge1).\tag{3}
$$

In particular, additive energy supplies no constraint beyond (2). The stated
second and higher *unweighted* moments are not independent new Sidon input.

### 1.2 Simultaneous equality in the moment relaxation (PROOF)

Fix $N,k$ and any finite family of autocorrelations $C_1,\dots,C_R$ supported in
$(-N,N)$. Let $U$ be the union of their positive support lags, and suppose
$|U|\le K\le N-1$. Define $\delta(d)=1$ on $U$, and set $\delta(d)=1$ at any
$K-|U|$ further points in $\{1,\dots,N-1\}\setminus U$. Set all other values to
zero and $r(\pm d)=\delta(d)$, $r(0)=k$.

This binary $r$ has exactly the support, total-pair count, and every moment in
(2). Nevertheless, for every $r$,

$$
\sum_{d\ne0}r(d)C_r(d)=1-C_r(0).\tag{4}
$$

Hence every diagonal off-diagonal bound is an equality at this one feasible
point. Products and joint moments of the scale energies are also at their
diagonal upper-bound values there. Adding second moments or taking a joint
quadratic inequality cannot improve the value of this relaxation. This does
**not** assert that $r$ comes from a genuine Sidon set: realizability and the
locations of the pairs are exactly the missing arithmetic information.

For scale, even a direct second-moment Cauchy estimate is too weak. For the
uniform kernel of length $H$,

$$
C(d)=\frac{(H-|d|)_+}{H^2},\qquad
\sum_{d>0}C(d)^2=\frac{(H-1)(2H-1)}{6H^3},
$$

so (2) gives only

$$
\sum_{d>0}\delta_A(d)C(d)
\le \sqrt{K\frac{(H-1)(2H-1)}{6H^3}}.
$$

At $K\asymp N$ and $H\asymp N^{3/4}$ the right side grows like $N^{1/8}$, while
the diagonal bound is less than $1/2$.

## 2. Exact mass-augmented Cauchy--Schwarz (PROOF)

Use the notation of Hou--Zhao Theorem 2.1. On
$\mathcal J=\{0,\dots,N+H-2\}$, put $J_0=N+H-1$ and

$$
E=\sum_r\lambda_r\|u_r\|_2^2,\quad
S=\sum_r\lambda_r\|Q_r\|_2^2,\quad
c(Q,u)=\sum_r\lambda_r\langle Q_r,u_r\rangle\ge k.
$$

Besides $c(Q,u)\ge k$, the convolution definition gives the exact unused input

$$
\langle\mathbf1,u_r\rangle=k\qquad\text{for every }r.\tag{5}
$$

Define

$$
c_r=\langle\mathbf1,Q_r\rangle,\quad C_1=\sum_r\lambda_rc_r,\quad
C_2=\sum_r\lambda_rc_r^2,\quad
T=S-\frac{C_2}{J_0}=\sum_r\lambda_r
 \left\|Q_r-\frac{c_r}{J_0}\mathbf1\right\|_2^2,
$$

and $\alpha=1-C_1/J_0$. If $T>0$, projection onto the indicated affine
subspaces yields the exact minimizer and hence

$$
\boxed{\quad E\ge k^2\left(\frac1{J_0}+
 \frac{\alpha_+^2}{T}\right),\qquad \alpha_+=\max(\alpha,0).\quad}\tag{6}
$$

For the proof, write $u_r=(k/J_0)\mathbf1+v_r$. Then
$\langle\mathbf1,v_r\rangle=0$ and
$E=k^2/J_0+\sum_r\lambda_r\|v_r\|_2^2$. Covering requires

$$
\sum_r\lambda_r\langle Q_r-c_rJ_0^{-1}\mathbf1,v_r\rangle\ge k\alpha.
$$

If $\alpha\le0$, $v_r=0$ is feasible. If $\alpha>0$, Cauchy--Schwarz in the
weighted direct sum proves (6), with equality when
$v_r=(k\alpha/T)(Q_r-c_rJ_0^{-1}\mathbf1)$. If $T=0$, either the flat
minimizer applies or the relaxed constraints are inconsistent. No sign
restriction on $u_r$ was relaxed away: (6) minimizes over a larger real Hilbert
space and is therefore a valid lower bound for the actual nonnegative convolutions.

Because (5) restricts the original Cauchy feasible set, (6) is always at least
as strong as $E\ge k^2/S$. The positive part matters: when the flat vector
already satisfies covering, the covering inequality is inactive.

### 2.1 Its second-order coefficient is only normalization (PROOF)

Set $q_j^{(r)}=w_j^{(r)}-1$ and define

$$
z=\frac2m\sum_r\lambda_r\sum_jq_j^{(r)},\qquad
t=\frac2m\sum_r\lambda_r\sum_j(q_j^{(r)})^2\ge0.
$$

Then $b=1+t+2z$. Also $c_r=J_0+Hz_r$ with
$z_r=(2/m)\sum_jq_j^{(r)}$, and, writing $z_2=\sum_r\lambda_rz_r^2$,

$$
C_1=J_0+Hz,\qquad T=Ht-\frac{H^2z_2}{J_0},\qquad
\alpha=-\frac{Hz}{J_0}.
$$

Thus, at the order governing the $N^{1/4}$ coefficient, (6) has the ordinary
form $(N+b_{\rm mass}H)^{-1}$ with

$$
b_{\rm mass}=\begin{cases}
1-z^2/t,&z<0,\\[2pt]
1,&z\ge0.
\end{cases}\tag{7}
$$

(When $z<0$, necessarily $t>0$.) But now take any $c=1+\varepsilon>0$ and
normalize the same boundary system by

$$
\widetilde w_j^{(r)}=1+\frac{q_j^{(r)}}c
=\frac{w_j^{(r)}+\varepsilon}{1+\varepsilon}.
$$

Every covering is preserved because its value becomes
$1+(\text{old covering}-1)/c$, and the tail remains $1$. The kernels and $a$ do
not change, while

$$
\widetilde b(c)=1+\frac{t}{c^2}+\frac{2z}{c}.\tag{8}
$$

If $z<0$, the unique minimizer is $c=-t/z>0$ and
$\widetilde b=1-z^2/t=b_{\rm mass}$. If $z\ge0$, the infimum as $c\to\infty$
is $1=b_{\rm mass}$. Therefore mass-augmented Cauchy--Schwarz has **exactly the
same certificate infimum at quarter-power order** as the original method. It
can improve a non-optimally normalized fixed system, but supplies no new family
of coefficients and, in particular, cannot cross a lower barrier already proved
for all ordinary certificates.

### 2.2 Exact rational replay on the supplied certificate (COMPUTATION)

`verify_finer.py` independently reconstructs all $12{,}289$ covering values of
the supplied $n=512$ certificate, checks both the original and optimally
normalized coverings in integer/rational arithmetic, and evaluates (8). It
finds $z<0$ and the finite minimizer $c=-t/z$, with

$$
a=\frac{349525}{262144},\qquad
b-\widetilde b>0.
$$

The positive difference $b-\widetilde b$ is approximately
$2.553\times10^{-23}$ (informational decimal only). The exact normalized
product $a\widetilde b$ satisfies

$$
a\widetilde b>\frac89,\qquad
\sqrt{a\widetilde b}\le\frac{942809491151629}{10^{15}},
\qquad a\widetilde b<
\left(\frac{9428095}{10^7}\right)^2.
$$

All three comparisons were accepted by integer cross-multiplication. This is a
finite algebraic normalization of the known certificate, **not** a barrier
break. Full fractions and the input SHA-256 are in `verification.json`.

The same replay exhaustively checked (1)--(3) and powers through five on all
$1{,}368$ Sidon subsets of intervals through $N=12$, performed $16{,}735$ exact
uniform-kernel energy checks, and constructed $134$ abstract simultaneous
saturation checks for Section 1.2. These finite tests are implementation audits;
the general assertions above are proved algebraically.

## 3. What a real improvement must retain (PROOF formula + source context)

Let $c(A)=c(Q,u)$ and $V(A)=SE-c(A)^2\ge0$. With
$S=N-1+bH$ and the mixed difference slack $\Delta(A)$ from Section 1,

$$
\boxed{\quad c(A)^2+V(A)+S\Delta(A)
=S\left(1+\frac{a(k-1)}H\right).\quad}\tag{9}
$$

This is Akwei's Proposition 7.1 in the 16 November 2026 manuscript
*The limit of vector-valued smoothing for Sidon sets*; it follows immediately
from (1), the definitions, and $V=SE-c^2$. Hou--Zhao's estimate discards the
covering excess, $V$, and $\Delta$.

Since $c(A)^2\ge k^2$,

$$
k^2\le S\left(1+\frac{a(k-1)}H\right)-V(A)-S\Delta(A).\tag{10}
$$

At the usual optimizing scale $H\sim\sqrt{a/b}\,N^{3/4}$, an additional proved
bound

$$
V(A)+S\Delta(A)\ge\eta N^{3/4}
$$

would lower the coefficient by $\eta/2$. Equivalently, it suffices to retain
energy defect $V(A)/S$ or difference slack $\Delta(A)$ of order
$N^{-1/4}$. This is a precise target, not evidence that such a bound is true.
Akwei's Theorem 7.7 proves that even the natural **location-sensitive pair
semidefinite relaxation**, retaining variance and every difference budget, is
$\sqrt N+(2\sqrt2/3)N^{1/4}+O(1)$, also with distinct-sum and
Sherali--Adams constraints. The failure of unweighted moments in Section 1 is
therefore weaker than an existing result, not a replacement for it.

The session's exact sum-collision classification $S_{\rm coll}=H+T+P$ gives no
positive discarded term on an integer Sidon set: all of
$S_{\rm coll},H,T,P$ are zero. Equivalently $(m_s-1)(m_s-2)=0$ pointwise. The
$r$-subset compatibility identity is consequently $0=0$ for every subset of a
Sidon set. Weighting smooth near-collisions could be useful only if it is
converted into a lower bound on $V+S\Delta$ that is false for the extremal pair
relaxation. Merely reproducing the support-size identity cannot do so.

**Delimited conclusion (PROOF).** Off-diagonal higher unweighted moments add no
usable restriction to the diagonal relaxation; exact-mass Cauchy adds only
boundary normalization at the $N^{1/4}$ coefficient; and the $H+T+P$ ledger
alone adds no positive Sidon slack. A barrier improvement via
finer accounting must use global realizability/arithmetic beyond these inputs.
This does not rule out three/four-point or fully global arguments. Akwei Section
7.5 records only preliminary results there, not a general impossibility theorem.

## 4. Source statements and attribution

* Hou--Zhao, *An Improved Upper Bound for Finite Sidon Sets via Vector-Valued
  Smoothing*, v3, arXiv:2607.01169, Theorem 2.1: every feasible finite
  kernel--boundary system gives
  $k^2\le(N+bH-1)(1+a(k-1)/H)$ and hence
  $k\le\sqrt N+\sqrt{ab}\,N^{1/4}+O(1)$. Their stated numerical coefficient is
  $\gamma_0=0.94349\ldots<0.9435$.
* Akwei, *The limit of vector-valued smoothing for Sidon sets*, version dated
  16 November 2026: Theorem 4.4 states $b\ge4w/3-w^2a/2$, hence $ab\ge8/9$ for
  every discrete or continuum symmetric/two-sided certificate; Proposition 7.1
  is (9), and Theorem 7.7 is the pair-relaxation result quoted above. This
  source, not this note, originates those barrier and pair-relaxation results.
* Carter--O'Bryant--Tao, *On the diameter and distribution of Sidon sets*, v1,
  arXiv:2610.36207: their abstract states
  $|A|\le N^{1/2}+0.945N^{1/4}+0.447$ for $A\subset[1,N]$, and the stronger
  large-$k$ diameter estimate $\operatorname{diam}A\ge k^2-1.88607k^{3/2}$ for
  $k\ge483$. That diameter route is separate from the kernel--certificate proof
  analyzed here.

All algebraic claims above are tagged PROOF; finite replay results are tagged
COMPUTATION. There is no conjectural coefficient claim in this note.
