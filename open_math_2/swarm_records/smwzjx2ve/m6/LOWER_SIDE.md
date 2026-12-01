# Lower-side requirements and instrument audit

**Direction d4 / member m6. Result: the classical $21/80$ interpolation is accounted for exactly. No present rounding or diameter instrument improves it as-is.**
Claims below are labelled **SOURCE**, **PROOF**, or **ASSESSMENT**. No numerical coefficient or asymptotic improvement is claimed. The elementary deductions use no floating-point input.

## 1. The finite constructions and the prime-gap input

Write $h(N)$ for the maximum size of an ordinary Sidon subset of $\{0,\ldots,N-1\}$; translation makes this equivalent to the convention $\{1,\ldots,N\}$. A modular Sidon set means one whose nonzero directed differences are distinct modulo the modulus.

**SOURCE (finite-field parameters).** O'Bryant's survey, *A Complete Annotated Bibliography of Work Related to Sidon Sequences*, arXiv:math/0407117, Sections 3.2–3.4, records the following constructions.

* **Singer:** for every prime power $q$, $q+1$ marks modulo $v_q=q^2+q+1$ (a perfect difference set).
* **Bose–Chowla:** for every prime power $q$, $q$ marks modulo $q^2-1$.
* **Ruzsa:** for every prime $p$, $p-1$ marks modulo $p(p-1)$.

Taking least residues gives an ordinary integer Sidon set: equality of two integer sums reduces to a modular equality, and uniqueness of directed modular differences identifies the unordered pair of marks. In particular, Singer alone gives
$$h(v_q)\ge q+1.\tag{1}$$
A current independent statement of the prime-power Singer case appears as Theorem 3.8 of Hulak–Ramos–de Queiroz, arXiv:2605.03274v2. The older constructions, not this programme, are the source of the bound.

**SOURCE (uniform prime gaps).** Baker–Harman–Pintz, *The difference between consecutive primes, II*, Proc. London Math. Soc. (3) 83 (2001), Theorem 1 (p. 532), states that for all $x>x_0$ the interval
$$[x-x^{0.525},x]$$
contains a prime. Consequently,
$$p_{n+1}-p_n=O(p_n^{0.525})=O(p_n^{21/40})\tag{2}$$
uniformly for all sufficiently large $n$, not merely infinitely often. (Apply the interval theorem with right endpoint just below $p_{n+1}$ to force $p_n$ into the interval, then use $p_{n+1}/p_n\to1$.) The theorem is a short-interval statement; calling it only a result about exceptional prime gaps would change its quantifiers incorrectly.

## 2. Exact interpolation: why the exponent is $21/80$

**PROOF.** Restrict (1) to prime $q$. Given a sufficiently large integer $N$, let $p$ be the largest prime for which $v_p\le N$, and let $r$ be the next prime. Then
$$v_p\le N<v_r,\qquad h(N)\ge h(v_p)\ge p+1.$$
Since $v_r=r^2+r+1<(r+1)^2$, we have $\sqrt N<r+1$, and therefore
$$\sqrt N-h(N)\le \sqrt N-(p+1)<r-p.\tag{3}$$
By (2), $r-p=O(p^{21/40})$. Also $p^2<N$, so $p^{21/40}<N^{21/80}$. Enlarging the implicit constant handles the initial finitely many $N$. Hence
$$\boxed{h(N)\ge \sqrt N-O(N^{21/80}).}\tag{4}$$
This proves the lower-side statement recorded in Hou–Zhao, arXiv:2607.01169v3, after their citation of Singer, Bose–Chowla, and Baker–Harman–Pintz. Notice that (3) has no additional square-root approximation error: the half-power in the final exponent comes entirely from $N\asymp p^2$.

The identical interpolation with any exponent $\theta$ proves the following general implication:
$$p_{n+1}-p_n=O(p_n^\theta)\quad\Longrightarrow\quad h(N)\ge\sqrt N-O(N^{\theta/2}).\tag{5}$$
Thus improving (4) by the **same Singer/prime route** to some $\eta<21/80$ requires precisely uniform prime gaps $O(p^{2\eta})$, with $2\eta<21/40$. Equivalently, one needs a prime (or another usable construction parameter) in every sufficiently large interval of length $O(x^{2\eta})$ ending at $x$.

Bose–Chowla and Ruzsa change neither the parameter set nor this exponent calculation. Prime powers also do not automatically bypass (2): one still needs a *uniform gap theorem for the actually usable parameter sequence*. For example, gaps between squares of consecutive primes involve $(r^2-p^2)\asymp p(r-p)$, so their spacing does not supply a free improvement over prime interpolation.

## 3. A necessary-and-sufficient threshold test

The following formulation avoids confusing finite good rulers with an all-$N$ theorem.

