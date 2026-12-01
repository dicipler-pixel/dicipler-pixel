# Exact convergence profile of the centred-uniform renewal certificate

## Outcome and scope

**PROOF (general $n$, ordinary mathematical proof).** For the expedition's
centred-uniform kernels at resolution $m=2n$, the unrounded renewal recurrence
in the supplied certificate gives an exact solution of the infinite-boundary
optimization problem. Its constants are

$$
 a_n=\frac43-\frac1{3n^2},\qquad
 b_{\infty,n}=\frac23+\frac1{3n^2},
$$

and therefore

$$
 \boxed{a_nb_{\infty,n}=\frac89+\frac2{9n^2}-\frac1{9n^4}}. \tag{1}
$$

The infinite boundary makes **every even covering constraint active**, and
convexity proves that it is optimal. Truncating and repairing it gives finite
rational Hou--Zhao certificates whose costs converge to this value. Thus, for a
suitable choice $L_n$ of finite boundary depth, one can make the squared
coefficient differ from the right side of (1) by at most $n^{-6}$. In particular

$$
 a_nb_{L_n,n}=\frac89+\frac2{9n^2}+O(n^{-4}),\qquad
 \lim_{n\to\infty}a_nb_{L_n,n}=\frac89.
$$

This proves the full second-order convergence profile, not just $O(n^{-2})$.
It gives **no improvement below $8/9$** and no new Sidon upper-bound record.
The $2\sqrt2/3$ barrier and symmetric sharpness are Akwei's results; this note
independently derives the exact formula for the explicit recurrence used by the
programme's certificate.

The argument is specific to this centred-uniform family and its renewal
boundary. It does not claim a new universal lower-bound proof. The universal
inequality $ab\ge8/9$ is Akwei's Theorem 4.4/Corollary 4.5; an independent
check is in member m1's `REPORT.md`.

## 1. The exact discrete problem

Fix $n\ge1$, put $m=2n$, and for $1\le\ell\le n$ set

$$
 p_i^{(\ell)}=\frac1{2\ell}\quad(n-\ell\le i<n+\ell),
 \qquad p_i^{(\ell)}=0\ \text{otherwise},
$$

with

$$
 \lambda_\ell=\frac{4\ell^3}{n^4}\quad(\ell<n),\qquad
 \lambda_n=\frac{2n-1}{n^2}.
$$

These are probability kernels and $\sum_\ell\lambda_\ell=1$. Since
$\sum_i(p_i^{(\ell)})^2=1/(2\ell)$,

$$
 a_n=m\sum_\ell\lambda_\ell\sum_i(p_i^{(\ell)})^2
 =n\sum_\ell\frac{\lambda_\ell}{\ell}
 =\frac{4n^2-1}{3n^2}. \tag{2}
$$

For the infinite-boundary problem, real weights
$w_j^{(\ell)}$, $j\ge0$, must satisfy

$$
 C_q:=\sum_\ell\lambda_\ell\sum_i p_i^{(\ell)}w_{q+i}^{(\ell)}
 \ge1\qquad(q\ge0). \tag{3}
$$

Write $e_j=w_j-1$ and define the convergent sums

$$
 U=\frac1m\sum_\ell\lambda_\ell\sum_{j\ge0}e_j^{(\ell)},\qquad
 Q=\frac1m\sum_\ell\lambda_\ell\sum_{j\ge0}(e_j^{(\ell)})^2,
 \qquad F=Q+2U. \tag{4}
$$

With truncation at depth $L$, the usual finite coefficient is $b=1+2F$;
the same formula defines $b_\infty$ here. The infinite problem is the limit of
the finite problems, as verified in Section 6.

## 2. The renewal sequence and its generating function

Ignore only the fixed-point floors in the constructor and let $x_k=V_k/D$.
The recurrence is exactly

$$
 x_0=\frac{n^2}{2n-1},\qquad
 (2n-1)x_k=2\sum_{j=\max(0,k-n+1)}^{k-1}x_j
 +\mathbf1_{k\ge n}x_{k-n}\quad(k\ge1). \tag{5}
$$

Put $x_j=0$ for $j<0$. Equation (5) can also be written

$$
 (2n-1)x_k=2\sum_{j=\max(0,k-n)}^{k-1}x_j-x_{k-n}.
