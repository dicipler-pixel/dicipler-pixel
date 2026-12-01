# E-INTEGER: the stated level-2 relaxation has a closed-form linear diameter

**Status: COMPLETE for the diameter program as stated; calibration premise refuted by an explicit feasible moment distribution.** This is a statement about this one relaxation only, not about $h(N)$ or about actual Sidon rulers.

There are two useful readings of “support.” The main theorem uses the intended atomwise support $1\le X_{ij}\le D$ (equivalently, degree-2 support localizers, including $E[h_ih_j]\ge0$ for nonnegative $h_i,h_j$). The real-valued relaxation does not state an integrality constraint on $D$; if every atom is additionally required to be integral, only a ceiling changes. If support is imposed only on means, an even smaller value is given in §7.

## 1. Reduction and notation

Put $n=k-1$ and $g_i=X_{i,i+1}$ for $i=1,\dots,n$. For a contiguous interval $I=\{i,\dots,j-1\}$, write $X_I=X_{ij}$.

The zero-second-moment triangle equations, together with PSD of the degree-1 moment matrix, make every triangle violation zero in mean and variance and kill all of its cross moments. Thus, in all degree-2 expressions,
$$X_I=\sum_{t\in I}g_t.$$
In particular, all means are additive. If $m=E[g]\in\mathbb R^n$ and $Q=E[gg^T]$, the raw span moment matrix is
$$\begin{pmatrix}1&m^TB^T\\Bm&BQB^T\end{pmatrix},$$
where $(Bg)_I=\sum_{t\in I}g_t$. Its Schur complement is $B(Q-mm^T)B^T$; since $B$ has full column rank, PSD is equivalent to $Q-mm^T\succeq0$. Hence no $436\times436$ optimization is needed. For the diameter bound, the following two-sided argument avoids optimization altogether.

Set
$$h_i=g_i-1\ge0,\qquad H=D-n=\sum_{i=1}^nh_i.$$
The endpoint equality makes $H$ constant. Under the real-valued relaxation $D$ (and hence $H$) is real; under atomwise integral support it is a nonnegative integer.

## 2. Universal lower bound (PROOF, for every feasible point)

Use only the adjacent-gap members of condition (2). For each $i<j$,
$$E[(h_i-h_j)^2]=E[(g_i-g_j)^2]\ge1.$$
Summing the algebraic identity
$$\sum_{i<j}(h_i-h_j)^2=n\sum_i h_i^2-\left(\sum_i h_i\right)^2$$
gives
$$\binom n2\le n\sum_iE[h_i^2]-H^2.\tag{1}$$
Atomwise nonnegativity (or its degree-2 support products) gives
$$H^2-\sum_ih_i^2=2\sum_{i<j}h_ih_j\ge0$$
in every atom, respectively in pseudoexpectation. Therefore $\sum_iE[h_i^2]\le H^2$, and (1) becomes
$$\binom n2\le(n-1)H^2,\qquad\boxed{H^2\ge n/2}.$$
Consequently every feasible diameter satisfies
$$D\ge n+\sqrt{n/2},$$
and under atomwise integral support $D\ge n+\lceil\sqrt{n/2}\rceil$.

## 3. Matching feasible moment distribution (PROOF + exact COMPUTATION)

Take any $H\ge0$ with $2H^2\ge n$. Let $T$ be uniform on $\{1,\dots,n\}$ and define
$$g_i=1+H\,\mathbf1_{\{T=i\}}.$$
Thus the $n$ equally likely atoms are the permutations of $(H+1,1,\dots,1)$, and $D=n+H$. All atoms have exact triangle additivity, endpoint $X_{1k}=D$, and $1\le X_I\le D$. The raw moment matrix of $(1,X)$ is PSD automatically because it is $N^{-1}\sum_{\rm atoms}zz^T$ (with the appropriate number $N=n$ of atoms).

It remains to check every averaged separation, not just adjacent gaps. For intervals $I,J$, put
$$r=|I|,\quad s=|J|,\quad\delta=r-s,\quad q=|I\triangle J|.$$
Then $X_I=r+H\mathbf1_{\{T\in I\}}$. Direct conditioning on $T\in I\setminus J$, $T\in J\setminus I$, and its complement yields
$$\begin{aligned}
E[(X_I-X_J)^2]
&=\Bigl(1-\frac qn\Bigr)\delta^2
+\frac{|I\setminus J|}{n}(H+\delta)^2
+\frac{|J\setminus I|}{n}(\delta-H)^2\\
&=\boxed{\delta^2\left(1+\frac{2H}{n}\right)+\frac{qH^2}{n}}.\tag{2}
\end{aligned}$$
Here $|I\setminus J|-|J\setminus I|=\delta$. For distinct $I,J$, $q\ge1$. If $\delta\ne0$, integrality of $r,s$ gives $\delta^2\ge1$, so (2) is at least 1. If $\delta=0$, distinct equal-cardinality intervals have $q\ge2$, and (2) is at least $2H^2/n\ge1$.

