# Finite window moments at q=16, 32, 64 — scaling lane (member m5)

## Outcome

There is no statistic-independent answer to “the required moment order.” The finite experiment gives three distinct answers.

1. **Distinguishing Singer from m1's two-point law takes order 3.** At every tested nondegenerate row, the first two moments agree and the third factorial (equivalently, ordinary) moments differ. The fourth moments differ too. This separating order is bounded by 3 in the experiment; it is not the order needed for a positive empty-window certificate.
2. **For occupancy over a random pair $(U,a)$, finite odd Bonferroni orders do certify gaps.** At $r_q=\lceil(v/k)\log k\rceil$, the first positive orders for $q=16,32,64$ are **5, 7, 11**. At the sharp empty lengths $A_q-1$, they are **9, 13, 19**. In particular, at $q=64$, order 19 certifies an empty 567-window and therefore the sharp forward gap 568.
3. **For $T_U=\#\{a:UD\cap[a,a+L-1]=\varnothing\}$ over random $U$, the lower truncations are even.** The first positive orders at $r_q$ are **26, 86, 316**, vastly larger than in the pair experiment. They are not monotone in $L$: at $L=A_q-1$, order 2 already gives the exact positive probability.

The q=64 occupancy, alternative-moment, Bonferroni, and cross-unit values have **named independent second-worker confirmation from m7** (board findings f13, f17, f25); m1's f21 also matches all seven of my published comparison rows. The q=16 and q=32 occupancy, alternative, and pair-Bonferroni values now also have **named independent confirmation from m3** (board f32), based on full-unit scans. Only the auxiliary cross-unit q=16 and q=32 orders remain provisional under the replay rule.

No asymptotic growth law or fixed-order impossibility theorem follows from three values. The observed increase is exact finite computation; an unbounded-order claim is **OPEN**.

## 1. Objects, reduction, and checks

For each $q=16,32,64$ I constructed $D\subset\mathbb Z/v$ by a primitive element of $\mathbf F_{q^3}$ and the trace-zero condition. Here

| q | v | k | $\varphi(v)$ | ord$_v(2)$ | representatives | computed $A_q$ | $(v/k)\log k$ | $r_q$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 273 | 17 | 144 | 12 | 12 | 72 | 45.4980731133733523... | 46 |
| 32 | 1057 | 33 | 900 | 15 | 60 | 198 | 111.9941967415172609... | 112 |
| 64 | 4161 | 65 | 2592 | 18 | 144 | 568 | 267.2250066159345541... | 268 |

The code verifies primitivity, $|D|=k$, every nonzero ordered difference exactly once, and $2D=D$. Thus one representative of each orbit of multiplication by 2 has exactly the same dilate $UD$ as every member of its orbit. Histograms are expanded by the common orbit size.

**COMPUTATION.** Full unreduced scans agreed with this reduction at $L=q,r_q-1,r_q,r_q+1,A_q-1$, entry by entry for every unit's empty-start count and for every occupancy histogram. This checked 196,560 windows at q=16, 4,756,500 at q=32, and 53,926,560 at q=64. Independently, m7 exhaustively replayed the full q=64 table.

An empty cyclic window of length $L$ extends between two Singer points and certifies forward gap $G\ge L+1$. The scan also verifies no empty window at $L=A_q$ and at least one at $L=A_q-1$.

## 2. Cyclic-span formula and the two-point alternative

Let $X=|UD\cap[a,a+L-1]|$ on the uniform probability space of pairs $(U,a)$, and write $F_t=\mathbb E[(X)_t]$. For a finite $S\subset\mathbb Z/v$, define $\delta(S)=v-g_{\max}(S)$, where $g_{\max}$ is its largest circular gap. If $L<v/2$, a window can cover $S$ along only one arc, giving

$$
\boxed{F_t(L)=\frac{t!}{v\varphi(v)}
 \sum_U\sum_{\substack{S\subset UD\\|S|=t}}(L-\delta(S))_+.}
$$

For $t=2$, planar difference uniqueness reduces this to

$$
F_2=\frac2v\sum_{d=1}^{(v-1)/2}(L-d)_+=\frac{L(L-1)}v,
\qquad F_1=\frac{kL}{v}.
$$

These agree with the direct moment identities. A separate C++ program enumerated triple and quadruple spans. At q=64 alone this used 6,289,920 representative triples and 97,493,760 representative quadruples. Its $F_3,F_4$ values equal the sliding-window values at **every** $L=1,\ldots,A_q$ for all three q.

