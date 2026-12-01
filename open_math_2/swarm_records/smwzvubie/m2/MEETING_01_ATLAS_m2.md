# MEETING 01 — Atlas + instruments, m2: the balls instrument on a corrected ledger

28 Nov 2026. **Direction:** Front 2, the owner's late-echo wall. The ball/echo picture and the original instrument are the owner's prior work; this report retraces the algebra independently and corrects the finite ledger. No novelty or prize claim is made.

**Bottom line.** The wall is exact, and it has a sharper shifted-difference form that separates the one-way and tail readings. The corrected fits, however, do not give a diameter theorem. A short-window count on selected full rulers is not the required upper bound on every prefix seed at its actual completion width. The right capacity is at most 1 on all 61 curated rulers and on the archived complete near-optimal cells tested here, but silent-site count is not generally equal to right capacity.

## 1. Notation and exact theorem (PROOF: every normalized Sidon ruler)

Let $A\subset\mathbb Z$ be Sidon, with $\min A=0$, $\max A=D$, $|A|=k$. Put
\[
\Delta(A)=\{b-a:a,b\in A,\ a<b\},\qquad |\Delta(A)|=n:=\binom k2,
\]
and let the positive right-tip offsets be
\[
Y^+=\{D-c:c\in A,\ c<D\}=(D-A)\setminus\{0\}.
\]
For $w\ge1$, define the short-hole count
\[
H(A,w)=\bigl|[1,w]\setminus\Delta(A)\bigr|.
\]
The set $\mathcal S(A,w)$ consists of those $j\in[1,w]$ for which $A\cup\{D+j\}$ is Sidon. Let $S(A,w)=|\mathcal S(A,w)|$; these are the **silent late-echo sites**. The **true right capacity** $C_R(A,w)$ is the largest cardinality of a set $B\subset(D,D+w]$ for which $A\cup B$ is Sidon. It allows simultaneous additions and is not merely the number of individually legal sites.

### 1.1 The one-way/tail decomposition

For $x>D$, the owner's third echo is
\[
L(x)=\#\{(a,d,c)\in A^3:d<a,\ d<c,\ x=a+c-d\}.
\]
A site $x$ is blocked exactly when some new distance $x-a$ equals an old distance $c-d$. This gives a bijection with the displayed paths: $x>D\ge c$ implies $a>d$, and $c>d$ because the distance is positive. Thus $L(x)=0$ exactly when $A\cup\{x\}$ is Sidon.

Split paths according to $c=D$ (one-way through the far ball) and $c<D$ (tail feedback). Writing $x=D+j$ gives two exact assertions.

1. **One-way:** a path with $c=D$ exists iff $j\in\Delta(A)$. Indeed, $D+j=a+D-d$ is equivalent to $j=a-d$.
2. **Tail:** a path with $c<D$ exists iff there is $y\in Y^+$ with $j+y\in\Delta(A)$. For the forward direction put $y=D-c$; then $j+y=a-d$. Conversely, if $y=D-c$ and $j+y=a-d$, then $D+j=a+c-d$.

Consequently,
\[
\boxed{\ \mathcal S(A,w)=
 \{j\in[1,w]:j\notin\Delta(A)\ \text{and}\ (j+Y^+)\cap\Delta(A)=\varnothing\}. \ }
\]
If $T(A,w)$ counts one-way holes killed by the tail, then
\[
\boxed{\ S(A,w)=H(A,w)-T(A,w),\qquad 0\le T(A,w)\le H(A,w). \ }
\]
This also explains why the round trip can distinguish homometric rulers: the one-way term depends only on $\Delta(A)$, whereas the tail also uses the reflected **position** set $D-A$.

### 1.2 The capacity chain, with strictness

Every member of a legal simultaneous extension must first be individually legal. Hence
\[
\boxed{\ C_R(A,w)\le S(A,w)=H(A,w)-T(A,w)\le H(A,w). \ }
\]
There is equality $C_R=S$ when $S\le1$. In general there can be mutual collisions among silent sites.

**Smallest strict example found in the replay.** Take $A=\{0,1,4,6\}$ and $w=8$. Then $\Delta=\{1,2,3,4,5,6\}$, the holes are $j=7,8$, and $D+j=13,14$ are both silent. Each singleton extension is Sidon, but both additions together repeat the gap $14-13=1$. Thus
\[
C_R=1<S=H=2.
\]
Raw certificate: `wall_rulers_round.csv`, row `golomb_optimal_k4`; both feasibility and infeasibility were independently rechecked with unordered pair sums.

