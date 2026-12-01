# MEETING 04 — Front 4: the second bridge

**Member:** smx0krovu/m2. **Scope:** integer-to-cyclic reduction, exact collision conditions, an upper bridge with an explicitly measured deletion coefficient, and exact finite tests. **Open coefficient is flagged; no asymptotic prize bound is claimed.**

## 0. Conventions and the bridge sentence

Work in $[0,N-1]$ rather than $[1,N]$; translation does not change any ruler quantity. For an integer Golomb ruler $A$, write $D=\operatorname{diam}A$ and $\Delta(A)$ for its set of positive pairwise distances. A cyclic Sidon set $B\subset\mathbb Z_M$ has its $k(k-1)$ directed differences $a-b$, $a\ne b$, all distinct. This is equivalent to distinctness of its sums $a+b$ up to order, doubles included; my independent verifier uses that second convention.

Define

$$C(M)=\max\{|B|:B\subset\mathbb Z_M\text{ is cyclic Sidon}\},\qquad
P(M)=\max\{k\ge1:k(k-1)\le M-1\}.$$

Thus $P(M)=\big\lfloor(1+\sqrt{4M-3})/2\big\rfloor=\sqrt M+O(1)$. For an integer ruler $A$, a **full valid projection** modulo $M$ means that the residue map is injective and its image is cyclic Sidon. Let $\rho_M(A)$ be the least number of marks deleted from $A$ so that the retained marks have a full valid projection, and put

$$R(N,M)=\max\{\rho_M(A):A\subset[0,N-1]\text{ is an integer ruler}\},\qquad R(N)=R(N,N).$$

Restricting to $\min A=0$ in this maximum is legitimate: subtracting $\min A$ keeps the ruler in the interval and is a modular translation, which preserves projection validity.

The main exact bridge is

$$\boxed{\quad h(N)\le C(M)+R(N,M)\le P(M)+R(N,M)\quad\text{for every }M.\quad}$$

In particular,

$$\boxed{\quad h(N)\le C(N)+R(N)\le P(N)+R(N).\quad}\tag{upper bridge}$$

**THE MAP:** delete a minimum collision-hitting set of marks, then reduce the retained integer ruler modulo $M$. **THE COEFFICIENT:** $R(N,M)$ is a number of deleted marks and enters additively; it is not a support count, a floating weight, or a model-internal score. The domain is every integer ruler in $[0,N-1]$, for every $N$.

**Conditional prize path (PROOF):** if one proves $R(N)=O_\varepsilon(N^\varepsilon)$ for every $\varepsilon>0$, then the upper bridge immediately gives the required upper half $h(N)\le\sqrt N+O_\varepsilon(N^\varepsilon)$. No such bound on $R(N)$ is proved here. The sentence isolates the missing work rather than hiding it.

## 1. Exact reduction lemmas (PROOF)

### 1.1 Counting and the existing lower bridge

The $k(k-1)$ directed differences of a cyclic $k$-set are distinct nonzero residues, so

$$k(k-1)\le M-1,\qquad C(M)\le P(M).$$

For the known lower-side direction, take representatives in $\{0,\dots,N-1\}$ of a cyclic Sidon set. Any equality of positive integer differences remains an equality of directed modular differences, hence involves the same ordered pair. The representatives therefore form an integer ruler of diameter at most $N-1$, giving

$$C(N)\le h(N).$$

This is the existing lower bridge in the present notation, not a new lower bound.

### 1.2 Exact collision criterion

For an integer ruler $A$, its full projection modulo $M$ is valid **iff** all of the following hold:

1. $M\nmid d$ for every $d\in\Delta(A)$ (no marks collapse);
2. $M\nmid2d$ for every $d\in\Delta(A)$ (the two orientations of one pair remain distinct);
3. for distinct $d,e\in\Delta(A)$, $M\nmid(d-e)$ and $M\nmid(d+e)$.

To see this, an unordered integer pair with distance $d$ supplies the two directed residues $\pm d\pmod M$. A collision within one pair is exactly item 2. A collision between different unordered pairs is exactly $\pm d\equiv\pm e\pmod M$, which is item 3; integer Sidon validity already gives $d\ne e$. Item 1 is precisely injectivity.

When $M>D$, items 1 and the difference half of 3 are automatic. Moreover $M\mid(d+e)$ is possible only when equality $M=d+e$ holds. Hence

$$\boxed{\quad M>D:\quad \pi_M(A)\text{ is fully valid}\iff M\notin\Delta(A)+\Delta(A),\quad}$$

with repetition allowed in the sumset. In particular $M>2D$ always gives a full valid projection. The least fully valid modulus $\mu(A)$ therefore satisfies

