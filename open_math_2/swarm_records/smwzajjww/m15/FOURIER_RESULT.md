# Fourier sign certificates at $\mathbb Z_{319}$: an exact feasibility witness

## Outcome

**PROOF (exact computer algebra): the binary Fourier-only relaxation is feasible.** There is a 120-element candidate distance record $D\subset\{1,\ldots,159\}$ whose intensity is strictly positive at every nonzero $319$th root of unity. Therefore nonexistence of a 16-mark Sidon set **cannot** be proved using only the binary autocorrelation conditions and nonnegativity of its discrete Fourier intensity.

This is not a construction of a Sidon set, and it does not prove that the candidate record is realizable by marks. It does rule out a global impossibility certificate whose sole inputs are precisely those Fourier/distance constraints. Endpoint incidence or higher-order information must be added.

## 1. The exact relaxation

For a 16-mark cyclic Sidon set, define its undirected occupied distance classes by a set $D$. Cyclic Sidonicity gives

$$D\subseteq\{1,\ldots,159\},\qquad |D|=\frac{16\cdot15}{2}=120.$$

The corresponding necessary Fourier conditions are

$$F_k=16+2\sum_{d\in D}\cos\frac{2\pi kd}{319}\ge 0
\quad(1\le k\le159),$$

with $F_0=16^2=256$. Frequencies $k$ and $319-k$ give the same condition.

Let $M=\{1,\ldots,159\}\setminus D$, so $|M|=39$. The geometric-series identity at a nontrivial $319$th root of unity gives $\sum_{d=1}^{159}\cos(2\pi kd/319)=-1/2$. Hence the entirely equivalent omission-set formula is

$$F_k=15-2\sum_{d\in M}\cos\frac{2\pi kd}{319}.$$

Take the following explicit 39-element omission set:

```text
M = [2,4,5,12,13,14,17,23,26,27,32,34,36,52,56,57,61,64,
     70,72,78,81,82,85,86,91,96,97,101,102,106,119,124,127,
     128,129,130,134,141]
```

and let $D$ be its complement. It remains to prove that every $F_k$ is positive.

## 2. Exact proof of all 159 strict inequalities

Fix a primitive $n$th root of unity $\zeta_n$ and define

$$\alpha_{n,h}=15-\sum_{d\in M}(\zeta_n^{hd}+\zeta_n^{-hd}).$$

For $1\le k\le159$, put

$$g=\gcd(k,319),\qquad n=319/g,\qquad h=k/g.$$

Since $319=11\cdot29$, we have $n\in\{319,29,11\}$ and $\gcd(h,n)=1$. Choosing $\zeta_n=\zeta_{319}^g$ gives $F_k=\alpha_{n,h}$. Each $\alpha_{n,h}$ is real.

For each $n\in\{319,29,11\}$, PARI/GP computes, over the integers in an exact cyclotomic `Polmod`, the minimal polynomial $Q_n$ of $\alpha_{n,1}$. The degrees are respectively $140,14,5=\varphi(n)/2$. Since $\zeta_n\mapsto\zeta_n^h$ is a field automorphism, $Q_n(F_k)=0$.

The certificate has a particularly simple sign check. Every coefficient of $R_n(u)=Q_n(-u)$ is nonzero and has one common sign:

| conductor $n$ | $\deg Q_n$ | common coefficient sign in $Q_n(-u)$ |
|---:|---:|---:|
| 319 | 140 | $+1$ |
| 29 | 14 | $+1$ |
| 11 | 5 | $-1$ |

Consequently $R_n(u)$ has no real root with $u\ge0$: all its terms have the same sign and its constant term is nonzero. Thus $Q_n$ has no nonpositive real root. Because $F_k$ is a real root of $Q_n$, every $F_k$ is strictly positive. Finally, $F_0=256>0$.

This uses exact minimal-polynomial and integer-coefficient computations, not numerical rounding. As a numerical diagnostic only, direct evaluation gives $\min_{1\le k\le159}F_k\approx0.388644264107635$, attained at $k=27$.

### Reproduction

From this directory:

```bash
gp -q -s 4G verify_fourier.gp
python3 verify_spectrum.py
```

The GP script recomputes all three minimal polynomials, checks their degrees and coefficient signs, verifies the base algebraic relations, and checks that the three conductor families cover all 159 frequencies. Its clean output is in `verify_fourier.out`. The alternative exact minimal polynomials are also recorded in `fourier_minpols.txt`.

## 3. What this rules out—and what it does not

The constraint system

$$x_d\in\{0,1\},\qquad \sum_{d=1}^{159}x_d=120,\qquad
16+2\sum_{d=1}^{159}x_d\cos(2\pi kd/319)\ge0$$

has the explicit feasible point $x_d=0$ for $d\in M$ and $x_d=1$ otherwise. Therefore a universal negative-angle argument cannot reject every point of this system. Equivalently, a sound dual/sign certificate cannot certify infeasibility of these constraints alone.

The result does **not** exclude stronger arguments using:

- which pairs of marks share an endpoint;
- cubic correlations, convolution, or other higher-order constraints;
- a different raw-mark trigonometric polynomial or additional representation-specific information;
- the original coordinates together with Fourier information.

In particular, realizability of this particular $D$ remains open. A 65-second, four-worker CP-SAT run with all marks constrained to realize exactly this distance support returned `UNKNOWN`, not a realization and not an infeasibility proof.

## 4. Discrete frequencies versus all real angles

The strict positivity above is for the finite Fourier transform on $\mathbb Z_{319}$, which is what a sign function on that group sees. It is not a claim that the canonical continuous trigonometric polynomial is globally positive.

In fact, **exact integer computation** at

$$\cos\theta=\frac{2499}{2500}$$

shows that the canonical polynomial $P(\theta)=16+2\sum_{d\in D}\cos(d\theta)$ is negative. `verify_spectrum.py` evaluates the Chebyshev polynomials in exact rational/integer arithmetic two independent ways. The resulting exact rational value is approximately

$$P(\theta)\approx-41.3549978226.$$

So arbitrary continuous angle probes can reject this particular representative. This does not change the feasibility of the finite-group Fourier relaxation, but it is an essential limitation on how the no-go result may be generalized.

## Status summary

- **PROOF (exact computer-assisted):** the displayed binary spectrum satisfies all 159 nontrivial cyclic Fourier inequalities strictly, plus $F_0=256$.
- **PROOF (exact integer arithmetic):** its canonical continuous polynomial is negative at $\cos\theta=2499/2500$.
- **CONSEQUENCE:** a global nonexistence certificate based only on binary cyclic autocorrelation and DFT nonnegativity is impossible; additional incidence/higher-order information is necessary.
- **COMPUTATION, diagnostic only:** CP-SAT found the candidate quickly; the approximate discrete minimum is $0.3886442641$; endpoint-constrained realization remained `UNKNOWN` after 65 seconds.
- **NOT ESTABLISHED:** existence or nonexistence of a 16-mark Sidon set in $\mathbb Z_{319}$, and realizability or unrealizability of this specific abstract spectrum.

This is an exact PARI/GP certificate, not a Lean formalization.
