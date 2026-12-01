# MEETING-01 audit m7: third audit of the SA square-root-depth obstruction

**Outcome:** **PROOF, within precisely the position-model scope below.** I found no gap in Codex's square-root-depth obstruction. In particular, the partial-block chord step, the complementary-prefix threshold, the local-moment support count, and the matching $\Theta(k^{3/2})$ relaxation deficit all survive an independent reconstruction. The reported finite claims I used were recomputed, not copied. **COMPUTATION:** all new exact checks pass. **GUESS:** none.

The one correction is presentational and was already noticed in the coordinator ledger: the second audit's caption saying that all eight displayed rows are at maximum depth is wrong at $k=1156$, where its row has $r=1$ but $r_{\max}=2$. I independently checked $(1156,2)$, both by the exact gates and by direct evaluation of all actual span-tail prefixes for two alternate-prime jitter vectors. Nothing else in that caption changes.

## 1. Exact statement audited and credit

Let level 1 denote the base linear ordered-position one-hot model. At level $r$, cylinders contain assignments to at most $r-1$ marks. Include every pairwise span-collision no-good, including arbitrary pairs of ranks, and every lower and upper sorted subset-tail inequality, lifted by all such cylinders. The claim is that, for all sufficiently large $k$ and every

$$1\le r\le \left\lfloor\sqrt{k/32}\right\rfloor-4,$$

this linear relaxation has a feasible point at

$$D=(k-1)(G_0(k)+4)=k^2-\frac{2}{\sqrt3}k^{3/2}+O(k),$$

where $G_0$ is defined exactly below. Moreover, its optimal relaxation deficit is $\Theta(k^{3/2})$ throughout this range. These are consistent pseudo-local moments, not a single law on whole rulers. Aggregate per-length capacities and PSD moment constraints are not imposed.

I audited `Codex_SA_Sqrt_Depth_v1.md`, `Codex_SA_Sqrt_Depth_v1.py`, `jitter_theorem.md`, the constant-gap derivation in `meeting01_codex/Codex_Swap_Fractional_v1.md`, m1's second audit, and the coordinator summary. The partial-injection construction and model are credited to GPT/Codex Cycle 1; the alphabet is the Erdős–Turán construction, and the original bundle cites Dantchev–Martin–Rhodes for the partial-injection precedent. I did not use m1's generated certificates or import any programme code in my checker.

## 2. Notation and the exact flat threshold

Put $T(n)=n(n+1)/2$. For rank $h$, there are $k-h$ spans. Define

$$m_h=\sum_{q=1}^h(k-q)=hk-T(h),\qquad
R_h=\sum_{q=1}^h q(k-q)=\frac{T(h)(3k-2h-1)}3.$$

The constant-gap means $hG$ pass all lower and upper subset tails exactly when

$$G\ge \max\left\{\frac{3(k+1)}8,\ \max_{1\le h<k}\frac{T(m_h)}{R_h}\right\}.$$

Thus $G_0$ is the ceiling of this maximum. My checker generated $R_h$ by recurrence, independently checked its closed form at every $h$, compared all ratios as `Fraction`s, and applied the ceiling only after the exact maximum was known.

## 3. Independent reconstruction of the bounded-jitter proof

Take $G=G_0+4$, $0\le e_i\le J\le k/8$ with $e_0=e_{k-1}=0$, and $x_i=iG+e_i$. The $e_i$ may be real or rational and may be conditional means. Since $G>2J$, different rank bands are disjoint and spans of one rank have the form $hG+\delta_i$, where $\delta_i=e_{i+h}-e_i\in[-J,J]$.

### 3.1 Complete lower prefixes

Telescoping gives $\sum_i\delta_i\ge-hJ$ at rank $h$. Hence the surplus at the end of rank $h$ is at least

$$B_h=GR_h-T(m_h)-JT(h).$$

Using $G_0R_h\ge T(m_h)$ and $R_h/T(h)=(3k-2h-1)/3\ge(k+1)/3$,

$$B_h\ge 4R_h-JT(h)
 \ge\left(4-\frac{3J}{k+1}\right)R_h\ge3R_h\ge0.$$

The last step uses $J\le k/8<(k+1)/3$. My checker tested every inequality in cross-multiplied integer arithmetic, including the stronger displayed lower bound, not merely $B_h\ge0$.

### 3.2 Partial blocks: the chord step in full

Fix a rank block $h$ of $n=k-h$ spans, sort its perturbations as $\delta_{(1)}\le\cdots\le\delta_{(n)}$, and write $L_t=\sum_{s\le t}\delta_{(s)}$, $Z=L_n$. At a prefix of $t$ entries in that block, the actual surplus over $T(m_{h-1}+t)$ is

$$S_t=B_{h-1}+hGt+L_t-\bigl(T(m_{h-1}+t)-T(m_{h-1})\bigr).$$