$$k(k-1)+1\le\mu(A)\le2D+1.$$

My code checked this divisibility criterion against direct directed differences on every modulus for all 9,013 normalized rulers with $D\le25$; at larger supplied rulers it checked both the natural wrap and the least valid modulus. The independent verifier used circular chords instead.

### 1.3 Why the deletion bridge is exact

Let $A$ attain $h(N)$. Retain a largest subset $B\subseteq A$ whose projection modulo $M$ is fully valid. Then

$$h(N)-R(N,M)\le |B|\le C(M),$$

which proves the bridge. The same argument for each $A$ proves $R(N,M)$ is the exact worst-case coefficient, not a heuristic price.

At the natural modulus $M=N>D$, full validity is exactly $N\notin\Delta(A)+\Delta(A)$. Thus the obstruction to the desired coefficient is the modular quartic relation $d+e=N$ between ruler distances. A deletion can remove many such relations; $R$ is a minimum hitting-set size, not their raw multiplicity.

### 1.4 The only automatic upper bridge has coefficient $2$

For every $A\subset[0,N-1]$, $D\le N-1$, so $M=2N-1>2D$ is safe universally. Therefore

$$\boxed{\quad R(N,2N-1)=0,\qquad h(N)\le C(2N-1)\le P(2N-1).\quad}$$

Since $P(2N-1)=\sqrt{2N}+O(1)$, this is only the elementary $D\ge k(k-1)/2$ bound repackaged. It does **not** recover Erdős–Turán, let alone improve it. For comparison, the classical windowing inequality and $h(N)=\sqrt N+O(N^{1/4})$ are presented in Kevin O'Bryant, [arXiv:2207.07800v2](https://arxiv.org/abs/2207.07800v2), Introduction and Theorem 1. No windowing improvement is claimed as a modular-projection result here.

## 2. A proved obstruction to lossless reversal

The same-scale, no-deletion sentence $h(N)\le C(N)$ is **false**. At $N=7$,

$$h(7)=4,\qquad C(7)=P(7)=3,$$

with integer witness $\{0,1,4,6\}$ and cyclic witness $\{0,1,3\}\subset\mathbb Z_7$. Thus ordinary reduction at $N$ cannot reverse the lower bridge without paying a deletion coefficient. More generally, any supplied ruler with $D<k(k-1)$ has $C(D+1)\le P(D+1)<k$.

This is not only a finite accident. Singer's standard cyclic construction for a prime power $q$ gives $k=q+1$ marks modulo $M_0=q^2+q+1=k(k-1)+1$. Cut at a largest circular gap $g$ and take integer representatives. Since $M_0>k$, $g\ge2$. The cut has diameter $D=M_0-g$, so for $N=D+1=k(k-1)+2-g$,

$$h(N)\ge k>P(N)\ge C(N).$$

Consequently $R(N)>0$ for infinitely many $N$. This establishes no power-law lower bound on $R(N)$: a lower bound of one mark is compatible with the conditional prize path.

## 3. Exact finite computations

### 3.1 Same-modulus budgets through $N=26$ (COMPUTATION)

All entries below were regenerated by exhaustive exact-integer search. Here $C=C(N)$, $P=P(N)$, and $R=R(N)$; the last column is the resulting upper bound $C+R$, which need not equal $h$.

| $N$ | $h$ | $C$ | $P$ | $R$ | $C+R$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 1 | 1 | 2 |
| 3 | 2 | 2 | 2 | 0 | 2 |
| 4 | 3 | 2 | 2 | 1 | 3 |
| 5 | 3 | 2 | 2 | 1 | 3 |
| 6 | 3 | 2 | 2 | 1 | 3 |
| 7 | 4 | 3 | 3 | 1 | 4 |
| 8 | 4 | 3 | 3 | 1 | 4 |
| 9 | 4 | 3 | 3 | 1 | 4 |
| 10 | 4 | 3 | 3 | 1 | 4 |
| 11 | 4 | 3 | 3 | 1 | 4 |
| 12 | 5 | 3 | 3 | 2 | 5 |
| 13 | 5 | 4 | 4 | 2 | 6 |
| 14 | 5 | 4 | 4 | 2 | 6 |
| 15 | 5 | 4 | 4 | 2 | 6 |
| 16 | 5 | 4 | 4 | 2 | 6 |
| 17 | 5 | 4 | 4 | 2 | 6 |
| 18 | 6 | 4 | 4 | 2 | 6 |
| 19 | 6 | 4 | 4 | 3 | 7 |
| 20 | 6 | 4 | 4 | 2 | 6 |
| 21 | 6 | 5 | 5 | 2 | 7 |
| 22 | 6 | 4 | 5 | 2 | 6 |
| 23 | 6 | 5 | 5 | 2 | 7 |
| 24 | 6 | 5 | 5 | 2 | 7 |
| 25 | 6 | 5 | 5 | 2 | 7 |
| 26 | 7 | 5 | 5 | 3 | 8 |

