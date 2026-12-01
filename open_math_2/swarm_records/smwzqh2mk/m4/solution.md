# E-INTEGER: exact reduction, diameter, and calibration

**Status: COMPLETE for (i) the atomwise-support/averaged-separation program described by “per sample”, and (ii) the weaker scalar-mean-support moment program.** No claim about $h(N)$ or about the owner's connection-energy framework is made.

The main result is stronger than a failed $k^{3/2}$ fit: the stated relaxation has only linear diameter growth. With $n=k-1$, its exact real-valued atomwise-support optimum is
$$\boxed{D_{\rm bound}(k)=n+\sqrt{n/2}},$$
and, when the sample gaps are required to be integers,
$$\boxed{D_{\rm bound}^{\mathbb Z}(k)=n+\left\lceil\sqrt{n/2}\right\rceil}.$$
Thus $k^2-D_{\rm bound}(k)=\Theta(k^2)$ in either version. Moreover, the exact fixed-$(9,48)$ $L$-maximum of the atomwise-support moment problem is $687/8=85.875$, not $32$.

## 1. Reduction of the degree-two moments

Put $g_r=X_{r,r+1}$ ($1\le r\le n$), and let $a_I\in\{0,1\}^n$ be the incidence vector of an interval $I=\{i,\ldots,j-1\}$, so that additivity reads $X_I=a_I^{\mathsf T}g$.

For a triangle violation $T= X_{ij}+X_{jl}-X_{il}$, the conditions $E[T^2]=0$ and $E[1]=1$ give $E[T]=0$. The degree-two PSD matrix also gives $E[YT]=0$ for every linear form $Y$ in the spans: the vector representing $T$ is in the kernel of that PSD matrix. In a finitely supported ordinary pseudo-distribution, this is simply the statement $T(x_s)=0$ at every positive-weight atom. Hence, to degree two,
$$X_I=\sum_{r\in I}g_r=a_I^{\mathsf T}g.$$
It suffices to impose the adjacent triangles; the other triangle identities follow linearly.

Define
$$m_r=E[g_r],\qquad Q_{rs}=E[g_rg_s],\qquad
M_g=\begin{pmatrix}1&m^{\mathsf T}\\m&Q\end{pmatrix}\succeq0.$$
Because the singleton spans are included, $M_g$ is a principal submatrix of the original span-moment matrix. Conversely, the whole span matrix is $BM_gB^{\mathsf T}$ for the linear substitution $(1,X)=(1,Ag)$, so its PSD condition adds nothing beyond $M_g\succeq0$. The reduced separation and endpoint conditions are
$$(a_I-a_J)^{\mathsf T}Q(a_I-a_J)\ge1\quad(I\ne J),$$
$${\bf1}^{\mathsf T}m=D,\qquad Q{\bf1}=Dm.$$
The second equality is fixed-total second-moment consistency, $\sum_rg_r=D$ sample by sample. Mean support is $1\le Am\le D{\bf1}$; any degree-two support localizers also rewrite directly as linear inequalities in $(m,Q,D)$.

So the general functional problem needs only an $(n+1)\times(n+1)$ gap-moment matrix, not a $436\times436$ matrix at $k=30$. It has $O(k^2)$ scalar moment unknowns. The PSD condition is equivalently
$$C:=Q-mm^{\mathsf T}\succeq0,\qquad C{\bf1}=0,$$
so residual covariances are genuine: the general relaxation is **not** just an LP over the means. The diameter objective, however, collapses further by the following exact proof.

## 2. Exact diameter bound (PROOF, for every $k\ge3$)

### 2.1 Lower bound

Use only separation between pairs of singleton spans, namely
$$E[(g_r-g_s)^2]\ge1\qquad(1\le r<s\le n).$$
Atomwise support and the fixed endpoint give $g_r\ge1$ and $\sum_rg_r=D$. Write
$$A=D-n\ge0,\qquad y_r=g_r-1\ge0,$$
so $\sum_ry_r=A$ sample by sample. Consequently,
$$\sum_rg_r^2=n+2A+\sum_ry_r^2
\le n+2A+\left(\sum_ry_r\right)^2=n+2A+A^2.$$
Summing the gap-pair separations and using the algebraic variance identity gives
$$\begin{aligned}
\frac{n(n-1)}2
&\le\sum_{r<s}E[(g_r-g_s)^2]\\
&=n\sum_rE[g_r^2]-D^2\\
&\le n(n+2A+A^2)-(n+A)^2=(n-1)A^2.
\end{aligned}$$
Therefore $A^2\ge n/2$ and $D\ge n+\sqrt{n/2}$. If $D$ and the sample gaps are integral, this becomes $D\ge n+\lceil\sqrt{n/2}\rceil$.

These calculations use degree-two consequences of atomwise support, in particular $y_ry_s\ge0$. They are valid for every ordinary distribution on the stated sample support.

