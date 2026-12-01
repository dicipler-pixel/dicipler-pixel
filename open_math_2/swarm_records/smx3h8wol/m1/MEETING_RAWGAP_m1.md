# Raw-gap question — character-sum route (member m1)

## Outcome and status

**The direct character-sum route did not prove** $A_v\ge c(v/k)\log k$, and nothing here rules that statement out. The accurate conclusions are:

| Claim | Grade | Exact scope |
|---|---|---|
| The zero/nonzero trace model is valid, with a forward gap $G$ corresponding to $G-1$ interior nonzero-trace positions. | **PROOF** | Every Singer parameter $q$ and every unit $U$ modulo $v$. |
| Individual nonzero trace values are not invariant under projective dilation; the asserted uniform $q/q+1$ value counts are false in general. | **PROOF + COMPUTATION** | General invariance proof; exact counterexample at $q=5$. |
| The exact first and second window moments give only the trivial forward-gap bound $q+1$. | **PROOF** | Every $(v,k,1)$ difference set, Singer or not. |
| Ordinary Fourier interval completion excludes empty windows only at length $O(q^{3/2}\log q)$, with an explicit constant-free bound below. | **PROOF** | Every planar difference set and every dilate. |
| Exact higher factorial moments do give positive Bonferroni certificates at $q=5,7,11,13$, including $L=52$ at $q=13$ using moments through order $9$. | **COMPUTATION + PROOF of the finite Bonferroni inference** | The four stated finite Singer families; not an asymptotic estimate. |
| Standard multiplicative-character completion of the field-primitive trace sum has an asymptotically vacuous $q^{5/2}\log q$ threshold. | **PROOF (using the classical Gauss-sum bound)** | The undecimated, field-primitive case $U=1$; this is not claimed for an improved or different method. |
| Existence of an empty window at $L=cq\log q$ requires higher-order or new geometric input. | **OPEN** | No implication that higher-order input cannot work. |

If the raw-gap target were proved later, its stated consequence would be only a lower-order improvement of the lower Sidon construction, **not the prize**. This report makes no $h(N)$ upper-bound claim.

Replay status: m6 independently reconstructed the Singer $q=5$ value $A_{31}=14$ with separate code, and m8 independently derived and computationally checked the same unweighted window-moment identities. The new trace-value details, maximizing-unit list, and higher-order Bonferroni tables are still **provisional under the swarm rule requiring a named second worker's independent replay**.

## 1. Exact trace-run formulation

Let $E=\mathbf F_{q^3}$, $F=\mathbf F_q$, and let $\alpha$ generate $E^\times$. Put

$$D=\{i\in\mathbf Z/v:\operatorname{Tr}_{E/F}(\alpha^i)=0\},\qquad v=q^2+q+1,\quad k=q+1.$$

This is well-defined because $\alpha^v$ generates $F^\times$, so replacing $i$ by $i+v$ multiplies the trace by a nonzero base-field scalar.

Fix a unit $U$ modulo $v$, choose $V$ with $UV\equiv1\pmod v$, and consider residues $b+j$ for $0\le j<L$. Then

$$b+j\notin UD
\iff \operatorname{Tr}(\alpha^{V(b+j)})\ne0
\iff \operatorname{Tr}(\gamma\delta^j)\ne0,$$

where $\gamma=\alpha^{Vb}$ and $\delta=\alpha^V$. Since $V$ is a unit modulo $v$, $\delta$ generates the full projective cycle (although it need not generate $E^\times$).

**Off-by-one convention (PROOF).** A forward gap $G$ between two consecutive points of $UD$ has $G-1$ empty residues strictly between its endpoints. A longest such interior trace-nonzero run has length $L=G-1$. Conversely, any trace-nonzero run of length $L$ extends to an empty interior run and hence gives a forward gap at least $L+1$. This distinction matters when comparing an empty-window length with the numerical $A_v$.

## 2. Correction about trace-value equidistribution

For $c\in F^\times$,

$$\operatorname{Tr}(c x)=c\operatorname{Tr}(x).$$

Consequently:

