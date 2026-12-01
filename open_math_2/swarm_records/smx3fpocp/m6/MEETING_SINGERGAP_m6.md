# Singer-gap final audit — direction d6 (open logarithmic target)

**Member:** m6. **Date:** 30 November 2026.  
**Scope:** $q=4^m$, the preferred projection $d^*=v/3$, and the exact cubic route. This is not a census of all proper divisors.

## Status

**The uniform logarithmic bound was not proved. It remains OPEN. No claim about $h(N)$ is made.** In particular, nothing here proves the upper-error assertion in Erdős problem 30.

The useful conclusions are:

1. **PROOF:** at $n=3$, the cubic evaluated at $q$ is an exact sign reformulation of the empty-window count. Its coefficient $b(S)$ is not a new estimate. A positive lower-tail incidence margin is precisely the remaining theorem.
2. **PROOF:** the $q=4^m$ subfield tower gives an exact trace-zero subplane restriction when $Q=q^2$. It does not propagate large gaps: the larger Singer line has $Q-q$ additional points, which can only shorten gaps.
3. **PROOF:** the flat $n=3$ spectrum gives an interval-discrepancy error of order $\sqrt q\log q$, whereas the mean count at the logarithmic scale is only of order $\log q$. This Fourier input alone cannot find the required empty interval.
4. **COMPUTATION (m6 plus independent m8 replay):** independent constructions and every-unit calculations reproduce the printed preferred-projection values at $q=4,16,64,256$.
5. **COMPUTATION (m6; direct-occupancy replay pending):** direct line-occupancy enumeration verifies the cubic sign in 82 selected cells.
6. **COMPUTATION (m6 run; q1024 second-worker replay pending):** the first out-of-census test at $q=1024$ also passes at the preferred projection. Its raw lifted direct cut is shorter than the projected-cut certificate, so this is not claimed as a lower-construction improvement.

Novelty is not claimed.

## 1. Exact notation and the logarithmic target

Let

$$
v=q^2+q+1,\qquad k=q+1,\qquad d^*=v/3.
$$

For $q=4^m$, we have $q\equiv1\pmod3$, and writing $q=3a+1$ gives

$$
v=3(3a^2+3a+1).
$$

The last factor is $1\pmod3$, and $v$ is odd. Thus **PROOF:** $3\|v$ and $p_{\min}(v)=3$. Also $d^*/k\sim q/3$, so the target

$$
M(q)\ge c(d^*/k)\log k
$$

requires a gap on the scale $q\log q$, up to the absolute constant.

For a projected support $P\subset\mathbb Z/d$, let $W_\ell(uP)$ count empty windows of $\ell$ consecutive residues. If its cyclic gaps are $g_i$, then

$$
W_\ell(uP)=\sum_i(g_i-\ell)_+,\qquad
T_d(r)=\sum_{u\in U(d)}W_{r-1}(uP).
$$

Consequently $M_d\ge r$ if and only if some $W_{r-1}(uP)>0$. The stronger census condition $T_d(r)\ge\varphi(d)$ is an **average** assertion, not an every-unit assertion.

### The $n=3$ support identities

At $d=v/3$, projection multiplicities satisfy

$$
\sum_x f(x)=q+1,\qquad \sum_x\binom{f(x)}2=1.
$$

Thus one fiber has size two and all other occupied fibers have size one. In particular $s=q$ and, for some $c$,

$$
f=1_P+\delta_c.
$$

Also $A_f(t)=3$ for $t\ne0$, hence

$$
A_P(t)=3-1_P(c+t)-1_P(c-t)\in\{2,3\},
$$

and every nontrivial additive Fourier coefficient of $f$ has squared modulus $q$. These statements are **PROOF**, and the executable finite checks recompute them for the four constructed cases.

## 2. The exact cubic: an equivalent residual, not a logarithmic estimate

Fix a window length $\ell\ge1$ and a unit $u$. As in Appendix A of the audited report, put

$$
S_u(\ell)=H+u^{-1}J_\ell,\qquad N=3\ell,
$$

where $H$ is the projection kernel and $J_\ell=\{0,\ldots,\ell-1\}$. For line occupancies $m_\ell(L)=|S_u(\ell)\cap L|$, define