### 2.2 Matching feasible moments

Let $A=\sqrt{n/2}$ and take the uniform distribution on the $n$ permutations of
$$(g_1,\ldots,g_n)=(1+A,1,\ldots,1).$$
Each atom has exact additive spans, total $D=n+A$, and every span in $[1,D]$. Its raw moment matrix is the average of rank-one matrices $zz^{\mathsf T}$, $z=(1,X)$, hence PSD without approximation.

Let $T$ be the random position of the large gap. For an interval $I$, $X_I=|I|+A\,1_{T\in I}$. If $I,J$ have cardinalities $r,s$, put $d=r-s$ and $u=|I\triangle J|$. Exact averaging over $T$ gives
$$E[(X_I-X_J)^2]
=d^2+\frac{2Ad^2+A^2u}{n}.\tag{1}$$
If $r\ne s$, then $d^2\ge1$ and the other terms are nonnegative. If $r=s$ and $I\ne J$, then $u\ge2$, so (1) is at least $2A^2/n=1$. Every averaged separation constraint holds and the lower bound is attained.

For integer sample gaps, replace $A$ by $\lceil\sqrt{n/2}\rceil$; equation (1) again proves feasibility. The one-large-gap witness is supported on integer additive configurations in this rounded version.

## 3. Every $k=8,\ldots,30$ (COMPUTATION plus the proof above)

Here $\Delta=k^2-D_{\rm bound}$. Decimals are display only; the exact formulas and rational witnesses are the certificates.

| $k$ | $D_{\rm bound}=n+\sqrt{n/2}$ | $\Delta$ | $D_{\rm bound}^{\mathbb Z}$ | $k^2-D_{\rm bound}^{\mathbb Z}$ |
|---:|---:|---:|---:|---:|
| 8 | 8.870828693387 | 55.129171306613 | 9 | 55 |
| 9 | 10.000000000000 | 71.000000000000 | 10 | 71 |
| 10 | 11.121320343560 | 88.878679656440 | 12 | 88 |
| 11 | 12.236067977500 | 108.763932022500 | 13 | 108 |
| 12 | 13.345207879912 | 130.654792120088 | 14 | 130 |
| 13 | 14.449489742783 | 154.550510257217 | 15 | 154 |
| 14 | 15.549509756796 | 180.450490243204 | 16 | 180 |
| 15 | 16.645751311065 | 208.354248688935 | 17 | 208 |
| 16 | 17.738612787526 | 238.261387212474 | 18 | 238 |
| 17 | 18.828427124746 | 270.171572875254 | 19 | 270 |
| 18 | 19.915475947423 | 304.084524052577 | 20 | 304 |
| 19 | 21.000000000000 | 340.000000000000 | 21 | 340 |
| 20 | 22.082207001484 | 377.917792998515 | 23 | 377 |
| 21 | 23.162277660168 | 417.837722339832 | 24 | 417 |
| 22 | 24.240370349204 | 459.759629650796 | 25 | 459 |
| 23 | 25.316624790355 | 503.683375209645 | 26 | 503 |
| 24 | 26.391164991563 | 549.608835008437 | 27 | 549 |
| 25 | 27.464101615138 | 597.535898384862 | 28 | 597 |
| 26 | 28.535533905933 | 647.464466094067 | 29 | 647 |
| 27 | 29.605551275464 | 699.394448724536 | 30 | 699 |
| 28 | 30.674234614175 | 753.325765385825 | 31 | 753 |
| 29 | 31.741657386774 | 809.258342613226 | 32 | 809 |
| 30 | 32.807886552932 | 867.192113447068 | 33 | 867 |

Exactly,
$$\Delta(k)=k^2-k+1-\sqrt{(k-1)/2}\sim k^2.$$
Thus the asymptotic exponent is $2$, independently of fitting. For the requested finite-range diagnostic, OLS on $(\log k,\log\Delta(k))$, $k=8,\ldots,30$, gives
$$\Delta(k)\approx e^{-0.297282637118}k^{2.078934969888}.$$
All 23 leave-one-out exponents lie in
$$[2.074082934739,\;2.080398230429].$$
For the integer-rounded table, the fitted exponent is $2.082457067172$, with leave-one-out range $[2.078345344510,2.083934455474]$.

Neither stipulated fitted branch occurs: the exponent is not in $[1.35,1.65]$, and is not $\le1.2$. The exact $\Theta(k^2)$ deficit is a stronger negative result about the usefulness of this relaxation than the $k^{3/2}$ branch: it does not even recover the leading quadratic diameter term. This is a statement about this relaxation alone.

## 4. Calibration at $(9,48)$ (COMPUTATION, exact)

### 4.1 The two owner numbers