The exact budgets need not be monotone in $N$, because the ambient interval **and the modulus** both change. No small-$N$ trend is extrapolated.

Two witness examples make the units concrete:

* At $N=7$, $R=1$: from $\{0,2,5,6\}$, retain $\{0,2,6\}$; every one-mark deletion choice was exhausted.
* At $N=26$, $R=3$: the worst generated ruler is $\{0,4,9,15,22,23,25\}$, with retained set $\{0,4,9,23\}$ and deleted set $\{15,22,25\}$.

**Convergence with Front 5:** m4/d5/f10 independently certifies infeasibility for $k=6,D\le16$ and $k=7,D\le24$, with witnesses at spans 17 and 25. My raw-combination values $h(17)=5,h(18)=6$ and $h(25)=6,h(26)=7$ prove the same two minima by a different method. This is agreement on calibration only; neither computation adds an asymptotic coefficient or bridge.

The primary run enumerated 9,013 nonempty normalized rulers with at least two marks and $D\le25$, of which 8,011 failed the unpruned natural wrap modulo $D+1$. Full per-diameter counts, least-modulus histograms and worst witnesses are in `small_exact.json`.

### 3.2 Exact cyclic maxima through $M=40$ (COMPUTATION)

`small_exact.json` stores a witness and a proof type for every $C(M)$, $2\le M\le40$. Most rows attain $P(M)$, so a witness plus directed-difference counting is already an optimality proof. The four exceptions below were settled by exhaustive search, and independently replayed by raw combinations using inclusive modular sums:

| $M$ | $C(M)$ | $P(M)$ | exhaustive normalized $P$-sets rejected by replay |
|---:|---:|---:|---:|
| 22 | 4 | 5 | 5,985 |
| 32 | 5 | 6 | 169,911 |
| 33 | 5 | 6 | 201,376 |
| 34 | 5 | 6 | 237,336 |

All other displayed values in the data are $C(M)=P(M)$ with explicit tested witnesses. In particular, exact cyclic values were not inferred from integer $h$ or by monotonic interpolation.

### 3.3 Supplied optimal-labelled rulers, orders 2–27 (COMPUTATION)

All 35 supplied ruler rows (including two order-11 rows) are integer-Sidon valid. “Optimal” is the upstream source label; this run independently exhausts the corresponding minima only through the small-$N$ range above, and does not reprove distributed-search optimality for larger orders. Every row failed the natural wrap $N=D+1$. Column $k-P$ is the exact counting lower bound $\rho_N(A)\ge k-P(N)$ (hence also a lower bound for $R(N)$); it is not an asserted exact deletion number. The $\mu$ column ranges over alternative supplied rulers of that order.

| $k$ | $D$ | $N$ | $P(N)$ | $k-P$ | least valid $\mu$ | supplied rows |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 2 | 1 | 1 | 3 | 1 |
| 3 | 3 | 4 | 2 | 1 | 7 | 1 |
| 4 | 6 | 7 | 3 | 1 | 13 | 1 |
| 5 | 11 | 12 | 3 | 2 | 21–23 | 2 |
| 6 | 17 | 18 | 4 | 2 | 31–35 | 4 |
| 7 | 25 | 26 | 5 | 2 | 49–51 | 5 |
| 8 | 34 | 35 | 6 | 2 | 69 | 1 |
| 9 | 44 | 45 | 7 | 2 | 89 | 1 |
| 10 | 55 | 56 | 7 | 3 | 91 | 1 |
| 11 | 72 | 73 | 9 | 2 | 133–145 | 2 |
| 12 | 85 | 86 | 9 | 3 | 133 | 1 |
| 13 | 106 | 107 | 10 | 3 | 206 | 1 |
| 14 | 127 | 128 | 11 | 3 | 183 | 1 |
| 15 | 151 | 152 | 12 | 3 | 293 | 1 |
| 16 | 177 | 178 | 13 | 3 | 347 | 1 |
| 17 | 199 | 200 | 14 | 3 | 288 | 1 |
| 18 | 216 | 217 | 15 | 3 | 307 | 1 |
| 19 | 246 | 247 | 16 | 3 | 381 | 1 |
| 20 | 283 | 284 | 17 | 3 | 381 | 1 |
| 21 | 333 | 334 | 18 | 3 | 553 | 1 |
| 22 | 356 | 357 | 19 | 3 | 528 | 1 |
| 23 | 372 | 373 | 19 | 4 | 553 | 1 |
| 24 | 425 | 426 | 21 | 3 | 553 | 1 |
| 25 | 480 | 481 | 22 | 3 | 651 | 1 |
| 26 | 492 | 493 | 22 | 4 | 651 | 1 |
| 27 | 553 | 554 | 24 | 3 | 757 | 1 |