$$

Define

$$
 T_n(z)=\sum_{j=0}^{n-1}(2n-1-2j)z^j,\qquad
 X_n(z)=\sum_{k\ge0}x_kz^k.
$$

Multiplying (5) by $z^k$ and summing gives the exact rational identity

$$
 \boxed{X_n(z)=\frac{n^2}{(1-z)T_n(z)}}. \tag{6}
$$

For $n=1$ this just says $X_1(z)=1/(1-z)$. For $n\ge2$, partial fractions
show that $x_k-1$ decays exponentially. Indeed, the equivalent denominator
$(2n-1)-2z-\cdots-2z^{n-1}-z^n$ has no zero with $|z|<1$; on $|z|=1$, the
triangle inequality and the nonzero linear term force $z=1$. That zero is
simple, all other zeros lie outside the unit disc, and

$$
 \lim_{z\to1}(1-z)X_n(z)=\frac{n^2}{T_n(1)}=1.
$$

Consequently all the infinite sums below converge, and the boundary weights
constructed next tend to $1$ exponentially along the boundary.

Two elementary values are

$$
 T_n(1)=\sum_{j=0}^{n-1}(2n-1-2j)=n^2,
$$

$$
 T_n'(1)=\frac{n(n-1)(2n-1)}6.
$$

It follows from (6) that the exact centred first moment is