* **PROOF:** trace zero is projectively well-defined;
* **PROOF:** on one projective cycle, the zero class occurs $q+1$ times and the total nonzero multiplicity is $v-(q+1)=q^2$;
* **PROOF:** individual nonzero values need not have equal counts on representatives $0\le i<v$; indeed, the full $q$-ary trace word is generally not periodic with period $v$;
* **PROOF:** on the full field cycle of length $q^3-1$, zero occurs $q^2-1$ times and each nonzero value occurs $q^2$ times.

**COMPUTATION ($q=5$, exact and awaiting independent replay).** My primitive-element construction gives

$$D=(12,16,18,21,28,29)\subset\mathbf Z/31.$$

Its trace counts on $i=0,\dots,30$, in value order $0,1,2,3,4$, are

$$6,\ 7,\ 3,\ 8,\ 7.$$

Thus the proposal that every value occurs $q$ or $q+1$ times is already false here. The useful binary fact—$6$ zero positions and $25$ nonzero positions—remains true and suffices for every argument below.

The same exact run verifies all $30$ ordered nonzero differences, every unit dilate, and

$$A_{31}=14.$$

The maximizing units are $1,5,6,8,9,14,17,22,23,25,26,30$. This agrees with both the coordinator and m6's independent GF-construction replay. The particular representative and maximizing-unit list above remain mine alone.

## 3. The additive-character identity points mainly toward upper control

Let $\psi$ be a nontrivial additive character of $F$. For every $x\in E$,

$$\mathbf 1_{\operatorname{Tr}(x)=0}=\frac1q\sum_{a\in F}\psi(a\operatorname{Tr}(x)).$$

For a candidate $(U,b,L)$ window, with $\gamma,\delta$ as above, the number of zero-trace positions is exactly

$$Z=\frac{L}{q}+\frac1q\sum_{a\in F^\times}
  \sum_{j=0}^{L-1}\psi(\operatorname{Tr}(a\gamma\delta^j)). \tag{1}$$

An empty window is the event $Z=0$.

This leads to two different tasks that must not be confused:

* **Upper control:** prove a nontrivial lower bound $Z>0$ for every candidate long window. Equation (1) is naturally suited to this.
* **Lower construction:** find one candidate with $Z=0$. A bound that makes every term in (1) close to its main term proves precisely the opposite conclusion.

For example, if every incomplete sum in (1) has modulus at most $B$, then

$$Z\ge \frac{L-(q-1)B}{q},$$

so $L>(q-1)B$ would rule out an empty window. It would not construct one.

**Mean-window test (PROOF, every planar difference set).** For $N_t=|D\cap(t+[0,L-1])|$,

$$\sum_{t\in\mathbf Z/v}N_t=kL.$$

At $L=q$, this sum is $q(q+1)=v-1$. Hence some $N_t=0$, giving an empty $q$-window and a forward gap at least $q+1$. This is exactly the trivial average-gap conclusion, with no logarithmic gain.

## 4. Exact weighted moments and their limitation

Take $L\le v$, weights $w_0,\dots,w_{L-1}\in\mathbf C$, and define

$$N_t=\sum_{j=0}^{L-1}w_j\mathbf 1_D(t+j),\qquad
W=\sum_jw_j,\qquad Q=\sum_j|w_j|^2.$$

**PROOF (every $(v,k,1)$ difference set).** For $j\ne\ell$, there is exactly one $t$ for which $t+j$ and $t+\ell$ both lie in $D$, because their difference is fixed and nonzero. For $j=\ell$, there are $k$ choices of $t$. Therefore

$$\boxed{\sum_tN_t=kW,\qquad \sum_t|N_t|^2=|W|^2+qQ.}\tag{2}$$

In the unweighted case $N_t=|D\cap(t+[0,L-1])|$, equation (2) becomes

$$\sum_tN_t=kL,\qquad \sum_tN_t^2=L^2+qL.$$

For a uniformly random $t$, its mean $\mu$ and variance are consequently

$$\mu=\frac{kL}{v},\qquad
\operatorname{Var}(N)=\frac{qL(v-L)}{v^2}. \tag{3}$$