Substituting the relation at $t=n$ gives the exact identity

$$S_t=\left(1-\frac tn\right)B_{h-1}+\frac tnB_h
 +L_t-\frac tnZ+\frac{t(n-t)}2.$$

Independently,

$$0\le \frac tnZ-L_t
 =\frac{t(n-t)}n\left(\frac{Z-L_t}{n-t}-\frac{L_t}{t}\right)
 \le\frac{2Jt(n-t)}n.$$

Consequently

$$S_t\ge\left(1-\frac tn\right)B_{h-1}+\frac tnB_h
 +t(n-t)\left(\frac12-\frac{2J}{n}\right).$$

If $n\ge4J$, the final term is nonnegative and both reserves are nonnegative. If $n<4J$, then $t(n-t)\le n^2/4$ gives the explicit bound

$$S_t\ge\min(B_{h-1},B_h)+\frac{n^2}{8}-\frac{Jn}{2}.$$

Thus the exact finite gate $2\min(B_{h-1},B_h)\ge Jn$ is sufficient; my checker also retained the sharper $+n^2/8$ term.

For the all-large-$k$ proof, $n<4J\le k/2$ implies $h>k/2$. Both reserves are at least $3R_{h-1}$, and

$$R_{h-1}\ge\sum_{q=1}^{\lfloor k/4\rfloor}q(k-q)
 \ge\frac{3k}{4}T(\lfloor k/4\rfloor)\ge c k^3$$

for an absolute $c>0$. Meanwhile $Jn/2\le k^2/16$. Therefore the reserves pay the worst partial-block loss for all sufficiently large $k$. This closes the step without any hidden rank or jitter assumptions.

### 3.3 Complementary prefixes and the $D+1-d$ normalization

The correct complement is $D+1-d$; in particular the full span has complement 1. A proper rank-$h$ span has complement at least

$$1+(k-1-h)(G-J).$$

Put $g=G-J$. After the full-span block and $s$ proper high-rank blocks, the number of entries is $m=T(s+1)$, and the pointwise lower bounds sum to $m+gQ_s$, where

$$Q_s=\sum_{q=1}^s q(q+1)=\frac{s(s+1)(s+2)}3.$$

The required complementary lower tail is $T(m)$, so the exact condition is

$$gQ_s\ge T(m)-m=\frac{s(s+1)(s+2)(s+3)}8
 =\frac{3(s+3)}8Q_s.$$

Since $1\le s\le k-2$, the uniform condition is exactly $g\ge3(k+1)/8$. In a partial next block, the baseline sum is linear in the number selected while $T(m+t)$ is convex; hence the surplus is concave and its minimum on the block occurs at an endpoint. No additional chord estimate is needed. This also resolves the apparent off-by-$m$ issue if one forgets the baseline $m$ or uses $D-d$ instead of $D+1-d$.

Together, Sections 3.1–3.3 prove every sorted lower and upper prefix for arbitrary conditional mean jitters.

## 4. Alphabet and genuine local SA moments

For $M=r+3$, choose a prime $M+1\le p\le2(M+1)$ and define

$$A_j=2pj+(j^2\bmod p),\qquad 0\le j\le M.$$

