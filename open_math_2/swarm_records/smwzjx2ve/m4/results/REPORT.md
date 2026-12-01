# Line 1 outcome: alternative kernels cannot cross the smoothing barrier

## Status and provenance

**PROOF (Akwei; independently audited here).** In the discrete and continuum
Hou--Zhao certificate frameworks, including arbitrary finite mixtures and the
two-sided/asymmetric extension, every admissible collection of kernels and
boundary weights satisfies

\[
 ab\ge \frac89,\qquad \sqrt{ab}\ge \frac{2\sqrt2}{3}.
\]

Consequently tents, power-law profiles, two-scale profiles, changes of mixing
weights, and asymmetric kernels **cannot beat the barrier by changing the
kernel family inside this framework**. This is stronger than a table of
unsuccessful examples.

This is not a new result of this expedition. The source is John Akwei, *The
limit of vector-valued smoothing for Sidon sets is $2\sqrt2/3$*, version 16
November 2026, Theorem 1, Theorem 4.4, and Corollary 4.5:
<https://github.com/johnakwei/Science/blob/main/limit_vector_smoothing.pdf>.
The public PDF fetched on 27 November 2026 was byte-identical to the audited
local PDF; its SHA-256 is
`3770c77da9533c307e14b828ed58070421f92271f2f1c50925a6313064d0233a`.
The extracted local text has SHA-256
`f1289c82352f1516227171c3a844756e2dc4047e66a9f5b72b24729d2afcbf22`.
This is an unrefereed preprint, so the derivation below records precisely what
was checked rather than relying on its abstract.

The implication from a finite certificate to a Sidon upper bound is Akwei's
Proposition 2.1, citing Hou--Zhao, Theorem 2.1, arXiv:2607.01169v3. The barrier
proof itself concerns only the certificate optimization problem.

## 1. Scope, exactly

A discrete symmetric certificate has probability vectors $p^{(k)}$ on
$\{0,\ldots,m-1\}$, mixing weights $\lambda_k\ge0$ of sum one, and boundary
weights $w^{(k)}$, extended by one beyond the finite boundary, satisfying

\[
 \sum_k\lambda_k\sum_i p_i^{(k)}w_{q+i}^{(k)}\ge1
 \qquad(0\le q\le Lm).
\]

Its two parameters are

\[
 a=m\sum_k\lambda_k\sum_i(p_i^{(k)})^2,\qquad
 b=1+2\left(\frac1m\sum_k\lambda_k\sum_{j<Lm}(w_j^{(k)})^2-L\right).
\]

Two-sided certificates replace the single boundary system by one for each end
and do not require the kernels to be symmetric. The definitions in Section 2 of
Akwei's manuscript reproduce the same $a,b$ and the two boundary energies.

To prove a bound for all resolutions at once, read each discrete kernel as a
step density on $[0,1]$ and each boundary vector as a step profile on
$[0,\infty)$. At an inter-cell shift the covering sum is a convex combination of
two adjacent discrete covering sums. Thus every discrete certificate becomes a
continuum certificate with the **same** $a,b$ (Akwei, Lemma 2.5). It therefore
suffices to treat continuum probability densities $\rho_k$ on $[0,1]$, two
boundary profiles $\omega_k,\omega_k'$ with
$\omega_k-1,\omega_k'-1\in L^1\cap L^2$, and the corresponding covering
inequalities. Here