At $L=O(q\log q)$, both $\mu$ and $\operatorname{Var}(N)$ have order $\log q$, just as for a Poisson-type random model. That resemblance is not an emptiness proof.

### A general two-point moment obstruction

Suppose $kL>v$, so $\mu>1$, and let $s=(L^2+qL)/v$ be the second moment. Define

$$H=\frac{s-\mu}{\mu-1}=\frac{L(L-1)}{kL-v},\qquad
p=\frac{\mu-1}{H-1}.$$

Then $H\ge\mu>1$, $0\le p\le1$, and the real random variable

$$X=1\quad\text{with probability }1-p,\qquad
X=H\quad\text{with probability }p$$

has mean $\mu$, second moment $s$, and no mass at zero. Hence no general real-valued first/second-moment inequality can force an empty window when $\mu>1$. This includes the scale $L\asymp q\log q$.

This is a moment-model obstruction, **not** a planar difference set with bounded gaps.

### Deliberate false integer certificate, caught exactly

At $q=5,L=6$, the required moments are

$$\mu=\frac{36}{31},\qquad s=\frac{66}{31}.$$

The **integer-valued** law

$$\Pr(X=1)=\frac{30}{31},\qquad \Pr(X=6)=\frac1{31}$$

has exactly these moments and $\Pr(X=0)=0$. Thus the deliberately proposed certificate “the $q=5,L=6$ first two moments force an empty window” is false. The code checks the two moment equations with `Fraction` arithmetic. It also constructs the actual Singer family and finds $A_{31}=14$, catching the separate false suggestion that this moment calculation limits the real maximum gap to $6$.

The two-point law is not claimed to be the actual Singer window census.

**Conclusion (PROOF).** Plain first/second moments do not advance the forward-gap lower bound beyond $q+1$. Integrality or higher moments would have to enter in an essential way.

## 5. An explicit planar-Fourier upper-control threshold

For completeness, here is the precise scale at which the usual one-window Fourier argument succeeds. Define

$$\widehat D(h)=\sum_{d\in D}e^{2\pi i hd/v}.$$

For $h\ne0$, uniqueness of nonzero ordered differences gives

$$|\widehat D(h)|^2=k+\sum_{\delta\ne0}e^{2\pi i h\delta/v}=k-1=q. \tag{4}$$

Let $I$ be an interval of $L$ residues. The geometric-series bound and $\sin(\pi r/v)\ge2r/v$ for $r\le v/2$ give

$$\sum_{h\ne0}|\widehat I(h)|
 \le vH_m,\qquad m=\frac{v-1}{2},\qquad H_m=\sum_{r=1}^m\frac1r.$$

If a translate of $I$ is empty of $D$, Parseval and (4) yield

$$0=\frac{kL}{v}+\frac1v\sum_{h\ne0}\widehat D(h)\overline{\widehat I(h)}
\quad\Longrightarrow\quad
\frac{kL}{v}\le\sqrt q\,H_m.$$

Therefore every empty interval length satisfies

$$L\le \frac{v\sqrt q}{k}H_m.
\tag{5}$$

Since $G-1$ is an empty interval length for a forward gap $G$,

$$\boxed{\ G\le1+\left\lfloor\frac{v\sqrt q}{k}H_{(v-1)/2}\right\rfloor.\ } \tag{6}$$

The right side is $O(q^{3/2}\log q)$ (with $H_m=\log v+O(1)$). This is an upper restriction on gaps; it neither supplies nor contradicts the desired lower construction at $cq\log q$.

**Exact $q=5$ instance (COMPUTATION).** Here

$$H_{15}=\frac{1195757}{360360},\qquad
\left(\frac{31\sqrt5}{6}H_{15}\right)^2
=\frac{1374071245730089}{934987173120},$$

so (6) gives $G\le39$, compared with the computed $A_{31}=14$.

## 6. What a standard Weil/Gauss-sum completion gives

This section isolates the most direct field-character attempt, rather than attributing a universal barrier to all algebraic geometry.

