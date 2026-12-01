# Window stability of the outside-mark wall instrument

**Member/direction:** m2, d6. **Status:** exact finite computations plus a proof of the stabilization and frontier arguments. No asymptotic or $h(N)$ claim is made.

## 1. Conventions and search scope

A seed is one of the packet's normalized six-mark Sidon rulers $A=(0,\ldots,D)$. For nonnegative integer paddings $p,q$, candidate outside marks are

$$x\in[-p,-1],\qquad y\in[D+1,D+q].$$

`Sidon` always means that all **unordered sums, doubles included**, are distinct. A pair $(x,y)$ is ordered only by its coordinate role (left/right), so it represents the unordered two-mark set exactly once. $L_A$ and $R_A$ are the infinite individually legal left/right sets, and $S_A=A+A=\{a+b:a,b\in A\}$. The location map audited here is

$$J_{p,q}(A)=\{(x,y):x\in L_A\cap[-p,-1],\ y\in R_A\cap[D+1,D+q],\ x+y\notin S_A\}.$$

Two rulers are separated at $(p,q)$ exactly when their **sets** $J_{p,q}$ differ in the same coordinates. Equal cardinalities are not separation. Pooled chart totals below sum over both rulers of each pair; each candidate placement and each wall collision is counted once.

**COMPUTATION — COMPLETE:** the census is the packet's 66,457 normalized rulers, 66,426 spectra, and 31 ambiguous two-ruler families with diameters $15\le D\le40$ (the ambiguous diameters actually occurring are 17–40). All 31 pairs were audited, not just the 17 with $D>30$.

## 2. Finite stabilization and why the wall formula is exact

**PROOF:** For one left mark $x<0$, $2x$ cannot equal an old sum (negative versus nonnegative). A mixed collision $x+a=b+c$ forces $x=b+c-a\ge-D$. Hence every $x<-D$ is individually legal. Similarly, $y+a=b+c$ forces $y=b+c-a\le2D$, and $2y>2D$ cannot equal an old sum. Every $y>2D$ is individually legal.

Given two individually legal outside marks, equal sums involving both new marks reduce as follows. Equalities such as $x+y=x+a$ or $2x=x+a$ force $y=a$ or $x=a$ and are impossible. The nontrivial double-cross cases are also geometric: $2x=y+a$ is impossible because the left side is negative and the right side positive; $2y=x+a$ is impossible because $2y>2D$ while $x+a<D$; and $x+a=y+b$ is impossible because $x+a<D<y+b$. Sums involving just one new mark were already checked individually. Thus the sole joint obstruction is $x+y=a+b$, including $a=b$. This establishes the displayed formula for $J_{p,q}$.

Consequently all windows are determined by the finite signature

$$I(A)=\big(([-D,-1]\setminus L_A),\ ([D+1,2D]\setminus R_A),\ S_A\big).$$

**PROOF:** Equal $I(A),I(B)$ imply equal $J_{p,q}$ in every window. Conversely, if the individual illegal lists differ, choose a very remote partner on the other side so that both partners are individually legal and the cross sum lies outside $[0,2D]$; this exposes the individual-legality difference. If $s\in S_A\triangle S_B$, a wall-only difference is exposed by completely remote marks as follows:

* if $s\ge D$, take $x=-D-1$, $y=s+D+1$;
* if $s<D$, take $x=s-2D-1$, $y=2D+1$.

Both marks are beyond the individual-illegal bands, $x+y=s$, and both paddings are at most $2D+1$. One joint placement is killed and the other survives. Hence unequal finite signatures imply separation in some finite window; this is not a stopped or merely empirical assertion.

## 3. Why padding 10 and padding 21 must not be conflated

**COMPUTATION — COMPLETE for the 17 pairs with $D>30$:**

| symmetric padding $p=q$ | raw placements $34p^2$ | pass both individual checks | joint survivors | wall loss | different location maps |
|---:|---:|---:|---:|---:|---:|
| 10 | 3,400 | 549 | 139 | 410 | 16/17 |
| 21 | 14,994 | 2,883 | 1,013 | 1,870 | 17/17 |

At $p=21$, exactly one pair has equal joint counts at different locations: global pair id 21,