## 2. Exactly what the wall says about diameter

### 2.1 Total holes are a diameter restatement (PROOF)

All $n=\binom k2$ differences are distinct elements of $[1,D]$. Therefore
\[
\boxed{\ D=n+H(A,D). \ }
\]
For $w\le D$, $H(A,w)\le H(A,D)$, so the direct lower-bound consequence of a short-hole count is
\[
D\ge n+H(A,w).
\]
At $w=D$ this is the identity itself. For $w>D$, every integer in $(D,w]$ is missing and $H(A,w)=w-n$, which again only restates the count. In particular, an **upper** estimate on short holes does not bound the total holes above. An exact statement $H(A,w)=o(k^{3/2})$ on a family would give only $D\ge n+o(k^{3/2})$ by this route, far from a near-$k^2$ diameter conclusion; a fitted value is not even a valid term in that inequality.

The gap is visible on individual rulers:

| ruler | $n$ | $D$ | total $H(A,D)=D-n$ | short $w$ | short $H(A,w)$ |
|---|---:|---:|---:|---:|---:|
| optimal $k=16$ | 120 | 177 | 57 | 64 | 6 |
| Singer $q=13$ | 91 | 127 | 36 | 52 | 0 |
| Singer $q=61$ | 1891 | 3215 | 1324 | 488 | 0 |

Thus zero short holes do not imply few total holes.

### 2.2 The valid conditional extension statement (PROOF)

Let $B=\{0=b_1<\cdots<b_m=N\}$ be any hypothetical Sidon ruler, and let $A_s=\{b_1,\dots,b_s\}$ be its $s$-mark prefix, $D_s=b_s$, $w=N-D_s$. Every one of the remaining $m-s$ marks lies to the right of $A_s$ and is individually legal. Therefore
\[
\boxed{\ m-s\le C_R(A_s,w)\le S(A_s,w)\le H(A_s,w). \ }
\]
So a uniform theorem $H(A_s,N-D_s)\le t$ for **every such prefix of every hypothetical ruler** would imply $m\le s+t$. This is a valid conditional cardinality/diameter obstruction.

It is also a transparent counting statement: the distances $b-D_s$ from the right endpoint of the seed to its $m-s$ future marks are distinct elements of $[1,w]\setminus\Delta(A_s)$. The late echo's additional information is the site-wise one-way/tail decomposition, not an independent asymptotic consequence.

The quantifiers are the obstruction to using the curated table:
* $A_s$ is usually a proper prefix, not one of the full $k$-mark rulers measured;
* the actual width is $N-D_s$, often of order $N$, not $s^{3/2}$;
* an upper bound is required for every such seed, whereas a log-space fit describes selected positive observations;
* no uniformity over other arbitrary seeds or other windows follows.

The corrected finite fits therefore justify neither the desired conditional bound nor a claim that the whole instrument is dead. They leave the uniform shifted-cover question open.

## 3. Recomputed finite ledger (COMPUTATION: stated rows only)

### 3.1 Method and checks

`balls_wall_recompute.py` uses exact integer arithmetic and three independent tests:

1. direct collision witnesses versus the owner's $O(k^3)$ echo definition;
2. the shifted-difference tail characterization proved above;
3. complete DFS for right capacity, cross-checked against exhaustive subsets and unordered-sum feasibility.

`balls_wall_validate.py` does not import the generator. It rereads the raw CSVs, recomputes every hole and silent site by the shifted rule, checks $D=n+H(A,D)$, and recomputes every reported capacity by exhaustive subsets. It passed **29,718 ruler-width sites**. Nested echo/direct agreement was checked on **10,502** sites; all sites in the raw tables passed the shifted and total-hole checks.

Width convention matters. The archived script and JSON used
`int(round(k**1.5))`, although the prose said floor. The replay preserves that convention in `wall_rulers_round.csv` and separately computes the exact floor as `isqrt(k**3)` in `wall_rulers_floor.csv`.

* 61/61 old missing counts reproduce under the original round convention.
* 27/61 rows change width when round is replaced by floor.
* Three rows change $H$: optimal $k=6$: $2\to1$; Ruzsa $p=11$: $6\to5$; Ruzsa $p=59$: $23\to22$.
* Fits below are log-space least squares on **positive rows only**. They are descriptive finite fits, not bounds or asymptotic exponent certificates.

