# Target B — Chebyshev/Pincherle fence and independent audit

Status labels below are **PROOF** (checked in Lean) or **CONJECTURE** (the proposed prize connection). No claim about $h(N)$ or a solution of the Erdős prize problem is made.

## General mathematics first

For a real sequence $x_\ell$ consider

$$x_{\ell+2}=c x_{\ell+1}-x_\ell.$$

Its Casoratian $x_\ell y_{\ell+1}-x_{\ell+1}y_\ell$ is constant for every pair of solutions. Two solutions are independent exactly when this constant is nonzero. “Minimal” must refer to a **nonzero** solution $Z$ whose projective ratio to every independent solution $D$ tends to zero:

$$\frac{|Z_\ell|}{|Z_\ell|+|D_\ell|}\longrightarrow0.$$

Without nonzeroness, the zero sequence satisfies the universal definition vacuously, and the assertion that no minimal solution exists inside the circle is false.

The normalized prime-trace sequence has $t_0=2$, $t_1=c$ and the same recurrence. Thus

$$t_\ell(c)=C_\ell(c)=2T_\ell(c/2),$$

where $C$ is Mathlib's rescaled first-kind Chebyshev polynomial. Put $u_\ell(c)=S_\ell(c)=U_\ell(c/2)$. Then $u_0=1$, $u_1=c$, and

$$u_{\ell+2}=c u_{\ell+1}-u_\ell,\qquad u_{\ell+1}^2-u_\ell u_{\ell+2}=1.$$

The continued-fraction ratio in the paper is $R_n=u_n/u_{n-1}$ for $n\ge1$, not $u_{n-1}/u_n$.

### Outside: $|c|>2$

Let $\Delta=\sqrt{c^2-4}>0$. For $c>2$, take

$$\lambda_d=\frac{c+\Delta}{2},\qquad \lambda_s=\frac{c-\Delta}{2}.$$

For $c<-2$ the dominant and subordinate formulas exchange:

$$\lambda_d=\frac{c-\Delta}{2},\qquad \lambda_s=\frac{c+\Delta}{2}.$$

In both signs, $\lambda_d+\lambda_s=c$, $\lambda_d\lambda_s=1$, and $|\lambda_s|<1<|\lambda_d|$. Every solution is $A\lambda_d^\ell+B\lambda_s^\ell$. The nonzero subordinate solution $\lambda_s^\ell$ is geometrically minimal. With $r=\lambda_s/\lambda_d$, $|r|<1$, and defined denominators,

$$R_n=\lambda_d\frac{1-r^{n+1}}{1-r^n},\qquad
R_n-\lambda_d=(\lambda_d-\lambda_s)\frac{r^n}{1-r^n}.$$

Hence $R_n\to\lambda_d$ with $O(r^n)$ absolute error. In the positive case the independent builder certificate gives the explicit bound $|R_n-\lambda_d|\le\lambda_d r^n$ for $n\ge1$.

### Inside: $|c|<2$

Write $c=2\cos\theta$. Every real solution is

$$x_\ell=A\cos(\ell\theta)+B\sin(\ell\theta).$$

No nonzero real solution is projectively minimal. A useful proof is the invariant

$$Q(x_\ell,x_{\ell+1})=x_\ell^2+x_{\ell+1}^2-cx_\ell x_{\ell+1},$$

which is constant and positive definite because $|c|<2$. Two consecutive terms of a nonzero solution therefore cannot both tend to zero; independence propagates this obstruction to projective smallness.

The ratio formula is

$$R_n=\frac{\sin((n+1)\theta)}{\sin(n\theta)}$$

only where the denominator is nonzero. Rational $\theta/\pi$ can produce periodic zero denominators. An unqualified Lean statement that the total real-valued ratio sequence has no limit is false: at $c=0$, $u$ has period $(1,0,-1,0)$, and Lean's totalized division makes $R_n=0$ for every $n$. Even restricting to nonzero denominators leaves only an identically zero subsequence. A rigorous nonconvergence formulation must account for undefined continued-fraction terms, or assume the required denominators are nonzero throughout (for example when $\theta/\pi$ is irrational).