$$
 \begin{aligned}
 Y_n:=\sum_{k\ge0}(x_k-1)
 &=\lim_{z\to1}\left[X_n(z)-\frac1{1-z}\right]\\
 &=\lim_{z\to1}\frac{n^2-T_n(z)}{(1-z)T_n(z)}
 =\frac{T_n'(1)}{T_n(1)}
 =\boxed{\frac{(n-1)(2n-1)}{6n}}. \tag{7}
\end{aligned}
$$

This is a rational expansion at $z=1$, not a floating-point summation.

## 3. Exact covering: a finite Laurent-polynomial identity

For $0\le s<n$ define

$$
 \rho_s=\frac1{n^4}\left(\frac{4n^3-n}{3}
 +\frac{1-6n^2}{3}s+\frac23s^3\right), \tag{8}
$$

and put $\rho_s=0$ for $s\ge n$. Extend by $\rho_{-s}=\rho_s$. If

$$
 \Lambda_n(z)=\sum_{i=0}^{n-1}(2i+1)z^i,
$$

then the Laurent generating function of $\rho$ is

$$
 \mathcal R_n(z):=\sum_{s\in\mathbb Z}\rho_sz^s
 =\frac{\Lambda_n(z)\Lambda_n(z^{-1})}{n^4}. \tag{9}
$$

In particular, $\sum_s\rho_s=1$ and $\rho$ is the autocorrelation of the
probability vector $((2i+1)/n^2)_{i<n}$. The definition in (8) also obeys
the mixture identity

$$
 \sum_{\ell=1}^n\frac{\lambda_\ell}{\ell^2}(\ell-s)_+=\rho_s
 \qquad(s\ge0), \tag{10}
$$

by direct summation of $\ell(\ell-s)$.

Define the unrounded boundary weights, for every $j\ge0$, by

$$
 w_j^{(\ell)}=\frac1\ell
 \sum_{\substack{k\ge0\\n-\ell\le j-2k<n+\ell}}x_k. \tag{11}
$$

They are nonnegative. Substitution into (3), first counting the admissible $i$
for a fixed $k$, gives

$$
 C_q=\sum_{k\ge0}x_k\sum_\ell
 \frac{\lambda_\ell}{2\ell^2}(2\ell-|q-2k|)_+. \tag{12}
$$

At even $q=2s$, equations (10) and (12) yield

$$
 C_{2s}=\sum_{k\ge0}x_k\rho_{s-k}. \tag{13}
$$

The following lemma evaluates (13) in a few algebraic lines.

**Discrete Wiener--Hopf lemma.** If the initial value $x_0$ is arbitrary and
the later $x_k$ follow (5), then every $C_{2s}$ with $s\ge0$ equals
$(2n-1)x_0/n^2$. With the normalization in (5), $C_{2s}=1$.

*Proof.* If $A=(2n-1)x_0$, the same recurrence calculation as in (6) gives
$X_n(z)=A/((1-z)T_n(z))$. Direct comparison of coefficients gives

$$
 T_n(z)=z^{n-1}\Lambda_n(z^{-1}). \tag{14}
$$

Hence, by (9),

$$
 X_n(z)\mathcal R_n(z)
 =\frac{A}{n^4}\frac{z^{-(n-1)}\Lambda_n(z)}{1-z}. \tag{15}
$$

Expand $(1-z)^{-1}=1+z+z^2+\cdots$. Since
$z^{-(n-1)}\Lambda_n(z)$ has powers from $-(n-1)$ through $0$, every
nonnegative coefficient in (15) contains all of $\Lambda_n$ and is therefore

$$
 \frac{A}{n^4}\sum_{i=0}^{n-1}(2i+1)=\frac{A}{n^2}.
$$

These coefficients are precisely (13). $\square$

For odd $q$, each function
$d\mapsto(2\ell-|d|)_+$ is linear at an odd integer between its two even
neighbours (including at $d=\pm1$). Thus (12) gives

$$
 C_{2s+1}=\frac{C_{2s}+C_{2s+2}}2=1. \tag{16}
$$

So **all** covering constraints hold with equality. Akwei V6, page 25, reports
exact checks of this discrete renewal statement for small $n$; (14)--(15)
prove it for every $n$.

## 4. The exact cost

The unconstrained interval of integers $k$ in (11) always has $\ell$ elements.
Let $c_{j,\ell}$ be the number remaining after imposing $k\ge0$, and put

$$
 D_\ell=\sum_{j\ge0}(\ell-c_{j,\ell}).
$$

Writing the omitted negative indices as $k=-t$ and changing variables to
$d=j+t$ gives

$$
 D_\ell=\sum_{d=n-\ell}^{n+\ell-1}\left\lfloor\frac d2\right\rfloor
 =\ell(n-1). \tag{17}
$$

Subtract $1$ inside each sum in (11). Each fixed $x_k-1$ occurs for exactly
$2\ell$ values of $j$, so (7) and (17) give

$$
 \sum_{j\ge0}(w_j^{(\ell)}-1)
 =2Y_n-\frac{D_\ell}{\ell}
 =2Y_n-(n-1)=-\frac{n^2-1}{3n}. \tag{18}
$$

Notably, this is independent of $\ell$. Hence

$$
 \boxed{U=\frac{2Y_n-(n-1)}{2n}=-\frac{n^2-1}{6n^2}}. \tag{19}
$$

Next, (11) can be written

$$
 w_j^{(\ell)}=2\sum_i p_i^{(\ell)}x_{(j-i)/2},
$$

where only terms with $j-i\in2\mathbb Z_{\ge0}$ occur. Since the even
covering constraints are active, substitution into $Q+U$ gives

$$
 \begin{aligned}
 Q+U
 &=\frac1m\sum_\ell\lambda_\ell\sum_j e_j^{(\ell)}w_j^{(\ell)}\\
 &=\frac2m\sum_{k\ge0}x_k(C_{2k}-1)=0.
\end{aligned} \tag{20}
$$

Thus $Q=-U$ and $F=Q+2U=U$. Combining (2) and (19) yields

$$
 b_{\infty,n}=1+2U=\frac{2n^2+1}{3n^2},
$$

and (1) follows by multiplication:

$$
 a_nb_{\infty,n}=\frac{(4n^2-1)(2n^2+1)}{9n^4}
 =\frac89+\frac{2n^2-1}{9n^4}.
$$

The excess over $8/9$ is exactly $(2n^2-1)/(9n^4)>0$.

## 5. Optimality among all infinite boundaries

The exact recurrence boundary is not merely feasible. Let $v$ be any other
feasible infinite boundary with finite cost, and put $f=v-1$. Its functional
$F(v)$ is convex. The derivative of $F$ at the renewal boundary $w$ applied to
$f-e$ is

$$
 DF(w)(f-e)=\frac2m\sum_\ell\lambda_\ell\sum_jw_j^{(\ell)}(f_j-e_j).
$$

Using (11) exactly as in (20), this equals

$$
 \frac4m\sum_{k\ge0}x_k
 \big[(C_{2k}(v)-1)-(C_{2k}(w)-1)\big]
 =\frac4m\sum_{k\ge0}x_k(C_{2k}(v)-1)\ge0. \tag{21}
$$

The last inequality uses $x_k\ge0$ and feasibility of $v$. Convexity gives
$F(v)\ge F(w)+DF(w)(f-e)\ge F(w)$. Thus $b_{\infty,n}$ is the exact optimal
infinite-boundary value for the fixed kernels, without any assumption that the
competing weights come from a recurrence.

## 6. Finite-depth truncation and repair

The programme requires finite boundaries. The exact infinite solution can be
approximated as follows. Choose $L$, put $M=Lm$, initially set
$w_j^{(\ell),L}=w_j^{(\ell)}$ for $j<M$ and $w_j^{(\ell),L}=1$ beyond it.
For $q\le(L-1)m$, no affected entry occurs. Only shifts in the last block can
lose covering, and their in-box entries lie in the tail where
$|w_j^{(\ell)}-1|$ is arbitrarily small.

Choose $\eta_L\ge0$ larger than every such tail deviation, with
$\eta_L\to0$ as $L\to\infty$, and add $\eta_L$ to every in-box weight. The
extra in-box covering mass cancels any loss from entries beyond the box, so
all $0\le q\le M$ are feasible. Since the original weights and all deviations
are rational, $\eta_L$ can be chosen rational.

The repair changes $F$ by at most a fixed $n$-dependent multiple of
$L\eta_L+L\eta_L^2$, plus the convergent second-moment tail. Both tend to
zero. This proves

$$
 b_{\mathrm{opt}}(L,n)\downarrow b_{\infty,n}\qquad(L\to\infty), \tag{22}
$$

where $b_{\mathrm{opt}}(L,n)$ is the exact finite-depth optimum. Optimality in
Section 5 gives the lower comparison, and the repaired truncations give the
upper one. Choosing $L_n$ so that $|a_n(b_{L_n,n}-b_{\infty,n})|\le n^{-6}$
gives the finite-certificate convergence statement in the outcome.

## 7. Machine checks and relation to the verified $n=512$ certificate

Two independent checks are included:

```bash
python3 verify_identities.py
python3 reference/verify.py reference/certificate.json
```

The first uses only `Fraction` arithmetic. It checks 460 instances of the even
Wiener--Hopf identity for $1\le n\le10$, including 230 with arbitrary
unnormalized initial values, all 55 triangular boundary deficiencies, and the
exact product formulas. These finite audits support, but do not replace, the
general-$n$ proofs above.

The second is the unchanged independent certificate verifier. Its run here
passed **12,289/12,289** covering inequalities and the exact rational squared
comparison. At $n=512$, (2) agrees with the certificate's exact

$$
 a=\frac{349525}{262144}.
$$

The exact reconstructed finite certificate has

$$
 n^2(ab-8/9)=0.22222384780592333\ldots,
$$

whereas (1) predicts $2/9=0.222222222222\ldots$ in the infinite-depth limit.
The small difference is the finite-$L$ truncation, integer flooring, and repair.
The displayed decimals are diagnostics only; acceptance by `verify.py` uses
integer cross-multiplication and gives
$\sqrt{ab}\le942809491151629/10^{15}$.

## 8. Provenance and limitation

Hou--Zhao, arXiv:2607.01169v3, Theorem 2.1, is the source of the
kernel--boundary framework and the implication from a certificate to
$h(N)\le\sqrt N+\sqrt{ab}\,N^{1/4}+O(1)$. John Akwei, *The limit of
vector-valued smoothing for Sidon sets is $2\sqrt2/3$*, version 16 November
2026, proves the universal bound $ab\ge8/9$ (Theorem 4.4/Corollary 4.5) and
symmetric sharpness at rate $O(n^{-2})$ (Theorem 5.3 and Appendix D). His V6,
page 25, introduces the discrete renewal multiplier used here and records the
clean infinite-box formula after small-$n$ checks.

The contribution of this note is the general-$n$ algebraic proof of that
recurrence statement and the exact coefficient expansion (1). It is not a new
smoothing method, a new kernel family, or a way through the $2\sqrt2/3$ wall.
Carter--O'Bryant--Tao's diameter/window-table results are separate and are not
used in this calculation.
