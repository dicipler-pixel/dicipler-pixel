# MEETING-01: independent audit of the SA square-root-depth witness

**Member:** m1, direction 4 (independent second)  
**Result:** **Proof stands within the hierarchy explicitly stated by Codex; no gap found.** The mathematical audit below is **PROOF** for that limited statement. The new finite checks are **COMPUTATION**, with exact integer/`Fraction` certificates and a separate certificate reader. There are no **GUESS** claims in this report.

This front does **not** compute model-3 minima at $k=9,10,11$, does not propose a price family, and therefore does not by itself decide the run's fixed OPEN/CLOSED criterion for the conditioned-budget encoding. It also makes no $h(N)$, prize, priority, PSD, or global-extension claim.

## 1. Precise scope and credit

I audited `Codex_SA_Sqrt_Depth_v1.md` and its script in the supplied GPT Cycle-1 replay bundle. Credit for the model, Erdős–Turán alphabet, uniform partial-injection construction, and original certificates is GPT/Codex as recorded in that bundle. I did not treat the coordinator's replay as a substitute for this audit. My scripts import no code or data from the original scripts.

The statement audited is the **linear** ordered-position one-hot Sherali–Adams relaxation with all pairwise collision no-goods and both sorted subset tails. Level 1 is the base LP. The witness supplies consistent local moments, not a global distribution. It need not satisfy aggregate per-distance capacity rows or any semidefinite moment matrix. Those restrictions are essential, not omissions repaired here.

The exact flat threshold was independently evaluated as

$$
G_0=\left\lceil \max\left\{\frac{3(k+1)}8,\ 
\max_{1\le h<k}\frac{T(m_h)}{R_h}\right\}\right\rceil,
\quad T(n)=\frac{n(n+1)}2,
$$

where $m_h=hk-T(h)$ and $R_h=h(k-h)+R_{h-1}$, $R_0=0$. Equivalently, $R_h=T(h)(3k-2h-1)/3$. I did not re-audit the earlier constant-gap report cited for the asymptotic expansion of $G_0$; that expansion is needed only for the final $O(k)$ diameter estimate, not for the finite exact inequalities.

## 2. Bounded-jitter lemma: proof audit and new checks

### 2.1 Complete prefixes

For $e_0=e_{k-1}=0$ and $0\le e_i\le J$, telescoping at rank $q$ gives

$$
\sum_i(e_{i+q}-e_i)\ge -qJ.
$$

Consequently the guaranteed complete-prefix surplus is

$$
B_h=GR_h-T(m_h)-JT(h)\ge 4R_h-JT(h).
$$

The direct derivation is what was checked: $G_0R_h\ge T(m_h)$, $G=G_0+4$, and $R_h/T(h)=(3k-2h-1)/3\ge(k+1)/3$. Hence

$$
B_h\ge 4R_h-JT(h)
 \ge \left(4-\frac{3J}{k+1}\right)R_h\ge3R_h.
$$

Both inequalities were cross-multiplied and checked in integer arithmetic at every $h$, not merely $B_h\ge0$ as in the original short script.

### 2.2 Partial block: the chord/interpolation identity

The original prose is correct, but the following explicit form makes the quantifiers checkable. In a rank block of $n$ spans, let $\delta_i=e_{i+h}-e_i\in[-J,J]$, sort them as $\delta_{(1)}\le\cdots\le\delta_{(n)}$, and put $L_t=\sum_{s\le t}\delta_{(s)}$ and $Z=L_n$. Then, exactly,

$$
\frac tn Z-L_t
 =\frac{t(n-t)}n\left(\frac{Z-L_t}{n-t}-\frac{L_t}{t}\right)
 \le \frac{2Jt(n-t)}n.
$$

For $m=m_{h-1}$, the triangular cost obeys

$$
T(m+t)=\left(1-\frac tn\right)T(m)+\frac tnT(m+n)-\frac{t(n-t)}2.
$$

Interpolating between the two adjoining complete blocks therefore lower-bounds the actual surplus at an interior prefix by

$$
\left(1-\frac tn\right)B_{h-1}+\frac tnB_h
 +t(n-t)\left(\frac12-\frac{2J}{n}\right).
$$

If $n\ge4J$, the last term is nonnegative. If $n<4J$, its worst possible magnitude is at most $Jn/2-n^2/8\le Jn/2$, paid by $\min(B_{h-1},B_h)$. This is exactly why checking $2\min(B_{h-1},B_h)\ge Jn$ is sufficient. I checked both that condition and the sharper expression with $-n^2/8$ restored.

For the asymptotic small-$n$ case, $n<4J\le k/2$ implies $h>k/2$. Both reserves are at least $3R_{h-1}$, and

$$
R_{h-1}\ge \sum_{q=1}^{\lfloor k/4\rfloor}q(k-q)
 \ge \frac{3k}{4}T(\lfloor k/4\rfloor)\ge ck^3
$$

for an absolute $c>0$, while $Jn/2=O(k^2)$. The supplied limiting argument has no hidden dependence on a particular rank or jitter assignment.

