# The smoothing barrier is exactly $2\sqrt2/3$

## Outcome and status

**PROOF (analytic, independently checked; not a new method).** Every
Hou--Zhao kernel--boundary certificate, with any finite number of symmetric
probability kernels, arbitrary real boundary weights, and any resolution and
boundary depth, satisfies

$$
 ab\ge \frac89,\qquad\text{hence}\qquad \sqrt{ab}\ge \frac{2\sqrt2}{3}.
$$

The proof also applies to the two-sided/asymmetric extension. In fact the
stronger one-parameter inequality

$$
 b\ge \frac{4w}{3}-\frac{aw^2}{2}\qquad(w>0)
$$

holds; $w=4/(3a)$ gives $ab\ge8/9$. Consequently $b>0$ is automatic.

**PROOF (sharpness).** This is not merely a lower bound for a structured
subfamily. Akwei's Appendix D constructs admissible weights for precisely the
centred-uniform symmetric family in the expedition and obtains
$ab\le8/9+O(n^{-2})$. Therefore the infimum over **all** Hou--Zhao
certificates, and already over this symmetric family, is exactly
$2\sqrt2/3$. No alternative kernel family obeying the same covering system can
beat it.

**COMPUTATION (exact rational replay).** The supplied $n=512$ certificate was
replayed independently: all 12,289 covering inequalities pass, its exact
squared coefficient exceeds $8/9$ by

$$
\frac{140738517867880420278715799564515173973078855837}
{166020696663385964544000000000000000000000000000000000},
$$

and $\sqrt{ab}\le942809491151629/10^{15}$. The checks use integers or
`Fraction`, with no floating-point acceptance step. A corrupted certificate is
rejected. See `replay/` and the results below.

This closes Lines 1 and 2 for the stated certificate framework. It does **not**
prove a barrier for arguments using higher-point Sidon information, and it says
nothing about whether $h(N)$ itself can be improved by such an argument.

### Provenance