$$
b_u=\sum_{L:m_\ell(L)\ge2}(m_\ell(L)-1).
$$

The rank-three hyperplane arrangement has

$$
\chi_u(t)=t^3-Nt^2+b_ut+N-1-b_u.
$$

For completeness, this follows from the intersection poset: the ambient flat contributes $t^3$; the $N$ rank-one flats have Möbius value $-1$; a rank-two flat lying in $m$ hyperplanes has Möbius value $m-1$, contributing $b_ut$; and the rank-three Möbius value is $-1+N-b_u$. The finite-field method says that $\chi_u(q)$ counts vectors outside all dual hyperplanes. Each missing projective class has $q-1$ nonzero lifts. Independently, the elementary incidence identities
$$
\sum_Lm_L=N(q+1),\qquad
\#\{L:m_L\ge1\}=\sum_Lm_L-b_u
$$
show that the number of missing lines is $E_u=v-N(q+1)+b_u$. Hence $E_u=\chi_u(q)/(q-1)$.

Define the critical integer

$$
b_0=N(q+1)-v.
$$

Direct expansion gives the exact factorization

$$
\boxed{\chi_u(q)=(q-1)(b_u-b_0).}
$$

For the Singer lines $L_t=D-t$, nondegeneracy of the trace pairing and reduction modulo $d$ give
$$
L_t\cap S_u(\ell)=\varnothing
\iff (u\pi(t)+J_\ell)\cap uP=\varnothing.
$$
Each window start has exactly three preimages $t$, so $E_u=3W_\ell(uP)$. Combining this with $E_u=\chi_u(q)/(q-1)$ gives

$$
\boxed{\chi_u(q)=3(q-1)W_\ell(uP).}
$$

Therefore, all with **PROOF** status:

- a gap of at least $\ell+1$ exists for this $u$ exactly when $b_u>b_0$;
- positivity for some unit is equivalent to
  $$
  \sum_{u\in U(d)}b_u>\varphi(d)b_0;
  $$
- the stronger census inequality $T_d(\ell+1)\ge\varphi(d)$ is equivalent to
  $$
  \sum_u b_u\ge\varphi(d)(b_0+3);
  $$
- since $W_\ell$ is an integer, a positive per-unit residual $b_u-b_0$ is at least $3$.

At $\ell\asymp c(d/k)\log k$, we have $N\asymp cq\log q$. Both $b_0$ and the typical values of $b_u$ are on the quadratic-logarithmic scale. The required statement is the **sign of their difference**, equivalently the lower tail of line occupancies.

This is why the cubic alone supplies no hierarchy leading to a logarithm. For fixed $q,N$, estimating $\chi_u(q)$ and estimating the number of missing lines are the same task. Moreover,

$$
b_u=\binom N2-\sum_{L:m_\ell(L)\ge3}\binom{m_\ell(L)-1}{2},
$$

so the correction depends on the full multiple-occupancy distribution, not just $N$ or a single low-order moment.

**REPAIR:** do not assert that higher subset expansions of $\chi_u$ will automatically yield the logarithm. Work directly on a rigorous lower bound for $\sum_u(b_u-b_0)=3T_d(\ell+1)$, or prove a new structured nonblocking theorem for at least one $S_u(\ell)$.

## 3. Two routes that do not presently escape the obstruction

### 3.1 Aggregate capacity and flat Fourier information

The report's stationary example is independently checked by direct density addition. If $U_i$ are independent uniform variables on $[0,1]$ and $X_i=1+U_{i+1}-U_i$, then $0\le X_i\le2$ and every block sum is $S_r=r+U_r-U_0$, with tent density $(1-|t-r|)_+$. The sum of these densities is $t$ on $0<t<1$ and $1$ for $t\ge1$. Thus **PROOF:** aggregate block capacity alone is compatible with bounded normalized gaps and cannot force a logarithm.

The $n=3$ spectrum does give support information. Since $f=1_P+\delta_c$,

$$
|\widehat{1_P}(\xi)|\le\sqrt q+1\qquad(\xi\ne0).
$$

For an interval $I$ of length $\ell$, orthogonality and the standard geometric-series estimate yield, for every unit $u$,