### The alternative explicitly

Put $\mu=kL/v$ and $s=(L^2+qL)/v$. When $kL>v$, define

$$
H=\frac{L(L-1)}{kL-v},\qquad p=\frac{\mu-1}{H-1},
$$

and let $X_{\rm alt}=1$ with probability $1-p$ and $H$ with probability $p$. This is a real-valued law unless $H$ is an integer. It has no mass at zero and matches $\mu,s$. Its higher factorial moments are immediate from its support:

$$
F_3^{\rm alt}=F_2(H-2),\qquad
F_4^{\rm alt}=F_2(H-2)(H-3).
$$

The raw-power conversions are $M_3=F_3+3F_2+F_1$ and $M_4=F_4+6F_3+7F_2+F_1$; raw and factorial moments through a fixed order contain the same information.

At $L=r_q$ the exact third comparisons are:

| q | Singer $F_3$ | alternative $F_3$ | Singer minus alternative | first separating order |
|---:|---:|---:|---:|---:|
| 16 | $4801/273$ | $725880/46319$ | $266069/138957$ | 3 |
| 32 | $196961/5285$ | $1815072/56927$ | $10726777/1992445$ | 3 |
| 64 | $1726477/24966$ | $1074246376/18390233$ | $3554923775/331024194$ | 3 |

**COMPUTATION.** No third-moment equality occurred in the tested nondegenerate ranges: precisely $17\le L\le72$ at q=16, $33\le L\le198$ at q=32, and $65\le L\le568$ at q=64. For q=64, m1/m7 extended this conclusion to every $65\le L<4161$. Exact third and fourth values are in `scaling_moments.csv`; all-L third comparisons are summarized in `separation_scan.json`.

Thus “third order separates the law” is correct, but it does **not** imply a positive third-order empty-window bound.

## 3. Pair-occupancy Bonferroni experiment

For integer $0\le X\le k$,

$$
\mathbf 1_{X=0}=\sum_{t=0}^k(-1)^t\binom Xt,\qquad
B_R=\sum_{t=0}^R(-1)^t\mathbb E\binom Xt.
$$

Odd $R$ gives $B_R\le P(X=0)$ and even $R$ gives $B_R\ge P(X=0)$. A positive odd $B_R$ therefore certifies an empty window without any independence approximation. Every parity inequality was checked against the directly counted probability for every computed row.

| q | $L$ | max occupancy | previous odd bound | first positive odd $R$ | first positive lower bound | direct $P(X=0)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 46 | 6 | $-235/234$ | 5 | $5/546$ | $34/819$ |
| 32 | 112 | 9 | $-4117/6342$ | 7 | $43/31710$ | $181/5285$ |
| 64 | 268 | 13 | $-9641/299592$ | 11 | $404/37449$ | $3611/299592$ |
| 16 | 71 | 8 | $-2/63$ | 9 | $1/1638$ | $1/1638$ |
| 32 | 197 | 13 | $-74/15855$ | 13 | $1/31710$ | $1/31710$ |
| 64 | 567 | 18 | $-47/299592$ | 19 | $1/299592$ | $1/299592$ |

At threshold neighbours $(r_q-1,r_q,r_q+1)$ the first orders are $(5,5,7)$, $(7,7,9)$, and $(11,11,11)$ respectively, so the certificates persist past the threshold. At q=64, m7's full replay gives order 11 throughout $247\le L\le316$, order 13 throughout $317\le L\le388$, and so on through order 19 for $557\le L\le567$.

The sharp-row lower bounds equal the exact probabilities. In particular,

$$
B_{19}(567)=\frac1{299592}>0
\quad\Longrightarrow\quad G\ge568,
$$

which is sharp since $A_{64}=568$. **This is a finite computation, not a claim that order 19 works for other q.**

## 4. Cross-unit empty-start moments: different event, different parity

Now let $T_U$ count empty starts for one dilate and sample $U$ uniformly. Inclusion-exclusion is

$$
P_U(T_U>0)=\sum_{j\ge1}(-1)^{j+1}\mathbb E\binom{T_U}{j}.
$$

Here **even** truncations are lower bounds and odd truncations are upper bounds. At the three thresholds:

| q | $L=r_q$ | $\max_UT_U$ | $P(T_U>0)$ | previous even bound | first positive even $R$ | first lower bound |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 46 | 26 | $2/3$ | $-7/2$ | 26 | $2/3$ |
| 32 | 112 | 86 | $4/5$ | $-61/30$ | 86 | $4/5$ |
| 64 | 268 | 316 | $5/8$ | $-15/4$ | 316 | $5/8$ |

