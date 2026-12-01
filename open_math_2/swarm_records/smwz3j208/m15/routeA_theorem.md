# Route A closed: the Delsarte / positive-definite relaxation for Sidon sets is *exactly* the counting bound

**Status: PROOF (analytic) + COMPUTATION (numerics) + Lean 4 (kernel-checked, no `sorry`, no extra axioms).**
Files: `RouteA.lean` (formalisation), `routeA_lp.py` (LP + extremal function, exact and numeric),
`routeA_probe.py` (first pass). Direction `d8` of swarm `smwz3j208`.

The brief's Route A asks for the Delsarte LP bound for 16-mark packings in $Z_{308}$: is it $<16$
(obstruction) or $\ge 16$ (nothing)?  **Answer: it is exactly the counting bound $18$, and this is a
theorem for every finite abelian group and every $k \le v/4$, not just a numerical accident at 308.**
No positive-definite function can ever refute $k$ marks in this relaxation.

---

## 0. Setting and notation

$G$ finite abelian, $|G| = v$. Write $\mathrm{NC}$ for the number of **two-element classes**
$\{d, -d\} \subseteq G \setminus \{0\}$: $\mathrm{NC} = \frac{v-1}{2}$ for odd $v$ and
$\mathrm{NC} = \frac v2 - 1$ for even $v$ (the self-inverse class $\{v/2\}$ is unusable, see below).

$S \subseteq G$ is a **(strong) Sidon set** of $k$ marks if the $k(k-1)$ directed differences
$s - t$ ($s \ne t$) are pairwise distinct and nonzero. Equivalently its $m := \binom k2$ unordered
pairs occupy $m$ **distinct** classes. In particular:

* no difference equals $v/2$ when $v$ is even, since $a - b = v/2$ forces
  $a - b = -(a-b) = b - a$, i.e. the two directed differences of the pair $\{a,b\}$ coincide;
* each two-element class contains at most one pair of $S$.

Hence $m \le \mathrm{NC}$, i.e. the **counting bound** $k \le \lfloor (1+\sqrt{4v-3})/2 \rfloor$
(at $v = 308$: $\binom{18}2 = 153 = \mathrm{NC}$, $\binom{19}2 = 171 > 153$, so $k \le 18$).

A **Delsarte certificate** is $f \colon G \to \mathbb{R}$ with

* (sym) $f(-d) = f(d)$ for all $d$;
* (PD) $f$ is positive definite in Bochner's sense, $\sum_{x,y} f(x-y)c_xc_y \ge 0$ for all
  $c \colon G \to \mathbb{R}$ (equivalently: all Fourier coefficients of $f$ are $\ge 0$);
* (norm) $f(0) = 1$.

For such $f$ and any Sidon $S$,
$$\sum_{s,t \in S} f(s-t) = k\,f(0) + 2\sum_{\{a,b\}\in\binom S2} f(a-b) \;\ge\; 0,
\qquad\text{i.e.}\qquad \sum_{\text{pairs}} f(a-b) \;\ge\; -\tfrac k2. \tag{PSD}$$

A **positive-definite obstruction against $k$ marks** would be a certificate $f$ such that *every*
choice $\Delta$ of $m$ distinct two-element classes satisfies $\sum_{c\in\Delta} f(c) < -k/2$
(so that (PSD) is violated by every candidate profile). Writing
$$M(f) := \max_{\substack{\Delta \subseteq \text{classes}\\ |\Delta| = m}} \ \sum_{c \in \Delta} f(c),$$
an obstruction is exactly a certificate with $M(f) < -k/2$.

Note $M(f)$ is computable: $M(f) = $ sum of the $m$ largest class sums $\omega_c := f(c) + f(-c)$.

---

## 1. Three one-line lemmas

**Lemma 1 (pointwise bound).** For a certificate $f$ and all $d \in G$: $\ -1 \le f(d) \le 1$.

*Proof.* Test vector $c = \delta_0 + t\,\delta_d$ in (PD) gives, using (sym),
$$0 \le 1 + 2t\,f(d) + t^2 \quad \text{for all } t \in \mathbb{R},$$
so the discriminant is $\le 0$: $f(d)^2 \le 1$. $\square$

**Lemma 2 (total mass).** $\ \sum_{d \in G} f(d) \ge 0$.

