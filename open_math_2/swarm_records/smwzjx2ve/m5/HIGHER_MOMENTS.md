# Dual higher moments in Hou--Zhao smoothing

## Outcome and scope

**PROOF (a generalized finite inequality).** The covering step can be combined
with an $L^p$ norm for any $1<p<2$, rather than only with Cauchy--Schwarz.
Interpolating between $L^1$ and $L^2$ gives the same quadratic energy as before,
but changes the boundary norm.  For a probability-kernel system, put
$r=p/(p-1)>2$ and define

$$
S_r=\sum_\ell\lambda_\ell\|Q_\ell\|_r^r,\qquad
 b_r=1+2\left(\frac1m\sum_\ell\lambda_\ell
       \sum_{0\le j<Lm}|w_j^{(\ell)}|^r-L\right).
$$

Then $S_r=N+b_rH-1$, and the usual covering and energy hypotheses imply

$$\boxed{k^2\le(N+b_rH-1)\left(1+\frac{a(k-1)}H\right)}.\tag{1}$$

For fixed $b_r>0$, the same choice $H\asymp N^{3/4}$ therefore gives
$k\le\sqrt N+\sqrt{ab_r}\,N^{1/4}+O(1)$.  At $r=2$ this is exactly the
Hou--Zhao bound.

**PROOF (a precise no-go for $p>2$).** Directly replacing Cauchy--Schwarz by
higher $L^p$ moments cannot even recover the square-root leading term.  Indeed
$0\le u_\ell\le1$, so $\sum_\ell\lambda_\ell\|u_\ell\|_p^p\le E$, and Hölder
only yields $k^p\le S_{p/(p-1)}^{p-1}E$.  With $S=O(N)$ and $E=O(1)$ this gives
$k=O(N^{1-1/p})$, whose exponent is strictly larger than $1/2$.

**PROOF (universal comparison, but not an $8/9$ proof for the new norm).**
For every real boundary weight and every $r\ge2$, convexity of
$y\mapsto y^{r/2}$ at $y=1$ gives
$|w|^r=(w^2)^{r/2}\ge1+\frac r2(w^2-1)$.  Summing over the same covering system
thus gives
$$b_r\ge1+\frac r2(b_2-1),\qquad
 ab_r\ge\left(1-\frac r2\right)a+\frac r2ab_2
 \ge\left(1-\frac r2\right)a+\frac{4r}{9}.$$
The last step uses Akwei's $ab_2\ge8/9$.  This comparison holds for arbitrary
finite covering systems, but is too weak to establish $ab_r\ge8/9$ when $r>2$.

**COMPUTATION (exact rational, tested family only).** On the expedition's
$n=512$ certificate, the original cubic coefficient is

$$b_3=0.81178228987925557949\ldots,\qquad
 ab_3=1.08237535427111361093\ldots.$$

The feasible common smoothing $w\mapsto1+\frac35(w-1)$ lowers this to

$$b_3=0.71934589014464454619\ldots,\qquad
 ab_3=0.95912693883059267047\ldots>\frac89.$$

All 12,289 original and 12,289 transformed covering inequalities, the affine
cover identities, and both exact comparisons with $8/9$ are checked in
`replay/verify_higher_moments.py`.  These are decimals for readability only;
the script stores and compares the corresponding rationals.

This does **not** prove $\inf ab_r\ge8/9$ for $r\ne2$, and does not claim that
the displayed cubic coefficients are optimal.  Akwei's general quadratic
barrier does not itself assert a lower bound for the new quantity $b_r$.
A proof of the corresponding dual inequality for $b_r$, or a full cubic
boundary optimization, remains open.

## 1. Derivation of (1)

Use the notation of the verified certificate proof.  Let
$u_\ell=1_A*K_\ell$, let $Q_\ell$ be the boundary-weighted test function on
$J=\{0,\dots,N+H-2\}$, and set

$$E=\sum_\ell\lambda_\ell\|u_\ell\|_2^2
 \le1+\frac{a(k-1)}H.$$

Introduce a finite product measure on pairs $(\ell,n)$, with mass
$\lambda_\ell$ at $\ell$ and counting measure at $n$, and write
$F(\ell,n)=u_\ell(n)$ and $G(\ell,n)=Q_\ell(n)$.  Then

$$\|F\|_1=k,\qquad \|F\|_2^2=E,\qquad \int GF\ge k.$$

For $1<p<2$ and $r=p/(p-1)$ express $1/p$ as a convex combination of $1$ and
$1/2$.  Log-convexity of $L^p$ norms gives

$$\|F\|_p\le\|F\|_1^{2/p-1}\|F\|_2^{2-2/p},$$

hence

$$\|F\|_p^p\le k^{2-p}E^{p-1}.$$

On the other hand, Hölder and the covering give