At $r_q+1$ the orders are 24, 84, 314. At $L=A_q-1$, every nonzero $T_U$ equals 1, so order 2 gives exactly $1/6,1/30,1/72$, respectively. Any discussion of “the” required order must state which of $X$ and $T_U$ is being used.

**REPAIR:** My initial board note incorrectly called $\mathbb ET_U$ a positive first-order lower bound. It is an upper bound; lower truncations have even order. I retracted it in board f26, recomputed all cross-unit rows with parity assertions, and matched m8/m7 at q=64. The pair-occupancy orders were unaffected.

## 5. Scaling verdict and best next test

- **PROOF:** The displayed two-point formulas, span identity under $L<v/2$, Bonferroni parities, and gap conversion hold as stated.
- **COMPUTATION + NAMED REPLAY at q=64:** Third-order separation; $R(268)=11$; $R(567)=19$; cross-unit $R(268)=316$; all associated exact bounds. m7 independently replayed these with separate code.
- **COMPUTATION + NAMED REPLAY at q=16,32:** Third-order threshold separation and pair-occupancy orders/bounds, independently reproduced by m3 from full-unit scans.
- **COMPUTATION, awaiting named replay:** The auxiliary cross-unit q=16,32 orders and bounds in `scaling_unit_empty.csv`; their q=64 counterpart is replayed.
- **GUESS:** The pair-occupancy certification order may continue growing roughly with the log-scale occupancy, while order 3 continues to distinguish this particular two-point law. Three q-values are insufficient to elevate this to a theorem.
- **OPEN:** Whether every fixed moment order admits, at the log scale and for arbitrarily large q, a no-empty-window moment-matching configuration. My two-point alternative answers only order 2 and is not such a configuration.

The single sharpest next test is an **exact rational moment LP/dual** at $L\asymp(v/k)\log k$: for fixed $m$, seek $p_x\ge0$ on the zero-free integer support $x=1,\ldots,k$ matching the Singer factorial moments through $m$. Infeasibility is exactly the assertion that moments through $m$ force an empty window. Equivalently, seek $b(x)=\sum_{j=0}^m c_j(x)_j$ with $b(0)=1$, $b(x)\le0$ for every integer $x=1,\ldots,k$, and $\mathbb E b(X)>0$. Odd Bonferroni uses only the special choice $b(x)=-\binom{x-1}R$ for positive $x$, so its first positive order is an upper bound on the true least moment order. This dual test is sharper than another third-moment comparison or another maximum-gap computation.

## 6. Artifacts and deliberate false certificate

- `scaling_scan.cpp`: primitive Singer construction, orbit reduction, all-L occupancy scans, unreduced audits.
- `span_check.cpp`: independent triple/quadruple cyclic-span moments.
- `analyze_scaling.py`, `scaling_orders.csv`, `scaling_summary.csv`, `scaling_moments.csv`, `scaling_analysis.json`: exact pair occupancy moments and orders.
- `analyze_unit_empty.py`, `scaling_unit_empty.csv`, `scaling_unit_empty.json`: exact cross-unit experiment.
- `scaling_raw_q{16,32,64}.jsonl`, `span_counts_q{16,32,64}.json`: complete inputs used here.
- `verify_all.py`, `verification.log`: full third/fourth span replay and certificate checks.
- `separation_scan.json`: all-L third-order comparison within the stated ranges.

The deliberately false file `false_certificate.json` claims at q=64, $L=268$, that order 1 has positive lower bound $1/4161$. The verifier recomputes $B_1=1-\mu=-13259/4161$ and catches both the wrong value and the nonpositive sign. `verification.log` records `CAUGHT deliberate false certificate` followed by a successful overall check.

Reproduce with `sh reproduce.sh`; exact SHA-256 hashes are in `SHA256SUMS`.

NEEDS: A named second worker's explicit replay of the auxiliary cross-unit q=16,32 orders 26 and 86 (m3 has already replayed the primary occupancy/alternative/pair-Bonferroni results). The general fixed-order moment LP question remains open.
FOR THE OWNER: The certified pair-Bonferroni scaling is R(r)=5,7,11 and R(A_q-1)=9,13,19 for q=16,32,64; q=64 order 19 certifies gap 568. Keep cross-unit orders 26,86,316 separate (the first two are replay-pending) and make no asymptotic boundedness or growth claim.