### 2.3 Upper/complementary prefixes

For a proper rank $h$, the complementary length is pointwise at least $1+(k-1-h)(G-J)$; the full-span complement is 1. After $s$ complete complementary blocks there are $m=T(s+1)$ entries, and with $g=G-J$ their baseline sum is $m+gQ_s$, where

$$
Q_s=\sum_{q=1}^s q(q+1)=\frac{s(s+1)(s+2)}3.
$$

The required inequality is $gQ_s\ge T(m)-m$, equivalently $g\ge3(s+3)/8$. Its largest right side, at $s=k-2$, is $3(k+1)/8$. Thus the claimed threshold is exact. Partial upper prefixes follow by componentwise domination after sorting; no chord estimate is needed. My code directly checked the integer slack for every $s$, rather than only checking the final threshold.

### 2.4 New exact rows

Eight rows below are at the maximum depth $r=\lfloor\sqrt{k/32}\rfloor-4$. The full raw table has 14 rows, additionally $(16384,r)$ for $r=1,5,18$ and $(65536,r)$ for $r=1,7,41$. The original table's powers $1024,4096,16384,65536,262144$ are therefore not simply being copied. Exact $D=(k-1)(G_0+4)$ and exact deficits are recorded; no floating fit was used.

| $k$ | $r$ | $J$ | $G_0$ | $G$ | $D$ | $k^2-D$ | expected capacity uses |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 800 | 1 | 41 | 768 | 772 | 616828 | 23172 | 797/12 |
| 1156 | 1 | 41 | 1117 | 1121 | 1294755 | 41581 | 1153/12 |
| 1296 | 2 | 74 | 1255 | 1259 | 1630405 | 49211 | 1293/20 |
| 2048 | 4 | 159 | 1996 | 2000 | 4094000 | 100304 | 2045/42 |
| 8192 | 12 | 514 | 8088 | 8092 | 66281572 | 827292 | 8189/210 |
| 32768 | 28 | 2330 | 32560 | 32564 | 1067024588 | 6717236 | 6553/186 |
| 131072 | 60 | 8458 | 130655 | 130659 | 17125605789 | 54263395 | 131069/3906 |
| 524288 | 124 | 33290 | 523452 | 523456 | 274441175872 | 436731072 | 524285/16002 |

Every one of the $14$ rows passed all $k-1$ complete reserves, all small/large block alternatives, all $k-2$ direct upper-prefix inequalities, alphabet uniqueness, spacing, and strict capacity overflow. Raw minimum margins and their minimizing ranks are in `sa_prefix_table.csv`; alphabet values and more certificate detail are in `sa_sqrt_depth_audit.json`.

As a separate test of the actual chord formula, the generator exhaustively tested all $3^n$ vectors with entries in $\{-1,0,1\}$ for $n=2,\ldots,7$ (3,276 vectors), plus 250 deterministic rational vectors with $2\le n\le40$. All 23,124 prefix chord identities and $2J$ bounds passed exactly. This is finite evidence for the algebra, while the identity displayed above is the all-$n$ proof.

## 3. Erdős–Turán alphabet and genuine local SA moments

### 3.1 All-$k$ argument checked

For $M=r+3$, the construction uses $A_j=2pj+(j^2\bmod p)$ for $j=0,\ldots,M$, with $M+1\le p\le2(M+1)$ prime. Here $A_0=0$ is the endpoint color and the **$M$ positive interior colors are $A_1,\ldots,A_M$**. This indexing is slightly compressed in the original prose, but it is internally consistent and is how the capacity denominator $M(M-1)$ arises.