If two positive differences agree, their index lags first agree: unequal lags differ by a nonzero multiple of $2p$, whereas the residue corrections differ by less than $2p$. For equal lag $\ell$, reduction modulo $p$ gives $2\ell(j-j')=0\pmod p$. Since $0<\ell\le M<p$ and $p$ is odd, the starting indices agree. Thus all directed nonzero jitter differences identify their ordered pair, including differences involving $A_0=0$. My code checked both all positive and all directed differences independently.

Also

$$J=A_M<4(M+1)^2\le k/8$$

under the stated depth bound. Interiors use the $M$ positive colors and each local scope of at most $M$ interior marks receives the uniform law on injections. Restriction multiplies counts by the appropriate falling factorial, so all marginals agree. The two anchors use the reserved zero color. Position orders and one-hot consistency hold atomwise.

A collision no-good uses at most four interior marks. Adding a level-$r$ position cylinder gives at most $4+(r-1)=M$. Rank bands are disjoint. Within one rank, equality of lengths forces an identical directed jitter difference, hence identical ordered color pairs; an interior color identifies its mark under the local injection. The only zero-difference positive span is the full endpoint span. Thus every lifted collision row holds. Negated literals are sums of complementary positive assignments. For a lifted subset row, the conditional distribution determines one vector of mean jitters in $[0,J]$, and Section 3 applies directly.

**Encoding distinction checked.** The earlier `jitter_theorem.md` also mentions one-hot span variables. Its alphabet has $q=2r+6$ positive colors. An arbitrary cylinder of $r-1$ span variables touches at most $2r-2$ interior marks, so a collision plus that cylinder touches at most $2r+2\le q$; the broader fixed-level statement is covered. The smaller $M=r+3$ argument is specific to the later, explicitly position-encoded square-root-depth theorem. There is no unproved substitution of $M$ into the broader statement.

## 5. The coefficient and the matching lower bound

### 5.1 Exact asymptotics of $G_0$

Write $F_h=T(m_h)/R_h$. Exact expansion, independently checked by `symbolic_checks.py`, gives

$$\frac{2(kR_h-T(m_h))}{h}
 =k^2-\frac{4k}{3}+\frac{kh^2}{3}-\frac{h^3}{4}
 -\frac{h^2}{2}+\frac h4+\frac12.$$

For $k\ge12$ and $h\le k$, the right side is at least $k^2/2+kh^2/24$. With $2R_h/h\le(h+1)k$ this yields

$$k-F_h\ge\frac{k}{4h}+\frac{h}{48}.$$

At $h$ nearest $\sqrt{3k}$, direct substitution gives $k-F_h=O(\sqrt k)$. Since the maximum $F_h$ has deficit $O(\sqrt k)$, the displayed lower bound forces every maximizing rank to be $\Theta(\sqrt k)$. Uniformly on that range,

$$k-F_h=\frac{k}{h}+\frac h3+O(1).$$

Writing $h=a\sqrt k$ makes the leading deficit $(a/3+1/a)\sqrt k$, and AM–GM gives

$$\min_{a>0}\left(\frac a3+\frac1a\right)=\frac2{\sqrt3},$$

attained at $a=\sqrt3$ and at an integer within $O(1)$ of $\sqrt{3k}$. The complementary threshold $3(k+1)/8$ is asymptotically smaller than $k-O(\sqrt k)$. Hence

$$G_0=k-\frac2{\sqrt3}\sqrt k+O(1),$$

and the stated diameter expansion follows. This is a proof, not a fit. Raw exact values at $k=100,1000,10000,100000$ are in `audit_results.json` and printed beside their descriptive normalized ratios in `audit_run.out`.

### 5.2 Why the exponent cannot improve inside the stated hierarchy

For any real mean positions, let $u>0$ and let $F(t)$ count mean marks in $[t,t+u)$. If $m$ spans have $d<u$, the lower subset row gives their sum at least $T(m)$, hence

$$\sum_{i<j}(u-d_{ij})_+\le mu-T(m)\le mu-\frac{m^2}{2}
 \le\frac{u^2}{2}.$$

The interval-overlap identity is

$$\int F(t)^2\,dt=ku+2\sum_{i<j}(u-d_{ij})_+\le ku+u^2.$$

Since $\int F=ku$ and its support has length $D+u$, Cauchy–Schwarz gives

$$(ku)^2\le(D+u)(ku+u^2).$$

After division by $u$, let

$$f_D(u)=Dk+(D+k-k^2)u+u^2\ge0.$$

If $D_* = k(\sqrt k-1)^2$ and $u_0=k^{3/2}-k$, then exact algebra gives

$$f_{D_*}(u)=(u-u_0)^2.$$

For $D<D_*$, positivity of $k+u_0$ makes $f_D(u_0)<0$, a contradiction. Therefore every feasible point has $D\ge D_*$, so $k^2-D\le2k^{3/2}-k$. The explicit witness supplies the opposite $\Theta(k^{3/2})$ order. `symbolic_checks.py` verifies the square exactly, and 200 independent exact event-sweep tests (2,167 segments) verify the interval identity used above.

## 6. Fresh computations

Run from this directory:

```bash
python3 audit_m7.py > audit_run.out 2>&1
python3 symbolic_checks.py > symbolic_checks.out 2>&1
```

Both returned status 0. All assertions use integers or `Fraction`s; floating values printed as normalized ratios are descriptive only. The checker does not read or import any earlier result.

### 6.1 Canonical rows recomputed

The following table is my fresh output. Full exact gate margins, maximizing ranks, alphabets for small rows, and raw fractions are in `prefix_rows.csv` and `audit_results.json`.

| $k$ | $r$ | $r_{\max}$ | $J$ | $G_0$ | $G$ | $D$ | $k^2-D$ | expected uses |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 800 | 1 | 1 | 41 | 768 | 772 | 616828 | 23172 | 797/12 |
| 1024 | 1 | 1 | 41 | 988 | 992 | 1014816 | 33760 | 1021/12 |
| 1156 | 1 | 2 | 41 | 1117 | 1121 | 1294755 | 41581 | 1153/12 |
| 1156 | 2 | 2 | 74 | 1117 | 1121 | 1294755 | 41581 | 1153/20 |
| 1296 | 2 | 2 | 74 | 1255 | 1259 | 1630405 | 49211 | 1293/20 |
| 2048 | 4 | 4 | 159 | 1996 | 2000 | 4094000 | 100304 | 2045/42 |
| 4096 | 7 | 7 | 221 | 4023 | 4027 | 16490565 | 286651 | 4093/90 |
| 8192 | 12 | 12 | 514 | 8088 | 8092 | 66281572 | 827292 | 8189/210 |
| 16384 | 18 | 18 | 970 | 16237 | 16241 | 266076303 | 2359153 | 16381/420 |
| 32768 | 28 | 28 | 2330 | 32560 | 32564 | 1067024588 | 6717236 | 6553/186 |
| 65536 | 41 | 41 | 4145 | 65241 | 65245 | 4275831075 | 19136221 | 65533/1892 |
| 131072 | 60 | 60 | 8458 | 130655 | 130659 | 17125605789 | 54263395 | 131069/3906 |
| 262144 | 86 | 86 | 17330 | 261553 | 261557 | 68565336651 | 154140085 | 23831/712 |
| 524288 | 124 | 124 | 33290 | 523452 | 523456 | 274441175872 | 436731072 | 524285/16002 |

Every complete reserve, small/large block alternative, upper prefix, spacing bound, alphabet difference count, and strict capacity overflow passed at every row. In particular the new $(1156,2)$ row has minimum small-block gate 94,024,994,640 and the same exact $D$ as the $(1156,1)$ row; depth changes the alphabet and gates, not the diameter formula.

### 6.2 Direct attacks that bypass the sufficient chord gates

For an additional test, I selected the largest admissible prime rather than the canonical smallest one and directly formed all spans of explicit jitter vectors. This gives distinct valid parameters, not a discrepancy with the canonical table. Four vectors at $(800,1)$ had 319,600 spans each; two at $(1156,2)$ had 667,590 spans each. Modes were zero, alternating extremes, deterministic sawtooth, and block extremes at $k=800$, and zero/alternating at $k=1156$. The code sorted the actual lengths and actual complements and evaluated every prefix, with no reserve or chord formula involved.

- Total explicit span vectors: **2,613,580**.
- Total exact lower-plus-complementary prefix evaluations: **5,227,160**.
- All passed. Full per-mode minima and indices are in `direct_tails.csv`.
- Separately, **9,837** ternary perturbation vectors through length 8 produced **63,972** exact full-surplus/chord/triangular identity checks. The minimum $2J$ chord-bound slack was exactly 0, so the bound was also attained on the panel.

These are finite computations supporting the proof; the all-$k$ conclusions above rest on the displayed algebra, not on extrapolating these rows.

## 7. Why the capacity cut matters but does not contradict the theorem

For $d=G+A_2-A_1$, exactly the $k-3$ nearest-neighbour spans joining two interior marks can realize the length. Each realizes it with probability $1/[M(M-1)]$, because $(A_1,A_2)$ is the unique ordered alphabet pair with that difference and anchor differences cannot supply it. Hence expected demand is exactly

$$\frac{k-3}{M(M-1)}.$$

Under the depth bound this exceeds 1 for all sufficiently large $k$; the fresh canonical table confirms it at every tested row. This identifies a violated aggregate per-length capacity row. The audited relaxation deliberately does not contain that row, and no conclusion is drawn here about relaxations that do.

## 8. Final grading and limitations

- **PROOF — accepted statement stands:** ordered-position linear SA with all pairwise collision no-goods and both lifted subset tails has the stated feasible diameters through $r\le\lfloor\sqrt{k/32}\rfloor-4$ for all sufficiently large $k$, and the relaxation's optimal deficit has exact order $\Theta(k^{3/2})$ there.
- **PROOF — details independently reconstructed:** the complete and partial lower-prefix argument, complementary threshold, Erdős–Turán local laws, $G_0$ expansion, and matching Cauchy–Schwarz lower bound.
- **COMPUTATION — exact finite scope:** the 14 canonical rows, six complete direct-tail vectors (5,227,160 prefix checks), 63,972 chord/surplus identities, 200 interval identities, and all symbolic identities described above.
- **GUESS:** none.
- **Correction:** change the second audit's “eight rows ... at the maximum depth” caption to note the exception $(1156,1)$, or display the now independently verified $(1156,2)$ row instead. The coordinator ledger already contains this correction.
- **Scope discipline:** no assertion about a global ruler law, aggregate capacities, PSD constraints, other encodings beyond the support distinction proved above, or any quantity outside the stated relaxation.

## Artifacts

- `audit_m7.py` — fresh exact generator and direct checker.
- `audit_run.out` — successful raw run, including all displayed rows and descriptive ratios.
- `audit_results.json` — complete raw results and support-count panel.
- `prefix_rows.csv` — all canonical gate margins and exact rows.
- `direct_tails.csv` — per-mode direct span-tail checks.
- `symbolic_checks.py`, `symbolic_checks.out` — exact asymptotic and normalization identities.