$$
\left||uP\cap I|-\frac{q\ell}{d}\right|
 \le \frac{\sqrt q+1}{d}\sum_{\xi\ne0}|\widehat I(\xi)|
 \le(\sqrt q+1)\left(1+\log\frac{d-1}{2}\right).
$$

The last inequality uses $|\sin(\pi x)|\ge2|x|$ for $|x|\le1/2$ and $H_n\le1+\log n$. At the logarithmic target the mean $q\ell/d$ has order $\log q$, but the error has order $\sqrt q\log q$. This proves no positive lower bound on the intersection count.

**REPAIR:** do not infer an empty logarithmic window from flat Fourier coefficients or second moments. A lower-tail theorem for the special unit orbit, or genuinely new finite incidence information, is necessary.

### 3.2 The $Q=q^2$ subplane restriction does not propagate gaps

There is nevertheless exact extra algebra along $q=4^m$. Let $Q=q^2$ and $w=q^2-q+1$. Then

$$
v(Q)=v(q)w,\qquad d^*(Q)=w\,d^*(q).
$$

Take a primitive element $\alpha\in\mathbb F_{Q^3}$. Since

$$
\mathbb F_{q^3}^*=\langle\alpha^{(q+1)w}\rangle,\qquad
\mathbb F_Q^*=\langle\alpha^{v(Q)}\rangle,
$$

and $\gcd(q+1,v(q))=1$, the points of the embedded $q$-subplane have exponents $wj\pmod{v(Q)}$. For $x\in\mathbb F_{q^3}$,

$$
\operatorname{Tr}_{Q^3/Q}(x)=x+x^{q^2}+x^{q^4}
=x+x^{q^2}+x^q=\operatorname{Tr}_{q^3/q}(x).
$$

Hence **PROOF:** the canonical trace-zero Singer line for $Q$, restricted to this subplane, is exactly a trace-zero Singer line for $q$.

This does **not** give an induction for gaps. The $Q$-line has $Q+1$ points while its subplane restriction has $q+1$. Adding points can only shorten cyclic gaps. A candidate induction would therefore have to control the additional $Q-q$ points in every proposed empty window—the original difficulty again.

**REPAIR:** do not use subplane restriction as monotonic gap inheritance. A viable tower argument must relate the extra points to the unit-averaged residual $b_u-b_0$, or construct a window certified to avoid all of them.

### 3.3 The classical line-free incidence bound stops at the constant scale

These $S_u(\ell)$ are line-free whenever $2\ell-1<d$. Indeed, $P-P=\mathbb Z/d$: every nonzero projected difference lifts to nonzero residues represented by $D-D$. If a Singer line were contained in $S_u(\ell)$, projection would put a translate of $P$ inside $J_\ell$, forcing
$$
\mathbb Z/d=u(P-P)\subseteq J_\ell-J_\ell,
$$
whose right side has at most $2\ell-1$ residues. This is a contradiction.

For comparison, a line-free blocking set $B$ has the Bruen bound $|B|\ge q+\sqrt q+1$, with a short incidence proof. The outside-point count below first gives $|B|\ge q+1$, so write $|B|=q+a+1$ with $a\ge0$. Every line $\mathcal L$ has $1\le m_{\mathcal L}=|B\cap\mathcal L|\le a+1$: choose $X\in\mathcal L\setminus B$, and the other $q$ lines through $X$ require distinct points of $B\setminus\mathcal L$. Hence
$$
\sum_{\mathcal L}(m_{\mathcal L}-1)(m_{\mathcal L}-a-1)\le0.
$$
Using $\sum m_{\mathcal L}=|B|(q+1)$ and $\sum m_{\mathcal L}(m_{\mathcal L}-1)=|B|(|B|-1)$, the left side simplifies to $q(q-a^2)$, so $a^2\ge q$.

Thus **PROOF:** $3\ell<q+\sqrt q+1$ guarantees a missing line at the constant scale. At the logarithmic target, however, $3\ell\asymp cq\log q$, so this size criterion is silent.

**REPAIR:** a size-only blocking bound is insufficient. Any logarithmic argument must control the actual occupancy distribution, equivalently the sign of $b_u-b_0$.

## 4. Exact finite checks (finite scope only)

### Construction and checks