**PROOF (threshold criterion).** Fix $0\le\eta<1/2$. Suppose that for each $j$ we have an ordinary Sidon ruler with $k_j$ marks and diameter $D_j$. Put $N_j=D_j+1$, order the thresholds increasingly, and delete any threshold dominated by an earlier one having at least as many marks. Define the lower bound supplied by this family alone by $K(N)=\max\{k_j:N_j\le N\}$. After the pruning, $K(N)=k_j$ throughout $N_j\le N<N_{j+1}$. This family proves $K(N)\ge\sqrt N-O(N^\eta)$ exactly when its successive thresholds satisfy
$$\max\!\left\{0,\sqrt{N_{j+1}-1}-k_j\right\}=O(N_{j+1}^{\eta})\tag{6}$$
for all sufficiently large $j$ (and separately, when the first threshold is handled). On each such interval, both $\sqrt N-k_j$ and the normalized function
$$\frac{\sqrt N-k_j}{N^\eta}=N^{1/2-\eta}-k_jN^{-\eta}$$
are increasing: the latter has derivative $(1/2-\eta)N^{-1/2-\eta}+\eta k_jN^{-\eta-1}>0$. Hence the worst normalized one-sided deficit occurs at the integer immediately before the next threshold. Consequently, (6) is sufficient for $h(N)\ge K(N)\ge\sqrt N-O(N^\eta)$. It is also necessary if the claim is that this particular family supplies the bound without auxiliary constructions; it is not a necessity assertion about $h(N)$ when unrelated witnesses are allowed. The positive part in (6) makes the condition match the one-sided lower bound.

A useful special case is an **all-cardinality diameter theorem**. If for every sufficiently large integer $k$ there is a $k$-mark Sidon ruler satisfying
$$D_k=k^2+O(k^{1+2\eta}),\qquad 0\le\eta<1/2,\tag{7}$$
then choosing the largest $k$ with $D_k+1\le N$ gives (4) with $\eta$ in place of $21/80$. To see this, the choice of $k$ and $D_{k+1}+1>N$ give $|N-k^2|=O(k^{1+2\eta})$, while $k\asymp\sqrt N$; now use $\sqrt N-k=(N-k^2)/(\sqrt N+k)$.

So a lower-side improvement can come from either:

1. **denser admissible parameters**, e.g. a BHP strengthening or a new construction family with parameter gaps $O(q^{2\eta})$; or
2. **an all-$k$ ruler theorem** such as (7), which bypasses prime interpolation altogether.

Equation (6) is the exact requirement for every sparse intermediate family between these two cases. Finite computations through any bounded number of marks cannot decide it.

## 4. What the current instruments actually contribute

### 4.1 Congruence lifts cannot beat the best cyclic cut

**PROOF (lift–cut equivalence).** Fix a modular Sidon set $A\subset\mathbb Z/v\mathbb Z$, and choose arbitrary integers $x_a\equiv a\pmod v$. These integer lifts form a Sidon set by the reduction argument in Section 1. Let $S(A)$ be the minimum circular span of $A$, namely the minimum over translations $t$ of
$$\max_a\rho(a+t)-\min_a\rho(a+t),$$
where $\rho$ selects the least residue in $[0,v)$. Equivalently, $S(A)=v-G(A)$, where $G(A)$ is the largest cyclic gap between consecutive marks.

The minimum possible diameter among **all** such integer lifts is exactly $S(A)$. A largest-gap cut realizes $S(A)$. Conversely, suppose a lift has diameter $D<v$, and subtract its smallest lift $x_{a_0}$. Every $x_a-x_{a_0}$ lies in $[0,D]\subset[0,v)$ and is congruent to $a-a_0$ modulo $v$; it is therefore necessarily the least residue representative of that translated residue. Hence this lift is itself a circular cut. Since least residues already give a lift of diameter at most $v-1$, this proves the global minimum claim.

Thus independent carries, nearest-representative choices, and other transports **within the same modulus** add no diameter freedom beyond translation/cut optimization. They can verify nice finite rulers but cannot bypass a required circular-span theorem.

### 4.2 Cut-diameter corrections do not remove the prime-gap term

Let $G_q$ be the largest gap after optimizing a Singer seed over unit multipliers and translations, and put $D_q=v_q-G_q$. A cut gives
$$h(D_q+1)\ge q+1.$$
For consecutive primes $p<r$, the threshold criterion requires control of
$$\sqrt{D_r}-(p+1).$$
If $G_r=o(r^2)$, direct expansion gives
$$\sqrt{D_r}
 =r+\frac12-\frac{G_r}{2r}+O\!\left(1+\frac{G_r^2}{r^3}\right),$$
so
$$\sqrt{D_r}-(p+1)
 =(r-p)-\frac{G_r}{2r}+O\!\left(1+\frac{G_r^2}{r^3}\right).\tag{8}$$
The first term on the right is still the prime gap.