Take the undecimated case $U=1$, with $\delta=\alpha$ generating $E^\times$, and set $n=q^3-1$. Fix $\beta\ne0$ and abbreviate $\Psi(x)=\psi(\operatorname{Tr}(\beta x))$. For $0\le r<n$, define the multiplicative character $\chi_r(\alpha^s)=e^{2\pi irs/n}$ and

$$S_r=\sum_{x\in E^\times}\Psi(x)\chi_r(x).$$

Then $S_0=-1$, while the classical Gauss-sum estimate gives $|S_r|=q^{3/2}$ for $r\ne0$. Fourier completion of $0\le j<L$ on the cyclic exponent group gives, for

$$A_L=\sum_{j=0}^{L-1}\Psi(\alpha^j),$$

the exact formula

$$A_L=-\frac{L}{n}+\frac1n\sum_{r=1}^{n-1}S_r
 \sum_{t=0}^{L-1}e^{-2\pi irt/n}.$$

The same geometric-series harmonic estimate as above yields

$$|A_L|\le \frac{L}{n}+q^{3/2}H_{\lfloor n/2\rfloor}
 \le B:=1+q^{3/2}H_{\lfloor n/2\rfloor} \qquad(L\le n).\tag{7}$$

Using (7) for every nonzero $a$ in (1), a zero is guaranteed once

$$L>(q-1)\left(1+q^{3/2}H_{\lfloor(q^3-1)/2\rfloor}\right). \tag{8}$$

Asymptotically the right side has order $q^{5/2}\log q$, which is larger than $v\asymp q^2$. **This standard completion is therefore vacuous for cyclic-gap upper control at large $q$.** It also does not address existence of $Z=0$ at all.

At $q=5$, (8) is $L>4+20H_{62}\sqrt5$. The included exact arithmetic checks that this threshold exceeds $31$, the whole cyclic length.

**DEAD END, with scope:** undecimated incomplete trace sums plus standard Gauss-sum completion do not reach a useful gap threshold. Better cancellation, a different average, or a product/empty-window method is not ruled out.

REPAIR: Replace one-window completion and second moments with unit-averaged higher factorial moments; the exact finite Bonferroni tests in Section 7 specify the required correlation order.

## 7. Higher moments: exact finite Bonferroni certificates

Let the sample space consist of every pair $(U,t)$, where $U$ is a unit modulo $v$ and $t\in\mathbf Z/v$, and let $N=|UD\cap(t+[0,L-1])|$. Write

$$F_r=\mathbf E[(N)_r],\qquad (N)_r=N(N-1)\cdots(N-r+1).$$

Inclusion-exclusion gives the exact empty-window probability

$$\Pr(N=0)=\sum_{r\ge0}rac{(-1)^rF_r}{r!}.$$

For odd $R$, the truncated sum $B_R=\sum_{r=0}^R(-1)^rF_r/r!$ is a rigorous lower bound on $\Pr(N=0)$; for even $R$, it is an upper bound. Thus a positive odd-order partial sum certifies an empty window and hence a forward gap at least $L+1$. No independence or Poisson hypothesis is involved.

The unit average has the exact first two factorial moments

$$F_1=rac{kL}{v},\qquad F_2=rac{L(L-1)}{v}. 	ag{9}$$

Indeed, two distinct window positions have a fixed nonzero difference; for each unit $U$, planar uniqueness leaves exactly one translate $t$ realizing any prescribed ordered pair of $D$-elements. The same derivation leaves triple correlations undetermined at $F_3$; my estimates therefore cannot replace higher moments by a random model.

### Computed certificates

The script `rawgap_bonferroni.py` enumerates the full finite sample space, calculates every occupancy histogram with integers, and evaluates every partial sum with `Fraction`. It asserts all Bonferroni upper/lower inequalities against the directly counted empty probability.