\[
 a=\sum_k\lambda_k\int_0^1\rho_k^2,\qquad
 b=1+\sum_k\lambda_k\int_0^\infty(\omega_k^2+\omega_k'^2-2).
\]

Corollary 4.6 of the same source also covers signed finite-dimensional
vector-valued kernels under reflection, normalization, nonnegative aggregate
correlation, and covering hypotheses. No sign hypothesis on individual
coordinates is needed there. This broader statement was not needed for Line 1.

## 2. The dual quadratic bound

Put

\[
 R=\sum_k\lambda_k\rho_k\star\widetilde\rho_k,
 \qquad \widetilde\rho_k(x)=\rho_k(-x).
\]

Then $R$ is even and nonnegative, supported in $[-1,1]$, with

\[
 \int_{\mathbb R}R=1,\qquad R(0)=a.
\]

Define $G=\int_{\mathbb R}|s|R(s)\,ds$ and
$T(v)=\int_v^\infty R(s)\,ds$ for $v\ge0$. A multiplier is a nonnegative measure
on $[0,\infty)$ of the form $\mu=4\,\mathrm{Leb}+\nu$, where $\nu$ is a finite
signed measure.

Write $e_k=\omega_k-1$ and $e_k'=\omega_k'-1$. Subtract $1$ in each covering
inequality, integrate against $\mu/(2)$, and subtract the resulting nonnegative
quantities from $b-1$. On either end, completing the square in the boundary
error gives the pointwise identity

\[
 e^2+(2-F/2)e=(e+1-F/4)^2-(1-F/4)^2,
 \qquad F=\mu\star\rho.
\]

The square is nonnegative and the minimizer is $e=F/4-1$. Expanding the two
ends, the two constants $1-E|X_k-Y_k|$ sum to the contribution $G$ after mixing.
This yields Akwei's Lemma 3.1:

\[
\boxed{\quad b\ge G+\int T\,d\nu-\frac18
 \iint R(u-v)\,\nu(du)\nu(dv).\quad}
\tag{1}
\]

No symmetry or single-kernel assumption enters this step; mixture dependence is
entirely through $R$.

## 3. The renewal identity used in (1)

Let $U$ be uniform density on $[0,1)$, and let
$M=\sum_{j\ge0}U^{*j}$ be its renewal measure. It has an atom of mass one at
zero and a density $r$ on $(0,\infty)$. The renewal equation is
$r=U+U\star r$. In particular,

\[
 r(x)=e^x\quad(0\le x<1),\qquad
 r(x)=e^x-xe^{x-1}\quad(1\le x<2),
\]

and $r(x)=\int_{x-1}^x r(t)\,dt$ for $x\ge1$. Set

\[
 g=r-2,\qquad G_1(t)=\int_0^t g,\qquad
 A(t)=\int_0^\infty g(x)g(x+t)\,dx.
\]

The explicit exponential decay of $g$ (Akwei, Lemma 4.1(b)) makes these
integrals and the differentiations below valid. I checked the following
functional-equation computation from Lemma 4.2.

For $0<t<1$, differentiating $A$ and using the renewal equation gives

\[
 A'(t)=A(t)-A(1-t)+e^{1-t}+4t-4.
\]

For $D(t)=A(t)-A(1-t)$, it follows that
$D'(t)=e^t+e^{1-t}-4$ and $D(1/2)=0$, hence
$D(t)=e^t-e^{1-t}-4t+2$. Substitution gives $A'(t)=e^t-2$, so
$A(t)=e^t-2t+C$. To determine $C$, use
$A'(t)=A(t)-A(t-1)$ for $t>1$ and the two invariant expressions

\[
 \Phi(t)=A(t)-\int_{t-1}^tA(s)\,ds,\qquad
 \Psi(t)=\int_{t-1}^t(s-t+1)A(s)\,ds.
\]

They satisfy $\Phi'=0$ and $\Psi'=\Phi$. Since $A$ and these integrals vanish at
infinity, $\Phi=\Psi=0$. Evaluating $\Psi(1)$ gives

\[
 0=\int_0^1s(e^s-2s+C)\,ds=\frac13+\frac C2,
\]

so $C=-2/3$. Therefore

\[
\boxed{\quad A(t)=e^t-2t-\frac23\quad(0\le t\le1),\qquad
 \int_0^\infty(r(x)-2)^2\,dx=A(0)=\frac13.\quad}
\tag{2}
\]

Now take $\nu=2M-4\,\mathrm{Leb}=2\delta_0+2g\,dx$ and define

\[
 h(s)=2s+\nu([0,s])-\frac14\int\nu(du)\nu(d(u+s)).
\]

Expanding the atom and density terms gives
$\int\nu(du)\nu(d(u+s))=4g(s)+4A(s)$ and hence

\[
 h(s)=2s+2+2G_1(s)-g(s)-A(s).
\]

On $0<s<1$, $g(s)=e^s-2$ and $G_1(s)=e^s-1-2s$; together with (2), every term
cancels except

\[
 h(s)=\frac83\qquad(0<s<1).
\tag{3}
\]

For completeness beyond the first window, observe that (2) also gives
$A=G_1+1/3$ on $[0,1]$. For $t>1$, both $A$ and $G_1+1/3$ satisfy the same
one-unit delay equation, so this identity persists for all $t>1$ by the method
of steps. Since $g(s)=G_1(s)-G_1(s-1)$, it yields

\[
 h(s)=\frac83+M([0,s-1])\ge\frac{11}{3}\qquad(s>1).
\tag{4}
\]

Thus $h(s)\ge8/3$ for every $s>0$.

## 4. Scaling and the product barrier

For any scale $\sigma>0$, let $M_\sigma$ be the renewal measure of the uniform
law on $[0,\sigma)$, and put $\mu_\sigma=2\sigma M_\sigma$. Equivalently,

\[
 \mu_\sigma(du)=2\sigma\delta_0+2r(u/\sigma)\,du,
 \qquad \nu_\sigma=\mu_\sigma-4\,\mathrm{Leb}.
\]

Applying (1) with $\nu_\sigma$, evenness of $R$, and the scaling calculation for
the autocorrelation of $\nu_\sigma$ gives

\[
 b\ge \int_0^\infty R(s)\,\sigma h(s/\sigma)\,ds
       -\frac{\sigma^2a}{2}
 \ge \frac{4\sigma}{3}-\frac{\sigma^2a}{2}.
\tag{5}
\]

The second inequality uses $R\ge0$, $\int_0^\infty R=1/2$, and (3)--(4).
Finally $a>0$, and the concave quadratic in $\sigma$ has its maximum at

\[
 \sigma=\frac{4}{3a},\qquad
 \frac{4\sigma}{3}-\frac{\sigma^2a}{2}=\frac{8}{9a}.
\]

Hence every continuum or discrete certificate, symmetric or two-sided, obeys

\[
 b\ge\frac{8}{9a},\qquad \boxed{ab\ge\frac89}.
\]

This proof uses arbitrary finite mixtures and does not presume any special
support, profile, or boundary recurrence. It is a universal obstruction to all
Line 1 variations inside the stated framework, not merely numerical barrier
evidence.

## 5. Sharpness and the existing exact certificate

**Published sharpness statement (not originated here).** Akwei's Theorem 1(b)
identifies the continuum two-sided extremal density $\rho(x)=2x$. Theorem 5.3
and Appendix D prove sharpness within the original symmetric framework using
centred uniform kernels, with $ab\le8/9+C/n^2$. I audited the lower-bound
sections above in detail; the full Appendix D construction is cited here as the
source's sharpness theorem, not claimed as a new proof in this report.

For the supplied centered-uniform family with $m=2n$ and mixing weights
$\lambda_\ell=4\ell^3/n^4$ ($\ell<n$),
$\lambda_n=(2n-1)/n^2$, direct summation gives

\[
 a=\frac43-\frac1{3n^2}.
\]

**COMPUTATION (exact rational replay).** `check_barrier.py` independently
replays the supplied $n=512,m=1024,L=12,D=10^{18}$ certificate. It passes all
12,289 covering inequalities and obtains

\[
 a=\frac{349525}{262144},
\]

\[
 ab=\frac{16397121480910475645380030968422173835019330342095093}
 {18446744073709551616000000000000000000000000000000000}
 >\frac89.
\]

Exactly,

\[
 ab-\frac89=
 \frac{140738517867880420278715799564515173973078855837}
 {166020696663385964544000000000000000000000000000000000},
\]

and $512^2(ab-8/9)=0.22222384780592332459\ldots$ informationally. This agrees
with the sharp $n^{-2}$ convergence profile and with the limiting coefficient
$2/9=0.222222\ldots$. The exact dual slack $b-8/(9a)$ is also positive. A
negative control with the first renewal numerator set to zero is rejected at
shift zero. See `barrier_replay.json`; all acceptance decisions use integers
and `Fraction`, with decimal formatting only after acceptance.

The replayed certificate has SHA-256
`fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab`.

## 6. Consequences and limits

* There is no reason to spend further Line 1 computation trying to get
  $ab<8/9$ from tents, power laws, two-scale mixtures, asymmetry, or larger
  $n$. Such a numerical result would indicate an indexing or feasibility bug.
* Optimization can still improve the finite-size gap above $8/9$, and the
  source notes that the bounded-number-of-symmetric-kernels question is finer
  than the universal infimum. Neither possibility contradicts the barrier.
* The statement is not a lower bound on arbitrary future Sidon upper-bound
  methods. It applies exactly to the discrete/continuum certificates above (and
  the separately stated signed vector-valued extension).
* The existing Sidon coefficient $0.942809491151629$ is above the floor; this
  computation is not a claim of a new research record. Hou--Zhao originated the
  vector-valued framework, Akwei's current preprint proves its limit, and the
  distinct Carter--O'Bryant--Tao method and its coefficient are not reproved
  here.

No $N^\varepsilon$ claim is made.

## Replay

```bash
python3 results/check_barrier.py
```

The script writes `results/barrier_replay.json`, uses only the Python standard
library, and requires no floating-point package or network access. It imports
`verify_certificate.py`, the standalone covering/norm verifier, and reads
`results/certificate.json`.