$$A=(0,4,5,18,26,35),\qquad B=(0,4,21,22,30,35),$$

has 23 survivors on each ruler but unequal location sets. At $p=10$ it instead has counts 4 and 3; the equal-count phenomenon is window-dependent.

**FINDING — convention inconsistency, not a failure of the numerical chart:** the literal instruction “21 positions on each side (symmetric padding 10)” is internally inconsistent. The claimed totals use $p=21$: $x\in[-21,-1]$ and $y\in[D+1,D+21]$. Padding 10 gives the smaller totals above and misses global id 14,

$$A=(0,2,5,14,24,31),\qquad B=(0,2,9,12,26,31),$$

for which $J_{10,10}(A)=J_{10,10}(B)=\varnothing$. This pair first separates at symmetric padding 11. Independent full eight-mark sum tests agree with these counts.

## 4. Exact asymmetric and symmetric frontiers

**PROOF:** Enlarging either window preserves every old placement. A differing placement $(x,y)$ is visible exactly when $p\ge-x$ and $q\ge y-D$. The set of all differing placements gives the Pareto-minimal separating windows directly. In particular, separation is monotone under coordinatewise window expansion.

The script enumerates every placement through $p=q=100$. Every pair already has a bounded difference. Any difference outside that square has both padding coordinates $>100$ and is dominated by the known bounded difference, so the reported per-pair **Pareto frontiers are exact for arbitrary nonnegative windows**, not merely complete up to 100. A separate run with cutoff 81 produced identical frontiers.

**COMPUTATION — COMPLETE:** all 31 pairs are separated at symmetric padding 20; all 17 large-diameter pairs are separated at symmetric padding 11. The Pareto-minimal universal rectangles are

| population | minimal $(p,q)$ separating every pair in that population |
|---|---|
| all 31 (and the 14 with $D\le30$) | $(19,24),(20,20),(21,18),(24,14)$ |
| the 17 with $D>30$ | $(4,15),(6,11),(11,5),(15,4)$ |

Per-pair data follow; JSON stores both ruler coordinate tuples and all supporting counts.

| id | $D$ | least symmetric $p$ | Pareto-minimal $(p,q)$ |
|---:|---:|---:|---|
| 0 | 17 | 20 | (14,22), (18,20), (21,14) |
| 1 | 18 | 20 | (19,21), (20,12), (23,9) |
| 2 | 19 | 20 | (13,20), (20,18), (21,13) |
| 3 | 20 | 17 | (16,18), (17,16), (21,10) |
| 4 | 21 | 20 | (15,24), (20,12), (24,4) |
| 5 | 23 | 20 | (11,20), (20,11), (24,7), (26,2) |
| 6 | 23 | 19 | (11,19), (19,18), (24,11) |
| 7 | 25 | 17 | (6,24), (8,17), (19,15), (22,8) |
| 8 | 26 | 20 | (3,21), (13,20), (20,4) |
| 9 | 27 | 18 | (2,22), (5,21), (9,18), (18,2) |
| 10 | 28 | 13 | (2,14), (8,13), (13,3), (14,2) |
| 11 | 29 | 6 | (3,6), (22,4) |
| 12 | 29 | 13 | (2,13), (13,2) |
| 13 | 30 | 7 | (1,10), (7,1) |
| 14 | 31 | 11 | (4,15), (6,11), (11,1) |
| 15 | 31 | 6 | (1,12), (6,3), (23,1) |
| 16 | 32 | 6 | (3,6), (6,4) |
| 17 | 33 | 9 | (2,11), (3,9), (10,2) |
| 18 | 34 | 5 | (1,5), (15,1) |
| 19 | 34 | 4 | (1,7), (4,1) |
| 20 | 35 | 6 | (3,6), (6,4) |
| 21 | 35 | 6 | (2,10), (3,6), (6,2) |
| 22 | 36 | 3 | (1,5), (3,1) |
| 23 | 36 | 2 | (2,1) |
| 24 | 37 | 6 | (1,10), (3,8), (6,1) |
| 25 | 37 | 7 | (2,7), (7,3), (8,2) |
| 26 | 38 | 4 | (2,5), (4,2) |
| 27 | 38 | 6 | (3,6), (6,4) |
| 28 | 38 | 3 | (1,3), (3,1) |
| 29 | 39 | 4 | (1,7), (4,2), (7,1) |
| 30 | 40 | 3 | (1,5), (3,1) |