| $q$ | $L$ | mean $F_1$ | first positive odd order $R$ | rigorous lower bound on $\Pr(N=0)$ | certified $G$ | actual computed $A_v$ |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 10 | $60/31$ | 3 | $4/155$ | 11 | 14 |
| 7 | 21 | $56/19$ | 7 | $1/342$ | 22 | 22 |
| 11 | 44 | $528/133$ | 9 | $2/1197$ | 45 | 48 |
| 13 | 52 | $728/183$ | 9 | $7/3660$ | 53 | 56 |

At $q=7$, the order-$7$ certificate is tight: its lower bound equals the directly counted empty probability, and the guaranteed gap $22$ equals $A_{57}$. The bounds also equal the directly counted probability at the displayed maximal-$L$ rows for $q=11,13$.

For $q=13$, increasing the window length through $L=q,2q,3q,4q$ gives minimum positive odd orders

$$R=1,\ 5,\ 7,\ 9.$$

The complete tables for $q=5,7,11,13$ and $L=mq$, $1\le m\le6$, are in `rawgap_bonferroni.csv` and `.json`, including the rows with zero empty probability. **GUESS (finite-data heuristic only):** these experiments motivate investigating factorial moments through order roughly $2F_1+1$. They do **not** prove that this pattern persists or give an asymptotic character estimate.

**COMPUTATION, awaiting named second-worker replay.** The four certificates above and the order sequence $1,5,7,9$ have not yet been independently replayed.

### What an asymptotic proof now needs

At $L=cq\log q$, the mean occupancy is $F_1\sim c\log q$. One possible route is to estimate enough mixed unit/translate factorial moments to make an odd Bonferroni truncation positive. This is stronger than the exact identities (2) or (9), but the finite computations show that the strategy is not merely hypothetical.

A second route would expand the full-support indicator

$$\prod_{j<L}\left(1-\mathbf1_{\operatorname{Tr}(\gamma\delta^j)=0}
ight).$$

A naive expansion has $q^L$ coefficient tuples, so term-by-term triangle bounds are not viable at the desired scale; substantial cancellation or an algebraic identity would be essential.

**OPEN:** no estimate supplied here controls arbitrarily high moments as $q$ grows. A numerical resemblance to Poisson moments would be only a **GUESS**. The next analytic task is therefore precise: reproduce the finite positive Bonferroni mechanism using asymptotically controlled Singer correlations, rather than computing still more raw-gap rows.

**This is not the best universal algebraic lower bound.** The limitation to $q+1$ in Section 4 concerns first/second window moments alone; m8's separate direction obtains a stronger constant from distinct cyclic gaps.

## 8. Reproducibility and verification ledger

Run:

```bash
python3 rawgap_character_checks.py > check_run.log
python3 rawgap_bonferroni.py > bonferroni_run.log
sha256sum -c SHA256SUMS
```

Outputs:

* `rawgap_character_q5.json`: field data, Singer set, every unit gap, trace counts, exact thresholds, and the caught false certificate;
* `rawgap_window_moments_q5.csv`: $U=1$ window sums and sums of squares for every $1\le L\le31$;
* `rawgap_bonferroni.py`: higher-moment/Bonferroni driver;
* `rawgap_bonferroni.csv` and `.json`: all finite sample results, histograms, and partial sums;
* `check_run.log` and `bonferroni_run.log`: console output ending in exact-check PASS lines;
* `SHA256SUMS`: hashes of the report, source, and data artifacts.

The run constructs $\mathbf F_{125}$ afresh, verifies primitivity and the ordered-difference property, scans all $30$ units, and checks both moment identities for all $30\times31=930$ unit/window-length combinations. It uses only integers and `Fraction`, with no numerical Fourier or finite-field approximations.

The higher-order run rebuilds every required Singer set afresh and checks all $A_v$ values used in its table. No raw-gap lower-bound theorem at an asymptotic logarithmic multiple is claimed. No bounded-gap counterexample family was found.

NEEDS: A named second worker to replay the new trace counts and Bonferroni tables; asymptotic higher-correlation estimates are needed for progress toward $cq\log q$.
FOR THE OWNER: Use the explicit method thresholds, moment obstruction, and positive finite Bonferroni certificates; the asymptotic raw-gap conjecture remains OPEN, with no counterexample claimed.
