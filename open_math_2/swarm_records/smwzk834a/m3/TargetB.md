# Target B — Chebyshev/Pincherle fence note

**Status: PROOF in Lean.** This note is the mathematical source; `TargetB.lean` is the check.
It does not claim a prize result, an $h(N)$ bound, the $2\sqrt2/3$ barrier, or a proof of Akwei's certificate mechanism.

## General principle, before the Lean encoding

For $c\in\mathbb R$, consider
$$x_{\ell+2}=c x_{\ell+1}-x_\ell.$$
Its solution space is determined by $(x_0,x_1)$. Two solutions are independent exactly when their initial Casoratian is nonzero; the Casoratian is constant because the state transition has determinant $1$.

To make “$Z$ is infinitely smaller than $D$” meaningful even when $D_\ell$ vanishes, the Lean development uses the projective ratio
$$\frac{|Z_\ell|}{|Z_\ell|+|D_\ell|}\longrightarrow0.$$
A minimal solution is nonzero and has this limit against every independent solution. This avoids Lean's total convention $a/0=0$, which would otherwise create spurious convergence.

For $c>2$, put
$$d=\frac{c+\sqrt{c^2-4}}2,\qquad s=\frac{c-\sqrt{c^2-4}}2.$$
Then $d+s=c$, $ds=1$, $1<d$, and $0<s<1$. Every solution is $Ad^\ell+Bs^\ell$, and $s^\ell$ is minimal. For $c<-2$, the roots are $-d(-c)$ and $-s(-c)$, with the corresponding alternating-sign statement.

For $|c|<2$, write $c=2\cos\theta$, $\theta=\arccos(c/2)$. Every real solution is
$$x_\ell=A\cos(\ell\theta)+B\sin(\ell\theta).$$
Such solutions are bounded. If a projective ratio tended to zero, boundedness would force the numerator solution and its shift to tend to zero; their constant nonzero Casoratian would then tend to zero, a contradiction. Hence **no nonzero solution is minimal**.

For $|c|=2$, write $\sigma=c/2\in\{\pm1\}$. Every solution is
$$x_\ell=(A+B\ell)\sigma^\ell.$$
The root power $\sigma^\ell$ is minimal against every independent solution, because independence forces the comparison's $B$ to be nonzero. Against the basis $D_\ell=\ell\sigma^\ell$, its projective ratio is exactly $1/(\ell+1)$, exposing polynomial rather than geometric degeneration.

## Chebyshev and continued-fraction statements

The recursively defined normalized share satisfies $t_0=2$, $t_1=c$ and
$$t_\ell(c)=2T_\ell(c/2).$$
The sequence $u_\ell(c)=U_\ell(c/2)$ has $u_0=1$, $u_1=c$ and the same recurrence. Its Sylvester/Casoratian determinant is
$$u_nu_{n+2}-u_{n+1}^2=-1.$$

For $n\ge1$, $\operatorname{conv}_n(c)=u_n(c)/u_{n-1}(c)$. For $c>2$ and $q=s/d$,
$$\operatorname{conv}_n(c)=d\frac{1-q^{n+1}}{1-q^n},\qquad
|\operatorname{conv}_n(c)-d|\le d q^n.$$
Thus $\operatorname{conv}_n(c)\to d$ geometrically. Alternating signs give the analogous negative-$c$ theorem. Inside the bound,
$$u_n(2\cos\theta)\sin\theta=\sin((n+1)\theta),$$
so defined convergents have the usual sine-ratio form. If a real limit $L$ existed with **every denominator nonzero**, then $L^2=cL-1$, impossible when $|c|<2$. The nonconvergence theorem therefore explicitly assumes $\forall n,u_n(c)\ne0$; it does not hide zero denominators using Lean's division-by-zero convention. The separate sine-ratio theorem states its nonzero hypotheses.

At the boundary, $u_n(2\sigma)=(n+1)\sigma^n$, so for $n\ge1$,
$$\operatorname{conv}_n(2\sigma)=\sigma\frac{n+1}{n},\qquad
|\operatorname{conv}_n(2\sigma)-\sigma|=\frac1n.$$

## Erdős-programme interpretation: candidate barrier skeleton only

The proven fence is the following mechanism, not an application of it: distinct real roots give geometric separation, conjugate unit-modulus roots give no minimal direction, and a double root leaves only polynomial separation. **Conjecture to check:** Akwei's certificate-renewal recurrence may have a proved reduction to this constant three-term form near a $|c|=2$ degeneration, which could explain polynomial losses near the $2\sqrt2/3$ barrier. Neither that reduction nor the numerical barrier is proved here.

## Declaration map

- `share_eq_two_T`, `u_eq_U`, `u_casoratian`: Chebyshev and determinant identities.
- `exists_minimal_of_two_lt_abs`: both outside signs, explicit reciprocal roots and minimality.
- `convergent_tendsto_dominant`, `convergent_error_bound`, and their `_neg` versions: geometric Pincherle convergence.
- `solution_eq_trigonometric`, `no_minimal_of_abs_lt`: all inside solutions and strong non-minimality.
- `convergent_not_tendsto_of_abs_lt`, `u_mul_sin`, `convergent_eq_sin_ratio`: qualified continued-fraction non-settling and sine form.
- `solution_eq_boundary`, `minimal_of_abs_eq_two`, `boundary_root_projective_ratio`: double-root degeneration.
- `convergent_tendsto_of_abs_eq_two`, `convergent_error_of_abs_eq_two`: boundary limit and exact $1/n$ error.

## Verification

The VM actually provides **Lean 4.35.0** (rather than the version named in the expedition prompt) with Mathlib on `LEAN_PATH`; no elan operations were used. `TargetB.lean` compiles with `lean TargetB.lean`. It has no `sorry`, no `admit`, and no new `axiom` declaration. Every definition and theorem is audited with `#print axioms`; all 61 declaration-audit lines list only `propext`, `Classical.choice`, and `Quot.sound`.

Run `./verify.sh`. It replays the main file and four false controls. Each control is a complete standalone file and was observed to fail only at its marked wrong claim:

1. `WrongInsideDirection.lean`: falsely grants geometric minimality for $|c|<2`.
2. `WrongOutsideDirection.lean`: falsely denies minimality for $c>2$.
3. `WrongBoundaryError.lean`: changes the exact error $1/n$ to $1/(n+1)$.
4. `WrongChebyshevFactor.lean`: drops the factor $2$ from $t_\ell=2T_\ell(c/2)$.
