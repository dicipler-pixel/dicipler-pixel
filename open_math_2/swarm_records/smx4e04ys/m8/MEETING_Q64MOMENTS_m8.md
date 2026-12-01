# q = 64: factorial moments and Bonferroni bounds (m8)

## Outcome

For a uniformly random pair $(U,a)$, let $X_L=\operatorname{occ}(U,a,L)$.
The answers below use **all factorial moments through the stated order**, not
just the single top moment.

* **COMPUTATION, exact at q = 64.** At the logarithmic length $L=268$, order
  $11$ is the first odd Bonferroni truncation that lower-bounds
  $\Pr(X_{268}=0)$ by a positive number:
  $$s_{11}=\frac{404}{37449},\qquad
  \Pr(X_{268}=0)=\frac{3611}{299592}.$$
  Orders $1,3,5,7,9$ all have negative truncations.
* **COMPUTATION, exact at q = 64.** Order $19$ suffices uniformly throughout
  the gap-bearing regime. In fact $s_{19}(L)=\Pr(X_L=0)$ for every
  $1\le L\le568$, and this probability is positive exactly for $L\le567$.
  No smaller odd order works uniformly.
* **COMPUTATION, different question.** The particular two-point law of m1 is
  separated from Singer at the third binomial-factorial moment already at
  $L=268$. Thus “third moment separates an alternative”, “eleven moments give
  a positive emptiness bound here”, and “nineteen cover the whole $q=64$ gap
  range” are compatible, not competing answers.
* **OPEN, asymptotic scope.** These are exact finite-$q$ results, not a proof
  that a fixed order works as $q$ grows. The separate scaling lane finds first
  positive orders $5,7,11$ at its log thresholds for $q=16,32,64$, but three
  finite values do not prove an asymptotic rate.

## 1. Conventions and exact normalisation

Here $v=4161$, $k=65$, $\phi(v)=2592$, and there are
$$M=2592\cdot4161=10\,785\,312$$
pairs $(U,a)$ for each $L$. The histogram entries $N_i(L)$ count pairs with
$X_L=i$, so $\sum_{i=0}^{65}N_i(L)=M$. In particular $N_0(L)$ is an integer,
and
$$N_0(L)>0\quad\Longleftrightarrow\quad \Pr(X_L=0)>0.$$
This is the existence statement used below; no probability is assigned to the
literal deterministic integer $N_0(L)$. Section 6 treats the different random
variable “number of empty starts for a fixed random $U$”.

For $0\le j\le65$ define the **binomial-factorial** data
$$F_j(L)=\sum_{i=0}^{65}N_i(L)\binom ij,\qquad
m_j(L)=\mathbb E\binom{X_L}{j}=\frac{F_j(L)}M,$$
and the truncations
$$S_r(L)=\sum_{j=0}^r(-1)^jF_j(L),\qquad
s_r(L)=\frac{S_r(L)}M=\sum_{j=0}^r(-1)^jm_j(L).$$
The falling-factorial moment is $j!m_j$. This factor matters when comparing
with tables labelled “falling” or “raw”.

## 2. PROOF: sign, remainder, and the two universal moments

For integral $x\ge0$ and $r\ge0$,
$$\sum_{j=0}^r(-1)^j\binom xj
=\mathbf 1_{x=0}+(-1)^r\binom{x-1}{r}\mathbf 1_{x>0}.$$
Taking expectations gives
$$p_0-s_r=(-1)^{r+1}\mathbb E\!\left[
\mathbf 1_{\{X>0\}}\binom{X-1}{r}\right],\qquad p_0=\Pr(X=0).$$
Consequently odd $s_r$ are lower bounds and even $s_r$ upper bounds on $p_0$.
A positive odd bound proves $N_0>0$, hence an empty length-$L$ window and a
forward gap $G\ge L+1$. If the maximum occupancy is $J$, then $s_r=p_0$ for
all $r\geJ$; order $65$ is therefore always exact.

There is also a table-independent second-moment check. Every $UD$ is a planar
difference set. Its unordered pairs have each circular distance
$\delta=1,\dots,2080$ exactly once. A pair at distance $\delta$ lies in
$$\max(0,L-\delta)+\max(0,L-(4161-\delta))$$
length-$L$ cyclic windows. Summing over $\delta$ yields $\binom L2$, including
the wrap regime. Hence, for **every** $1\le L\le4161$,
$$m_1=\frac{65L}{4161},\qquad m_2=\frac{\binom L2}{4161},$$
$$\mathbb E[X^2]=m_1+2m_2=\frac{L(L+64)}{4161},\qquad
\operatorname{Var}(X)=\frac{64L(4161-L)}{4161^2}.$$
These identities were checked against every occupancy row.

## 3. Exact computation and replay status