### 3.2 Family table, original round convention

Here $R(k)=\operatorname{round}(k^{3/2})$. The arrays are in increasing source order.

| family | rows | $H(A,R(k))$ | $S(A,R(k))$ | positive-row fit |
|---|---|---|---|---|
| optimal, $k=4..16$ | 13 | 2,1,2,3,2,2,0,4,0,3,0,4,6 | 2,0,2,0,0,0,0,0,0,0,0,0,0 | $0.406603916k^{0.863881157}$, 10 points, 3 zeros |
| Singer | 15 | 1,0,0,0,0,0,0,0,0,0,0,0,0,0,0 | same as $H$ | undefined: one positive point |
| Bose | 15 | 2,3,3,3,4,4,5,5,5,6,6,6,7,8,7 | 0,0,0,0,0,0,0,0,0,0,0,0,1,0,0 | $0.656494899k^{0.588301897}$, 15 points |
| Ruzsa | 15 | see raw table below | see raw table below | $1.258576598k^{0.633139653}$, 15 points |
| cyclic 312/314/319 | 3 | 11,12,11 | 0,0,0 | slope undefined at fixed $k=16$ |

Thus “Singer exactly zero” must be scoped to $q\ge11$ in this panel; the $q=7$ row has $H=S=1$. The previous aggregate algebraic fit also reproduces as $0.949926816k^{0.608876841}$ over 34 positive points; it is not the Ruzsa-only fit.

With the exact-floor convention, Bose and cyclic counts/fits are unchanged, while
\[
\text{Ruzsa: }1.158151205k^{0.653962840},\qquad
\text{optimal: }0.291093858k^{0.987347457}.
\]
The optimal fit is especially sample-sensitive: one changed count is enough to move its slope. This is another reason not to infer an asymptotic exponent from the panel.

### 3.3 Raw Ruzsa table, round convention

$T$ is the number of one-way holes killed by tail feedback, and $C_R$ is exact simultaneous right capacity.

| $p$ | $k$ | $D$ | $w$ | $H$ | $T$ | $S$ | $C_R$ | capacity witness |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 | 6 | 20 | 15 | 4 | 4 | 0 | 0 | — |
| 11 | 10 | 78 | 32 | 6 | 5 | 1 | 1 | 110 |
| 13 | 12 | 112 | 42 | 6 | 6 | 0 | 0 | — |
| 17 | 16 | 194 | 64 | 7 | 7 | 0 | 0 | — |
| 19 | 18 | 265 | 76 | 8 | 8 | 0 | 0 | — |
| 23 | 22 | 392 | 103 | 8 | 8 | 0 | 0 | — |
| 29 | 28 | 607 | 148 | 10 | 10 | 0 | 0 | — |
| 31 | 30 | 737 | 164 | 10 | 10 | 0 | 0 | — |
| 37 | 36 | 1148 | 216 | 13 | 11 | 2 | 1 | 1332 |
| 41 | 40 | 1318 | 253 | 12 | 12 | 0 | 0 | — |
| 43 | 42 | 1610 | 272 | 13 | 12 | 1 | 1 | 1806 |
| 47 | 46 | 1877 | 312 | 14 | 13 | 1 | 1 | 2162 |
| 53 | 52 | 2399 | 375 | 16 | 15 | 1 | 1 | 2756 |
| 59 | 58 | 3071 | 442 | 23 | 20 | 3 | 1 | 3422 |
| 61 | 60 | 3194 | 465 | 14 | 14 | 0 | 0 | — |

Across all 61 curated rows, exact $C_R\le1$. Four rows have strict $C_R<S$. The raw marks, hole lists, silent sites, witnesses, and DFS node counts are in `wall_rulers_round.csv`.

## 4. Near-optimal cells and the real prefix obligation

### 4.1 Archived complete near-optimal cells (COMPUTATION on those cells)

The replay consumed the 109 reflection representatives in the archived `b_census` cells marked `COMPLETE` for $k=6..13$ and $D=D_{\mathrm{opt}},\dots,D_{\mathrm{opt}}+2$. It did **not** claim a new enumeration of those cells and did not use any `CATALOG` cell. Every listed ruler was rechecked, and both orientations were evaluated because right capacity is not reflection invariant. There were 218 oriented rulers (empty cells included in the domain), each at $w=k,2k,R(k)$.

At the rounded natural width:

| $k$ | oriented rulers | $w=R(k)$ | $H$ range | $S$ range | maximum $C_R$ |
|---:|---:|---:|---:|---:|---:|
| 6 | 56 | 15 | 1..4 | 0..3 | 1 |
| 7 | 64 | 19 | 2..4 | 0..2 | 1 |
| 8 | 48 | 23 | 1..6 | 0..1 | 1 |
| 9 | 18 | 27 | 0..4 | 0..1 | 1 |
| 10 | 2 | 32 | 0..0 | 0..0 | 0 |
| 11 | 26 | 36 | 3..5 | 0..1 | 1 |
| 12 | 2 | 42 | 0..0 | 0..0 | 0 |
| 13 | 2 | 47 | 3..3 | 0..0 | 0 |

At all three widths, $C_R\le1$. Eleven ruler-width rows have $C_R<S$. Full cell-by-cell ranges and every witness are in `balls_wall_recompute.out` and `nearopt_wall.csv`.

### 4.2 Proper prefixes at actual completion widths (COMPUTATION)

`prefix_seed_scan.py` tests all 91 proper prefixes of length at least 3 in the 13 optimal rulers for $k=4..16$. For each prefix it checks that every remaining mark is a silent site in $w=D_{\mathrm{full}}-D_s$, hence $m-s\le S\le H$ exactly.

For the optimal 16-mark ruler, the full-ruler short-window table has $H(A,R(16))=6$ at $w=64$. Its prefixes at actual completion widths instead give:

| seed size $s$ | seed diameter $D_s$ | actual $w$ | remaining marks | $H$ | $S$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 4 | 173 | 13 | 170 | 170 |
| 6 | 32 | 145 | 10 | 130 | 125 |
| 9 | 76 | 101 | 7 | 65 | 49 |
| 12 | 134 | 43 | 4 | 16 | 4 |
| 15 | 168 | 9 | 1 | 1 | 1 |

Across the whole 16-mark prefix column, the maxima are $H=170$ and $S=170$. This is not a counterexample to the wall—it verifies the wall. It is a direct demonstration that the selected full-ruler, short-window table does not supply the seed-uniform input required by the conditional extension argument.

## 5. Graded outcome and a minimal next test

* **PROOF, all rulers:** $L(x)$ is the blocking multiplicity; one-way holes are exactly missing short differences; the tail has the shifted-difference characterization; $C_R\le S=H-T\le H$; $D=\binom k2+H(A,D)$; and the conditional prefix inequality in §2.2.
* **COMPUTATION, exact finite scope:** all tables above, 61/61 old-row reproduction, 29,718 independently rechecked sites, all stated exhaustive capacities, 218 archived near-optimal orientations, and 91 proper-prefix rows.
* **GUESS, not yet a diameter mechanism:** a useful route would have to turn the shifted cover $[1,w]\subseteq\Delta\cup(\Delta-Y^+)$, possibly with a bounded number of exceptions, into a uniform bound over every relevant prefix seed. The finite tail-coverage measurements alone do not do that.

The smallest honest extension of this work is to enumerate every affine cut and every proper prefix for one small Singer modulus, then test any proposed uniform bound on both $H$ and the shifted tail cover at the **actual completion widths**. Best cuts alone cannot decide that question. A finite success remains local; a counterexample would identify exactly which uniform formulation fails.

## 6. Reproduction and artifacts

From this member directory:

```bash
python3 balls_wall_recompute.py > balls_wall_recompute.out
python3 balls_wall_validate.py > balls_wall_validate.out
python3 prefix_seed_scan.py > prefix_seed_scan.out
```

The scripts use only the Python standard library. All certificate arithmetic is integral; floating arithmetic appears only in the explicitly descriptive log-space fits.

* `balls_wall_recompute.py`, `balls_wall_recompute.out`: echo/direct/shifted tests, 61-row replay, fits, and near-optimal cell results.
* `balls_wall_validate.py`, `balls_wall_validate.out`: independent raw-CSV verification and both width-convention fits.
* `wall_rulers_round.csv`, `wall_rulers_floor.csv`: raw marks, widths, holes, silent sites, capacities, and witnesses.
* `nearopt_wall.csv`: all 654 near-optimal ruler-width rows.
* `wall_summary.json`: fits, convention differences, and cell ranges.
* `prefix_seed_scan.py`, `prefix_seed_scan.out`, `prefix_seed_scan.csv`: the 91-prefix uniform-obligation scan.