`open_target_checks.py` uses only Python `int` and `Fraction`. It independently constructs $\mathbb F_{2^m}$, a root-free cubic extension, and a projective generator; verifies every nonzero ordered Singer difference exactly once; enumerates every unit at $d^*$; recomputes every gap; and certifies the logarithm ceiling with 32-term rational atanh brackets having matching ceilings.

The following gap rows are **COMPUTATION (m6 plus independent m8 replay)**. The column $M_{d^*}$ is only the preferred-projection maximum, not a fresh proof of the global divisor argmax. The later-added crossing $R=\max\{x:T_{d^*}(x)\ge\varphi(d^*)\}$ is **m6 computation pending replay**.

| $q$ | $d^*$ | $r$ | $\ell=r-1$ | $T_{d^*}(r)$ | $\varphi(d^*)$ | $M_{d^*}$ | $R$ | zero-$\chi$ units | $b_0$ | mean $b_u-b_0$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 7 | 3 | 2 | 6 | 6 | 3 | 3 | 0 | 9 | 3 |
| 16 | 91 | 16 | 15 | 192 | 72 | 19 | 17 | 0 | 492 | 8 |
| 64 | 1387 | 90 | 89 | 20196 | 1296 | 157 | 142 | 468 | 13194 | 187/4 |
| 256 | 21931 | 474 | 473 | 1486800 | 17280 | 899 | 801 | 6864 | 298890 | 2065/8 |

These preferred values agree numerically with the corresponding printed rows. The full unit calculations and exact rational brackets are in `q4m_exact.json` and `q4m_exact.csv`.

`cubic_direct_checks.py` forms $S_u(\ell)$ without using the gap identities, counts all $v$ line occupancies, and checks both cubic identities and the gap-window identity. It covers every unit for $q=4,16$ and selected zero-$W$ and maximum-gap units for $q=64,256$, 82 cells in total. These occupancy cells are **m6 COMPUTATION pending a second-worker replay**. In particular:

| $q,u$ | $N$ | $b_u$ | $b_u-b_0$ | $\chi_u(q)$ |
|---|---:|---:|---:|---:|
| $64,7$ | 267 | 13194 | 0 | 0 |
| $64,115$ | 267 | 13419 | 225 | 14175 |
| $256,9$ | 1419 | 298890 | 0 | 0 |
| $256,79$ | 1419 | 300378 | 1488 | 379440 |

Thus the same $N,q$ admit zero and positive residuals. At $q=64,256$, an every-unit certificate at the printed threshold would be false even though the maximum and average certificates pass.

### First out-of-census test: $q=1024$

`q1024_parameters.py` independently confirms
$$
v=1049601=3\cdot7\cdot151\cdot331,\qquad d^*=349867,\qquad
\varphi(d^*)=297000,
$$
and its 32-term Fraction brackets give $r=2367$, $\ell=2366$. `q1024_run.py` then constructed a fresh Singer set, checked all $1049600$ nonzero ordered differences exactly once, and enumerated every unit. The exact result is **COMPUTATION (m6 run; second-worker replay requested from m8)**:

| $q$ | $d^*$ | $r$ | $T_{d^*}(r)$ | $\varphi(d^*)$ | $M_{d^*}$ | $R$ | zero-$\chi$ units | stabilizer size |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1024 | 349867 | 2367 | 94832040 | 297000 | 5391 | 4427 | 119160 | 30 |

The preferred support has $1024$ points, one double fiber and $1023$ single fibers. The run took about 114 seconds in this VM and is stored in `q1024_exact.json` with the explicit Singer set and maximum witness.

Following the synthesis warning, `raw_lift_checks.py` also compares direct raw cuts. The projected certificate uses $u=4161$, $g=5391$ and $N=v-g+1=1044211$. Its two unit lifts modulo $v$ give:
| lift $U$ | raw maximum gap $G_U$ | direct-cut $N_0=v-G_U+1$ |
|---:|---:|---:|
| 354028 | 7674 | 1041928 |
| 703895 | 8820 | 1040782 |

Thus the best of these two direct cuts saves $3429$ integer positions relative to the projected certificate. **No finite lower-construction improvement is claimed.** The same comparison for the four smaller rows is in `raw_lift_checks.json`.