Hence every constraint of the relaxation holds. Combining §§2–3 proves
$$\boxed{D_{\rm bound}^{\mathbb R}(k)=k-1+\sqrt{\frac{k-1}{2}}},$$
and, if atomwise integrality is retained,
$$\boxed{D_{\rm bound}^{\mathbb Z}(k)=k-1+\left\lceil\sqrt{\frac{k-1}{2}}\right\rceil}.$$
Selecting $H=\sqrt{n/2}$ in §3 is the real-valued attainment; selecting its ceiling is the integral attainment. The script `certify.py` checks the integral witness directly with `Fraction` for every unordered span-pair comparison (2016 at $k=9$ and 94395 at $k=30$), for all requested $k$, and independently checks formula (2) against enumeration of all atoms.

## 4. Deficit and requested table (COMPLETE)

The real-valued deficit has the exact expression
$$\boxed{\Delta(k)=k^2-D_{\rm bound}^{\mathbb R}(k)
=k^2-k+1-\sqrt{\frac{k-1}{2}}}.$$
Thus $\Delta(k)/k^2\to1$; in particular $\Delta(k)=\Theta(k^2)$, not $\Theta(k^{3/2})$ and not sub-$k^{3/2}$. The integer-atom convention changes this only to $k^2-k+1-\lceil\sqrt{(k-1)/2}\rceil$.

| $k$ | exact $D_{\rm bound}^{\mathbb R}$ | $D_{\rm bound}^{\mathbb R}$ (decimal) | $\Delta(k)$ (decimal) | $D_{\rm bound}^{\mathbb Z}$ |
|---:|---:|---:|---:|---:|
| 8 | $7+\sqrt{7/2}$ | 8.870828693 | 55.129171307 | 9 |
| 9 | $8+\sqrt4$ | 10.000000000 | 71.000000000 | 10 |
| 10 | $9+\sqrt{9/2}$ | 11.121320344 | 88.878679656 | 12 |
| 11 | $10+\sqrt5$ | 12.236067977 | 108.763932023 | 13 |
| 12 | $11+\sqrt{11/2}$ | 13.345207880 | 130.654792120 | 14 |
| 13 | $12+\sqrt6$ | 14.449489743 | 154.550510257 | 15 |
| 14 | $13+\sqrt{13/2}$ | 15.549509757 | 180.450490243 | 16 |
| 15 | $14+\sqrt7$ | 16.645751311 | 208.354248689 | 17 |
| 16 | $15+\sqrt{15/2}$ | 17.738612788 | 238.261387212 | 18 |
| 17 | $16+2\sqrt2$ | 18.828427125 | 270.171572875 | 19 |
| 18 | $17+\sqrt{17/2}$ | 19.915475947 | 304.084524053 | 20 |
| 19 | $18+\sqrt9$ | 21.000000000 | 340.000000000 | 21 |
| 20 | $19+\sqrt{19/2}$ | 22.082207001 | 377.917792999 | 23 |
| 21 | $20+\sqrt{10}$ | 23.162277660 | 417.837722340 | 24 |
| 22 | $21+\sqrt{21/2}$ | 24.240370349 | 459.759629651 | 25 |
| 23 | $22+\sqrt{11}$ | 25.316624790 | 503.683375210 | 26 |
| 24 | $23+\sqrt{23/2}$ | 26.391164992 | 549.608835008 | 27 |
| 25 | $24+2\sqrt3$ | 27.464101615 | 597.535898385 | 28 |
| 26 | $25+\sqrt{25/2}$ | 28.535533906 | 647.464466094 | 29 |
| 27 | $26+\sqrt{13}$ | 29.605551275 | 699.394448725 | 30 |
| 28 | $27+\sqrt{27/2}$ | 30.674234614 | 753.325765386 | 31 |
| 29 | $28+\sqrt{14}$ | 31.741657387 | 809.258342613 | 32 |
| 30 | $29+\sqrt{29/2}$ | 32.807886553 | 867.192113447 | 33 |

Ordinary least squares on $\log\Delta$ versus $\log k$ for all 23 rows gives
$$\log\Delta=-0.297282637118+2.078934969888\log k.$$
The 23 leave-one-out exponents lie in $[2.074082934739,2.080398230429]$. For the integer-rounded table, the exponent is $2.082457067172$ with leave-one-out range $[2.078345344510,2.083934455474]$. These fits are descriptive; the exact formula above is the proof of the growth rate.

The fixed numerical kill window $[1.35,1.65]$ is not triggered, and neither is the $\le1.2$ “major deliverable” branch. Analytically, however, this relaxation cannot yield a sub-$k^{3/2}$ deficit: its deficit is asymptotic to $k^2$.

## 5. Calibration against actual rulers (exhaustive COMPUTATION)

`enumerate_rulers.py` performs a complete DFS of all sorted integer mark sets with nine marks, first mark 0, last mark 48. It starts with endpoints $(0,48)$ and used distance 48; adding a mark requires all new distances to be mutually unused. Apart from the arithmetic bound leaving exactly enough slots for remaining marks, no candidates are pruned. Therefore every ruler occurs exactly once. A separate leaf check verifies nine distinct sorted marks and 36 distinct positive distances.