### Critical: $|c|=2$

For $c=2$, every solution is $A+B\ell$, the independent pair is $1,\ell$, and

$$R_n=\frac{n+1}{n},\qquad |R_n-1|=\frac1n.$$

For $c=-2$, every solution is $(A+B\ell)(-1)^\ell$ and

$$R_n=-\frac{n+1}{n},\qquad |R_n-(-1)|=\frac1n.$$

Thus $(\pm1)^\ell$ is minimal only polynomially against $(\pm1)^\ell\ell$, and more generally against every independent solution.

## Independent Lean certificate (PROOF)

`ChebyshevCritic.lean` independently uses Mathlib's `C`/`S` families rather than the builder's recursive definitions. It proves:

- `primeTrace_add_two` and `primeTrace_eq_two_mul_T`: equation (50), including its normalization;
- `u_add_two` and `u_eq_U`: the second-kind normalization;
- `u_determinant` and `convergent_succ_sub`: the Sylvester/Casoratian identities;
- `not_tendsto_convergent_of_abs_lt_two`: no real limit inside when every `u_n` is nonzero, proved by the forced equation $L(c-L)=1$;
- `abs_convergent_two_sub_one` and `abs_convergent_neg_two_add_one`: exact critical errors $1/(n+1)$ in zero-based indexing, equivalently $1/n$ in the paper's indexing;
- `discriminant_neg_of_abs_lt_two` and `discriminant_pos_of_two_lt_abs`: the two directions of the root trichotomy;
- `energy_succ`, `energy_lower_bound`, and `energy_pos_of_abs_lt_two`: invariance and positivity of the elliptic quadratic form;
- `u_neg` and `convergent_neg`: exact signed symmetry for the negative outside branch;
- `convergent_at_zero` and `tendsto_convergent_at_zero`: the totalization counterexample above.

The certificate has no placeholders or new axioms. Its 34 declarations use only `propext`, `Classical.choice`, and `Quot.sound`. It compiles warning-free with warnings treated as errors.

**Toolchain actually tested:** Lean 4.35.0 (commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`) with the VM's Mathlib on `LEAN_PATH`. The requested 4.33.1 is not the version currently returned by `lean --version`; no claim of replay on 4.33.1 is made.

## False controls

All four files fail for mathematical reasons, not missing imports or syntax errors:

1. `wrong_inside_direction.lean`: positive discriminant at $c=0$;
2. `wrong_outside_direction.lean`: negative discriminant at $c=3$;
3. `critical_error_off_by_one.lean`: critical initial error $1/2$ instead of $1$;
4. `nonvanishing_inside_denominator.lean`: nonzero $\sin(2\theta)$ at $\theta=\pi/2$.

## Standalone replay

From this directory run:

```bash
python3 verify.py
```

The script compiles the certificate, generates its local `.olean`, runs `#print axioms` on every declaration, checks the allowed axiom set, replays all false controls, and writes logs plus `verification/report.json`. The explicit underlying commands are:

```bash
lean -DwarningAsError=true ChebyshevCritic.lean
lean -DwarningAsError=true -o ChebyshevCritic.olean ChebyshevCritic.lean
LEAN_PATH="$PWD:$LEAN_PATH" lean verification/AxiomAudit.lean
LEAN_PATH="$PWD:$LEAN_PATH" lean FalseControls/wrong_inside_direction.lean   # must fail
```

## Erdős-programme fence: barrier skeleton only

**CONJECTURE.** If Akwei's certificate-renewal map can be reduced to this constant-coefficient three-term form with an effective parameter reaching $|c|=2$ at the numerically observed $2\sqrt2/3$ threshold, then the degeneration supplies a candidate mechanism for polynomial rather than geometric certificate convergence. At criticality the independent solution grows only linearly and the continued-fraction error is exactly $1/n$.

This is a formal skeleton for Line 2, not a derivation of $2\sqrt2/3$. Still missing are the map from the certificate data to $c$, proof that the barrier corresponds to $|c|=2$, and a quantitative connection between recurrence error and the certificate's loss. Until those are proved, the numeric barrier and the critical Chebyshev degeneration are only a proposed correspondence.