If two positive differences are equal, their index lags must first agree: unequal lags differ by a nonzero multiple of $2p$, while the two residue corrections differ by less than $2p$. Reducing the equal-lag equation modulo $p$ gives $2\ell(j-j')=0\pmod p$. Since $0<\ell\le M<p$ and $p$ is odd, the starts agree. This proves the Golomb property including the zero/anchor color. My certificate enumerates every pair and obtains exactly $T(M)$ distinct positive differences at every tested $M$.

On a scope of at most $M$ interior vertices, the uniform law on injections into the $M$ positive colors restricts consistently by the falling-factorial count. A base collision uses at most four interior vertices and a level-$r$ cylinder at most $r-1$, so their union has at most $r+3=M$ vertices. This support bound includes arbitrary-rank span pairs.

Distinct ranks cannot collide when $G>2J$. Within one rank, alphabet difference uniqueness forces the two ordered spans to be identical. The checks specifically include spans sharing the left anchor or the right anchor, and the zero jitter difference occurs only for the full endpoint span. Negated one-hot conditioning is handled by summing over the complementary colors; this does not require a global injection.

For a lifted subset row, each interior mark has a well-defined conditional mean jitter in $[0,J]$ using a consistent one- or two-mark extension of the cylinder. Linearity gives all expected span lengths from this one vector, and the bounded-jitter proof applies. No nonlinear operation is performed before taking those means; sorting is only used to select the minimum among the fixed linear subset sums, so every individual lifted row remains linear.

### 3.2 Fully explicit finite $(k,r)=(8,2)$ system

This is a mechanism test, **not** a claimed member of the theorem's sufficiently-large-$k$ range. Here $M=5$, $p=7$, and

$$
(A_0,\ldots,A_5)=(0,15,32,44,58,74),\qquad J=74.
$$

I chose $G=149>2J$ and $D=1043$ so the small finite construction satisfies ordering and both tails. The generator explicitly built every local law on every scope of at most five of the six interior marks:

- 63 scopes and 4,051 atoms, with exact probabilities $1/(M)_s$;
- 58,650 atom-count checks of marginal restriction for every $S\subseteq T$;
- all $378$ unordered pairs of distinct spans under each empty/positive/negated one-mark cylinder: 23,058 lifted collision-clause checks, covering 865,440 counted realizations;
- 61 cylinders total ($1$ empty, $30$ positive, $30$ negated), with every conditional mean jitter recomputed from the saved laws;
- all 28 lower and 28 upper sorted subset prefixes for every cylinder: 3,416 exact inequalities.

All passed. The complete local laws are saved in `sa_local_laws_8_2.json`, and every conditional mean vector and minimum tail slack is saved in `sa_local_system_8_2.json` and `sa_conditional_tails_8_2.csv`.

The separate reader does something stronger than replaying collision clauses: it reconstructs every saved local atom together with both anchors and verifies that all pairwise lengths on that entire support are distinct. All 4,051 atoms are genuinely Golomb on their supports. It also independently recounts every restriction marginal and recomputes every positive/negative conditional mean and tail. Its run passed all checks.

## 4. Capacity overflow

The length $d=G+(A_2-A_1)$ can occur only on the $k-3$ rank-one edges joining two interior marks. Difference uniqueness including $A_0=0$ excludes both anchor edges, and rank separation excludes every other rank. Each interior pair has probability exactly $1/[M(M-1)]$ of carrying $(A_1,A_2)$, so expected total use is exactly

$$
\frac{k-3}{M(M-1)}.
$$

At the allowed depths, $M=r+3\le\lfloor\sqrt{k/32}\rfloor-1$, hence $M(M-1)<k/32$ and, throughout the nonempty depth range ($k\ge800$),

$$
\frac{k-3}{M(M-1)}>32\frac{k-3}{k}\ge\frac{3188}{100}>1.
$$

The overflow is uniform in the stated range, not merely observed near the asymptote. In particular, my independent run reproduces the coordinator-quoted row

$$
(k,r)=(65536,41):\quad M=44,\quad d=65342,\quad
\frac{k-3}{M(M-1)}=\frac{65533}{1892}>1.
$$

At the small explicit $(8,2)$ system the exact expected use is $5/20=1/4$; this checks the identity there, deliberately without claiming an overflow. Every large-row numerator, denominator, and strict margin is in the raw table.

## 5. Gap search outcome and limitations

I specifically tried to break the argument at partial rank blocks, at the two zero-colored anchors, in complementary rather than lower tails, under negated conditioning, and by confusing local moments with a global ruler distribution. None yielded a counterexample. The only presentational point worth clarifying is that $A_0=0$ is reserved for anchors while interiors use exactly the $M$ colors $A_1,\ldots,A_M$; once stated, the support and capacity counts agree.

The conclusion is therefore: **PROOF — the stated pairwise-no-good/subset-tail linear SA square-root-depth obstruction stands, within its stated scope.** **COMPUTATION — exact certificates pass at the 14 parameter rows and the full finite $(8,2)$ local system described above.** This audit does not establish feasibility of any stronger relaxation, does not show that aggregate capacities improve an exponent, and does not decide the conditioned-budget model's next experiment.

## 6. Replay and artifacts

Run from this member directory:

```bash
python3 Audit_SA_Sqrt_Depth_m1.py
python3 Verify_SA_Audit_m1.py
```

Observed final lines were `ALL EXACT ASSERTIONS PASSED` and `CERTIFICATE READER: ALL CHECKS PASSED`, saved respectively in `sa_audit_run.out` and `sa_verify_run.out`.

- `Audit_SA_Sqrt_Depth_m1.py` — independent exact generator; no original-code import.
- `Verify_SA_Audit_m1.py` — separate certificate reader/recomputer.
- `sa_sqrt_depth_audit.json` — all 14 large-row summaries and chord counts.
- `sa_prefix_table.csv` — raw exact large-row margins and values.
- `sa_local_laws_8_2.json` — complete 63-scope, 4,051-atom local system.
- `sa_local_system_8_2.json` — finite checks and all 61 conditional tail summaries.
- `sa_conditional_tails_8_2.csv` — raw conditional jitters and tail margins.
- `sa_audit_run.out`, `sa_verify_run.out` — raw successful run logs.
- `SHA256SUMS` — integrity hashes for the deliverables.