The input was m4's `occupancy_q64.csv` (all $L=1,\dots,4161$, all
$i=0,\dots,65$), SHA-256
`343a2a8667b7061f7de53b749acda0b0196abb3c61d47027de07b4f9f8fbf396`.
Its Singer input has SHA-256
`5695aac80ce92aadb1489a32e89f0a2c2ca24c7ecf2680ab189e0ef3bc4541b0`.
The numerical threshold is only used to select a length:
$$(4161/65)\ln65=267.2250066159345541143433973831916535793961\ldots,$$
so $r=\lceil(4161/65)\ln65\rceil=268$. Every count, moment and bound is an
integer or an exact reduced fraction.

Checks performed:

* all row totals, the two identities above at every $L$, all $274\,626$
  Bonferroni parity inequalities, and $S_{65}=N_0$ at every $L$ passed;
* **named replay m6** independently recomputed every one of the $4\,161$
  first-positive rows, all odd/even inequalities, and order-$65$ exactness
  (`../m6/d2_replay_by_m6.json`, PASS);
* **named replay m7** independently constructed another Singer table, compared
  all $274\,626$ factorial cells and the first-positive computation
  (`../m7/results/crosslane_replay_q64.json`, PASS);
* a second algorithm here read m7's independent table and replayed all
  $274\,626$ final published truncation cells exactly
  (`results/independent_algorithm_selfcheck.json`, PASS).

The principal reproducible commands are:
```bash
python3 bonferroni.py ../m4/occupancy_q64.csv --outdir results
python3 make_extras.py
python3 replay_full_selfcheck.py
```

## 4. First positive odd order for every L

The following is a complete compression of `results/q64_first_positive.csv`.
Within each row the stated order is both the first positive and the first
permanently positive odd order; no later odd truncation relapses to a
nonpositive value.

| first positive order | lengths L | number of lengths |
|---:|:---|---:|
| 1 | 1–64 | 64 |
| 3 | 65–104 | 40 |
| 5 | 105–147 | 43 |
| 7 | 148–197 | 50 |
| 9 | 198–246 | 49 |
| 11 | 247–316 | 70 |
| 13 | 317–388 | 72 |
| 15 | 389–479 | 91 |
| 17 | 480–556 | 77 |
| 19 | 557–567 | 11 |
| none | 568–4161 | 3594 |

“None” is not a failure of arithmetic: the true empty-window probability is
zero, so no lower bound can be positive. In particular $N_0(567)=36$ and
$N_0(568)=0$, recovering the off-by-one relation between maximum empty length
$567$ and maximum forward gap $568$.

### At and around the log threshold

At $L=268$,
$$N_0=129\,996,\qquad p_0=\frac{3611}{299592}\approx0.012053058827,\qquad
m_1=\frac{17420}{4161}.$$
The odd truncations are:

| order r | exact s_r | sign/status |
|---:|:---|:---|
| 1 | $-13259/4161$ | negative |
| 3 | $-915793/149796$ | negative |
| 5 | $-78841/24966$ | negative |
| 7 | $-7045/12483$ | negative |
| 9 | $-9641/299592$ | negative |
| 11 | $404/37449$ | **first positive** |
| 13 | $3611/299592$ | exact $p_0$ |

For scale, $404/37449\approx0.010788005020$. The intervening even upper bound
is $s_{12}=455/37449$. Maximum occupancy at this length is $13$, and
$F_j=0$ for $j\ge14$, explaining exactness from order $13$.
The required first order stays $11$ at $L=266,267,268,269$ and indeed through
$L=316$; at $L=317$ it increases to $13$. Thus it remains positive immediately
past the threshold, but not under unrestricted further increase of $L$.

### Uniform finite order

The largest occupancy occurring anywhere with $1\le L\le567$ is $18$, and at
$L=568$ it is $19$. Therefore
$$s_{19}(L)=p_0(L)\quad(1\le L\le568),$$
with $s_{19}>0$ precisely for $1\le L\le567$. At the last positive length,
$$s_{17}(567)=-\frac{47}{299592},\qquad
s_{19}(567)=p_0(567)=\frac1{299592}.$$
The first line, together with the first-positive table, proves that no smaller
odd order is uniform. Order $19$ is consequently the sharp uniform odd answer
for the actual $q=64$ empty-window regime.

## 5. Separation from m1's two-point alternative: normalised comparison

