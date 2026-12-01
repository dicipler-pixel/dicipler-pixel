# LEAD_v5 item 3: exact diameter bound and calibration obstruction

**Status: COMPLETE for the level-2 relaxation literally specified in the task.**
The result is not an estimate of any Sidon-ruler function $h(N)$. It concerns only
this relaxation.

## 1. Moment reduction

Put $n=k-1$ and let $g_i=X_{i,i+1}$ ($1\le i\le n$). For a triangle violation
$T_{ijl}=X_{ij}+X_{jl}-X_{il}$, the conditions $E[1]=1$ and $E[T_{ijl}^2]=0$
give
$$E[T_{ijl}]=0,\qquad E[Y T_{ijl}]=0$$
for every linear form $Y$ in the span variables. (The second assertion also
follows from the degree-two moment PSD by Cauchy--Schwarz.) Thus all first and
second moments of the spans are represented by those of the $n$ gaps:
$$X_I=\sum_{t\in I}g_t,\qquad I=\{i,\ldots,j-1\},$$
at the level required by this relaxation. In particular, no $436\times436$
SDP is needed to determine the diameter objective. The residual degree-two
moment freedom is just the freedom in the gap moments; the moment PSD is
automatically satisfied by the explicit ordinary distributions below.

The equalities used in the lower bound are degree-two consequences of exact
additivity and support. For the upper bound, there is no pseudo-expectation
technicality: I exhibit finitely supported ordinary probability distributions.

## 2. Exact optimum

**THEOREM (PROOF, for every integer $k\ge3$).** Under conditions (1)--(4) as
stated, with real-valued moment variables,
$$\boxed{D_{\mathrm{bound}}(k)=k-1+\sqrt{\frac{k-1}{2}}.}$$
If $D$ is additionally constrained to be an integer, the exact value is
$$\boxed{D_{\mathrm{bound}}^{\mathbb Z}(k)
=k-1+\left\lceil\sqrt{\frac{k-1}{2}}\right\rceil.}$$
The integer-rounded witness below also has integer spans in every atom.

### Lower bound

Exact additivity and $X_{1k}=D$ give $\sum_i g_i=D$ sample by sample, while
support gives $g_i\ge1$. Write $A=D-n\ge0$ and $y_i=g_i-1$. Then $y_i\ge0$ and
$\sum_i y_i=A$, so
$$\sum_i g_i^2=n+2A+\sum_i y_i^2
\le n+2A+\left(\sum_i y_i\right)^2=n+2A+A^2.$$
The separation constraints for the $\binom n2$ pairs of adjacent-gap variables
imply
$$\frac{n(n-1)}2
\le\sum_{i<j}E[(g_i-g_j)^2]
=n\sum_iE[g_i^2]-E\left[\left(\sum_i g_i\right)^2\right]
=n\sum_iE[g_i^2]-D^2.$$
Combining the two displays yields
$$\frac{n(n-1)}2
\le n(n+2A+A^2)-(n+A)^2=(n-1)A^2,$$
and hence $A^2\ge n/2$. This proves $D\ge n+\sqrt{n/2}$.

### Matching feasible moments

Let $A=\sqrt{n/2}$ and take the uniform distribution on the $n$ permutations of
$$(g_1,\ldots,g_n)=(A+1,1,\ldots,1).$$
In each atom, define marks by partial sums and spans by differences of marks.
Then all triangle violations are exactly zero, $1\le X_I\le D$, and
$X_{1k}=D$. Its raw degree-two moment matrix is PSD because it is the weighted
sum of $zz^{\mathsf T}$, where $z=(1,X)$ in each atom.

It remains to check every averaged separation constraint. In an atom, let $T$
be the position of the large gap and set $b_I=1$ if $T\in I$, and $0$ otherwise.
Then
$$X_I=|I|+A b_I.$$
For two span intervals $I,J$, put
$$r=|I|,\quad s=|J|,\quad d=r-s,\quad u=|I\triangle J|.$$
Since $T$ is uniform,
$$E[b_I-b_J]=\frac dn,\qquad
E[(b_I-b_J)^2]=\frac un.$$
Consequently, exactly,
$$E[(X_I-X_J)^2]
=d^2+\frac{2Ad^2+A^2u}{n}.\tag{*}$$
If $r\ne s$, then $d^2\ge1$ and both additional terms are nonnegative. If
$r=s$ and $I\ne J$, then $u\ge2$, so (*) is at least $2A^2/n=1$. Thus every
span-pair constraint holds and the lower bound is attained.

For an integer $D$, replace $A$ by $\lceil\sqrt{n/2}\rceil$. The same formula
(*) proves feasibility, and the lower bound proves optimality.

## 3. Values for every $k=8,\ldots,30$

The entries below use the exact real optimum $D=n+\sqrt{n/2}$ and
$\Delta=k^2-D=k^2-k+1-\sqrt{(k-1)/2}$. Decimal digits are display only; the
closed form and proof are the certificate, not a floating-point solver.