An independent exhaustive backtracking enumeration, with all $36$ pairwise lengths checked distinct, finds exactly
$$80\text{ oriented rulers,}\qquad \min L=14,\qquad\max L=32.$$
`rulers_9_48.txt` lists all 80; its SHA-256 is
`4535bca61af1c89e31d71895b272a7826f5cda05d66feec97f3a53e07f3687b6`.
This verifies the owner's combinatorial statement. The owner's replay also makes precise what “equal-means $36$” means: the equal-gap profile $g_r=48/8=6$ gives
$$L=(2+2+1+1)\cdot6=36.$$
It is a profile evaluation, not an independently specified SDP optimum.

### 4.2 The relaxation's exact $L$-maximum is $85.875$

Let $h_r=g_r-1\ge0$, so $\sum_{r=1}^8h_r=40$. Pointwise,
$$L=6+2h_1+2h_8+h_2+h_7,$$
and therefore
$$86-L=h_2+h_7+2(h_3+h_4+h_5+h_6).\tag{2}$$
Also $h_i+h_j\le40$ and $|h_i-h_j|\le h_i+h_j$, hence
$$(g_i-g_j)^2=(h_i-h_j)^2\le40(h_i+h_j).\tag{3}$$
Apply (3) to the four pairs $(2,3),(3,4),(4,7),(5,6)$ and take expectations. The right sides combine to exactly (2), so
$$\begin{aligned}
86-E[L]\ge{}&
\frac{E[(g_2-g_3)^2]+E[(g_3-g_4)^2]+E[(g_4-g_7)^2]}{40}\\
&+\frac{E[(g_5-g_6)^2]}{20}
\ge\frac1{40}+\frac1{40}+\frac1{40}+\frac1{20}=\frac18.
\end{aligned}$$
Thus $E[L]\le687/8$.

For attainment, use the eight permutations of the integer gap vector $(41,1,1,1,1,1,1,1)$. Assign probability $1597/3200$ to each atom whose large gap is $g_1$ or $g_8$, and probability $1/3200$ to each of the other six. All atoms satisfy exact additivity, support, and $D=48$. Exact rational enumeration of all $\binom{36}{2}=630$ distinct span pairs gives
$$\min E[(X_I-X_J)^2]=1.$$
The mean gaps are
$$\left(\frac{1677}{80},\frac{81}{80},\frac{81}{80},\frac{81}{80},
\frac{81}{80},\frac{81}{80},\frac{81}{80},\frac{1677}{80}\right),$$
so $E[L]=687/8$, and the four certified separations are all exactly $1$.

Hence the claimed $L\le32$ cannot follow from the displayed averaged separation constraints. The enumeration's $32$ is correct for actual Sidon atoms; the attribution of a four-unit improvement to this level-two encoding is not. The simpler uniform distribution on the same eight atoms also has minimum separation $211$ and $E[L]=36$, independently showing that even $36$ is not an upper bound for the full moment problem.

## 5. Support semantics: the two alternatives

**If “support” means only the scalar mean localizers $1\le E[X_I]\le D$**, rather than atomwise support, the exact diameter is even smaller:
$$D_{\rm bound}=n.$$
The lower bound is $\sum_rE[g_r]\ge n$. For attainment at $D=n$, take the uniform permutations of $(n,0,\ldots,0)$. These atoms need not satisfy support; this is a witness to the scalar moment program only. Every length-$r$ span has mean $r$, and for $I\ne J$,
$$E[(X_I-X_J)^2]=n|I\triangle J|\ge n\ge1.$$
Its raw moment matrix is PSD. Thus the $\Theta(k^2)$ deficit conclusion does not depend on overlooking this weakened support encoding.

**If separation is instead imposed atomwise** together with integer support, every atom is already a genuine Sidon ruler. Mixing such atoms does not relax the finite optimal-ruler problem at all. This third reading cannot be used to present the $32$ enumeration as a new level-two improvement.

## 6. Reproduction and provenance

Run `python3 verify.py` (about 7 seconds here). It checks every integer-rounded witness for every $k=8,\ldots,30$ over all span pairs using `Fraction`, verifies both calibration witnesses and the four-pair certificate, enumerates the 80 rulers, and reproduces both fits. `verification_output.txt` is the captured successful output. No floating-point optimizer or uncertified SDP is used.

Hierarchy references (bibliographic records checked through Crossref):

* H. D. Sherali and W. P. Adams, “A Hierarchy of Relaxations between the Continuous and Convex Hull Representations for Zero-One Programming Problems,” *SIAM Journal on Discrete Mathematics* **3**(3), 411–430 (1990), https://doi.org/10.1137/0403036.
* J. B. Lasserre, “Global Optimization with Polynomials and the Problem of Moments,” *SIAM Journal on Optimization* **11**(3), 796–817 (2001), https://doi.org/10.1137/S1052623400366802.

The $(9,48)$ calibration and the connection-energy framework are the owner's. The owner's replay is `results/meeting01/nine_mark_replay.py`; I independently reran it and also enumerated the rulers in `verify.py`. No connection-energy result is used or claimed.