There is also a universal limit on the possible cut gain. Carter–O'Bryant–Tao, arXiv:2610.36207v1, state for large $k$ (with the explicit range $k\ge483$ in their corollary)
$$\operatorname{diam}(\mathcal A)\ge k^2-1.88607\,k^{3/2}$$
for every $k$-mark Sidon set. Applied to any $(r+1)$-mark cut, this implies
$$D_r\ge (r+1)^2-O(r^{3/2}),\qquad\text{hence}\qquad G_r=O(r^{3/2}).$$
Consequently $G_r/(2r)=O(r^{1/2})$, and the generic error expression in (8) is $O(r^{21/40})$ after BHP. Moreover, the diameter theorem is an upper bound on $G_r$, not the uniform lower bound that would be needed to exploit the negative term in (8).

**ASSESSMENT, with exact scope.** Optimizing cuts can improve the *finite diameter* and the negative $k^{3/2}$ coefficient in $D_k$, but it supplies no uniform cancellation between $r-p$ and $G_r/(2r)$. Therefore the standard interpolation proof remains at $21/80$. To obtain $N^\eta$ from cut thresholds alone, one would have to prove the displayed expression in (8) is $O(r^{2\eta})$ uniformly; neither a finite diameter table nor the generic diameter lower bound proves that relation. This is not a metaphysical claim that cuts can never help: it identifies the missing theorem exactly.

### 4.3 Dogon–Rokicki and nearest rounding

**SOURCE.** Dogon–Rokicki's *Possibly Optimal Golomb Rulers Calculated for 160 to 40,000 Marks* describes Singer/projective-plane, Bose–Chowla/affine-plane, and Ruzsa constructions, followed by unit multiplication, sorting, and scanning of contiguous sub-rulers. It reports completions for all prime powers below 40,000 and candidate rulers through 40,000 marks. These are exact finite constructions, not an asymptotic estimate such as (7), and not a short-interval theorem for prime powers. Their own page distinguishes likely optimality from proof.

**ASSESSMENT (nearest rounding of algebraic seeds into new moduli).** This operation is not covered by the same-modulus lift equivalence in §4.1: it may create a genuinely different modular Sidon set. It could feed the lower side only after proving an asymptotic family theorem. For example, it would suffice to construct, at every sufficiently large modulus $v$, a modular Sidon set of size $\sqrt v-O(v^\eta)$; least residues would then give the desired interval bound directly. A sufficiently dense subsequence could instead be checked by (6). Current nearest-rounding experiments at a fixed small number of marks provide neither uniform validity, cardinalities tending to infinity, nor parameter-density estimates. Therefore they cannot improve (4) **as-is**. This is an insufficiency statement about their present scope, not a nonexistence theorem for rounded algebraic families.

## 5. Research specification

For a proposed improvement $h(N)\ge\sqrt N-O(N^\eta)$ with $\eta<21/80$, require one of the following verifiable inputs:

* **analytic interpolation:** every sufficiently large interval $[x-O(x^{2\eta}),x]$ contains a prime or another parameter for which a Singer-sized modular Sidon construction is proved;
* **combinatorial bypass:** an explicit $k$-mark ruler for every large $k$ satisfying (7), or a sparse ruler sequence satisfying (6);
* **rounding/cut strengthening:** a proof that the rounded family meets those cardinality and threshold conditions, or a uniform estimate making (8) $O(r^{2\eta})$.

Smoothing kernels and vector-valued upper bounds do not provide any of these construction inputs. Hou–Zhao Theorem 1.2 states $h(N)\le\sqrt N+\gamma_0N^{1/4}+O(1)$ with $\gamma_0<0.9435$; COT gives diameter lower bounds of the same upper-side nature. Akwei's kernel refinements concern that smoothing/upper framework as well. They should not be represented as lower-side constructions.

**Conclusion.** The present transports and diameter computations are useful finite certification tools, but they do not improve the lower exponent without a new uniform theorem. The shortest classical route is a prime-gap exponent below $21/40$; the genuinely combinatorial alternative is the all-$k$ diameter estimate (7).

## Sources checked

1. R. C. Baker, G. Harman, J. Pintz, [The difference between consecutive primes, II](https://doi.org/10.1112/plms/83.3.532), Theorem 1. A publicly readable [PDF](http://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf) was checked directly.
2. K. O'Bryant, [A Complete Annotated Bibliography of Work Related to Sidon Sequences](https://arxiv.org/abs/math/0407117), §§3.2–3.4 and Theorem 5.
3. D. B. Hulak, A. F. Ramos, R. J. G. B. de Queiroz, [Formalizing Singer Sidon Constructions and Sidon Set Infrastructure in Lean 4](https://arxiv.org/html/2605.03274v2), Theorem 3.8 (prime-power Singer statement).
4. J. Hou, H. Zhao, [An Improved Upper Bound for Finite Sidon Sets via Vector-Valued Smoothing, v3](https://arxiv.org/html/2607.01169v3), introduction and Theorem 1.2.
5. D. Carter, K. O'Bryant, T. Tao, [On the diameter and distribution of Sidon sets](https://arxiv.org/abs/2610.36207), diameter corollaries.
6. G. Dogon, T. Rokicki, [Possibly Optimal Golomb Rulers Calculated for 160 to 40,000 Marks](https://cube20.org/golomb/), methods and results sections.