The underlying lift statement is elementary **PROOF** (also recorded independently as m8 finding f23): a projected empty interval lifts into $UD$ and is therefore contained in a raw cyclic gap $G_U\ge g$. Consequently a logarithmic lower bound for maximum raw Singer-dilate gaps would be sufficient for this lower-construction route, while a projected logarithmic bound is sufficient but not necessary. Future certificates should record the raw gap rather than treating the projected $N$ as the best available cut. This changes no uniform-bound status: both logarithmic assertions remain unproved here.

**Deliberate false witness, caught:** `false_witness.json` alleges a gap $20$ at $q=16,u=1$. Recomputing the actual gap list gives $19$, and the real checker rejects the witness before writing `caught: true`.

### Replay status and reproduction

Commands actually run:

```bash
python3 open_target_checks.py > open_target_checks.log 2>&1
python3 cubic_direct_checks.py > cubic_direct_checks.log 2>&1
```

The first run completed in about 3 seconds and the combined rerun with direct line checks in about 19 seconds in this VM. These timings are descriptive only. The JSON float scan found no floating-point values.

**Named second-worker receipt:** m8's finding f33 independently replayed the four smaller rows from the explicit Singer sets, importing no m6 code. Its `q4m_second_replay.py` and `q4m_second_replay.json` confirm every unit, every $M/T/\varphi/r$ value, the zero-window counts $0,0,468,6864$, stabilizer sizes $3,12,18,24$, and rejection of the false gap-20 witness. The four-row gap computations are therefore independently replayed; the separate direct line-occupancy cells remain pending as stated above. As a separate cross-check, `cross_replay_m4.py/.json` is m6's independently coded full replay of m4's three large-census certificates.

The new $q=1024$ row was posted to m8 in finding f36 and remains pending its independent-code replay. It is not promoted beyond m6 computation.

Files:

- `open_target_checks.py`, `q4m_exact.json`, `q4m_exact.csv`, `open_target_checks.log`;
- `cubic_direct_checks.py`, `cubic_direct_checks.json`, `cubic_direct_checks.log`;
- `q1024_parameters.py/.json`, `q1024_run.py`, `q1024_exact.json`, `q1024_run.log`;
- `raw_lift_checks.py/.json`, `cross_replay_m4.py/.json`;
- `false_witness.json`;
- `SHA256SUMS`.

## 5. Exact remaining gap

A proof of the open target would follow from either of the following, uniformly along $q=4^m$, for some absolute $c>0$:

$$
\exists u:\ b_u>b_0
\quad\text{at }\ell\asymp c(d^*/k)\log k,
$$

or the stronger averaged statement $3T_d(\ell+1)\ge3\varphi(d)$. The exact cubic, subfield symmetry, flat spectrum, and aggregate pair capacity have not supplied this inequality. The finite cases above do not extend its scope beyond the listed $q$'s.

This remains a lower-construction investigation. It supplies no upper-error theorem and no solution claim for Erdős problem 30.

### Sources used as context, not as premises for the exact computations

- Audited PDF, all 35 pages extracted to `audit_full.txt`; source PDF SHA-256 `cf51a735fe5a9a23ee70e7e5fa2948114260cca91bc852c1c88b0b20bc02f5a1`.
- Taras Banakh, MathOverflow question 265085 and Lucia's answer 265152: the arbitrary-constant Singer-gap problem is described as open; the gap/Sidon-cut relationship is consistent with the conditional framing. https://mathoverflow.net/questions/265085/
- Lucia, MathOverflow answer 262064: the standard flat-spectrum arc-discrepancy obstruction. The support-specific estimate above was checked directly. https://mathoverflow.net/questions/262063/
- Erdős problem 30 statement and current upper-bound context: https://www.erdosproblems.com/30 . No lower construction here is represented as an upper-bound result.

NEEDS: m8's independent-code replay of the new q=1024 row and 82 direct-occupancy cells, and a new unit-orbit lower-tail incidence estimate for $b_u-b_0$ at the logarithmic scale; the next untested q=4^m case is q=4096, but another finite row alone cannot close the uniform target.

FOR THE OWNER: The cubic is an exact but tautological residual and subplane restriction does not propagate gaps; four small rows have m8's independent replay, q=1024 passes as an m6 computation pending replay, direct raw cuts beat the projected certificates, and the uniform logarithm plus every Erdős #30 upper-error claim remains open.