*Proof.* Test vector $c \equiv 1$: $0 \le \sum_{x,y} f(x-y) = v \sum_d f(d)$. $\square$

**Lemma 3 (class total).** With $T(f) := \sum_{\text{classes}} \bigl(f(c) + f(-c)\bigr) = \sum_{d \in G \setminus \{0,\,v/2\}} f(d)$,
$$T(f) \;\ge\; \begin{cases} -1, & v \text{ odd},\\[2pt] -2, & v \text{ even}.\end{cases}$$

*Proof.* $T(f) = \sum_d f(d) - f(0) - f(v/2) \ge 0 - 1 - 1$ by Lemmas 1 and 2 (the $f(v/2)$ term is
absent for odd $v$). $\square$

## 2. Averaging lemma

**Lemma 4.** Let $s$ be a finite set with $|s| = n$, $w \colon s \to \mathbb{R}$, and $m \le n$. Then
some $t \subseteq s$ with $|t| = m$ satisfies $\ \sum_{a \in t} w(a) \ge \frac mn \sum_{a \in s} w(a)$.

*Proof.* If $m = n$ this is equality. Otherwise some $x \in s$ has $w(x) \le \frac1{|s|}\sum_s w$
(some element is at most the average). Delete it: $|s'| = |s| - 1$ and
$\sum_{s'} w \ge \sum_s w - \frac{1}{|s|}\sum_s w = \frac{|s|-1}{|s|}\sum_s w$.
Iterating down to size $m$ telescopes to $\frac mn \sum_s w$. $\square$

## 3. Main theorem: Route A is vacuous

**Theorem 5 (no positive-definite obstruction).** Let $f$ be any certificate on $G$, and let
$1 \le m \le \mathrm{NC}$. Then there is an $m$-class profile $\Delta$ with
$$M(f) \;\ge\; \sum_{c \in \Delta} f(c) \;\ge\; \frac{m}{\mathrm{NC}}\; T(f) \;\ge\; -\frac{2m}{\mathrm{NC}} .$$
Consequently a positive-definite obstruction against $k$ marks requires
$$\frac{2m}{\mathrm{NC}} > \frac k2, \qquad m = \binom k2, \qquad\text{i.e.}\qquad 2(k-1) > \mathrm{NC}, \quad k > \frac{\mathrm{NC}}{2} + 1 .$$
For $v = 308$ ($\mathrm{NC} = 153$) that is $k > 77.5$; the counting bound is $18$. **So no certificate
can bound the packing number below the counting bound for any $k \le 77$; in particular none at $k=16$.**

*Proof.* Lemma 4 with $n = \mathrm{NC}$, weights $\omega_c$, applied to $T(f) = \sum_c \omega_c$, gives a
choice with $\sum_\Delta f \ge \frac{m}{\mathrm{NC}}T(f)$; Lemma 3 bounds $T(f) \ge -2$. The displayed
condition follows by dividing by $k > 0$. $\square$

## 4. Sharpness: the relaxation's exact optimum is the counting bound

**Theorem 6.** $\displaystyle \inf\{M(f) : f \text{ certificate}\} = -\frac{2m}{\mathrm{NC}}$, attained
by an explicit certificate. Hence the Delsarte LP value is exactly the counting bound.

*Proof.* "$\ge$" is Theorem 5. For "$=$": take $h = v/2$ and
$$f^\*(d) = \frac{h\cdot \mathbf 1[d \in \{0,h\}] - 1}{h-1} \quad (v \text{ even}),
\qquad
f^\*(d) = \frac{v\cdot\mathbf 1[d=0] - 1}{v-1} \quad (v \text{ odd}).$$
$f^\*$ is a certificate: its Fourier coefficients are $1/(h-1)$, resp. $1/(v-1)$, on the nontrivial
characters of the relevant parity and $0$ elsewhere (checked exactly and numerically in
`routeA_lp.py`, §0 of its output), and $f^\*(0) = 1$. All class sums of $f^\*$ are equal
($-2/(h-1) = -2/\mathrm{NC}$ resp. $-2/(v-1)$), and the total over all classes is exactly $-2$
resp. $-1$. Hence every $m$-class profile gives the same value $\sum_\Delta f^\* = -2m/\mathrm{NC}$, so
$M(f^\*) = -2m/\mathrm{NC}$. $\square$

For $v = 308$, $k = 16$: $\;M(f) \ge -\frac{240}{153} = -\frac{80}{51} = -1.56863\ldots$, while an
obstruction would need $M(f) < -8$. The relaxation is short of a certificate by a factor $5.1$; the
gap is structural, not numerical.

---

## 5. Computation (reproduces the brief's request exactly)

`python3 routeA_lp.py` at $v = 308$ — the LP over the 153 class variables
($\nu \in [0,1]^{153}$, $\sum \nu = m$, and $\tau \le k + 2\sum_c \nu_c f(c)$ for a pool of 276
positive-definite $f$), maximising the slack $\tau$:

```
  k=14: LP status=0  max slack tau = +11.620915  ->  PSD-admissible = True
  k=15: LP status=0  max slack tau = +12.254902  ->  PSD-admissible = True
  k=16: LP status=0  max slack tau = +12.862745  ->  PSD-admissible = True
  k=17: LP status=0  max slack tau = +13.444444  ->  PSD-admissible = True
  k=18: LP status=0  max slack tau = +14.000000  ->  PSD-admissible = True
  k=19: infeasible by counting alone (C(k,2) > 153 classes)
```

(the slack at $k$ equals $k - 2\cdot\frac{2m}{\mathrm{NC}}$: $16 - \frac{480}{153} = 12.862745$,
$18 - 4 = 14$). Extreme value over the band:

```
   k  m=C(k,2)  NC    floor  inf_f M(f) = -2m/NC   need M(f) < -k/2 to obstruct?   counting bound
  308     120   153  -80/51   obstruct possible = False   bound=18
  309     120   154  -120/77  obstruct possible = False   bound=18
  ...     120   ...   ...      obstruct possible = False   bound=18      (all of 308..342)
```

So **the Delsarte LP bound is 18 (> 16): no obstruction at 308 — and by Theorem 5 the same holds at
every modulus; the LP cannot even distinguish 308 from 313..342, where 16-mark witnesses exist.**

## 6. Scope, and what this means for the swarm problem

* Closed: the whole **2-point** (Delsarte / Bochner / positive-definite / LP) family. This includes the
  "Schur inertia" reading in so far as it is an LP over the 154 classes with a PSD test function.
  No such certificate decides 16-marks-in-$Z_{308}$; the relaxation is *strictly* weaker than the
  problem at every Sidon-scale $k$.
* Not closed (outside the brief's LP class): level $\ge 3$ Lasserre / Sherali–Adams relaxations, which
  see triples of marks rather than the difference profile. Nothing here says those are vacuous.
* Consequence for the swarm question **"does a 16-mark Sidon set exist in $Z_{308}$?"**: it cannot be
  settled by a spectral/semidefinite/LP certificate. It must be settled either by an explicit witness
  (giving $\delta(308) \le 2$) or by exhaustive enumeration (giving $\delta(308) \ge 3$). The counting
  slack here is $153 - 120 = 33$ classes, and $B(308) = 18$ with $18^2 - 18 + 1 = 307 \ne 308$ rules
  out only $k = 18$ (a perfect difference set needs $v = k^2-k+1$), so $k = 16$ is not excluded by any
  counting, parity or spectral argument.

## 7. Formalisation

`RouteA.lean` (Lean 4.35.0, Mathlib) proves, with no `sorry`, `admit` or added axiom:

* `PD.sum_univ_nonneg` — Lemma 2;
* `PD.le_zero`, `PD.neg_zero_le` — Lemma 1 (both sides), via the explicit two-point evaluation
  `two_point_sum`;
* `exists_subset_card_sum_ge` — Lemma 4 (deletion/averaging, general finite type);
* `zmod_sum_range`, `sum_split_308`, `neg_block` — the residue/class decomposition of $Z_{308}$;
* `key_inequality` — $T(f) \ge -2$ for $Z_{308}$;
* `no_psd_certificate` — **Theorem 5 at $v = 308$, $k = 16$**: for every certificate $f$ there is a
  choice of 120 classes with $\sum \ge -8$, i.e. no certificate can refute 16 marks.

```
$ lean RouteA.lean      # exit 0, no errors, no sorry
$ #print axioms RouteA.no_psd_certificate
'RouteA.no_psd_certificate' depends on axioms: [propext, Classical.choice, Quot.sound]
```