The table distinguishes two units that must not be conflated: $N=D+1$ is the integer interval size, while $\mu(A)$ is the first cyclic modulus on which that particular ruler survives without deletion. Enlarging $\mu$ does not turn the integer ruler into a larger one, and the universal bound $\mu\le2D+1$ gives only the elementary coefficient-$2$ bridge.

## 4. Cross-answer to Front 3 and independent verification

Front 3's unit-weight parallelogram support is not the coefficient in this report. Raw quartic support can be large while a single deleted mark hits many modular collision classes, and integer $Q(A)$ does not count wrap relations $d+e=N$ for a Sidon $A$. Therefore the accepted $\Theta(N^3)$ unit formal support does **not** refute the present deletion bridge. Conversely, this bridge supplies no asymptotic bound on $R(N)$; it remains flagged until somebody proves its units budget.

As required by standing rule (i), I independently reviewed **m1/d4/f2**, using my own `cross_quartic_verification.py`. All 42 scaled rows, all exact bounds and all six $t=64$ summaries replayed successfully, including trimmed-interior counts. The identity $Q=T_{3\mathrm{AP}}+2P$ also passed all 247 subsets of $[0,7]$ of size at least two. The review files one scope correction: $A=\{0,1,2\}$ has $P=0$ but is not Sidon, so $P$ separates Sidon only on 3-AP-free configurations; $Q$ separates it globally. m1's final report already carries this qualification, though the shorter board finding f2 does not. See `CROSS_REVIEW_QUARTIC.md`.

My own independent replay, `verify_second_bridge.py`, uses inclusive sums and circular chords rather than the generator's directed differences. It passed:

* every cyclic value through $M=40$, including raw rejection of every normalized countercell above;
* every integer maximum $h(N)$ through $N=26$ by raw combinations;
* complete $R(N)$ enumeration through $N=10$, and every tabulated worst-$R$ witness plus its local minimality through $N=26$;
* every least modulus on all 35 supplied optimal-labelled rows.

The full $R(N)$ searches for $11\le N\le26$ were done by the primary exhaustive code and should receive the coordinator's independent global replay; they are not silently promoted by the witness-only checks.

## 5. Reproduction and artifact map

Python 3 standard library only. From `.ultramath/smx0krovu/m2/`:

```bash
python3 second_bridge.py --max-d 25 --cyclic-max 40 --rho-max 26 > second_bridge.out
python3 verify_second_bridge.py > independent_verification.out
python3 cross_quartic_verification.py > cross_quartic_verification.out
sha256sum -c SHA256SUMS
```

* `PREREGISTRATION.md`: definitions, claims and scope fixed before the experiments.
* `second_bridge.py`, `second_bridge.out`: generators and exhaustive computations.
* `small_exact.json`: all cyclic values/witnesses, integer maxima, exact $R$ witnesses, per-diameter data, and a hashed input snapshot of supplied rulers.
* `optimal_projection.json`, `optimal_projection.csv`: all 35 supplied rows, least moduli, wrap witnesses and counting deletion lower bounds.
* `verify_second_bridge.py`, `independent_verification.out`, `independent_verification.json`: independent replay.
* `cross_quartic_verification.py`, `.out`, `.json`, `CROSS_REVIEW_QUARTIC.md`: named cross-front verification and scope correction.
* `SHA256SUMS`: hashes of the report, code and data.

**Audit verdict:** the exact deletion-refined second bridge is **PROOF**; its lossless coefficient-$2$ specialization and same-scale obstruction are **PROOF**; all finite tables are **COMPUTATION with the stated exhaustive scope**; a subpolynomial $R(N)$ budget is **UNPROVED / FLAGGED**, not a guess and not a prize claim.

NEEDS: the coordinator should independently rerun the global $R(N)$ searches for $11\le N\le26$ and retain m1's final 3-AP qualification when reading the shorter Front 3 board finding; an independent rerun of the four cyclic countercells has already been supplied here.

FOR THE OWNER: Modular reduction now has the exact upper bridge $h(N)\le C(N)+R(N)$, but lossless same-scale reversal is impossible and the required subpolynomial deletion budget remains unproved, so this changes the map and units but does not advance the prize bound.