Output:
- exactly **80** rulers;
- $14\le L\le32$;
- $\max L=32$, attained by
  $(4,8,5,6,15,1,2,7)$ and its reversal $(7,2,1,15,6,5,8,4)$ in gap notation.

All 80 ordered mark sets, gaps, and exact $L$ values are in `rulers_9_48.json`.

## 6. Why the stated relaxation cannot reproduce $L\le32$ (or even $36$)

First, the symmetric member of §3 at $k=9,D=48$ has $n=8,H=40$. Exact direct enumeration of the eight atoms gives minimum span separation 211. Exchangeability gives every adjacent-gap mean $48/8=6$, hence $E[L]=36$. This alone refutes the required calibration bound 32.

In fact the exact $L$-bound is 85.875. First construct a feasible distribution with that value. Let $B$ be the atom of $W$ with gaps $(41,1,1,1,1,1,1,1)$, for which $L(B)=86$, and define
$$P=\frac{399}{400}B+\frac1{400}W.$$
For any two spans, if the $B$-difference is nonzero, its square is at least 1 and every $W$ moment is at least 211. If the $B$-difference is zero, the span lengths are equal, the large gap lies outside their union, $q\ge2$, and (2) gives the $W$ moment $200q\ge400$. Hence every $P$ moment is at least 1, and
$$E_P[L]=\frac{399}{400}86+\frac1{400}36=\frac{687}{8}.$$
All atoms are integral, additive, supported in $[1,48]$, and have diameter 48, so the raw moment matrix is PSD. Reversal-symmetrizing $P$ preserves feasibility and $L$. This gives an especially simple exact maximizer: on the eight permutations of $(41,1,\dots,1)$, assign weight $1597/3200$ to each of the two endpoint-large-gap permutations and weight $1/3200$ to each of the other six. Direct rational checking of all 2016 span pairs gives minimum separation exactly 1 and $E[L]=687/8$.

For the matching upper bound, subtract 1 from every gap. Then $h_i\ge0$, $\sum h_i=40$, and expansion of $L$ gives
$$86-L=h_2+h_7+2(h_3+h_4+h_5+h_6).$$
Since $0\le h_i\le40$, we have $(h_i-h_j)^2\le40(h_i+h_j)$. Consequently
$$\begin{aligned}
86-E[L]
&\ge \frac{E[(g_2-g_3)^2]+E[(g_3-g_4)^2]+E[(g_4-g_7)^2]}{40}
+\frac{E[(g_5-g_6)^2]}{20}\\
&\ge \frac3{40}+\frac1{20}=\frac18.
\end{aligned}$$
The four displayed adjacent-span pairs are distinct condition-(2) constraints. Therefore
$$\boxed{\max_{\rm stated\ relaxation,\;k=9,\;D=48}E[L]=\frac{687}{8}=85.875}.$$
This is COMPLETE with both an analytic upper certificate and an exact rational primal attainment.

**Consequence:** the owner-supplied “equal-means bound 36” may describe some separately defined, stronger mean program, but it is not an upper bound for the relaxation in the question. The claimed purchase $36\to32$ cannot be encoded by the listed constraints, even with exact triangle additivity.

## 7. Weaker mean-only support reading

If “$1\le X_{ij}\le D$” installs only mean inequalities and no atomwise/degree-2 support consequences, then $D\ge n$ follows from the adjacent-gap means. This is attained by uniformly permuting gaps $(n,0,\dots,0)$: every span mean is its interval length, the endpoint is always $D=n$, and for two distinct intervals $E[(X_I-X_J)^2]=n|I\triangle J|\ge n\ge1$. These atoms violate atomwise lower support but satisfy every mean-only support inequality. So under that reading $D_{\rm bound}=n=k-1$ exactly, and the deficit is $k^2-k+1$ exactly. This ambiguity does not rescue a sub-$k^{3/2}$ deficit.

## 8. Reproducibility and provenance

- `certify.py`: exact rational direct witness checks, formula checks, full real/integer tables, fits and leave-one-out fits, and both calibration distributions. Output: `certify.out`.
- `enumerate_rulers.py`: exhaustive exact integer ruler enumeration. Data: `rulers_9_48.json`.
- No iterative SDP solver, floating optimum, or rounded dual certificate is used.

Hierarchy background: H. D. Sherali and W. P. Adams, “A hierarchy of relaxations between the continuous and convex hull representations for zero-one programming problems,” *SIAM Journal on Discrete Mathematics* 3 (1990), 411–430; J. B. Lasserre, “Global optimization with polynomials and the problem of moments,” *SIAM Journal on Optimization* 11 (2001), 796–817, DOI `10.1137/S1052623400366802`. The 80-ruler/$L\le32$ and equal-means/36 calibration numbers are owner-supplied; the 80-ruler/$L\le32$ part was independently recomputed here. The connection-energy framework is the owner's and is not claimed by this report.