The complete least-symmetric-padding histogram is

$$\{2:1,3:3,4:3,5:1,6:7,7:2,9:1,11:1,13:2,17:2,18:1,19:1,20:6\}.$$

## 5. What is genuinely added by the two-mark wall

**COMPUTATION — COMPLETE:** $S_A\ne S_B$ for every one of the 31 homometric pairs. By the proof in §2, every pair therefore has a wall-only difference in some sufficiently remote window, independently of whether its single-mark legal sets agree.

Exactly two pairs (global ids 0 and 18) have identical infinite left/right individually legal sets. They are the diameter-17 pair

$$A=(0,1,4,10,12,17),\qquad B=(0,1,8,11,13,17)$$

and its dilation by 2. Thus these are not merely identical frames in a truncated chart: **for every window, all one-mark outside legality data coincide**, while joint wall maps differ. For id 0 the first symmetric separation is at 20; one witness is $(x,y)=(-18,37)$ in window $(18,20)$, where $x+y=19=8+11$ kills $B$ and survives $A$. For id 18 the first symmetric separation is at 5; $(x,y)=(-1,39)$ has sum $38=16+22$ and gives the analogous witness.

**Scope:** at a fixed small window, additional pairs can have identical truncated single-mark frames. For example ids 18, 22, 28, 30 are wall-separated with equal frames at padding 10, and ids 18 and 28 have this property at padding 21. Only ids 0 and 18 remain frame-equal after the complete finite illegal bands are checked. The other 29 pairs differ somewhere in their one-mark outside data.

This is an exact location invariant, not just a wall-loss scalar. It does not imply a uniform loss bound, an asymptotic exponent, or an upper estimate for $h(N)$.

## 6. Witnessed failure mode: fixed absolute padding does not commute with dilation

**COMPUTATION — COMPLETE for exact coordinate-dilation grouping within these 31 pairs:** four primitive/doubled groups occur. Their least symmetric paddings are:

| primitive id / doubled id | primitive $D$ / doubled $D$ | primitive least $p$ / doubled least $p$ |
|---|---:|---:|
| 0 / 18 | 17 / 34 | 20 / 5 |
| 1 / 22 | 18 / 36 | 20 / 3 |
| 2 / 28 | 19 / 38 | 20 / 3 |
| 3 / 30 | 20 / 40 | 17 / 3 |

These are exact counterexamples to transferring a fixed absolute wall window along dilation. The issue is not loss of Sidonicity: both coordinate sets and their sumsets dilate, but $[-p,-1]$ and $[D+1,D+p]$ do not dilate when $p$ is held fixed. Window expansion remains monotone (§4); rescaling the seed while keeping absolute padding fixed is a different operation. No claim is made here about other affine symmetries or arbitrary dilations outside the census.

## 7. Reproduction and integrity checks

Run from the project root:

```bash
cd .ultramath/smwzhz6tf/m2
python3 window_stability.py
```

The default run takes about two seconds here and writes:

* `window_stability_pairs.json`: coordinates, sumset differences, complete-frame status, selected counts, and exact frontiers for all 31 pairs;
* `window_stability_symmetric.csv`: separation/frame statistics for every padding 1–100;
* `window_stability_summary.json`: chart totals, universal frontiers, global pure-wall ids, and dilation groups;
* this report and `window_stability.out` when stdout is redirected with `python3 window_stability.py > window_stability.out`.

Checks executed by the script:

1. exact census totals and all claimed padding-10/21 chart totals are asserted;
2. bitmap row comparisons are checked against direct location-set construction at several symmetric and asymmetric windows for every pair;
3. at maximum padding, all $62\cdot100^2=620{,}000$ raw candidate placements are independently tested as full eight-mark rulers using unordered sums including doubles, and agree with the single-legal/wall formula;
4. cutoff 81 versus cutoff 100 was separately checked to give identical per-pair and universal frontiers and all summary data.

**Search status:** COMPLETE for the stated census and every bounded window tested; unbounded window conclusions are PROOF via §2 and the domination argument in §4. No UNKNOWN searches and no GUESS claims remain in this direction.
