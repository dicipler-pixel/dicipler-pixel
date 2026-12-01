# Audit of *Viazovska–Piccirillo Methods* for the $\mathbb Z_{319}$ task

## Outcome and scope

The notebook's three finite ruler claims are correct and independently reproducible. Its central methodological warning is also correct: a change of representation is useful only after the target property has been proved to transfer. The cited papers do not themselves supply a Sidon theorem, a reciprocal-gap theorem, or a nonexistence proof in $\mathbb Z_{319}$.

I checked the relevant primary sources and recomputed the finite examples with exact rational arithmetic (`audit_finite.py`, results in `audit_results.json`). I did not re-read all 47 bibliography entries or independently audit every bibliographic note; those retrieval and provenance claims remain outside this audit.

## 1. What the primary sources actually establish

### Viazovska: both global signs matter

Viazovska, [arXiv:1603.04246](https://arxiv.org/abs/1603.04246), Theorem 3, constructs a radial Schwartz $g$ on $\mathbb R^8$ with

$$g(x)\leq 0\quad(\lVert x\rVert\geq\sqrt2),\qquad
\widehat g(x)\geq0\quad(x\in\mathbb R^8),\qquad
g(0)=\widehat g(0)=1.$$

The deduction of the packing bound uses the Cohn–Elkies theorem (her Theorem 2), not merely interpolation or matching the $E_8$ shell zeros. Poisson summation forces the shell-zero pattern once the inequality is saturated. Thus *prescribed zeros + global signs + a bound valid for every competitor* is the transferable structure. No one of these ingredients suffices alone, and there is no direct finite cyclic-group theorem in this paper.

### Piccirillo: the transferred property is sliceness

Piccirillo, [arXiv:1808.02923](https://arxiv.org/abs/1808.02923), Lemma 1.3 states

$$K\text{ is slice}\quad\Longleftrightarrow\quad X(K)\text{ smoothly embeds in }S^4.$$

Consequently a diffeomorphism $X(K)\cong X(K')$ preserves sliceness. Proposition 1.4 constructs such a partner for the Conway knot; Theorem 1.5 and the subsequent computation give $s(K')=2$, so $K'$ is not slice. The argument does **not** assert that arbitrary knot invariants, arbitrary observables, or extension decisions are preserved by a change of representative. That is the exact caution applicable to reciprocal gaps.

### Hyperbolic Fourier series: not a finite reciprocal-map theorem

Bakan–Hedenmalm–Montes-Rodríguez–Radchenko–Viazovska, [arXiv:2110.00148](https://arxiv.org/abs/2110.00148), construct a biorthogonal system for phases involving $x$ and $1/x$. For $f\in L^1(\mathbb R,(1+x^2)^{-1}\,dx)$, its hyperbolic Fourier series converges in tempered distributions. This is a reconstruction theorem for a specified function class, dual probes, and convergence notion. It supplies no injectivity defect, sign certificate, or Sidon-preservation statement for coordinatewise reciprocation of finitely many positive gaps.

The strongly regular graph impossibility paper, [arXiv:1509.06286](https://arxiv.org/abs/1509.06286), likewise provides a methodological analogy: an arithmetically plausible parameter record can fail after additional geometric constraints are imposed. It supplies no ruler bound.

## 2. Independent checks of the notebook's finite experiments

### Six marks: $L(6)\geq17$ (exact computation giving a proof)

For a proposed six-mark Golomb ruler with diameter at most $16$, the 15 distances are $S_m=\{1,\dots,16\}\setminus\{m\}$ for some $m$. For every actual ruler,

$$\left|\sum_{a\in A}e^{ia\theta}\right|^2
=6+2\sum_{d\in S_m}\cos(d\theta)\geq0.$$

Using $\cos(d\theta)=T_d(\cos\theta)$ and the nine exact probes $\cos\theta=n/(n+1)$, $16\leq n\leq24$, each of the 16 records has a strictly negative rational value. **The audit strengthens this:** the single probe $\cos\theta=24/25$ is strictly negative for every one of the 16 records. Thus no denser family is needed even for this finite obstruction. `audit_results.json` records the value at $24/25$ for every record, as well as its most negative of the nine probes. The ruler $(0,1,4,10,12,17)$ gives the opposite inequality. This reproduces $L(6)=17$.

Completeness is essential: this is not a heuristic sample of possible rulers; it covers all 16 possible distance records.

### Seven marks: positivity does not imply realizability

For $S=\{1,\dots,24\}\setminus\{11,16,19\}$, define

$$p(x)=7+2\sum_{d\in S}T_d(x).$$

My independent implementation uses rational coefficient polynomials, confirms $\gcd(p,p')=1$, and builds a Sturm sequence. It obtains the same variation count at $-1$ and $1$, so $p$ has no root in $[-1,1]$. Since $p(0)=5>0$, $p>0$ throughout $[-1,1]$. Therefore no choice or densification of angle probes can expose a negative value for this record.

Nevertheless, because $24\in S$, endpoints may be fixed at $0,24$. Every interior mark $x$ must have both $x,24-x\in S$. Exactly 17 sites remain, and all $\binom{17}{5}=6188$ choices fail to realize $S$ as the distance set. This is an exhaustive unrealizability computation. It is a counterexample to the proposed *distance-record/Fourier relaxation*, not by itself a proof that every seven-mark distance record at diameter 24 fails.

### Homometric extension example

The two rulers $(0,1,4,10,12,17)$ and $(0,1,8,11,13,17)$ both have distance set

$$\{1,2,3,4,5,6,7,8,9,10,11,12,13,16,17\}.$$

Both accept $31$. The first then accepts $49$; the second does not, since $31-13=49-31=18$. This computation confirms that preserving the current distance set does not preserve a specified two-step extension predicate.

## 3. Reciprocation: exact inversion, so no intrinsic information loss

For $C>0$, the raw map

$$R_C(g)_i=C/g_i$$

is an involution on $\mathbb R_{>0}^m$: $R_C(R_C(g))=g$. It therefore loses no coordinate, ordering, summation, or wrap-around information when all coordinates and $C$ are retained.

If the domain is $\sum_i g_i=D$, the fixed-span normalized version is

$$T(g)_i=\frac{D}{g_i\sum_{j=1}^m1/g_j}.$$

It satisfies $\sum_iT(g)_i=D$ and $T(T(g))=g$, because $\sum_i1/T(g)_i=\sum_j1/g_j$ when $\sum_i g_i=D$. The arbitrary numerator $C$ cancels under normalization.

Thus the answer to “does the reciprocal map lose cyclic wrap-around information?” is **no, not for the full exact map**. What changes is the representation of that information:

* additive collision equations become nonlinear equations;
* integer gaps become divisibility/rounding conditions after return;
* Euclidean norms and wall clearances are not preserved;
* an approximate reciprocal-coordinate point need not have an integral inverse image.

If a collision is defined by $w\cdot g=0$, then on raw reciprocal coordinates $y=R_C(g)$ it is exactly

$$\sum_i w_i/y_i=0,$$

and equivalently $\sum_iw_i\prod_{j\ne i}y_j=0$ after clearing denominators. Independently reapplying the *original linear* walls to $y$ tests different predicates. Curved walls have point-dependent tangent normals, not one global normal each. Any genuine escape therefore requires an integer lift and exhaustive directed-difference verification; reciprocal clearance alone is only a heuristic diagnostic.

## 4. Exact finite-group criterion for a proposed sign function

Here is a finite analogue of the global-sign step, stated with all required hypotheses. Let $G=\mathbb Z_{319}$, and let $f:G\to\mathbb R$ satisfy $\widehat f(\chi)\geq0$ for every character $\chi$. For any $A\subseteq G$, with $r_A(d)=|\{(a,b)\in A^2:a-b=d\}|$,

$$0\leq\frac1{319}\sum_\chi\widehat f(\chi)\,|\widehat A(\chi)|^2
=\sum_{a,b\in A}f(a-b)
=|A|f(0)+\sum_{d\ne0}r_A(d)f(d).$$

Suppose moreover $f(0)=1$ and $A$ is a 16-mark modular Sidon set. Then $r_A(d)\in\{0,1\}$ for $d\ne0$, the support $D_A$ is symmetric and has 240 elements. Define

$$\mu_{\max}(f)=\max_{\substack{D=-D\\|D|=240}}\sum_{d\in D}f(d).$$

Every **realizable Sidon** support must satisfy $16+\sum_{d\in D}f(d)\geq0$. Consequently, if $16+\mu_{\max}(f)<0$, even the best possible abstract support violates the identity and no such $A$ exists. Since a real positive-definite $f$ is even, $\mu_{\max}(f)$ is computed by summing $2f(d)$ over the 120 pairs $\{d,-d\}$ with the largest values $f(d)$ among the 159 available pairs. (The maximum, not the minimum, is the correct quantifier for a universal rejection certificate.) This gives a precise, finite, independently checkable target for a proposed $f$.

For the supplied near-Sidon object, exactly the same identity holds with $r(54)=r(265)=2$ and every other nonzero multiplicity in $\{0,1\}$. Any proposed separation must therefore use these explicit multiplicities and establish the required sign comparisons; the labels $f(0)=1$ and $\widehat f\geq0$ alone do not provide a separation theorem.

This criterion still quantifies over distance supports, not endpoint incidence. A positive feasible relaxation must not be reported as an existence proof, and an unsuccessful search for $f$ must not be reported as nonexistence of rulers.

## 5. Exact limitation of the binary finite-group Fourier observable

An independently replayed exact certificate, using the witness found by the Fourier-search direction, shows that the criterion above cannot produce a universal no-go from binary distance data alone. Let $M$ be

```text
[2,4,5,12,13,14,17,23,26,27,32,34,36,52,56,57,61,64,70,72,
 78,81,82,85,86,91,96,97,101,102,106,119,124,127,128,129,130,134,141]
```

and let $D_{120}=\{1,\dots,159\}\setminus M$. It has 120 elements; let $D=D_{120}\cup-D_{120}$ modulo 319. The associated abstract intensity is

$$I_k=16+2\sum_{d\in D_{120}}\cos(2\pi kd/319)
=15-2\sum_{d\in M}\cos(2\pi kd/319)\quad(k\not\equiv0\pmod{319}),$$

and $I_0=256$. `audit_group_witness.gp` recomputes the exact minimal polynomials of the three conductor representatives $n=319,29,11$. Their degrees are $140,14,5=\varphi(n)/2$; every coefficient of $Q_n(-u)$ is nonzero and has a common sign. Hence $Q_n$ has no nonpositive real root. Cyclotomic conjugacy covers every $1\leq k\leq159$, proving $I_k>0$ exactly. Run `gp -q -s 4G audit_group_witness.gp`; the clean output is in `audit_group_witness.out`.

Now average against any real $f$ with $f(0)=1$ and $\widehat f\geq0$:

$$16+\sum_{d\in D}f(d)=\frac1{319}\sum_\chi\widehat f(\chi)I_D(\chi)\geq0.$$

Therefore this particular abstract support passes every such auxiliary-function test. In particular $16+\mu_{\max}(f)\geq0$ for every admissible $f$, so the universal rejection criterion in Section 4 cannot be satisfied. This is a proof that **binary autocorrelation plus discrete Fourier nonnegativity is insufficient**: additional endpoint incidence or other information is necessary.

The witness is not a set of marks. Its endpoint realizability, and hence existence or nonexistence of a 16-mark Sidon set, remains open. Discrete-group positivity also must not be confused with positivity of a chosen continuous trigonometric representative at every real angle; these are different transfer targets.

## 6. Proof status

* **PROOF:** the reciprocal involution formulas; the positive-definite convolution identity and universal 240-support criterion; the logical transfer statements above.
* **COMPUTATION COMPLETE FOR STATED FINITE CASES:** all finite ruler and object checks in `audit_results.json`, using exact integer/rational arithmetic; the explicit feasible binary group Fourier witness checked by exact PARI/GP computer algebra.
* **NOT ESTABLISHED:** existence or nonexistence of a 16-mark Sidon set in $\mathbb Z_{319}$; endpoint realizability of the abstract Fourier witness; a larger reciprocal clearance for the supplied object; the unexamined bibliographic entries in the notebook.