| $k$ | $D_{\mathrm{bound}}$ | $\Delta=k^2-D_{\mathrm{bound}}$ | integer-$D$ optimum |
|---:|---:|---:|---:|
| 8 | 8.870828693387 | 55.129171306613 | 9 |
| 9 | 10.000000000000 | 71.000000000000 | 10 |
| 10 | 11.121320343560 | 88.878679656440 | 12 |
| 11 | 12.236067977500 | 108.763932022500 | 13 |
| 12 | 13.345207879912 | 130.654792120088 | 14 |
| 13 | 14.449489742783 | 154.550510257217 | 15 |
| 14 | 15.549509756796 | 180.450490243204 | 16 |
| 15 | 16.645751311065 | 208.354248688935 | 17 |
| 16 | 17.738612787526 | 238.261387212474 | 18 |
| 17 | 18.828427124746 | 270.171572875254 | 19 |
| 18 | 19.915475947423 | 304.084524052577 | 20 |
| 19 | 21.000000000000 | 340.000000000000 | 21 |
| 20 | 22.082207001484 | 377.917792998515 | 23 |
| 21 | 23.162277660168 | 417.837722339832 | 24 |
| 22 | 24.240370349204 | 459.759629650796 | 25 |
| 23 | 25.316624790355 | 503.683375209645 | 26 |
| 24 | 26.391164991563 | 549.608835008437 | 27 |
| 25 | 27.464101615138 | 597.535898384862 | 28 |
| 26 | 28.535533905933 | 647.464466094067 | 29 |
| 27 | 29.605551275464 | 699.394448724536 | 30 |
| 28 | 30.674234614175 | 753.325765385825 | 31 |
| 29 | 31.741657386774 | 809.258342613226 | 32 |
| 30 | 32.807886552932 | 867.192113447068 | 33 |

Asymptotically,
$$\Delta(k)=k^2-k+1-\sqrt{(k-1)/2}\sim k^2,$$
so the exact growth exponent of the deficit is $2$. For the requested finite
range, ordinary least squares on $(\log k,\log\Delta(k))$ gives
$$\Delta(k)\approx e^{-0.297282637118}\,k^{2.078934969888}.$$
The 23 leave-one-out fitted exponents lie in
$$[2.074082934739,\;2.080398230429].$$
Thus the stipulated fitted-$k^{3/2}$ condition does **not** occur, and neither
does the $\le1.2$ sub-quarter-power branch. What occurs is stronger as a
weakness of the relaxation: its diameter is only $\Theta(k)$ and its deficit is
$\Theta(k^2)$.

## 4. The $(9,48)$ calibration is incompatible with the encoding

The following are exact-rational **COMPUTATION** checks, reproduced by
`verify.py`.

### Simple uniform witness

At $k=9$, take the uniform distribution on all eight permutations of the gaps
$$(41,1,1,1,1,1,1,1).$$
Every atom has $D=48$ and is additively consistent. An exact enumeration of all
$\binom{36}{2}=630$ unordered pairs of distinct span variables gives
$$\min E[(X_I-X_J)^2]=211\ge1.$$
Exchangeability gives $E[g_i]=6$ for every $i$, hence
$$E[2(g_1+g_8)+g_2+g_7]=36.$$
Therefore the relaxation cannot imply $L\le32$ (or any bound below $36$).

### Sharper nonuniform witness

Use the same eight atoms, but assign probability $1597/3200$ to each atom whose
large gap is $g_1$ or $g_8$, and probability $1/3200$ to each of the other six.
All probabilities sum to one. Exact enumeration gives minimum span-pair
separation exactly $1$. The adjacent-gap means are
$$\left(\frac{1677}{80},\frac{81}{80},\frac{81}{80},\frac{81}{80},
\frac{81}{80},\frac{81}{80},\frac{81}{80},\frac{1677}{80}\right),$$
and therefore
$$E[L]=\frac{687}{8}=85.875.$$
On the other hand, every additive configuration with eight gaps at least $1$
and diameter $48$ has $L\le86$, since the total gap excess over $1$ is $40$ and
the largest coefficient in $L$ is $2$. Hence the fixed-$D$ relaxed maximization
value $L_{\mathrm{relax}}$ satisfies
$$85.875\le L_{\mathrm{relax}}\le86.$$
No bound $32$ or $36$ is valid for this encoding.

This computation refutes the claimed implication of the relaxation; it does
not refute the owner-supplied statement about actual integer Sidon rulers. If
that combinatorial statement is correct, a correct encoding intended to recover
it must impose more than the averaged constraints (1)--(4), or use different
semantics.

## 5. Reproduction and provenance

Run `python3 verify.py`. It checks all integer-rounded witnesses for every
$k=8,\ldots,30$ with `Fraction`, checks both calibration distributions over all
630 span pairs exactly, and writes the numerical table and fit. Its captured
output is in `verification_output.txt`.

Hierarchy references (metadata checked through Crossref):

* H. D. Sherali and W. P. Adams, “A Hierarchy of Relaxations between the
  Continuous and Convex Hull Representations for Zero-One Programming
  Problems,” *SIAM Journal on Discrete Mathematics* **3**(3), 411–430 (1990),
  https://doi.org/10.1137/0403036.
* J. B. Lasserre, “Global Optimization with Polynomials and the Problem of
  Moments,” *SIAM Journal on Optimization* **11**(3), 796–817 (2001),
  https://doi.org/10.1137/S1052623400366802.

The $(9,48)$ calibration, the count $80$, and the numbers $32$ and $36$ are the
owner's claims. The connection-energy framework is likewise the owner's
framework; it is neither used nor claimed here. This report makes no $h(N)$
claim.