The barrier and sharpness results are due to **John Akwei**, *The limit of
vector-valued smoothing for Sidon sets is $2\sqrt2/3$*, current version 16
November 2026, Theorem 1, Theorem 4.4, Corollary 4.5, Theorem 5.3 and Appendix
D ([primary source](https://github.com/johnakwei/Science/blob/main/limit_vector_smoothing.pdf)).
The local primary-source snapshot is repository commit
`6142ad44cd053022990be0df695b1ce1f784d0b2`. This is a newer version than the
September "barrier" note cited in the expedition prompt. The paper is an
unrefereed preprint; the argument below records my independent mathematical
check, not a claim that this programme originated the result.

Hou--Zhao originated the framework used here. Carter--O'Bryant--Tao is cited
separately at the end; it is not used as a hypothesis in the barrier proof.

## 1. Exact family covered

Fix $m,L,K\ge1$. For $1\le k\le K$, let $p^{(k)}\in\mathbb R^m$ be a symmetric
probability vector, $\lambda_k\ge0$, $\sum_k\lambda_k=1$, and let
$w^{(k)}\in\mathbb R^{Lm}$, extended by $w_j^{(k)}=1$ for $j\ge Lm$. Assume

$$
\sum_k\lambda_k\sum_{i=0}^{m-1}p_i^{(k)}w_{q+i}^{(k)}\ge1,
\qquad 0\le q\le Lm. \tag{1}
$$

Define

$$
a=m\sum_k\lambda_k\sum_i(p_i^{(k)})^2,\qquad
b=1+2\left(\frac1m\sum_k\lambda_k\sum_{j<Lm}(w_j^{(k)})^2-L\right).
$$

Hou--Zhao, arXiv:2607.01169v3, Theorem 2.1, proves that (1) and $b>0$ imply
$h(N)\le\sqrt N+\sqrt{ab}\,N^{1/4}+O(1)$. Their Theorem 1.2 is the separate
certified coefficient $0.94349\ldots<0.9435$. The theorem below concerns the
optimization problem (1), independently of the Sidon-set application.

No nonnegativity or recurrence condition on $w$ is needed. The proof covers
triangular, asymmetric (in the two-sided extension), multiscale, power-law and
every other kernel choice: they only change an autocorrelation $R$.

## 2. Continuum form and the dual inequality

Read $p^{(k)}$ and $w^{(k)}$ as step functions on cells of width $1/m$, with
density $\rho_k=mp^{(k)}$ and boundary profile $\omega_k$. Then
$\omega_k-1\in L^1\cap L^2$ and (1) implies

$$
\sum_k\lambda_k\int_0^1\rho_k(x)\omega_k(u+x)\,dx\ge1\qquad(u\ge0).
$$

At $u=(q+s)/m$, $0\le s<1$, the left side is $(1-s)C_q+sC_{q+1}$, so checking
integer $q$ suffices. The values of $a,b$ are unchanged. This step-function
embedding means that a continuum lower bound applies to every finite
certificate without a limiting argument.

For the two-sided formulation there is a second profile $\omega'_k$ and the
reflected density $\bar\rho_k(x)=\rho_k(1-x)$. The symmetric case is
$\omega'_k=\omega_k$. Define the mixed autocorrelation

$$
R=\sum_k\lambda_k\rho_k*\widetilde\rho_k,\qquad
\widetilde\rho_k(x)=\rho_k(-x).
$$

It is even, nonnegative, supported in $[-1,1]$, has integral $1$, and
$R(0)=a$. Put

$$
G(R)=\int|s|R(s)\,ds,\qquad T(v)=\int_v^\infty R(s)\,ds.
$$

A **multiplier** is a nonnegative measure $\mu=4\,\mathrm{Leb}+\nu$ on
$[0,\infty)$, where $\nu$ is a finite signed measure.

**Dual lemma.** For every continuum certificate,

$$
 b\ge G(R)+\int T\,d\nu-\frac18\iint R(u-v)\,\nu(du)\nu(dv). \tag{2}
$$

*Checked derivation.* Write $e_k=\omega_k-1$ and
$f_k=\mu*\rho_k$. At one end, subtract $\frac12$ times the nonnegative
covering inequality integrated against $\mu$ and complete the square:

$$
2e_k+e_k^2-\frac12e_kf_k
=\left(e_k+1-\frac{f_k}{4}\right)^2-
 \left(1-\frac{f_k}{4}\right)^2.
$$

Doing this at both ends gives

$$
 b-1\ge-\sum_k\lambda_k\int_0^\infty
 \left[\left(1-C_k-\tfrac14\nu*\rho_k\right)^2+
 \left(1-C_{\bar k}-\tfrac14\nu*\bar\rho_k\right)^2\right],
$$

where $C_k(t)=\int_0^t\rho_k$, $C_{\bar k}(t)=\int_0^t\bar\rho_k$, and both
are zero for $t<0$. Expanding the
squares, the two constant terms sum to $1-\mathbb E|X_k-Y_k|$, the cross
terms give $\int T\,d\nu$, and the quadratic terms give the last term of (2).
This uses only Fubini and the covering inequality.

## 3. The renewal multiplier

Let $U$ be the uniform density on $[0,1)$ and
$M=\delta_0+\sum_{j\ge1}U^{*j}=\delta_0+r(x)\,dx$ its renewal measure. Use

$$
\mu_1=2M=2\delta_0+2r(x)\,dx,
\qquad \nu=2M-4\,\mathrm{Leb}=2\delta_0+2g(x)\,dx,
$$

where $g=r-2$. The renewal equation is

$$
r(x)=\mathbf1_{[0,1)}(x)+\int_{\max(0,x-1)}^x r(t)\,dt.
$$

Thus $g(x)=e^x-2$ on $[0,1)$, $g$ decays exponentially and belongs to
$L^1\cap L^2$, and, writing $G(t)=\int_0^tg$,

$$
 g(x)=G(x)-G(x-1)\qquad(x>1). \tag{3}
$$

For completeness, an explicit decay proof in Akwei's Lemma 4.1(b) uses

$$
 g(x)=-\int_0^1v(1-v)\,[g(x-1+v)-g(x-2+v)]\,dv\quad(x\ge2),
$$

which yields $|g(x)|\le3e^{-\kappa x}$, $\kappa=(\log3)/2$. Only some
exponential decay is needed below.

Define

$$
 A(t)=\int_0^\infty g(x)g(x+t)\,dx,\qquad
 h(s)=2s+\nu([0,s])-\frac14\int\nu(du)\nu(d(u+s)).
$$

The key weight computation is

$$
 h(s)=\frac83\quad(0<s<1),\qquad
 h(s)=\frac83+M([0,s-1])\ge\frac{11}{3}\quad(s>1). \tag{4}
$$

The second identity is a useful simplification of the proof in the preprint;
it avoids any numerical comparison on $[1,3/2]$.

### 3.1 Exact verification of (4)

On $0<t<1$, differentiating the renewal equation (with the jump at $1$ kept)
gives

$$
 A'(t)=A(t)-A(1-t)+e^{1-t}+4t-4. \tag{5}
$$

For $D(t)=A(t)-A(1-t)$ this gives
$D'(t)=e^t+e^{1-t}-4$, $D(1/2)=0$, hence

$$
D(t)=e^t-e^{1-t}-4t+2,
\qquad A'(t)=e^t-2.
$$

So $A(t)=e^t-2t+C$ on $[0,1]$.

To fix $C$, and also to handle the tail, use the following elementary delay
fact. If

$$
F'(t)=F(t)-F(t-1)\quad(t>1),\qquad F(t)\to0,
$$

then

$$
\Phi_F(t)=F(t)-\int_{t-1}^tF,\qquad
\Psi_F(t)=\int_{t-1}^t(s-t+1)F(s)\,ds
$$

satisfy $\Phi_F'=0$ and $\Psi_F'=\Phi_F$. Hence $\Phi_F$ is constant and
$\Psi_F$ is linear; both are identically zero because $F(t)\to0$.

For $t>1$, $A'(t)=A(t)-A(t-1)$, and $A(t)\to0$ by Cauchy--Schwarz and
exponential decay. The delay fact therefore gives $\Psi_A(1)=0$. Directly,

$$
0=\int_0^1sA(s)\,ds=\frac13+\frac C2,
$$

so $C=-2/3$ and

$$
 A(t)=e^t-2t-\frac23\quad(0\le t\le1),
 \qquad A(0)=\int_0^\infty g^2=\frac13. \tag{6}
$$

Now $\ell=\int_0^\infty g$ exists. Since $G-\ell$ tends to zero and satisfies
the same delay equation for $t>1$, the delay fact yields

$$
\ell=2\int_0^1sG(s)\,ds=-\frac13.
$$

Here $G(s)=e^s-1-2s$ on $[0,1]$. Furthermore
$B=A-G-1/3$ tends to zero and satisfies the delay equation. The preceding
computations give $\Psi_B(1)=0$, so the delay fact gives $B\equiv0$:

$$
 A(t)=G(t)+\frac13\qquad(t>1). \tag{7}
$$

Finally,

$$
 h(s)=2s+2+2G(s)-g(s)-A(s). \tag{8}
$$

For $0<s<1$, substitute $g,G,A$ above: every exponential and linear term
cancels except $8/3$. For $s>1$, use (3) and (7):

$$
h(s)=2s+\frac53+G(s-1)
=\frac83+\left(1+\int_0^{s-1}r\right)
=\frac83+M([0,s-1]).
$$

This proves (4). `symbolic_audit.py` checks every displayed algebraic
cancellation and the two definite integrals exactly.

## 4. The universal comparison $ab\ge8/9$

Scale the multiplier: for $w>0$ put

$$
\mu_w=2w\delta_0+2r(u/w)\,du,\qquad \nu_w=\mu_w-4\,\mathrm{Leb}.
$$

Applying (2), using evenness of $R$ and Fubini, its right side is

$$
\int_0^\infty R(s)\left[2s+\nu_w([0,s])
-\frac14\int\nu_w(du)\nu_w(d(u+s))\right]ds-\frac{w^2}{2}R(0).
$$

The bracket is $w\,h(s/w)$, hence at least $8w/3$ by (4). Since
$R\ge0$ and $\int_0^\infty R=1/2$,

$$
 b\ge\frac{8w}{3}\cdot\frac12-\frac{w^2a}{2}
 =\frac{4w}{3}-\frac{w^2a}{2}.
$$

Set $w=4/(3a)$ to obtain $b\ge8/(9a)$. Both sides are positive, so

$$
\boxed{ab\ge8/9}.
$$

No assumption beyond the covering framework entered: symmetry is not needed,
arbitrary finite mixtures are handled by $R$, and the boundary profiles can be
real-valued.

## 5. Why the bound is sharp inside the symmetric framework

For $n\ge1$, $m=2n$, take the expedition's kernels and weights

$$
p_i^{(\ell)}=\frac1{2\ell}\mathbf1_{[n-\ell,n+\ell)}(i),\qquad
\lambda_\ell=\frac{4\ell^3}{n^4}\ (\ell<n),\qquad
\lambda_n=\frac{2n-1}{n^2}.
$$

They satisfy $\sum\lambda_\ell=1$ and, exactly,

$$
 a_n=\sum_{\ell<n}\frac{4\ell^2}{n^3}+\frac{2n-1}{n^2}
 =\frac43-\frac1{3n^2}. \tag{9}
$$

Let $T_h(s)=(h-|s|)_+/h^2$. Their mixed autocorrelation is
$R_n=\sum_\ell\lambda_\ell T_{\ell/n}$, which is exactly the autocorrelation
of the cell-average discretization of $2x$ at mesh $1/n$. If
$R_*(s)=\frac23(1-|s|)^2(2+|s|)$ is the autocorrelation of $2x$, then
$E=R_n-R_*$ has integral zero and $|E|\le3/n^2$.

Akwei's Appendix D uses these kernels as follows; I checked the construction
step by step.

1. Put $\omega_\ell=\frac14\mu_1*\rho_\ell$ and
   $\Delta=\frac14\mu_1*R_n-1=\frac14\mu_1*E$. Substitution gives covering
   sum $1+\Delta(u)$. The multiplier identity $\frac14\mu_1*R_*=1$ and
   exponential decay of $g$ give
   $|\Delta(u)|\le C_2\varepsilon e^{-\kappa(u-1)_+}$, where
   $\varepsilon=3/n^2$ and $C_2=\max(5/2,C_0)$.
2. Add the same decaying repair
   $\eta(t)=\beta e^{-\kappa(t-2)_+}$, $\beta=C_2\varepsilon$, to every
   profile. Since $\rho_\ell$ is supported in $[0,1]$, the repair raises the
   covering sum by at least $\eta(u+1)$, exactly cancelling the lower bound
   for $\Delta$. The increments to $b$ are $O(n^{-2})$.
3. Average the repaired profiles over the $m$ cells. Because the kernels are
   cell-constant, every covering sum at $u=q/m$ is preserved. Cell averaging
   does not increase squared energy.
4. At depth $L$, replace the profile by $1$ outside the box and add an
   $O(e^{-\kappa L})$ increment inside. The last $m$ shifts are covered
   because every remaining in-box cell has profile within that increment of
   $1$. The additional cost is $O(Le^{-\kappa L})$.

Before truncation, the dual identity evaluates the un-repaired cost as

$$
 B(R_n,\mu_1)=\frac43-\frac{a_n}{2}=\frac23+\frac1{6n^2}.
$$

Thus the steps above give
$b=2/3+O(n^{-2})+O(Le^{-\kappa L})$. Taking
$L=\max(L_0,\lceil(3/\kappa)\log(n+1)\rceil)$ yields

$$
 a_nb\le\frac89+O(n^{-2}).
$$

Akwei's Proposition D.7 also gives an entirely explicit version:
$L=2\lceil3\log_3(n+1)\rceil+16$ and

$$
 a_nb\le\frac89+\frac{482}{n^2}+\frac{629}{n^4}. \tag{10}
$$

Together with the universal lower bound this proves
$\gamma^*_{\rm sym}=2\sqrt2/3$, with squared gap $O(n^{-2})$. The explicit
constants in (10) are very lossy and are not the observed optimal-boundary
convergence constant; no such numerical value is needed for the conclusion.

## 6. Exact certificate replay

Run from this directory:

```bash
python3 replay/verify.py replay/certificate.json
python3 replay/exact_checks.py
python3 symbolic_audit.py
```

The first two commands use only the Python standard library. Outputs are saved
in `replay/exact-checks-result.json` and `symbolic-audit-result.json`.

* Certificate SHA-256:
  `fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab`.
* Covering constraints: **12,289/12,289** pass; minimum cover is exactly $1$.
* Energy:

  $$a=\frac{349525}{262144}=\frac43-\frac1{3\cdot512^2}.$$

* Exact squared coefficient:

  $$\gamma^2=\frac{16397121480910475645380030968422173835019330342095093}
  {18446744073709551616000000000000000000000000000000000}.$$

* Exact integer cross-multiplication gives
  $\gamma\le942809491151629/10^{15}$.
* Setting the first renewal numerator to zero is rejected at covering shift
  zero.

This is a replay of the expedition's certificate, not a new upper-coefficient
claim. The analytic inequality $ab\ge8/9$ is a proof, not a finite LP
certificate; the symbolic script audits its algebra but is not a Lean
formalization.

## 7. Relation to COT and to finer ledgers

Carter--O'Bryant--Tao, *On the diameter and distribution of Sidon sets*,
arXiv:2610.36207v1, proves

$$
\operatorname{diam}(A)\ge k^2\left(\frac1{1+0.945/\sqrt k}
-\frac{0.945}{\sqrt k}\right)-1
$$

and hence $k\le\sqrt N+0.945N^{1/4}+0.447$. For $k\ge483$ it gives the
stronger $k\le\sqrt N+0.94304N^{1/4}+0.44466$. These are diameter/WT-triple
results, not the Hou--Zhao certificate theorem, and are not used above.

The present barrier theorem settles the optimization targeted by Lines 1--2.
It does not by itself rule out retaining higher-point collision identities,
$r$-subset compatibility, or support-size ledgers. Those leave the certificate
class defined by (1). A claimed improvement from such a ledger would still
require a new proof and an exact rational certificate. Likewise, this report
makes no $N^\varepsilon$ statement.

Two harmless typographical issues in the current preprint are worth recording:
the proof of Theorem 4.4 prints "$\mu=2\mu_w$" although the following formula
and the scaling use $\mu=\mu_w$; Corollary D.2 prints an $O(n^{-2})$ bound for
$\gamma^*_{\rm sym}$ when the displayed bound is for its square. Neither
affects the derivations above.