$$k^p\le\|G\|_r^p\|F\|_p^p
 =S_r^{p-1}\|F\|_p^p
 \le S_r^{p-1}k^{2-p}E^{p-1}.$$

Taking the $(p-1)$-st root after rearrangement yields $k^2\le S_rE$.  The
boundary sites occur at both ends, each macro weight occupies $h$ sites, and
all other weights equal one.  Thus

$$S_r=N+H-1-2LH+2h\sum_\ell\lambda_\ell
 \sum_{0\le j<M}|w_j^{(\ell)}|^r=N+b_rH-1,$$

which proves (1).  The interpolation is an identity of norms, with no appeal
to Sidon collisions; the Sidon hypothesis enters only in the same energy
input $E$ as at $r=2$.

For example, $r=3$, $p=3/2$ gives
$\|F\|_{3/2}^{3/2}\le k^{1/2}E^{1/2}$, and Hölder rearranges directly to
$k^2\le S_3E$.

For $r=3$, the pointwise comparison has the integral-factor form
$2x^3-3x^2+1=(x-1)^2(2x+1)\ge0$ for $x\ge0$.
At $a=4/3$ and $ab_2=8/9$, the resulting lower bound is only
$ab_3\ge2/3$, so the gap in the exact finite computations cannot be closed by
this comparison alone.

## 2. Exact finite checks

The certificate is the centred-uniform $n=512$ certificate from Akwei's
Appendix D family, with the independently constructed rational boundary weights
used by the expedition.  Its SHA-256 is
`fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab`.
The replay independently reconstructs every $W_j^{(\ell)}$, its first three
moments, and every shifted covering sum using integers.

For the transformed check, define

$$W'_j=2D+3W_j,\qquad w'_j=\frac{W'_j}{5D}
 =1+\frac35(w_j-1),$$

with the same formula at the tail $W_j=D$.  If $C_q$ is an original covering
sum, linearity and $\sum\lambda_\ell=1$ give
$C'_q=\frac25+\frac35C_q$.  The verifier checks both this affine identity and
the transformed covering numerator directly at every $q$; it does not infer
feasibility from a floating-point optimization.

The exact squared $L^2$ coefficient remains

$$ab_2-\frac89=
\frac{140738517867880420278715799564515173973078855837}
{166020696663385964544000000000000000000000000000000000}>0.$$

The exact transformed cubic value and its positive difference from $8/9$ are
recorded in `replay/higher-moments-result.json`.  No coefficient below $8/9$ is
claimed.

## 3. Rejected shortcuts and remaining obstruction

* Minimizing the quadratic objective separately in each scale produced an
  infeasible floating-point candidate with apparent $ab_2\approx0.83806$ but
  minimum covering approximately $0.965122<1$.  Scale-dependent interpolation
  between two feasible boundary vectors is not automatically a convex
  combination of the two full vectors.  This candidate was rejected.
* A common rescaling is feasible, but at $r=2$ its optimum leaves the original
  coefficient essentially unchanged.  A constrained numerical quadratic solve
  likewise returned scale rescalings extremely close to one.  These solver
  results are diagnostics, not certificates, and are not used above.
* Consequently, a higher-dual-norm improvement requires genuine reoptimization
  of the covering system, or a proof relating $b_r$ to the renewal dual.  It
  cannot be obtained just by substituting a cubic norm into the old weights.

This is a scoped no-go for norm interpolation, not a no-go for every use of
higher-point Sidon information.  In particular, location-sensitive collision
ledgers or restrictions on actual Sidon difference configurations are outside
its scope.

## 4. Provenance

Hou--Zhao, arXiv:2607.01169v3, Theorem 2.1, originated the vector smoothing
bound $k^2\le(N+bH-1)(1+a(k-1)/H)$ used here.  The centred-uniform kernel and
mixing family is Akwei's Appendix D construction, not a new kernel family from
this work.  Akwei's 16 November 2026 preprint, Theorem 1 and Corollary 4.5,
proves $ab_2\ge8/9$ for all certificates of this covering type, and Appendix D
proves sharpness $ab_2\le8/9+O(n^{-2})$ in the centred-uniform family.  The
present note examines whether changing the dual norm escapes that quadratic
optimization; it does not claim to weaken Akwei's theorem.

For comparison, Carter--O'Bryant--Tao, arXiv:2610.36207, prove their Sidon
 diameter bound with $k\le\sqrt N+0.945N^{1/4}+0.447$ (and the stated stronger
finite-$k$ refinement).  That diameter/WT-triple theorem is not used in the
interpolation proof or computations here.

## Replay

From this directory:

```bash
python3 replay/verify_higher_moments.py
```

The script uses only the Python standard library and exits nonzero on any
failed covering, affine identity, moment, or exact comparison.  Its JSON output
is already saved at `replay/higher-moments-result.json`.