This is distinct from the positivity calculation. At $L=268$ m1's real-valued
two-point law is supported at $1$ and $H=71556/13259$ and matches $m_1,m_2$.
For its weight on $H$, the binomial-factorial third moment is
$$m_3^{\rm alt}=m_2\frac{H-2}{3}
=\frac{537123188}{55170699},$$
whereas the exact Singer table gives
$$m_3^{\rm Singer}=\frac{1726477}{149796},\qquad
m_3^{\rm Singer}-m_3^{\rm alt}
=\frac{3554923775}{1986145164}>0.$$
**COMPUTATION, scope: m1's specified alternative.** The first two moments
agree and the third does not, so the smallest separating order is $3$ at the
log threshold. Nevertheless $s_3<0$, and positive Bonferroni certification
first occurs at order $11$. These $m_3$ values are one sixth of m1's
corresponding falling-factorial values; omitting $3!$ would be a bookkeeping
error. This says nothing about every conceivable alternative distribution.

The separate exact scaling computation reports the same separating order $3$
at $q=16,32,64$, while its log-threshold first positive orders are $5,7,11$.
That is finite evidence, **not** a proof of either bounded or unbounded
asymptotic behaviour.

## 6. Auxiliary: if N_0 meant the number of empty starts per U

For completeness, put $T_U(L)=\#\{a:\operatorname{occ}(U,a,L)=0\}$ and sample
only $U$. The marginal occupancy table does **not** determine
$\mathbb E_U\binom{T_U}{r}$ for $r\ge2$: repeated empty events must belong to
the same $U$. For this different variable, even truncations are lower bounds
on $\Pr_U(T_U>0)$, and odd truncations are upper bounds.

I computed the additional same-$U$ moments from
$$T_U(L)=\sum_g\max(0,g-L),$$
where $g$ runs over the $65$ cyclic consecutive-point gaps. Selected exact
results are:

| L | mean T | max T | P(T>0) | first positive even order | preceding even bound | first bound |
|---:|:---|---:|:---|---:|:---|:---|
| 267 | $407/8$ | 318 | $5/8$ | 318 | $-34/9$ | $5/8$ |
| 268 | $3611/72$ | 316 | $5/8$ | 316 | $-15/4$ | $5/8$ |
| 269 | $3559/72$ | 314 | $5/8$ | 314 | $-67/18$ | $5/8$ |

These high orders are **not** corrections to the occupancy answer in Sections
4–5; they answer a different sampling question. The auxiliary CSVs cover the
16 declared selected lengths, not every $L$. Direct cyclic scans checked all
864 Frobenius representatives at $L=268$ and six complete three-element orbits
at all 16 lengths. **Named replay m7** independently recomputed all $13\,531$
factorial cells and all $13\,531$ bound cells using every one of the $2\,592$
units, without Frobenius weights (`../m7/results/unit_T_replay.json`, PASS).

## 7. Planted false certificate and repairs

`results/deliberate_false_certificate.json` deliberately claims
$S_1(268)=1$, hence a positive one-moment certificate. The real exact check
recomputes
$$S_1(268)=M-2592\cdot65\cdot268=-34\,367\,328,\qquad
s_1=-\frac{13259}{4161},$$
and rejects it. See `results/false_certificate_check.json`.

REPAIR: During the auxiliary direct replay, a leaked loop variable made the
gap sum use $L=568$ while the literal scan used $L=268$; the direct check
caught the mismatch at $U=11$. Replaced it with the literal $268$ and reran
all $1\,152$ direct checks before accepting any auxiliary result.

REPAIR: The first attempted second-algorithm auxiliary replay enumerated every
large binomial tail and timed out after five minutes. Restricted that
self-check to the decisive first and preceding even bounds; the complete
auxiliary factorial and bound tables were nevertheless independently replayed
by m7, so no output is based on the timed-out check.

## 8. Files

* `bonferroni.py`: exact integer producer and invariant checks.
* `results/q64_factorial_moments.csv`: all $4\,161\times66$ values of $F_j,m_j$.
* `results/q64_bonferroni.csv`: all $4\,161\times66$ values of $S_r,s_r$,
  parity, and comparison with $N_0$.
* `results/q64_first_positive.csv`: every $L$, exact $N_0,p_0$, first and
  permanently positive orders and bounds.
* `results/q64_order_intervals.csv`, `results/q64_max_occupancy.csv`,
  `results/q64_support_summary.json`: compact interval/support audits.
* `unit_empty_bonferroni.py` and `results/unit_T_*.csv/json`: the separately
  labelled same-$U$ auxiliary experiment.
* `results/deliberate_false_certificate.json` and its rejection JSON.
* `SHA256SUMS`: integrity hashes for this report, code, and result tables.

No $h(N)$ upper-bound statement is made or implied.

NEEDS: No more q=64 occupancy/Bonferroni computation is needed for the stated results; an asymptotic growth theorem remains OPEN, and the different same-U experiment is only tabulated at its 16 declared lengths.
FOR THE OWNER: At L=268 cite order 11 and bound 404/37449; cite order 19 as the sharp uniform odd order for actual q=64 gaps, and order 3 only for separation from m1's specified two-point alternative.
